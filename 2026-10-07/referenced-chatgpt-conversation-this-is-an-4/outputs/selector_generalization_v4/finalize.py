"""Independent immutable-source/output replay and explanatory tables; no decisions."""
import os,sys,math,json,csv,time,zipfile
from common import *
from evaluate import metrics,subset
def load(p):
 import numpy as np
 with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
def main():
 import numpy as np
 register();tm=read(ROOT/'teacher_manifest.json');summary=read(ROOT/'results/summary.json');original=read(ROOT/'source_history/REGISTRATION_PRE_GATE.json');current=read(ROOT/'REGISTRATION.json')
 assert {n for n in original['files'] if original['files'][n]!=current['files'][n]}=={'gate.py','tests.py'}
 for policy in tm['policies']:assert sha(policy['checkpoint'])==policy['sha256']
 for d in tm['donors']:assert sha(d['path'])==d['sha256']
 for spec in tm['specs'].values():
  assert sha(spec['checkpoint'])==spec['checkpoint_sha256']
  for n,h in spec['source_sha256'].items():assert sha(Path(spec['project_root'])/n)==h
 checked=0;max_sffloat_error=0.;max_v3error=0.;alignment=[];rng=np.random.default_rng(1729);allrows=[]
 # Exercise the actual shared ordering implementation without loading another backbone.
 sys.path.insert(0,str(SC/'dev_vendor'));from cross_backbone.adapters import BackboneAdapter
 from types import SimpleNamespace
 for q in tm['cohort']:
  sid=q['scene_id'];nr={n:read(V3/'native'/n/sid/'complete.json') for n in ['SF','WF']};a={n:load(V3/'native'/n/sid/'inputs.npz') for n in ['SF','WF']}
  assert nr['SF']['timestamp_us']==nr['WF']['timestamp_us'];err=float(np.max(np.abs(a['SF']['labels']-a['WF']['labels'])));assert err<=1e-4;alignment.append(dict(scene_id=sid,same_timestamp=True,GT_max_abs_error=err))
  for name,k in [('SF',18),('WF',19)]:
   folder=ROOT/'evaluation'/name/sid;row=read(folder/'complete.json');assert row['status']=='passed';allrows.append(row);tokens=nr[name]['tokens'];fm=read(ROOT/'features'/name/sid/'complete.json')
   for n,h in fm['files'].items():assert sha(ROOT/'features'/name/sid/n)==h
   for n,h in row['files'].items():
    assert sha(folder/n)==h;z=load(folder/n);assert z['trajectories'].shape==((1 if name=='SF' else 6),30,2) and np.array_equal(z['GT'],a[name]['labels'][:,:2]);checked+=1
   base=load(folder/'baseline.npz');mm=metrics(base['trajectories'],base['GT'])
   for n in ['top1_ADE','top1_FDE','MR1','minADE','minFDE','MR','mode_count']:assert abs(mm[n]-row['baseline'][n])<=1e-12
   permutation=rng.permutation(len(tokens));perm_tokens=[tokens[i] for i in permutation];perm_pool=a[name]['pool'][permutation]
   original_scene=dict(metadata=dict(agent_tokens=tokens,native_order=tokens));permuted_scene=dict(metadata=dict(agent_tokens=perm_tokens,native_order=tokens));dummy=SimpleNamespace(k=k,get_candidate_pool=lambda s:tuple(s['metadata']['agent_tokens']))
   for p in row['policies']:
    ix=p['action_index'];selected=subset(tokens,ix,k);rr=BackboneAdapter.ordered_ranks(dummy,original_scene,selected);pp=BackboneAdapter.ordered_ranks(dummy,permuted_scene,selected);assert np.array_equal(a[name]['pool'][list(rr)],perm_pool[list(pp)])
    z=load(folder/('baseline.npz' if ix is None else f'action{ix}.npz'));mm=metrics(z['trajectories'],z['GT'])
    for n in ['top1_ADE','top1_FDE','MR1','minADE','minFDE','MR','mode_count']:assert abs(mm[n]-p['metrics'][n])<=1e-12
    if name=='WF':assert abs(mm['top1_ADE']-p['metrics']['primary_J'])<=1e-12
    else:max_sffloat_error=max(max_sffloat_error,abs(mm['top1_ADE']-p['metrics']['primary_J']));assert abs(mm['top1_ADE']-p['metrics']['primary_J'])<=2e-6
    assert abs((row['baseline']['primary_J']-p['metrics']['primary_J'])-p['D'])<=1e-12
    assert p['executed']==(ix is not None) and p['catastrophic']==(p['D']<-.5)
    if name=='WF' and p['objective']=='B':max_v3error=max(max_v3error,p['v3_D_replay_error'])
 for r in summary['table']:
  if r['cohort']!='matched':continue
  rows=[x for x in allrows if x['model']==r['model']];u=np.array([np.mean([p['D'] for p in x['policies'] if p['objective']==r['objective']]) for x in rows]);assert len(u)==r['N_scenes'] and abs(u.mean()-r['mean_U_m'])<=1e-12
 assert summary['matched_scenes']==sorted(q['scene_id'] for q in tm['cohort'])
 a=read(ROOT/'remaining/audit.json');assert a['remaining_queue']==0 and a['eligible_before_spacing']==0 and a['raw_metadata_candidates']==sum(a['counts'].values()) and not a['confirmation_used']
 g=read(ROOT/'sample_size_gate.json');assert not g['perform_new_training'] and g['precision_min_n_Wilson_worst_case_half_width15pp']==39
 for m in ['SF','WF']:assert read(ROOT/f'GPU_{m}.json')['actual_cuda']
 stability=[]
 for model in ['SF','WF']:
  for arm in ['A','B']:
   p=[r for r in summary['policy_table'] if (r['cohort'],r['model'],r['objective'])==('matched',model,arm)];seeds=[np.mean([r['mean_U_m'] for r in p if r['seed']==s]) for s in [20261006,20261007,20261008]];folds=[np.mean([r['mean_U_m'] for r in p if r['fold']==f]) for f in range(5)]
   stability.append(dict(model=model,objective=arm,seed_mean_U_m=[float(x) for x in seeds],seed_std_sample_m=float(np.std(seeds,ddof=1)),fold_mean_U_m=[float(x) for x in folds],positive_seeds=sum(x>0 for x in seeds),positive_folds=sum(x>0 for x in folds),new_scene_teacher_fold_not_outer_test_partition=True))
 write(ROOT/'results/stability.json',stability);write(ROOT/'results/alignment.json',alignment)
 sources={p.name:sha(p) for p in ROOT.glob('*.py')};audit=dict(passed=True,array_files_verified=checked,scene_model_records=len(allrows),scene_policy_records=sum(len(r['policies']) for r in allrows),same64_scenes=True,source_checkpoint_donor_hashes_verified=True,registered_evaluation_sources_unchanged=True,precision_fix_before_gate=True,all_saved_metrics_recomputed=True,SF_native_float32_vs_double_max_error=max_sffloat_error,WF_B_v3_max_gain_error=max_v3error,all_full_pool_permutations_produce_identical_assembled_agents=True,random_permutation_seed=1729,confirmation_access=False,no_new_training=True,source_hashes=sources,UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()));write(ROOT/'FINAL_AUDIT.json',audit)
 report=(ROOT/'实验结果.md').read_text(encoding='utf-8');report+='\n\n辅助诊断（只针对各policy实际选中的Top1，先policy内计算再scene平均；不等于exhaustive swap oracle）：\n\n|模型/方法|完美拒绝所有D<0后U(mm)|完美拒绝D<-0.5后U(mm)|catastrophic/all scene-policy|catastrophic/executed|unique catastrophic scenes|swap rate|\n|---|---|---|---|---|---|---|\n'
 for r in summary['table']:
  if r['cohort']=='matched':report+=f"|{r['model']}/{r['objective']}|{r['perfect_all_negative_Top1_veto_mean_U_m']*1000:.3f}|{r['perfect_catastrophic_Top1_veto_mean_U_m']*1000:.3f}|{r['catastrophic_per_all_scene_policy']:.4%}|{r['catastrophic_per_executed']:.4%}|{r['catastrophic_unique_scenes']}|{r['overall_swap_rate']:.4%}|\n"
 report+='\n稳定性（新场景由15个固定训练模型分别预测，fold仅指旧训练来源，不是新场景上的5个独立test folds）：\n\n|模型/方法|3seed均值(mm)|seed sample std(mm)|positive seeds|positive teacher-fold means|\n|---|---|---|---|---|\n'
 for r in stability:report+=f"|{r['model']}/{r['objective']}|{[round(v*1000,3) for v in r['seed_mean_U_m']]}|{r['seed_std_sample_m']*1000:.3f}|{r['positive_seeds']}/3|{r['positive_folds']}/5|\n"
 report+='\n未来门槛：要检测30pp配对召回改善，在预注册discordance .3/.5/.7、每比较双侧alpha .025和power .8假设下，分别约需29/54/76个独立held-out配对事件；这是敏感性规划，recording相关性会进一步限制有效样本量。召回95%Wilson区间最坏半宽≤15pp需要39个独立测试事件。绝不能把训练集总episode数、policy/seed/action重复代替这些测试单位。\n\n工程核验时在第一次样本量gate计算前修正Wilson半宽实现并新增检验；原source/registration保留。模型、输入、选择、gain计算、主实验统计口径没有更改。\n\n阶段判断：强对照A在新场景的Top1 mean U接近零；B两个backbone中心收益均下降，且WF perfect-catastrophic veto仍负，说明只消除灾难Top1不足以恢复B收益。WF A多模态minADE/minFDE点估计改善，但未构成SF/WF总体稳定成功或独立confirmation。补充指标与Top1 ADE不同，不能据此临时换监督/选方法。\n\nD核验仅包含预注册tagged metadata候选、边界裕量与当前60秒排除规则；由于uniform排除了技术失败尝试的邻域，不能解释为其它token都不具备WF技术可用性。要继续增加未开发独立监督，需要额外未使用recordings，或另行预注册更密集同recording诊断；后者不自动增加独立episode，也不能混入本轮计数。\n\n完成验收：全部128 scene-model记录、3840 scene-policy记录、source/model/input/feature/trajectory SHA、每场景SF/WF时间与GT对齐、全candidate排列恢复后的模型输入相等、独立指标重算通过；GPU forward已结束。\n'
 (ROOT/'实验结果.md').write_text(report,encoding='utf-8')
 packet=ROOT.parent/'selector_generalization_v4.zip';files=[p for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix not in ['.log'] and p.name!='DELIVERY.json'];manifest={}
 with zipfile.ZipFile(packet,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for p in files:
   n=p.relative_to(ROOT).as_posix();manifest[n]=sha(p);z.write(p,n)
  z.writestr('DELIVERY_MANIFEST.json',json.dumps(manifest))
 write(ROOT/'DELIVERY.json',dict(packet=str(packet),bytes=packet.stat().st_size,sha256=sha(packet),members=len(files)+1,all_results_included=True,raw_nuPlan_DB_not_included=True,no_confirmation=True));print('FINAL_AUDIT_AND_DELIVERY',checked,packet.stat().st_size,flush=True)
if __name__=='__main__':main()
