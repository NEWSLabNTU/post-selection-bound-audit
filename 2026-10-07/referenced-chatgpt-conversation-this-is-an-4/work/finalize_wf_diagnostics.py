import ast
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import sys
import zipfile
from collections import defaultdict
import numpy as np

root=Path(__file__).absolute().parents[1];package=root/'outputs/wf_diagnostics';results=package/'results'
sys.path.insert(0,str(package));from metrics import ndcg
def read(name):return json.loads((results/name).read_text(encoding='utf-8'))
def csvread(name):return list(csv.DictReader((results/name).open(encoding='utf-8-sig')))
def writecsv(name,rows):
    fields=list(dict.fromkeys(k for r in rows for k in r))
    with (results/name).open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
learn=read('learnability_summary.json');modes=read('mode_summary.json');head=read('headroom_summary.json');gpu=read('GPU_execution.json')
assert gpu['completed'] and gpu['swaps']==33497 and gpu['parameter_device']=='cuda:0'
assert gpu['max_top1_cached_ADE_error_m']==0
assert all(r['repeat_baseline_exact'] for r in gpu['records'])
scenes=csvread('learnability_per_scene.csv');actions=csvread('mode_all_swaps.csv');selected=csvread('mode_selected300.csv')
assert len(scenes)==3000 and len(actions)==33497 and len(selected)==300
assert modes['formal_results_unchanged'] and learn['training_updates']==0
assert abs(np.mean([float(r['D']) for r in selected])+.017655936937864394)<1e-12
worst='aefc75dc572356d4__0'
train_worst=[r for r in scenes if r['model']=='WF' and r['part']=='train' and r['scene_id']==worst]
assert len(train_worst)==12
fail_train=sum(float(r['selected_U'])<-2 for r in train_worst)
negative=[r for r in actions if float(r['D'])<-.1];switched_neg=[r for r in negative if r['mode_switched']=='True']
severe=[r for r in actions if float(r['D'])<-2]
assert len(severe)==112 and all(r['mode_switched']=='True' and r['scene_id']==worst for r in severe)
sw=[r for r in selected if r['mode_switched']=='True'];assert len(sw)==13
groups={r['group']:r for r in modes['all_swap_groups']};sg={r['group']:r for r in modes['selected_groups']}
additional=dict(large_negative_swaps=len(negative),large_negative_switched=len(switched_neg),
    switched_share_large_negative_loss=float(sum(-float(r['D']) for r in switched_neg)/sum(-float(r['D']) for r in negative)),
    severe_swaps112_all_one_scene_switch=True,worst_scene_training_failed=fail_train,worst_scene_training_models=12,
    selected_switched_count=len(sw),selected_switched_beneficial=sum(float(r['D'])>1e-5 for r in sw),
    selected_mean_fixed_baseline_query_gain_m=float(np.mean([float(r['D_fixed_baseline_query']) for r in selected])),
    selected_mean_rerank_component_m=float(np.mean([float(r['D_rerank_component']) for r in selected])))
additional['random_NDCG10pct']={}
with zipfile.ZipFile(root/'outputs/cross_backbone_selector_results_v2.zip') as z:
    for name in ('WF','SF'):
        refs=[]
        for path in z.namelist():
            if path.startswith('gains/'+name+'/') and path.endswith('.npz'):
                with np.load(io.BytesIO(z.read(path))) as g:d=g['D'].ravel()
                if len(d):
                    value=ndcg(np.zeros(len(d)),d)
                    if value is not None:refs.append(value)
        additional['random_NDCG10pct'][name]=float(np.mean(refs))
writecsv('learnability_summary_table.csv',[dict(model=n,part=p,**x) for n,y in learn['models'].items() for p,x in y.items()])
bin_rows=csvread('score_deciles_per_fold_seed.csv');bin_summary=[]
for name in ('WF','SF'):
    for part in ('train','test'):
        for b in range(10):
            rr=[r for r in bin_rows if r['model']==name and r['part']==part and int(r['bin'])==b and int(r['count'])>0]
            count=sum(int(r['count']) for r in rr)
            row=dict(model=name,part=part,score_bin=b,count=count)
            for k in ('score_mean','gain_mean','beneficial_rate','harmful_rate','large_negative_rate'):
                row[k]=sum(int(r['count'])*float(r[k]) for r in rr)/count if count else None
            bin_summary.append(row)
