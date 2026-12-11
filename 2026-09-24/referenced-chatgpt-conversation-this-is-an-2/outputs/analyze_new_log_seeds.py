import csv
import itertools
import json
import math
from pathlib import Path,PurePosixPath
import sys
import tarfile
import numpy as np

ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'outputs'))
from new_log_seed_confirmation_v1.common import checked,load,sha,code_hashes
from new_log_seed_confirmation_v1._engine.common import load_pool,validate_panel
from new_log_seed_confirmation_v1.result_checks import load_manifest,load_result
from new_log_seed_confirmation_v1.statistics import top_actions,scene_metrics,direction_summary,cluster_mean
from controlled_seed_extension_v1.workflow import require_close
from new_log_seed_confirmation_v1.workflow import unused_groups,IDS

archive=Path('C:/Users/12254/Downloads/new_log_seed_confirmation_results_v1.tar.gz')
received=ROOT/'work/new_log_seed_received_v1'
assert not received.exists();received.mkdir(parents=True)
with tarfile.open(archive) as f:
    names=set()
    for m in f.getmembers():
        p=PurePosixPath(m.name)
        assert not p.is_absolute() and '..' not in p.parts and '\\' not in m.name and ':' not in m.name
        assert m.isfile() or m.isdir()
        assert m.name not in names;names.add(m.name)
    f.extractall(received,filter='data')
root=received/'new_log_seed_workspace_v1';code=received/'new_log_seed_confirmation_v1'
contract=checked(load(root/'contract.json'));plan=checked(load(root/'candidate_plan.json'))
assert contract['code_sha256']==code_hashes()
for name,h in contract['code_sha256'].items():assert sha(code/name)==h
assert sha(root/'models.json')==contract['models_sha256'] and sha(root/'candidate_plan.json')==contract['candidate_plan_sha256']
assert (root/'run.exitcode').read_text().strip()=='0'
summary=load(root/'tables/summary.json');record=checked(load(root/'tables/completion.json'))
assert summary['contract_signature']==record['contract_signature']==contract['signature']
for name,h in record['file_sha256'].items():assert sha(root/'tables'/name)==h
export=checked(load(root/'received/export_manifest.json'))
omitted=[]
for name,h in export['files'].items():
    if name.endswith('.ckpt'):omitted.append(name);continue
    assert sha(root/'received'/name)==h
assert len(omitted)==3
assert export['signature']==contract['export_signature'] and export['code_sha256']==contract['code_sha256']
oldroot=ROOT/'work/confirmation_received_v1'
for name,h in contract['previous_files'].items():assert sha(oldroot/name)==h
oldplan=checked(load(oldroot/'inventory/candidate_plan.json'));oldstate=checked(load(oldroot/'pools/extraction_audit.json'))
expected,excluded,attempted=unused_groups(oldplan,oldstate,export['training_parents'])
assert plan['groups']==expected and plan['excluded_recordings']==excluded and len(expected)==20
state=checked(load(root/'pools/extraction_audit.json'))
assert state['plan_signature']==plan['signature'] and state['status']=='complete'
panel=validate_panel(root/'panel/panel.json',root/'pools')
assert panel['extraction_audit_sha256']==sha(root/'pools/extraction_audit.json')
assert panel['candidate_plan_signature']==plan['signature'] and panel['entries']==state['accepted']
groups=sorted(e['group'] for e in panel['entries']);n=len(groups)
assert n==len(set(groups))==20 and set(groups)=={g['group'] for g in expected}
assert not set(groups)&set(excluded)
gate=checked(load(root/'replay/replay_gate.json'))
assert gate['contract_signature']==contract['signature'] and gate['panel_signature']==panel['signature'] and gate['all_three_passed']
replay={mid:checked(load(root/'replay'/(mid+'.json'))) for mid in IDS}
assert all(r['contract_signature']==contract['signature'] and r['passed'] and r['maximum_error_m']<=1e-5 for r in replay.values())
models=checked(load(root/'models.json'))
oldmodels=checked(load(ROOT/'work/controlled_seed_extension_received_v1/controlled_seed_extension_workspace_v1/models.json'))
ms={mid:load_manifest(root/'runs',mid,panel)[0] for mid in IDS}
for spec,prior in zip(models['models'],oldmodels['models']):
    assert spec['id']==prior['id'] and spec['checkpoint_sha256']==prior['checkpoint_sha256']
    assert ms[spec['id']]['model']==spec and ms[spec['id']]['checkpoint_sha256']==prior['checkpoint_sha256']
    assert ms[spec['id']]['code_sha256']==prior['source_sha256']
