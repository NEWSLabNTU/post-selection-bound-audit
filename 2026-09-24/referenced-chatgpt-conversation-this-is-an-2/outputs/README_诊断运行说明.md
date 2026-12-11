# Fixed-Budget Oracle Selection-Headroom Diagnostic

仅对 **frozen SkillFormer** 做诊断前向推理，不训练、不改 selector、不改训练代码。
实现基于 `YatmingLuk/Real-Skillformer-Master` 的提交
`f963a8d0d3bbb6aedde789d05acf1799cce59702`。所有新增代码位于 `diagnostics/`。

## 先读：实际仓库与实验假设的差异

| 项目 | 实际实现与本诊断处理 |
|---|---|
| 生效 pipeline | `eval.py → Wayformer/wf_dataset.py → Wayformer/utils.py`，不是 `utils/data_processor.py` 的另一套 graph pipeline |
| 预测目标 | 固定 ego 的未来 3 秒、30 个 XY 点；不随邻车 subset 改变 |
| 模型输出 | 当前提交是单模态 8 维 skill 回归 + frozen VAE 解码；没有 NLL 或多模态概率。因此固定用 ego ADE 作为 J；此处 minADE=ADE、minFDE=FDE |
| 原 validation loss | skill MSE + trajectory SmoothL1 的混合值，不是 trajectory NLL。本诊断不把混合训练目标当作纯轨迹 NLL |
| K | 19 个邻车；ego 始终位于输入第 0 位，不属于可替换池。ego 也出现在 interaction branch，同时另有 history branch |
| 类型 | pedestrian、vehicle、bicycle |
| Top-K 前截断 | 首次出现顺序建立 ID 后，只为前 100 个 track 分配 tensor。eligible pool 保留这个限制；full-scene 指此限制及原过滤之后的完整 pool，不是原始全部 actor |
| 历史 | 过去 2 秒 20 帧，不追加当前帧。只检验最后时间戳 ≥1.8、首帧时间戳 <0.5；这不是逐帧完整性检查 |
| 缺失值 | 中间缺失帧保留初始化的全 1，并可能参与距离排序、模型输入；不擅自修复。NaN/Inf 则明确报错，不暗中换 scene 或过滤 agent |
| 距离 | 在当前 ego 固定坐标原点下，历史各帧平方距离的最小值；(x,y)=(0,0) 被替换为 1e8。不是逐帧到移动 ego 的距离 |
| 排序 | 原始 CPU `torch.argsort` 没有指定 stable。持久化一次完整 pool 的实际排序，subset 按此全序重排，保留原数值 ID 特征，不重编号。相同距离沿用原排序名次；不能承诺跨 Torch 版本完全相同的 tie-breaking |
| Padding | 保留原输入长度及模型 merge/mask 处理；不会给 N<K 的场景补造 K 个邻车。N<K 仅输出原 baseline，标记不满足 fixed-K；N=K 的 G1=0、P_beneficial=null |
| 旧诊断 | `analysis/evaluate_candidate_bias.py` 没有同样的 100-track cap，还用未来 6 秒 ≥80% 可见率组成 M_oracle，再做 NumPy 排序；其 rank 和 K 不得用来定义新 pool |
| 旧物理特征 | d_future_min 到固定初始 ego 原点；future_avg_speed 是可见轨迹累计路程/6 秒，缺失帧也有影响，不是严格连续时间平均速度 |
| Performance tier | 仓库未提供可核实的 Excellent/Good/Medium/Poor/Range 分档规则。只接收外部明确提供的标签，缺失写 unavailable，绝不杜撰阈值 |

既有 map builder 的 reshape、lane 排序及 encoder 行为均原样调用。若原始
`build_mapping()` 本身失败，本诊断会报出异常，不用另一套地图或模型填补。
真实 checkpoint 必须与此单模态提交兼容；strict loading 失败时不能跳过参数。

## 环境及输入

在原 SkillFormer 能正常执行的 Python/nuPlan/PyTorch 环境中运行以下命令。
从仓库根目录运行；纯搜索、统计、导出和测试只需要 Python 3.9+ 与 NumPy。
原仓库依赖仍按其 requirements 安装。本扩展不引入 scipy、pandas 或训练依赖。

需要：

1. nuPlan 原始数据库和地图（已有 Top-19 cache 无法恢复被截断的邻车）。
2. 对应版本 SkillFormer checkpoint，以及初始化所需 VAE 权重。
3. 预先确定的 held-out scene 清单。**提取器不会自动保证 train/val 不重叠**；
   原仓库按数量筛选的 val 构建也不能替代你自己的 split 审计。
