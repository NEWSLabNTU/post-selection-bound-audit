# SkillFormer COVERAGE：离线收益来源与稳健性诊断

## 最新状态：复跑与完整分析已完成

2026-10-07已完成全部50次原selector训练，50/50 fold gates通过；原summary点估计与bootstrap CI均复现。1000条U记录、500条scene×seed配对、1000份分数与50个checkpoint全部保存。checkpoint推理重放最大分数差为0。

总体mean +0.006870m的97.0%净收益来自一个fold2 scene；移除该scene后mean +0.000211m，移除top-5绝对ΔU scenes后−0.001544m。trim/winsor全部CI跨0。最大收益scene的关键是Coverage在5/5 seeds都选对outgoing slot1；最高oracle scene却略有负ΔU，所以headroom不是充分条件。

服务器完整结果位于`/root/autodl-tmp/coverage_diagnostics_v1/full_report_v1/`，原始记录/模型位于`/root/autodl-tmp/coverage_multiseed_v3_recovery_v1/`。无需再次训练；直接查阅输出。交付包中`full_report_v1/FINDINGS.md`为填好的结论，`scene_seed_pairs.csv`为直接可用配对表；`recovery/rows.json`含原格式1000条记录。记录是原配置复跑，不能冒称恢复了历史逐场景决策。

原始paired分析已全部执行；另外保存headroom分层/决策转移诊断及5个重点scene的同一checkpoint branch置零干预。后者仅推理，无新模型训练，不是重新训练的BASE对照，也未训练或验证gated selector。

**`analyze_coverage.py` 只做离线分析，不训练、不增加 selector feature。**仅复用已有结果、held-out 184D、exact r=1 gains 和原 protocol 元数据。分析运行仅需 NumPy；不需要 GPU、PyTorch 或原模型依赖。

## 2026-10-07：已获授权复跑原实验

在两台服务器的研究结果中均未找到本轮 raw rows 后，用户明确允许在 bjb2:52950 复跑原 selector。新增 `run_coverage_multiseed_v3_capture.py` 与 `run_recovery_and_analysis.sh` 用于此次复跑；它们会训练原 BASE/COVERAGE 的5 seeds×5 folds，下游保持冻结。该授权仅针对原配置复跑，不涉及 headroom-aware/gated selector。

启动时原 v3 网络、loss、特征函数及训练段均保持一致，并核对原脚本 SHA256 与206个缓存输入。每fold对照原日志均值做2e−6m复现检查，失败即停止。独立保存每fold rows、累计rows、action scores、swapped/action_index、checkpoint及coverage normalization。新记录明确标为复跑，不能冒称恢复了历史逐场景记录。

复跑输出：`/root/autodl-tmp/coverage_multiseed_v3_recovery_v1`；训练日志：`/root/autodl-tmp/coverage_diagnostics_v1/recovery_training.log`；完整分析：同目录`full_report_v1/`。launcher自动在训练通过后运行完整分析和原summary的点估计复现gate。拒绝覆盖既有复跑目录；未经检查不要重复启动。

以下“当前已验证结果”与`CURRENT_REPORT.md`是复跑之前的aggregate/cache诊断。完整复跑结果另行保留，不覆盖旧报告。

## 当前已验证结果

2026-10-07 在用户提供的服务器上读取了原日志、summary 和 100 个 held-out 缓存；每 fold 为 20 scenes。

- 总平均 paired ΔU：约 **+0.006870 m**。
- fold2 平均 paired ΔU：**+0.039385 m**。其净贡献占总净收益 **114.7%**，其他 folds 合计抵消部分收益。
- 去掉 fold2：**−0.001258 m**；5 seeds 中 **4 个为负**。LOFO 是删除评估场景后的汇总，绝不重新训练交叉验证。
- fold2/其他 folds 的 J0 均值：0.573736/0.433083 m；oracle G1：0.179372/0.081022 m；action 数：414/316.8。
- fold2 的 G1 中位数仅 0.049897 m；前三个 oracle scenes 占本 fold oracle 总量 63.3%。高 headroom 的均值本身也集中于尾部。

**能下的结论：本样本的总体正收益依赖 fold2。不能下的结论：Coverage 的实际 ΔU 一定只来自几个 scenes。**后者需要原逐场景结果。

