"""Build the final research report and influence table from committed metrics."""
from pathlib import Path
from local_support import config,panel
from cross_backbone.common import read,write,write_csv
import csv,numpy as np
here=Path(__file__).absolute().parent;plan=read(here/'plan.local.json');root=Path(plan['run_root']);r=read(root/'tables/summary.json')
labels={'baseline':'2BCE + RankNet','magnitude_BCE':'Magnitude BCE','magnitude_RankNet':'Magnitude RankNet','tail_combined':'Tail combined'}
def mm(x):return '%+.2f'%(1000*x)
def interval(x):return '[%+.2f, %+.2f]'%(1000*x[0],1000*x[1])
def read_csv(name):
    with (root/'tables'/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
test=read_csv('per_scene.csv');train=read_csv('train_per_scene.csv');tail=read_csv('catastrophic_action_recall.csv')
worst='aefc75dc572356d4__0';influence=[]
for kind in plan['losses']:
    for part,rows in [('train',train),('OOF',test)]:
        xs=[x for x in rows if x['model']=='WF' and x['loss']==kind and x['scene_id']==worst]
        us=np.array([float(x['U']) for x in xs])
        influence.append(dict(model='WF',loss=kind,scene_id=worst,part=part,models=len(xs),mean_selected_U=float(us.mean()),
            catastrophic_selected_0p5=int((us<-.5).sum()),minimum_selected_U=float(us.min()),maximum_selected_U=float(us.max())))
write_csv(root/'tables/WF_extreme_scene_train_OOF.csv',influence)
text='''# SF + WF：固定架构 loss ablation 实测报告

已完成 **4 loss × 2 backbone × 5-fold × 3-seed = 120 个主模型**，另完成两个独立 1000-step train-only probes。全部在同一本机 CPU 环境训练，未调用 GPU，也未再次运行 trajectory predictor。

**结论：本轮三个新 loss 均未达到双模型成功标准。** WF 四组的三个 seed 均为负收益；新 loss 相对 baseline 的 paired CI 全部跨零。SF 收益全部下降，Magnitude BCE 的 paired ΔCI 为负。当前预定 loss 方案不能作为已通过 cross-backbone validation 的主方法。

加权 loss 确实改善 WF 训练内严重负动作的压制，但 OOF 改善有限：Tail combined 的 D<−0.5 recall 从 baseline 的 train 74.55%/OOF 65.08% 变为 train 94.78%/OOF 68.03%。极端 scene 在 OOF 中四组仍均 3/3 次灾难选择。

另一方面，独立 fold0/seed20261006 probe 用原 baseline loss 延长到 250 steps，已将该训练内极端 scene 的 selected U 从 −3.196m 变为 +0.0074m，后续 500/1000 steps 保持。说明同一 184D/MLP 在该设置下能够学会这个训练实例；不能据此归因为表示完全不足，也不能宣布 objective mismatch 已被证实为唯一原因。优化预算与 OOF 泛化仍需区分。

本机不需要原始 nuPlan-val 数据库：本轮使用服务器已冻结、逐文件 SHA256 校验的 1000 份 184D feature 缓存、200 份各 backbone 独立 exact gain 缓存和原始 split。保持 100 scenes、scene ordering、各自原生候选池、SF K=18/WF K=19；6 个候选成员不同场景保留在主实验。

主实验锁定 LayerNorm184 → 64 → SiLU → 32 → SiLU → 1、AdamW、lr=0.001、weight decay=0.0001、100 updates、clip=5、每 scene 每 update 512 pairs、原三 seeds、LayerNorm-only normalization，以及原 max score>0 单 swap / 否则 no-op 决策。

运行环境为 Windows CPU、PyTorch 2.7.1+cpu、NumPy 2.0.2、每 worker 4 threads。与旧 Linux 环境有微小浮点参数差异，**不能宣称旧权重逐位复现**；但完整 baseline 600 次 OOF 选择及 U 完全复现。四组均重新训练，不混入服务器新 loss 结果。

## 预锁定目标函数

τ=0.1m；所有 weighted terms 使用 sum(w×loss)/sum(w)，scene 等权，保留 2:1 系数。BCE valid mask、RankNet pair sampling 与 baseline 相同。

| Loss | BCE weight | RankNet pair weight |
|---|---|---|
| Baseline | 1 | 1 |
| Magnitude BCE | 1+abs(D)/τ | 1 |
| Magnitude RankNet | 1 | 1+abs(Da−Db)/τ |
| Tail combined | 1+relu(−D/τ)² | 1+relu(−Da/τ)²+relu(−Db/τ)² |

Tail 权重连续；−0.1/−0.5m 仅用于灾难动作诊断。本轮没有新 feature、架构或 mode-switch gate，也没有按 OOF 结果调权重或阈值。

## 主结果

U>0 表示优于各自 native Distance Top-K。Worst tails 先对每 scene 的三个 seed 求平均，再取最差 5/10 scenes。比例基于 300 scene×seed 决策，不能当作 300 个独立 scenes。

| Backbone | Loss | U (mm) | ADE 改善 (%) | Worst5% (mm) | Worst10% (mm) | D<−0.1 选择率 | D<−0.5 选择率 | Beneficial | Oracle percentile↓ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
'''
for x in r['models']:
    text+='| %s | %s | %s | %+.2f | %s | %s | %.2f%% | %.2f%% | %.2f%% | %.2f |\n'%(x['model'],labels[x['loss']],mm(x['mean_U']),x['relative_improvement_pct'],mm(x['worst5pct_seed_averaged_scene_U']),mm(x['worst10pct_seed_averaged_scene_U']),x['catastrophic_selection_rate_0p1']*100,x['catastrophic_selection_rate_0p5']*100,x['beneficial_ratio']*100,x['oracle_percentile_rank_mean'])
text+='\n| Backbone | Loss | U 95% CI (mm) | ΔU vs baseline (mm) | Paired Δ 95% CI (mm) | Seed std (mm) | 正收益 seeds / folds |\n|---|---|---|---:|---|---:|---|\n'
for x in r['models']:
    text+='| %s | %s | %s | %s | %s | %.2f | %d/3 · %d/5 |\n'%(x['model'],labels[x['loss']],interval(x['conditional_U_CI95']),mm(x['delta_U_vs_baseline']),interval(x['paired_delta_U_CI95']),x['U_seed_std']*1000,x['positive_seeds'],x['positive_folds'])
text+='\nCI 使用 5000 次 scene bootstrap，先 seed 平均；Δ采用同 scene 配对重采。它条件于已拟合 OOF 模型，不包含重新训练不确定性。Oracle rank 只在存在正 headroom 的 scenes 定义。\n\n## 双模型判定\n\n'
for x in r['comparison']:
    text+='- **%s**：WF ΔU=%s mm，SF ΔU=%s mm；描述性双模型筛选=%s，paired CI 筛选=%s。\n'%(labels[x['loss']],mm(x['WF_delta_U']),mm(x['SF_delta_U']),'通过' if x['descriptive_screen'] else '未通过','通过' if x['conditional_paired_CI_screen'] else '未通过')
text+='\n筛选要求 WF U>0 且相对 baseline 改善、SF ΔU≥−1mm；CI 筛选要求 WF paired CI 下界>0、SF paired CI 下界≥−1mm。1mm 是预定探索性容差。请以完整连续结果和 CI 判断，不把筛选当显著性证明。\n\n## 灾难动作是否学会压制\n\nRecall=P(score≤0 | D<−t)，表示严重 negative 被压到既定 no-op 阈值下的比例，与灾难 selected-scene rate 不同。以下为 action-weighted recall；scene-equal 版本见原始表。\n\n| Backbone | Loss | Train recall D<−0.5 | OOF recall D<−0.5 |\n|---|---|---:|---:|\n'
for name in ('SF','WF'):
    for kind in plan['losses']:
        vals=[]
        for part in ('train','test'):
            x=next(x for x in tail if x['model']==name and x['loss']==kind and x['part']==part and float(x['threshold_m'])==.5)
            vals.append('未定义' if not x['action_weighted_recall'] else '%.2f%%'%(100*float(x['action_weighted_recall'])))
        text+='| %s | %s | %s | %s |\n'%(name,labels[kind],*vals)
text+='\nWF 原极端 scene `'+worst+'` 始终保留：\n\n| Loss | Train 灾难选择 / 12 | OOF 灾难选择 / 3 | OOF scene U (mm) |\n|---|---:|---:|---:|\n'
for kind in plan['losses']:
    tr=next(x for x in influence if x['loss']==kind and x['part']=='train');te=next(x for x in influence if x['loss']==kind and x['part']=='OOF')
    text+='| %s | %d/12 | %d/3 | %s |\n'%(labels[kind],tr['catastrophic_selected_0p5'],te['catastrophic_selected_0p5'],mm(te['mean_selected_U']))
text+='\n## 独立 1000-step train-only probe\n\n仅 fold0、seed20261006、原 baseline loss；不参与 100-step 主结果。BCE 已包含全部 train actions，RankNet 仍采 512 pairs，并非穷举所有 action pairs。\n\n| Backbone | Update | Train U (mm) | Recall D<−0.1 | Recall D<−0.5 | WF 极端 scene U (mm) |\n|---|---:|---:|---:|---:|---:|\n'
for name,curves in r['probe'].items():
    for x in curves:
        vals=['未定义' if x['tail'][str(t)]['recall'] is None else '%.2f%%'%(100*x['tail'][str(t)]['recall']) for t in (.1,.5)]
        extreme=next((z['selected_U'] for z in x['rows'] if z['scene_id']==worst),None)
        text+='| %s | %d | %s | %s | %s | %s |\n'%(name,x['update'],mm(x['mean_selected_U']),*vals,'—' if name!='WF' or extreme is None else mm(extreme))
text+='\n这个 probe 检验原目标下更长训练的 in-sample 拟合能力，不能单独证明表示或架构充分/不足。loss ablation 若改善，支持 objective 对当前错误代价有影响，不能唯一证明 objective mismatch 是全部原因。\n\n本 Val100 已反复用于研究开发；当前四组比较属探索性结果，不能替代新增 scenes 上的独立验证。同一方法两模型有效也不意味着 relevance universal。\n\n## 完整交付\n\n- [全部八组主指标](results_local_cpu/tables/main.csv)、[逐 seed](results_local_cpu/tables/per_seed.csv)、[逐 fold](results_local_cpu/tables/per_fold.csv)。\n- [逐 scene OOF](results_local_cpu/tables/per_scene.csv)、[train/OOF 排序指标](results_local_cpu/tables/train_test_metrics.csv)、[灾难动作 recall](results_local_cpu/tables/catastrophic_action_recall.csv)。\n- [极端 scene 训练/OOF 对比](results_local_cpu/tables/WF_extreme_scene_train_OOF.csv)、[协议审计](results_local_cpu/audit/final_protocol_audit.json)。\n- results_local_cpu/ 保存 120 个主权重、两个 probe 权重、全部 train/OOF scores、OOF decisions、curves 与 commit hashes。\n'
(here/'实验结果.md').write_text(text,encoding='utf-8')
print('CHINESE_REPORT_COMPLETE')