4. 若报告 Norm MAE/RMSE，应有训练集统计得到的 z_stats，或 checkpoint 中启用
   `use_z_norm` 的统计。否则只输出 Raw 指标，绝不用零均值/单位方差伪装归一化。

`scene_list.json` 格式（替换为你实际 held-out tokens）：

```json
[
  {"scenario_token": "YOUR_SCENARIO_TOKEN", "iteration": 0}
]
```

scene ID 一律为 `scenario_token__iteration`。不依赖 cache 行号。重复 key 报错。
ScenarioBuilder 仍遵循原仓库 scenario mapping/filter；如果 token 不在返回范围内，
命令会列出遗漏并失败。可以调整 `--scenarios-per-type` 或数据根目录。

## 1. 提取并持久化真正的 pre-TopK pool

```bash
python -m diagnostics extract --data-root /data/nuplan/mini --map-root /data/nuplan/maps --scene-list scene_list.json --output diagnostic_pools
```

继承原 data_processor，仅在原排序函数入口捕获完整 eligible tensor，继续调用原函数。
独立执行原 `collect_agents()`，要求 baseline tensor 逐元素完全相同才保存。
每个场景输出 `.npz + .json`：完整排序 pool、ego、固定 labels/map、原 baseline、
距离、track tokens、原始 ID、排序前下标、100-cap 丢弃数量、版本及 SHA256。
池文件已存在则报错，避免覆盖不同数据。元数据也记录距离 ties 数量。

不要把旧诊断的 M_oracle、critical tokens、rank≤40、未来可见性传入这个步骤。

## 2–3. Baseline 与 full-scene exact r=1

```bash
python -m diagnostics run --pools diagnostic_pools --checkpoint /models/skillformer.ckpt --vae-weights /models/trajectory_vae_8d_best.pth --output diagnostic_r1 --device cuda:0 --epsilon-num 0.000001 --ordering-repeats 0
```

`epsilon-num` 示例仅为起点，必须结合硬件和重复前向误差校准；代码不声称它是通用阈值。
每个 scene 首先重复 baseline 前向，比较重建 S0 与原存储 baseline 的 J。
观测数值差异超过容差立即停止。使用 eval、requires_grad=False、inference_mode、
确定性 Torch 算法和固定 seed；不执行 training_step、optimizer 或梯度更新。
某些硬件算子不支持确定性时会明确失败，需要在实验环境处理，不能偷偷放宽。

随后无 cutoff 枚举全部 K(N−K) 个 1-for-1 swaps。排序始终固定，ego/map/GT 不变。
`D[o,i] = J(S0) − J(S0−{o}+{i})`，包含每个 eligible outside agent。
最优搜索包含 S0，因此 G1≥0。P_beneficial 分母是全部合法 swaps；无 swaps 时为 null。

输出 `scene_id/gains.npz` 的 D 及行列 tokens；`result.json` 保存完整完成状态、
baseline、G1、outside-agent mean/median/max gain 以及 beneficial ratios。
阈值为 `max(epsilon_num, q*abs(J0))`，q = 0、0.005、0.01、0.02；比较使用严格 `>`。
max gain 仅作描述，不能用优化后的最大值做显著性检验。

## 4–6. r=2 exact/beam、r≥3 beam、cutoff sensitivity 与 random control

先确认 r=1 完整结果稳定。准备预先确定的代表性 scene ID 清单，例如
`sensitivity_ids.json`，内容为 `["TOKEN__0", "ANOTHER_TOKEN__0"]`。
应依据数据分层/预先抽样选择，不能只挑 gain 好看的场景。

```bash
python -m diagnostics run --pools diagnostic_pools --checkpoint /models/skillformer.ckpt --vae-weights /models/trajectory_vae_8d_best.pth --output diagnostic_level2 --device cuda:0 --epsilon-num 0.000001 --level2 --scene-ids sensitivity_ids.json --cutoffs 40 60 full --max-r 3 --exact-limit 100000 --beam-width 8 --random-repeats 20 --ordering-repeats 20
```

这是独立配置的结果目录。它先重新验证该 panel 的 full-scene r=1，然后做 Level 2；
不拿不兼容运行的缓存混在一起。正式完整场景 Level 2 可只用 `--cutoffs 40`，
另在 panel 比较 40/60/full。结果按 scene ID 可对齐，比较时必须使用相同 panel。

