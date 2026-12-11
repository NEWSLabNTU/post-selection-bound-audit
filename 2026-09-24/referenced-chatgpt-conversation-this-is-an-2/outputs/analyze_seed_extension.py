import csv
import hashlib
import itertools
import json
from pathlib import Path, PurePosixPath
import sys
import tarfile
import numpy as np

ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'outputs'))
from controlled_seed_extension_v1.common import checked,load,sha
from controlled_seed_extension_v1._engine.common import load_pool
from controlled_seed_extension_v1.result_checks import load_manifest,load_result
from controlled_seed_extension_v1.statistics import top_actions,scene_metrics,direction_summary,cluster_mean
from controlled_seed_extension_v1.workflow import require_close

archive=Path('C:/Users/12254/Downloads/controlled_seed_extension_results_v1.tar.gz')
received=ROOT/'work/controlled_seed_extension_received_v1'
assert not received.exists()
received.mkdir(parents=True)
with tarfile.open(archive) as f:
    for m in f.getmembers():
        p=PurePosixPath(m.name)
        assert not p.is_absolute() and '..' not in p.parts and '\\' not in m.name and ':' not in m.name
        assert m.isfile() or m.isdir()
    f.extractall(received,filter='data')
new=received/'controlled_seed_extension_workspace_v1'
old=received/'controlled_seed_diagnostic_workspace_v1'
panel=checked(load(received/'confirmation_workspace_v1/panel/panel.json'))
pools=received/'confirmation_workspace_v1/pools'
plan=checked(load(new/'plan.json'))
summary=load(new/'tables/summary.json')
assert (new/'run.exitcode').read_text().strip()=='0'
assert summary['plan_signature']==plan['signature'] and summary['status']=='complete'
record=checked(load(new/'tables/completion.json'))
for name,h in record['file_sha256'].items():assert sha(new/'tables'/name)==h
for name,h in plan['previous_result_files'].items():assert sha(old/name)==h
code=received/'controlled_seed_extension_v1'
for name,h in plan['code_sha256'].items():assert sha(code/name)==h
contract=checked(load(new/'training/training_contract.json'))
complete=checked(load(new/'training/runs/seed_20261005/complete.json'))
print('COMPLETE',json.dumps(complete,ensure_ascii=False)[:2500])
assert contract['seeds']==[20261005]
bootstrap=load(new/'tables/bootstrap_plan.json')
assert bootstrap==load(old/'tables/bootstrap_plan.json')
groups=sorted(e['group'] for e in panel['entries'])
assert len(panel['entries'])==len(groups)==len(set(groups))==100
draws=np.array(bootstrap['draws'])
assert bootstrap['groups']==groups and np.array_equal(draws,np.random.default_rng(panel['selection_seed']).integers(0,100,(2000,100)))
ids=summary['models']
roots={m:old/'runs' if m!=ids[-1] else new/'diagnostics/runs' for m in ids}
manifests={m:load_manifest(roots[m],m,panel)[0] for m in ids}
assert manifests[ids[-1]]['checkpoint_sha256']==complete['checkpoint_sha256']
rows=[];sensitivity=[];swaps=0
for e in panel['entries']:
    p=pools/(e['scene_id']+'.npz')
    assert sha(p)==e['pool_sha256'] and sha(p.with_suffix('.json'))==e['metadata_sha256']
    _,meta=load_pool(p)
    cache={m:load_result(roots[m],m,e,meta,panel,manifests[m]) for m in ids}
    for m,(D,b,r) in cache.items():
        swaps+=D.size
        g=max(0.,float(D.max()))
        sensitivity.append(dict(scene_id=e['scene_id'],group=e['group'],model=m,baseline_ADE_m=b,G1_m=g,G1_over_J0=g/b,uniform_gain_m=float(D.mean())))
    for s,t in itertools.permutations(ids,2):
        A,ja,_=cache[s];B,jb,_=cache[t]
        chosen,details=top_actions(A)
        rows.append(dict(scene_id=e['scene_id'],group=e['group'],source=s,target=t,**details,**scene_metrics(A,B,ja,jb,chosen,1e-5)))
assert swaps==100872
extra={}
for s,t in itertools.permutations(ids,2):
    k=s+'->'+t;rs=[r for r in rows if r['source']==s and r['target']==t]
    require_close(direction_summary(rs,groups,draws),summary['directions'][k])
    extra[k]={}
    for field in ('top5_gain_m','top5_excess_over_uniform_m','top5_gain_over_J0','top5_excess_over_uniform_over_J0'):
        v=np.array([r[field] for r in rs]);sort=np.sort(v)
        extra[k][field]=dict(median=float(np.median(v)),positive=int((v>1e-5).sum()),negative=int((v< -1e-5).sum()),leave_one_out_range=[float(x) for x in ((v.sum()-v)/99).minmax()] if False else [float(((v.sum()-v)/99).min()),float(((v.sum()-v)/99).max())],remove_largest_5_mean=float(sort[:-5].mean()),largest_5_fraction_of_net=float(sort[-5:].sum()/v.sum()))
for m in ids:
    rs=[r for r in sensitivity if r['model']==m]
    for field in ('baseline_ADE_m','G1_m','G1_over_J0','uniform_gain_m'):
        require_close(cluster_mean(rs,field,groups,draws),summary['model_sensitivity'][m][field])
with (new/'tables/transfer_per_scene.csv').open(encoding='utf-8-sig',newline='') as f:
    stored={(r['scene_id'],r['source'],r['target']):r for r in csv.DictReader(f)}