原 `run_coverage_multiseed_v3.py` 的注释虽然写了“save raw paired results”，实际保存的是 `out` summary，没有保存 `rows`、模型权重或逐场景选择分数。服务器现有 v3 文件只有脚本、日志和 summary；摘要不能逆推出 1000 条原始评估记录。已有旧 `heldout_scores` 对应其他方法，不能冒充本轮 BASE/COVERAGE。交付的 `CURRENT_REPORT.md` 和 CSV 明确区分已算结果与缺失项。

## 直接运行

服务器已部署到 `/root/autodl-tmp/coverage_diagnostics_v1`，已有部分分析在 `current_report/`。不修改原研究目录。

```bash
cd /root/autodl-tmp/coverage_diagnostics_v1
PY=/root/autodl-tmp/envs/confirmation/bin/python

# 目前真实数据可执行的部分：fold LOFO、缓存差异、真实 category/group 组成
$PY analyze_coverage.py --aggregate-only --out current_report

# 若找到了当时保存的原始 rows，再跑全部分析；不要把 summary 当 rows
$PY analyze_coverage.py \
  --rows /path/to/existing_raw_rows.json \
  --reference-summary /root/autodl-tmp/coverage_multiseed_v3_summary.json \
  --out full_report

# 数值与配对完整性检查
$PY test_analysis.py
```

本地也可运行，指定真实缓存根目录与结果路径；`pip install -r requirements.txt` 仅在没有 NumPy 时需要。若没有缓存，`--rows` 模式仍可运行全部 paired 稳健性分析，并注明缺少缓存解释项。默认不提供 rows 就报错；只有显式 `--aggregate-only` 才允许部分分析。

输入支持 JSON 数组、`{"rows": [...]}`、JSONL、CSV、无 pickle 的列式 NPZ。每条必需 `seed, fold, scene, variant, U`，variant 仅 BASE/COVERAGE。默认严格验证 100 scenes × 5 seeds × 2 variants、fold 归属、缺失配对、重复键、有限数值及 J0 一致性。seed/fold/scene 必须与当前协议一致，不做缺失填零。

推荐保留 `J0, swapped, action_index`。`swapped` 是实际决策布尔值；**U=0 不等于 no-op**。`action_index` 是 outgoing-major 的 flatten 索引 `out*m + incoming`；没有索引时只做 action-space 的 coverage 统计，不猜选中的动作。

如果原 Python/notebook 会话仍然存活，且其中确实还有那一轮的 `rows`，在**同一个会话**导出：

```python
import sys
sys.path.insert(0, '/root/autodl-tmp/coverage_diagnostics_v1')
from export_rows import export_rows
export_rows(rows, '/root/autodl-tmp/coverage_multiseed_v3_rows.json')
```

进程已退出时此方法不能恢复数据。**不要 import 或重新运行原 v3 脚本**，它会训练；本交付不提供重训指令。`export_rows` 拒绝覆盖已有文件。

## 分析口径与输出

正方向固定为 `ΔU = U_COVERAGE − U_BASE`，单位 m；每 scene 先跨固定 5 seeds 平均，scene 等权。原 no-op 返回 U=0；正 U 表示 ADE 改善。