rank 为完整 eligible pool 的 1-based 历史距离名次，cutoff 不包括 ego。
若 cutoff 内有 m 个 outside，r=2 shell 数量为 C(K,2)C(m,2)。不超过 exact-limit
则流式穷举；超过则 beam。r≥3 使用 beam；保留负收益中间节点，允许 joint gain。
beam 只向相对 S0 更高的 replacement depth 扩展，去重候选，保留 beam-width 最好节点。
高阶路径被剪枝后，累计 G 必须标记 approximate；这不是全局最优或 interaction 因果证明。

每个 cutoff 都从其合法 r=1 shell 起算 `G_r(M)`，并保留低阶最佳和 baseline。
**G2(40) 可能低于 G1(full)**，因为搜索域不同；同一 cutoff 下 G_r 单调不减。
beam 的不同 cutoff 没有最优性/单调性保证，饱和只可作给定搜索预算下的经验结论。
不可达的 r（outside 少于 r 或 r>K）不生成伪结果。

随机对照在每阶 shell 均匀无放回抽取 B 个不同 subset，多次重复：

- B 是 oracle 该阶实际访问的不同 subset 数，包含前向缓存命中；同时单列
  `new_forward_calls`。这是两个算法从空缓存运行时的等价预算，避免重算已知 J。
- r=1 已全枚举，双方共享该参考，不额外随机抽样。
- 每阶比较相同 shell 和相同 B；累计最佳比较也匹配逐阶预算。
- exact r=2 的 random B 等于全 shell，两者必然相同，这不是统计失败。
- `shell_J` 是该阶随机最佳；`J/G` 是截至该阶、含 baseline 和低阶的累计最佳。

## 7. Ordering sanity check

上面的 `--ordering-repeats 20` 固定 S0 和 exact-r1 最佳集合，分别打乱邻车顺序；
ego 始终第 0，整个 agent 历史和 ID 特征一起移动。这个前向绕过 canonical subset
缓存，记录 permutation、J、方差和相对 canonical 的最大偏差。
它不会改变正式 oracle 的距离排序约定。只做 r=1 时也可启用该参数。

## 8–10. Structural permutation、rank-controlled analysis、legacy convergence

先完成前向结果，再单独计算所有 eligible agent 的旧定义物理特征：

```bash
python -m diagnostics physics --data-root /data/nuplan/mini --map-root /data/nuplan/maps --scene-list scene_list.json --pools diagnostic_pools --output diagnostic_physics
```

未来信息只写独立 sidecar；从来不进入模型 mapping 或搜索规则。
未来覆盖不足的 agent **仍保留在 D 中**，只在后续特征分析中标为缺失。
也可直接使用旧 `candidate_bias_per_scene.json` 的 agent_details 作为缺失 sidecar 时的
token-keyed fallback。其历史距离/rank 不用于新分析，d_hist 始终重新取真实 pool 距离。

若已有明确定义的 performance tiers，提供 `tiers.json`：

```json
{"YOUR_SCENARIO_TOKEN__0": "Poor"}
```

```bash
python -m diagnostics summarize --results diagnostic_r1 --pools diagnostic_pools --physics diagnostic_physics --legacy analysis/results/candidate_bias_per_scene.json --tiers tiers.json --output diagnostic_tables_r1 --permutations 999
python -m diagnostics summarize --results diagnostic_level2 --pools diagnostic_pools --physics diagnostic_physics --legacy analysis/results/candidate_bias_per_scene.json --output diagnostic_tables_level2 --permutations 999
```

没有 tiers 就省略 `--tiers`。仓库旧结果没有 iteration 时只允许映射到 iteration=0。
无法匹配的 scene/agent 记录缺失，不猜测、不使用近似 token 或索引匹配。

Structural permutation 的统计量是场景内去均值后的 physical features 与整列
mean conditional gain 的标准化协方差。每次在 scene 内整体置换 feature vector
与 D 的完整列的对应，不打散 K 个 out-agent responses；完整特征列做 complete-case。
输出双侧加一校正 p 和跨该组特征的 max-stat 校正 p；零方差写 null。
这是**无条件结构对应检验**，不是控制 rank 后的 permutation 检验，不检验 G>0。

回归模型是 `D(s,o,i) = alpha(s,o) + b1 log(1+rank) + b2 log²(1+rank) + beta*x + error`。
对每个 scene×out-agent 行做 within 去均值，分别拟合：