writecsv('score_deciles_summary.csv',bin_summary)
(results/'additional_summary.json').write_text(json.dumps(additional,indent=2),encoding='utf-8')

# Standard Matplotlib export generated on the server CPU, avoiding unsupported
# Windows sandbox metadata calls in the local Matplotlib cache initialization.
assert (package/'score_margin_diagnostic.png').is_file()

w=learn['models']['WF'];sf=learn['models']['SF'];h=head['WF']
chart_path=(package/'score_margin_diagnostic.png').as_posix()
table='| Metric (scene-equal) | WF train | WF OOF | SF train | SF OOF |\n|---|---:|---:|---:|---:|\n'
for title,key,scale in [('Beneficial AUC','AUC',1),('Accuracy','accuracy',1),('Pairwise accuracy','pairwise_accuracy',1),
    ('NDCG@10%','NDCG10pct',1),('Spearman(score,D)','spearman',1),
    ('Oracle percentile rank, lower is better','oracle_percentile_rank_lower_is_better',1),('Selected U (mm)','selected_U',1000)]:
    table+='| '+title+' | '+' | '.join('%.3f'%(d[key]*scale) for d in (w['train'],w['test'],sf['train'],sf['test']))+' |\n'
mode_table='| Group | Swaps | Unique scenes | Mean D (mm) | Median D (mm) | P(D < −0.1m) |\n|---|---:|---:|---:|---:|---:|\n'
for name in ('mode_switch','no_switch'):
    g=groups[name];mode_table+='| %s | %d | %d | %+.3f | %+.3f | %.2f%% |\n'%(name,g['observations'],g['unique_scenes'],1000*g['mean_D'],1000*g['median_D'],100*g['large_negative_rate'])
joint_table='| Selected subgroup | Decisions | Scenes | Beneficial | Mean U (mm) |\n|---|---:|---:|---:|---:|\n'
for name in ('score_ge_1_low_margin','score_ge_1_high_margin'):
    g=sg[name];joint_table+='| %s | %d | %d | %.2f%% | %+.3f |\n'%(name,g['observations'],g['unique_scenes'],100*g['beneficial_rate'],1000*g['mean_D'])