|任务|输出与定义|
|---|---|
|fold2 深挖|`scene_ranking.csv`、`focus_scene_ranking.csv`：逐 seed ΔU、均值、样本方差/标准差（ddof=1）、正负 seed 数、排名、总均值贡献；`all/focus_top_positive/negative.csv` 只包含真实正/负值|
|fold2 vs 其他 folds|`scene_metrics.csv`、`fold_metric_statistics.csv`、`focus_vs_other_metrics.csv`：J0、G1、action 数，以及每个已有 184D/36D coverage 分量在 scene action-space 内的均值/标准差；再按 scene 等权比较 fold 均值、中位数、q10/q90、标准化差异|
|swap/no-op|`policy_rates.csv`：按 fold、全部/去fold2、seed/固定seed池报告；beneficial 分母为实际 swaps，no-op 分母为实际 scene×seed 决策；不把 scene 条件比率简单平均成 pooled beneficial rate|
|所选动作解释|若存在 `swapped=True` 且 `action_index`，核对 exact D 的 gain，并输出所选 coverage 分量的跨seed均值；不是模型输入改造|
|LOFO|`leave_one_fold_out.csv`：删除每个 fold 的评估场景，对同一删除集报告各 seed、总体均值、median 与 paired scene CI|
|trim/winsor|`robust_statistics.csv`：每尾 10%/20%；trim 删除两端各 floor(p×N)，winsor 用剩余边界顺序统计量替换两端；不分别处理两个 arm，始终处理 paired ΔU|
|top-k sensitivity|`top_k_sensitivity.csv`：按跨seed scene 均值的绝对值删除 k=0/1/2/3/5/10/20；另报删除 top positive；分别在全100及去fold2后重新排序；同一 scene 删除集用于所有 seeds|
|bootstrap|`summary.json`：5000 draws、seed=20261020，percentile 95% CI；先跨seed平均再抽 scene，保留配对，不把500 scene×seed视为独立。另报 fold 内分层抽样及真实 group 的 cluster bootstrap|
|已有组别|`group_analysis.csv`、`group_fold_composition.csv`：仅从 protocol entries 读取实际存在的 `group/location/scenario_type`；无字段就跳过；n<5 标注小组，n=1 不生成组内 CI|
|机制线索|`mechanism_associations.csv`：J0/G1/action 数及已有 coverage 正向动作比例与 scene ΔU 的 Spearman 关联，分别看全体/fold2/其他；只作为描述性线索，无特征筛选或多重显著性搜索|
|候选人工排查|`focus_oracle_ranking.csv`：按 oracle 排序，不能替代 ΔU 排名；`REPORT.md` 给出简洁结论模板|
|可追溯性|`provenance.json`：参数、脚本/输入/缓存 SHA256 与 NumPy 版本；`--reference-summary` 核对原摘要的均值、median、seed均值和胜率，失败即停止|

G1 明确定义为 `max(0, max(D))`，包括 no-op；另存 `raw_best_swap_gain`。action-space size 为 `D.size=18×(N−18)`，不含 no-op。`all_action_beneficial_rate` 是**所有候选动作**的正收益比例，不能替代所选 swap 的 beneficial rate。严格收益阈值 >0 与训练标签阈值 >1e−5 都单独报告。headroom 归一化的 ΔU/G1、U/G1 只对 G1>1e−5 计算。

184D 只用 `x184_dNNN` 表示原缓存坐标，不杜撰语义名称。36D 严格复用原 v3 的六个 6D block：add distance、remove distance loss、net distance、add distance reduction、remove reduction loss、net distance reduction。`distance reduction` 不是 closing rate。采用原未来六个时间点顺序；不使用新预测、不重新做训练 normalization。

## 如何填写结论

先读 `REPORT.md`，再依次核对：

1. 正均值是否在去 fold2 后消失；是否在 top-1/3/5/10 删除后消失；trim/winsor 是否同向。允许得出“依赖 fold2、尚不知是否依赖少数 scenes”，不要二选一硬下结论。
2. fold2 的高收益 scenes 是否跨seed同向，是否只是一两个 oracle headroom 很大的 scene。查看 top positive 与 top negative 的具体差别，避免只解释获益场景。
3. 同时看 J0/G1 的均值与中位数、action 数、所选 swap 正收益比例、no-op 变化和现有 coverage 统计。高 G1 是收益机会，只有所选动作记录才能支持“Coverage 捕获了机会”的机制解释。
4. 真实 location/scenario_type 分层若仍有类似关联，可作为后续独立验证的假设；单 scene 的 group 不能支持组内稳定性。当前 100 scenes 恰好对应100个不同 group，group cluster 与 scene 抽样单位实际上相同。

bootstrap 内每次重新计算 trim/winsor；top-k 删除集由已观察样本固定，删除后 CI 是剩余总体的条件描述，不能用来选择 k 后再声称显著。默认 CI 不含重新训练不确定性，共用外层训练折也会引入依赖。当前面板已经多次观察，所有结论是探索性，不是新的独立确认。

统计实现口径参考：[SciPy trim_mean](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.trim_mean.html)、[SciPy paired bootstrap](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html)。代码直接用 NumPy，实现无额外 SciPy 依赖。