bootstrap=load(root/'tables/bootstrap_plan.json');draws=np.array(bootstrap['draws'])
assert bootstrap['groups']==groups and np.array_equal(draws,np.random.default_rng(contract['selection_seed']).integers(0,n,(2000,n)))
rows=[];sensitivity=[];swap_count=0
for e in panel['entries']:
    _,meta=load_pool(root/'pools'/(e['scene_id']+'.npz'))
    cache={mid:load_result(root/'runs',mid,e,meta,panel,ms[mid]) for mid in IDS}
    for mid,(D,j,r) in cache.items():
        swap_count+=D.size;g=max(0.,float(D.max()))
        assert r['result_source']=='fresh_exact_r1'
        sensitivity.append(dict(scene_id=e['scene_id'],group=e['group'],model=mid,baseline_ADE_m=j,G1_m=g,G1_over_J0=g/j,uniform_gain_m=float(D.mean())))
    for s,t in itertools.permutations(IDS,2):
        A,ja,_=cache[s];B,jb,_=cache[t];chosen,detail=top_actions(A)
        rows.append(dict(scene_id=e['scene_id'],group=e['group'],source=s,target=t,**detail,**scene_metrics(A,B,ja,jb,chosen,1e-5)))
assert swap_count==summary['total_swaps']==18738
extra={}
for s,t in itertools.permutations(IDS,2):
    k=s+'->'+t;rs=[r for r in rows if r['source']==s and r['target']==t]
    require_close(direction_summary(rs,groups,draws),summary['directions'][k])
    v=np.array([r['top5_gain_m'] for r in rs]);q=np.sort(v)
    extra[k]=dict(U_median=float(np.median(v)),U_leave_one_parent_out_mean_range=[float(((v.sum()-v)/(n-1)).min()),float(((v.sum()-v)/(n-1)).max())],U_remove_largest_1_mean=float(q[:-1].mean()),U_largest_3_sum_over_net=float(q[-3:].sum()/v.sum()))
for mid in IDS:
    for key in ('baseline_ADE_m','G1_m','G1_over_J0','uniform_gain_m'):
        require_close(cluster_mean([r for r in sensitivity if r['model']==mid],key,groups,draws),summary['model_sensitivity'][mid][key])
with (root/'tables/transfer_per_scene.csv').open(encoding='utf-8-sig',newline='') as f:
    stored={(r['scene_id'],r['source'],r['target']):r for r in csv.DictReader(f)}
for r in rows:
    for field in ('top5_gain_m','top5_excess_over_uniform_m','top5_gain_over_J0','top5_excess_over_uniform_over_J0','spearman'):
        assert np.isclose(r[field],float(stored[r['scene_id'],r['source'],r['target']][field]),atol=1e-12,rtol=1e-12)
ns=np.array([e['N'] for e in panel['entries']]);r2=sum(math.comb(18,2)*math.comb(int(x)-18,2) for x in ns)
audit=dict(archive_sha256=sha(archive),new_scenes=n,new_parents=n,original_candidate_parents=132,previous_attempted_parents=112,unattempted_parents=20,
    overlap_with_prior_attempts_or_mini_train_dev=0,all_eligible_parents_retained=True,verified_matrices=60,verified_swaps=swap_count,
    six_direction_csv_summary_recomputed=True,original_three_checkpoint_hashes_match=True,checkpoint_binaries_excluded_not_locally_rehashed=True,
    maximum_cross_server_replay_error_m=max(r['maximum_error_m'] for r in replay.values()),bootstrap_plan_exactly_reproduced=True,
    N_quantiles=np.percentile(ns,[0,25,50,75,100]).tolist(),r2_eligible_scenes=int((ns>=20).sum()),r2_calls_per_model=r2,
    posthoc_distribution=extra)