report=f'''# WF headroom、184D learnability 与 mode switching 诊断

2026-10-07启动诊断，2026-10-08汇总交付。严格沿用正式100 scenes、原生WF pool/K19、SF pool/K18、5-fold×3-seed、原184D/SiLU/BCE2RankNet权重与决策规则。没有重新训练、改架构、加feature、fit calibration、换场景或改主J。正式WF U仍为−17.656mm。

## GPU说明与执行证据

上一轮selector训练为CPU；native frozen forward代码明确使用cuda:0，无WF静默CPU fallback。未保存上一轮连续nvidia-smi记录，因此无法还原用户当时查看时的利用率。GPU是否有活动取决于当时处于forward、CPU训练或已结束。

本次实验2全CPU；实验3真实CUDA完成全部33,497 swaps/100 baselines，模型参数与输出均在cuda:0（RTX4090、Torch2.7.1+cu118）。逐scene记录CUDA events；累计swap forward事件时长{gpu['total_cuda_elapsed_ms']/1000:.1f}秒。torch peak allocated约{gpu['peak_gpu_allocated_bytes']/1024**2:.1f}MiB，不含CUDA context及其他缓存；运行时曾实测nvidia-smi 731MiB/20%。详见GPU_execution.json。GPU阶段已完成，后续汇总无需GPU，可切无卡模式。

## 1. WF确有分布广泛的selection headroom

- Mean G1={h['mean_G1']:.6f}m；median G1={h['median_G1']:.6f}m；Q25/Q75=0.0123/0.1522m。
- P(G1>0.02/0.05/0.1m)=67%/49%/36%，与≥阈值统计相同。100场景为分母，4个N=K无合法swaps场景保留G1=0/no-op。
- Beneficial-swap ratio：全actions加权52.64%；96个有swap scene等权均值51.38%、中位52.11%。标签D>1e-5。
- Pooled swap mean/median D=+5.700/+0.287mm；scene等权mean D=+4.967mm；scene自身median D的中位为+0.267mm。
- Model-conditioned single-swap oracle ADE=0.699293m，相对native Top-K的oracle improvement=18.58%。仅oracle诊断，不可实现的GT选择上界。
- G1总和top1/top5 scene贡献13.73%/37.93%：右尾确实抬高mean，但median及阈值覆盖表明空间不只存在于一场景。

详见headroom_per_scene.csv与headroom_summary.json；每scene只有一个固定exact G1，本表median是跨100scene的分布中位，非跨seed估计。

## 2. 184D有有限信号，存在泛化落差，也有训练内的灾难动作识别失败

加载原30个ranker checkpoints，补存train及OOF action scores，共3000个checkpoint×scene评分记录（两模型各1200train+300OOF）。600份OOF scores与原保存数组逐位一致。train输入仍用原inner-crossfit feature，OOF仍用原outer-test feature；所有cutpoints只从对应fold/seed train scores得到。

{table}
WF train/test AUC gap=0.0874；pairwise gap=0.0514；Spearman gap=0.1442。OOF有弱正信号，而非完全学不动。WF的AUC、pairwise与Spearman还略高于SF OOF，但其oracle rank 48.10%接近随机50%，比SF41.59%差；识别少数最高gain action仍弱。NDCG随机排序期望为WF {additional['random_NDCG10pct']['WF']:.3f}、SF {additional['random_NDCG10pct']['SF']:.3f}，两边OOF均高于此参考。

WF accuracy 59.0%不足以独立证明可学性：逐scene majority-class参考为66.75%，说明不均衡影响accuracy。此majority参考使用该scene GT分布，不是可部署baseline；AUC和pairwise更有解释力。

关键补充：极端scene `{worst}` 在12个原模型的训练集中出现，**其中{fail_train}/12个模型仍选择约−3.2m的action**，分数约1.15–1.76。因此失败不只是held-out泛化；在当前表示/容量/目标/训练预算组合下，致命action在train内也没学好。不能仅凭这些指标把原因唯一归为184D representation不足，亦不能只归为score零阈值：这些错误分数明显为正。

OOF平均58%全部scene×seed beneficial、31% harmful、11% neutral；执行swaps的beneficial比例64.93%，高于原SF的60%。这解释了为什么“较多scene改善”仍可对应负mean utility：错的代价比错的频率更关键。BCE符号分类及平均排序指标不能保证规避大负gain或捕获最高gain。

10个score bins均保存mean score、mean D、beneficial/harmful/large-negative rates。主cutpoints为train-derived quantiles，未用OOF gain来设cutpoints或改阈值。WF OOF最低bin beneficial43.88%，最高bin61.38%；最高bin mean D仍仅−0.129mm，benefit概率上升并不保证gain均值上升，尾部损失与gain magnitude必须单独看。

指标严格定义：beneficial D>1e-5；另有abs(D)>EPS active样本分类结果；pairwise遍历全部unordered pairs，忽略|ΔD|≤EPS，score tie计半分；NDCG@ceil(10% actions)用linear max(D,0)，score ties取期望DCG；oracle为epsilon-tied正gain optimum，score midrank平均，percentile0=最好/100=最差。无swap/无两类/无正oracle时对应指标undefined，summary显式保存分母（WF OOF AUC282、ranking288、utility300）。统计按scene记录等权；1200/300不是独立场景数。

## 3. Mode switching解释最极端尾部，但不是普遍负gain原因

每个原生baseline和全部swap均记录query ID、全部logits与softmax probabilities、每mode ADE、Top-1 ADE、minADE@all、native logits Top-6 minADE、Top1–Top2 margin、Δmargin和原始D。没有按minADE重定义训练标签或选择。Mode ID是同一冻结decoder的learned query index，不是语义驾驶行为类；softmax概率未校准为轨迹正确概率。

{mode_table}
全量mode-switch比例=1322/33497=3.95%，仅15个scene出现。低baseline margin≤0.1的swap有9.52% switch，高margin>0.1为0%；这个cohort确实表现出margin与切换的关联。

但harmful swaps中只有404/15801=2.56%发生switch；D<−0.1m的大负swaps中仅114/2024=5.63%。**不能声称多数大负gain普遍来自mode switching。** 低margin组的D<−0.1频率为3.81%，还低于高margin组7.62%；低margin本身不构成普遍危险判据。Switch组action均值为正、scene等权条件均值为−39.3mm，说明条件平均也受scene构成和action数量影响。

尾部强度则不同：114个switch大负swaps贡献全部D<−0.1 negative loss的40.81%；所有112个D<−2m swaps都来自同一个极端scene并发生mode switch。另一scene只有2个较小switch负尾。

最终300决策中13次switch（5个scene），10次beneficial，3次harmful均是同一极端scene的3seed。11次selected D<−0.1中3次switch；其余8次不切换。Switch selected平均U=−460.17mm，非switch已执行255次平均+2.688mm。switch不等于harmful，不能按这个诊断直接统一拒绝所有switch。

原极端scene baseline query3 ADE=0.3534m；swap后query9成为Top-1，ADE≈3.55–3.59m，minADE@all≈0.215–0.229m。全部300决策的minADE@all utility均值≈−0.061mm，Top-1为−17.656mm。固定baseline query ID的只读代数分解得到mean gain={additional['selected_mean_fixed_baseline_query_gain_m']*1000:+.3f}mm、query重排项={additional['selected_mean_rerank_component_m']*1000:+.3f}mm，二者相加恢复Top-1 U；这是post-hoc诊断，不是可部署选择规则或新主指标。

100场景baseline raw logits/ADE重复forward逐位一致；全部33,497个Top-1 ADE与正式cache最大误差0。**标签数值确定，并没有观察到随机label noise。** 对不同subset的Top-1模式重排是一种输入扰动敏感性，需与数值/随机不稳定区分。

## 联合诊断：score × baseline margin

主结果为10个train-defined score deciles ×5个固定margin bins（[0,.05],(.05,.1],(.1,.25],(.25,.5],>.5）。保存OOF全部actions和实际selected两张二维表；action加权及scene等权量都提供。

{joint_table}
补充固定score≥1分组显示：低margin≤0.1的高分selected actions多数beneficial，但负均值巨大；高margin高分组均值为正。二维最高score decile、margin(.05,.1] cell为78.52% beneficial，却mean D=−17.72mm。这与罕见mode重排严重损失相容。

该模式仍被单个scene强烈主导。去掉它只是影响分析：正式WF mean U仍−17.656mm，原99-scene +14.596mm不能取代主结果。当前数据不足以证明通用的“低margin高score风险”机制，也不足以直接设计universal stability gate。

图中颜色范围截断于±100mm和30%，格内数字保留实际值；空格表示无观测。

![WF二维诊断]({chart_path})

## 当前研究判断与交付

WF headroom充分；184D有弱可学习信号且存在泛化落差；oracle极值识别与灾难action避险在训练内也失败。WF负overall由一场景的极端query重排主导，而广泛的大负swaps更多发生在不切换情形。因此下一步应先解释当前表示/训练目标为何给已见过的灾难动作高分，并区分rare loss severity、oracle ranking与跨场景泛化，不能把现象全归为mode switching或立刻新增feature。本轮没有提出已验证的新selector机制。

`results/`包含所有fold/seed/scene、score bins、headroom、33,497-row mode表、300-row selected表与二维表；独立结果ZIP含100份原始mode数组（logits/probabilities/per-mode ADE）和3000份train/test scores，SHA256 manifest。代码ZIP与本报告另行交付。原30个ranker权重沿用上一正式结果ZIP，未复制训练或重拟合。

服务器诊断代码`/root/autodl-tmp/wf_diagnostics_code_v1`，结果`/root/autodl-tmp/wf_selector_diagnostics_v1`。所有统计是该开发Val100上已拟合模型的描述性诊断；action数量/seed次数不当成独立样本，无新总体显著性或因果结论。
'''
(package/'诊断报告.md').write_text(report,encoding='utf-8')
(package/'README.md').write_text('''# WF selector diagnosis: no retraining or feature changes

See 诊断报告.md and results/. Same original100 scenes, five folds, three seeds; retain native pools. Formal artifacts stay unchanged.

Server Python: /root/autodl-tmp/envs/confirmation/bin/python. Modules reference the audited /root/autodl-tmp/cross_backbone_validation_v2 package and its config. Original data/checkpoints/feature donors are required and not bundled.

```bash
cd /root/autodl-tmp/wf_diagnostics_code_v1
python -m unittest discover -p test_metrics.py -v
python learnability.py --out /root/autodl-tmp/wf_selector_diagnostics_v1 # CPU; original weights, no updates
export CUBLAS_WORKSPACE_CONFIG=:4096:8
python modes.py --out /root/autodl-tmp/wf_selector_diagnostics_v1 # GPU: all native query modes; resumable scenes
python aggregate.py --out /root/autodl-tmp/wf_selector_diagnostics_v1 # CPU
```

Use the verified server Python absolute path rather than an arbitrary shell python. Running modes.py requires GPU even if cached scenes exist, because it validates a frozen CUDA backbone; aggregation/learnability need no GPU. All completed mode raw arrays and final OOF scores were verified against formal results. Local headroom.py reads the earlier cross_backbone_selector_results_v2.zip. Duplicate score quantiles can produce empty bins; undefined metrics keep null, never force zero. minADE uses GT solely for analysis and never changes model selection/labels.

Raw diagnostic ZIP: 100 modes NPZ (all logits/probabilities/ADE, baseline and swaps) and 3000 train/OOF score NPZ, summaries/CSV/hash manifest. No native predictor checkpoints/datasets are included. The earlier formal ZIP contains original unchanged ranker weights. Training scores are in-sample diagnostics with inner-crossfit motion features, not proof of out-of-sample performance.
''',encoding='utf-8')