- rank + delta_d + future_avg_speed；
- rank + d_future_min + future_avg_speed。

不同时放入 d_hist、d_future_min、delta_d。输出原量纲 beta、scene-cluster sandwich SE、
样本数量和条件数；秩亏明确标记，不输出伪系数。SE 是大样本近似，场景少时不可靠；
不把同一列 K 次替换视为独立样本，不提供独立-swap p 值。
控制 rank 后的关联也不能分离真实 agent value 与模型 OOD fragility。

Convergent analysis 输出 pool buckets、外部 tier 的 G/P 分组均值与中位数、旧变量及
G1 的描述性 Pearson 关联。bucket 使用无重叠区间 `<20, [20,40), [40,60), >=60`。
旧 critical 定义只是 supporting evidence。未匹配及 unavailable 项保持可见。

## 11. 统一结果表和核心图数据

| 文件 | 内容 / 可画的核心图 |
|---|---|
| scenes.csv | N、K、J0、G1、各阈值 P、G_r(M)、bucket/tier/legacy；headroom 分布、阈值敏感性 |
| swaps.csv | 全部 D、in/out token/rank、物理特征；gain heatmap、分布、rank–gain 图 |
| outside_agents.csv | mean/median/max conditional gain、P；outside-agent 条件效应图 |
| cutoff_search.csv | cutoff、r、exact/approx、B、G、subset；40/60/full 敏感性曲线 |
| matched_random.csv | 每次重复相同预算的随机 best-of-B；随机参考分布 |
| ordering.csv | canonical J、每次 permutation J、方差；ordering 稳定性图 |
| selected_trajectory_metrics.csv | baseline/选中 subset 的 minADE、minFDE、miss |
| trajectory_summary.csv | 各方法轨迹均值、**同一 scene 集合** baseline 均值及配对改善；miss 均值即 Miss Rate |
| skill_metrics.csv | 每种方法、每个 skill 的 Raw/Norm MAE/RMSE/Corr；Corr 在跨 scene 上计算，常量/单场景为 null |
| convergent_groups.csv | bucket/tier 分层 G/P；legacy 对照图 |
| convergent_associations.csv | 旧变量/未来特征与 G1 的描述性关联 |
| structural_analysis.json | permutation 和 rank-controlled 回归结果、缺失数 |

完整 D 始终保留在 NPZ，CSV 可用于后续绘图；本扩展不编造实际结果或效果图。
不同 checkpoint/配置的 run signature 不允许混合汇总。对照方法的样本集不同会导致
总体均值不可比，应读 trajectory_summary 的 paired baseline，或显式限定相同 scene IDs。

## 模块、恢复与验证

- `extract.py`：原 pipeline 捕获 + 独立物理特征。
- `model.py`：冻结模型、固定 ego target、技能输出。
- `search.py`：与模型解耦的 exact/beam/random/条件统计。
- `run.py`：数值验证、排序控制、scene 级恢复和完成标记。
- `analysis.py`：结构统计、旧诊断合并、统一表格。
- `common.py`：非 pickle 的 pool 持久化、SHA256、JSON/CSV。

重复相同 run 命令可跳过已完成场景，前提是 pool、代码、checkpoint、设备/版本、配置
签名及 gains hash 都一致。未完成场景从头重新做；暂不提供 scene 内半途 checkpoint。
错误直接停止，保留已完成场景；不随机替换坏数据，不吞掉异常。
一次一个 subset 前向，避免 batch padding/composition 变化；前向缓存可随场景规模增长，
大 r 的组合数、时间和内存需先依据输出数量估算；full cutoff beam 也可能昂贵。

```bash
python -m unittest discover -s diagnostics/tests -v
python -m compileall -q diagnostics
python -m diagnostics --help
```

测试涵盖 r=1 的 rank>40、完整组合数、N=K/N<K、全负增益、r=2 brute-force 对照、
仅 joint swap 有增益、beam 半径、random 预算及组合采样、排序缓存绕过、固定效应
系数恢复、列依赖保留、完整 toy 前向→结果→汇总、恢复签名及文件损坏检查。

交付时在本地 NumPy 环境执行上述逻辑测试；本机没有 PyTorch/nuPlan/原始数据/权重，
**真实模型加载、GPU 前向及原场景提取未实跑**。首个真实 scene 必须验收
baseline_tensor_equal、固定目标、数值重复误差、D.shape=(19,N−19) 和模型版本兼容性，
再扩展数据量。单元测试结果不代表实验已经证明存在 selection headroom。