for r in rows:
    for field in ('top5_gain_m','top5_excess_over_uniform_m','top5_gain_over_J0','top5_excess_over_uniform_over_J0','spearman'):
        assert np.isclose(r[field],float(stored[r['scene_id'],r['source'],r['target']][field]),atol=1e-12,rtol=1e-12)
prior=load(old/'tables/summary.json')
for k,v in prior['directions'].items():require_close(v,summary['directions'][k])
destination=ROOT/'outputs/controlled_seed_extension_analysis_v1';destination.mkdir(exist_ok=True)
audit=dict(archive_sha256=sha(archive),verified_scene_matrices=300,verified_swaps=swaps,all_six_directions_recomputed=True,old_pair_unchanged=True,bootstrap_unchanged=True,checkpoint_binaries_excluded_not_locally_rehashed=True,posthoc_distribution=extra)
(destination/'audit_and_distribution.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
def metric(v,scale=1,digits=4):
    ci=v['descriptive_recording_bootstrap_ci95']
    return f"{v['mean']*scale:+.{digits}f} [{ci[0]*scale:+.{digits}f}, {ci[1]*scale:+.{digits}f}]"
short=lambda m:m.rsplit('_',1)[-1][-2:]
lines=['# 第三个随机种子的受控补充实验：核验与结果','',
'本轮沿用已观察的NuPlan-Val-v1.1面板，100场景来自100父日志。增加seed20261005；原20261003/20261004结果只读复用。属于补充探索，不是未观察新面板上的独立确认。','',
'## 设计与估计量','',
'训练保持888样本/33父日志、307开发样本/9父日志、共享冻结VAE及原超参数不变。第三组从新初始化训练70轮、3920次更新，以最终第70轮checkpoint为准。固定18邻车预算，完整枚举单换出/单换入动作。每模型33,624次替换，三模型共100,872次。',
'','源模型以未来真值计算的收益挑选Top-5%动作。U是这些动作在目标模型上的平均ADE改善；R是目标模型全部合法动作的均匀平均改善；E=U−R。正值表示改善。六方向共享模型和场景，不能视为六次独立复现。逐场景归一化先计算U/J₀和E/J₀再等权平均，区别于均值之比。沿用原2000次父日志bootstrap；以下区间均为未校正多重比较的描述性95%区间。','',
'## 全部六个方向','',
'| 源→目标 | U（m）[95%区间] | E（m）[95%区间] | 改善/恶化/中性 | Spearman [95%区间] |',
'|---|---|---|---|---|']
for k,d in summary['directions'].items():
    s,t=k.split('->');me=d['measures'];print(k,json.dumps(d,ensure_ascii=False))
    u=extra[k]['top5_gain_m'];neutral=100-u['positive']-u['negative']
    lines.append(f"| {short(s)}→{short(t)} | {metric(me['top5_gain_m'])} | {metric(me['top5_excess_over_uniform_m'])} | {u['positive']}/{u['negative']}/{neutral} | {metric(me['spearman'])} |")
lines+=['','| 源→目标 | 场景平均U/J₀（%）[95%区间] | 场景平均E/J₀（%）[95%区间] | U中位数（m） |','|---|---|---|---|']
for k,d in summary['directions'].items():
    s,t=k.split('->');me=d['measures']
    lines.append(f"| {short(s)}→{short(t)} | {metric(me['top5_gain_over_J0'],100,2)} | {metric(me['top5_excess_over_uniform_over_J0'],100,2)} | {extra[k]['top5_gain_m']['median']:+.5f} |")
lines+=['','## 模型自身表现','', '| Seed | baseline ADE（m） | 自身G₁（m） | 场景平均G₁/J₀（%） |','|---|---|---|---|']
for m,st in summary['model_sensitivity'].items():
    lines.append(f"| {short(m)} | {metric(st['baseline_ADE_m'])} | {metric(st['G1_m'])} | {metric(st['G1_over_J0'],100,2)} |")
    print('MODEL',m,json.dumps(st))
lines+=['','## 数据核验','',f"结果包SHA256：`{sha(archive)}`。已核验300个场景矩阵、100,872个替换，候选池/结果文件哈希、矩阵合法域、重复推理校验记录、原bootstrap计划及六方向统计。逐项重算与CSV和summary在1e−12容差内一致，原两方向结果保持一致。包内不含checkpoint二进制，保留绑定哈希和训练完成记录，因此未在本地重新计算模型权重哈希。",'','## 分布补充（事后描述）','', '| 源→目标 | 删除单一场景后的U均值范围（m） | 删除最大5个U后的均值（m） | 最大5个U占净总收益比例 |','|---|---|---|---|']
for k,st in extra.items():
    s,t=k.split('->');v=st['top5_gain_m'];lo,hi=v['leave_one_out_range']
    lines.append(f"| {short(s)}→{short(t)} | [{lo:+.5f}, {hi:+.5f}] | {v['remove_largest_5_mean']:+.5f} | {v['largest_5_fraction_of_net']*100:.1f}% |")
lines+=['','尾部删除仅用于描述均值集中程度，不替代完整面板估计，也不用于挑选显著结果。自身oracle改善空间源于大量候选动作中的最优值，不能据此证明真实agent价值或部署可选性。第三个seed只扩展到这三个受控训练实例；共享VAE、单架构、mini训练范围和已观察评估面板等边界保留。']
(destination/'结果核验与数据报告.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('PASSED',destination)