raw=root/'outputs/wf_selector_diagnostics_results_v1.zip'
with zipfile.ZipFile(raw) as z:
    manifest=json.loads(z.read('SHA256_MANIFEST.json'))
    for path,expected in manifest.items():assert hashlib.sha256(z.read(path)).hexdigest()==expected,path
    assert sum(p.startswith('modes/') and p.endswith('.npz') for p in z.namelist())==100
    assert sum(p.startswith('scores/') and p.endswith('.npz') for p in z.namelist())==3000
for path in package.glob('*.py'):ast.parse(path.read_text(encoding='utf-8'),feature_version=(3,9))
files=[p for p in package.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.name!='DELIVERY_MANIFEST.json']
manifest={str(p.relative_to(package)).replace('\\','/'):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
(package/'DELIVERY_MANIFEST.json').write_text(json.dumps(dict(files=manifest,raw_results_sha256=hashlib.sha256(raw.read_bytes()).hexdigest()),indent=2),encoding='utf-8')
with zipfile.ZipFile(root/'outputs/wf_selector_diagnostics.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
    for p in files:z.write(p,str(p.relative_to(package)))
    z.write(package/'DELIVERY_MANIFEST.json','DELIVERY_MANIFEST.json')
print('Verified: all33497 swap ADE/cache parity, 300 decisions unchanged, 3000 score artifacts, original checkpoints unmodified.')
print('Additional summary:',additional)