out=ROOT/'outputs/new_log_seed_analysis_v1';out.mkdir(exist_ok=True)
(out/'audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
oldsummary=load(ROOT/'work/controlled_seed_extension_received_v1/controlled_seed_extension_workspace_v1/tables/summary.json')
short=lambda m:m.rsplit('_',1)[-1][-2:]
def value(x,scale=1,digits=4):
    a,b=x['descriptive_recording_bootstrap_ci95']
    return f"{x['mean']*scale:+.{digits}f} [{a*scale:+.{digits}f}, {b*scale:+.{digits}f}]"
lines=['# 固定三seed的新Val日志验证：结果与分析','',
'## 设计与核验','',
'此前132个Val候选父日志中112个曾尝试。排除全部既往尝试、mini以及训练/开发父日志后，对剩余20个未尝试父日志沿用原生提取资格和候选顺序；每父日志取首个合法场景。不按模型gain/loss筛选，未用旧失败父日志补足。本轮20/20父日志均取得资格，面板冻结后才预测。虽然设计在观察旧100场景之后形成，新面板结果此前未观察；它是小规模新日志验证，不是新的训练实例复现。','',
'固定seed20261003/04/05最终epoch70 checkpoint、共享VAE/z、K=18、full eligible pool、原单轨迹ego ADE；三个模型各6,246次完整r=1替换。源模型用未来真值收益选择ceil(5%合法动作)，目标评价相同动作。U相对原Top-K，E=U−均匀随机收益。全部六方向报告；逐场景比例先归一化再平均。2000次父日志bootstrap，全方向共享抽样；区间未校正多重比较，均为描述性95%区间。','',
f"已重算60矩阵、18,738替换与全部六方向CSV/summary，原三个checkpoint绑定哈希一致；跨服务器固定动作回放最大误差0。与原100场景及mini训练/开发父日志零重叠。包内不含checkpoint二进制，因此只核验权重绑定记录，没有在本地重新计算权重哈希。结果包SHA256：`{sha(archive)}`。",'',
'## 六方向完整结果','',
'| 源→目标 | U（m）[95%区间] | E（m）[95%区间] | 改善/恶化 | Spearman [95%区间] |','|---|---|---|---|---|']
for k,d in summary['directions'].items():
    s,t=k.split('->');m=d['measures']
    lines.append(f"| {short(s)}→{short(t)} | {value(m['top5_gain_m'])} | {value(m['top5_excess_over_uniform_m'])} | {d['top5_beneficial_scenes']}/{d['top5_harmful_scenes']} | {value(m['spearman'])} |")
lines+=['','| 源→目标 | mean(U/J₀)（%）[95%区间] | mean(E/J₀)（%）[95%区间] | U中位数（m） |','|---|---|---|---|']
for k,d in summary['directions'].items():
    s,t=k.split('->');m=d['measures']
    lines.append(f"| {short(s)}→{short(t)} | {value(m['top5_gain_over_J0'],100,2)} | {value(m['top5_excess_over_uniform_over_J0'],100,2)} | {extra[k]['U_median']:+.5f} |")
lines+=['','## 新旧面板分开对照','',
'以下只并列两个不同日志面板的点估计，不检验新旧差异、不合并120场景重写确认结果。','',
'| 源→目标 | 旧100 U→新20 U（m） | 旧100 E→新20 E（m） |','|---|---|---|']
for k,d in summary['directions'].items():
    s,t=k.split('->');o=oldsummary['directions'][k]['measures'];m=d['measures']
    lines.append(f"| {short(s)}→{short(t)} | {o['top5_gain_m']['mean']:+.5f} → {m['top5_gain_m']['mean']:+.5f} | {o['top5_excess_over_uniform_m']['mean']:+.5f} → {m['top5_excess_over_uniform_m']['mean']:+.5f} |")
lines+=['','## 模型自身表现','', '| 模型 | baseline ADE（m）[95%区间] | G₁（m）[95%区间] | mean(G₁/J₀)（%）[95%区间] |','|---|---|---|---|']
for mid,st in summary['model_sensitivity'].items():
    lines.append(f"| {short(mid)} | {value(st['baseline_ADE_m'])} | {value(st['G1_m'])} | {value(st['G1_over_J0'],100,2)} |")
lines+=['','## 结果解释','',
'1. **当前没有确认相对原输入的稳定平均收益。** 新20场景全部六方向的米制U区间都跨零；逐场景mean(U/J₀)区间也全部跨零。不能说效应为零或迁移不可能，但原100场景四个方向的正向绝对区间没有在此小面板再次获得同样支持。只有20父日志，区间较宽；不能只比较“跨零/不跨零”就宣布新旧效应显著不同。','',
'2. **相对随机仍有部分支持。** 03→04、04→03、04→05的米制E描述区间为正；03→04与04→05的mean(E/J₀)区间也为正。04→03米制E区间下界仅0.000168m，而且多项比较未校正，应谨慎。相对随机优越不等于优于原Top-K。','',
'3. **排序关联有选择性延续。** 03↔04全域Spearman=0.2302，区间为[0.0715,0.3775]；03↔05=0.1533、04↔05=0.0040，两者区间跨零。不能把全部模型对称为稳定共同排序，也不能把反向同一个相关系数当成独立复现。','',
'4. **方向模式并未简单重复。** 原100中05→03、05→04有正向U/E区间，新20中两者均未确认。原100中04→05未确认E，新20的E区间为正；但U仍跨零。这显示收益对日志面板与方向敏感，不能选择其中一张表讲统一成功或失败故事。','',
'5. **oracle空间和迁移分开。** 三模型自身的G₁描述的是大量合法扰动中的事后最优值。其存在不证明模型无关的agent价值，也不保证源模型的选择能在目标或部署场景带来收益。','',
'本轮准确结论：固定三个受控训练实例，在新的20个独立父日志上，部分方向保留相对随机的额外收益，03↔04保留弱排序关联；但没有确认六方向中任何方向相对原输入的平均实际改善。证据支持有限关联，尚不支持普遍、稳定、可部署的迁移收益。','',
'## r=2规模记录（不改变既定主面板）','',
f"新20场景N的最小/25%/中位/75%/最大为{audit['N_quantiles']}。其中{audit['r2_eligible_scenes']}场景可双替换；完整r=2新增动作每模型{r2:,}，三个模型{3*r2:,}。这些数量只用于资源估算。既定旧100场景完整r=2为每模型4,620,141；不因本轮结果弱而换面板、删方向或改变Top-5%主协议。"]
(out/'新日志验证分析报告.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps(audit,ensure_ascii=False,indent=2));print('MODEL',json.dumps(summary['model_sensitivity'],ensure_ascii=False));print('PASSED',out)
