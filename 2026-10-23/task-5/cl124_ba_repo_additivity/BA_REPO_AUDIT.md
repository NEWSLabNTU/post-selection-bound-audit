# BA_REPO_AUDIT：Beyond Accuracy / Right Results, Wrong Reasons（NeurIPS 2026）公开代码静态核对

状态标记：[核实·代码] = 用 Read 在 `ba_repo\` 里看到的代码行；[核实·文档] = README、数据卡、项目页、会议页上的文字；[未找到] = 在列出的范围内搜索无结果；[推断] = 由已核实的行推出、未经运行验证。
路径均相对 `ba_repo\`，行号为 Read 工具显示的行号。

---

## 1. 范围与取得方式

**论文正文未公开，以下结论以 commit `6432c5996e7700051f8b2b62020d8bfa0a38d363` 的代码与公开页面为限。**

| 项 | 记录 |
|---|---|
| 来源 | https://github.com/beyond-accuracy/beyond-accuracy |
| 取得命令设置 | `git clone --depth 1`；`GIT_TERMINAL_PROMPT=0`；`GIT_LFS_SKIP_SMUDGE=1`；`-c credential.helper=`（由主代理执行，本节照录其记录，本人未重新克隆） |
| commit | `6432c5996e7700051f8b2b62020d8bfa0a38d363`，提交时间 2026-10-19T15:10:51+09:00，提交说明 "Initial commit" |
| 克隆时间 | 2026-11-10T11:03:20–11:03:23+08:00 |
| 大小 | 工作树约 2 MB（`.git` 约 1 MB），120 个受版本控制的文件；GitHub API 报告 size 184 KB、license 字段 "Other / NOASSERTION" |
| 500 MB 上限 | 未触发，没有改用逐文件网页读取 |
| 阅读方式 | 只做静态阅读（Read / Grep / Glob）。没有安装 requirements，没有运行或 import 仓库代码，没有下载数据集、checkpoint 或 LFS 文件 |
| 公开页面 | 打开了项目页、HuggingFace 数据卡、NeurIPS 会议页各一至两次，均一次成功，无重试、无拒绝。数据卡只读页面，没有下载 parquet |
| OpenReview | 没有访问 |
| 页面引语的可靠性 | 三个页面经抓取工具转述，工具对长引语做了截断；本文件里的页面引语都是工具返回的短片段，**未逐字目视原始 HTML** |
| 指向执行方的指令 | 仓库文件与三个页面中都没有遇到 |

已读文件：`README.md`、`LICENSE`、`docs\LICENSE.AGPL`（前 12 行）、`.gitignore`、`scripts\run_loo_full_2datasets.sh`、`tools\` 下全部 9 个文件、`unitraj\analysis\` 下全部 7 个文件（`map_grouping.py` 读了前 60 行）、`unitraj\datasets\base_dataset.py` 全文及四个子类与 `__init__.py`、`unitraj\evaluation.py`、`unitraj\train.py`、`unitraj\utils\utils.py`、`unitraj\models\__init__.py`、`unitraj\models\base_model\base_model.py` 全文、`unitraj\configs\config.yaml`、`configs\dataset\*.yaml`（3 个）、`configs\method\{DeMo,autobot,wayformer}.yaml` 全文（其余 method 配置用 Grep 取关键字段），以及五个模型前向入口的相关段落（`autobot.py` 240–389、`wayformer.py` 85–194、`MTR.py` 40–61 / 134–273 / 410–440、`demo\trainer.py` 80–119、`demo\model.py` 112–221、`fmae\trainer_forecast.py` 80–129、`fmae\model_forecast.py` 78–150）。
行号来源：绝大多数来自 Read；`configs\method\{MTR,forecast,MAE}.yaml` 的行号与"全库搜索"类结论的行号来自 Grep 的带行号输出。
没有读：`requirements.txt`、`setup.py`、MTR 的 CUDA/C++ 算子、`unitraj\utils\visualization.py`、`submission_av2.py`、各模型的层定义文件。

---

## 2. 逐题作答

### Q1 屏蔽的实现方式

**结论**：原位屏蔽。把第 i 个槽位的 `obj_trajs` 全部特征置 0，同时把 `obj_trajs_mask` 全部时间步置 False；不删除、不压缩，其余 agent 的槽位不移动。 [核实·代码]

证据 `unitraj\analysis\loo_analyzer.py:144-148`
```python
new_trajs = obj_trajs_orig.clone()
new_mask  = obj_mask_orig.clone()
new_trajs[:, i, :, :] = 0.0
new_mask[:, i, :]     = False
new_inp   = {**inp, 'obj_trajs': new_trajs, 'obj_trajs_mask': new_mask}
```
- 只替换了 `obj_trajs` 与 `obj_trajs_mask` 两个键；`obj_trajs_pos`、`obj_trajs_last_pos`、`obj_trajs_future_state`、`obj_trajs_future_mask` 保持原值（同处第 148 行，`{**inp, ...}` 只覆盖两项）。 [核实·代码]
- 成组屏蔽 `_mask_agents_batch` 用同样的两行（`loo_analyzer.py:158-160`）。 [核实·代码]
- 项目页的描述与代码一致：屏蔽是坐标置零并在每个时间步关闭有效标志（页面片段 "turns off its valid flag at every timestep"）。 [核实·文档]
- 与我们"压缩并尾部补空"的差别是否影响数值，取决于模型对槽位顺序是否敏感：Wayformer 在 agent 维上加了按槽位索引的可学习位置嵌入（`unitraj\models\wayformer\wayformer.py:130-131`，`self.agents_positional_embedding[:, :, :num_agents]`） [核实·代码]；因此对 Wayformer，原位留空与压缩后的输入不等价 [推断]。AutoBot 只在时间维用 `pos_encoder`（`autobot.py:276`），social attention 处未见 agent 位置编码（`autobot.py:286-289`） [核实·代码]；对 AutoBot 两种做法是否数值等价未经运行验证 [推断]。

### Q2 屏蔽发生在 K 截断之前还是之后（最关键）

**结论**：屏蔽作用在**截断之后**的张量上。截断在建缓存时已经完成并写入 H5；LOO 脚本只读缓存，随后在内存里改 `obj_trajs` / `obj_trajs_mask`。没有"改场景后重新预处理"的调用，截断外的 agent 不会顺位补入。 [核实·代码]

调用链（均为静态阅读）：

1. **建缓存时截断**。`tools\build_cache.py:28-29` 设 `cfg.use_cache = False`、`cfg.overwrite_cache = True`，随后 `build_dataset` → `BaseDataset.load_data` → `process_data_chunk`（`base_dataset.py:124-128` 依次调用 `preprocess` / `process` / `postprocess`）→ `process` 调 `get_agent_data`（`base_dataset.py:381-389`）。
   截断位置 `unitraj\datasets\base_dataset.py:632-636`：
   ```python
   max_num_agents = self.config['max_num_agents']
   object_dist_to_center = np.linalg.norm(obj_trajs_data[:, :, -1, 0:2], axis=-1)

   object_dist_to_center[obj_trajs_mask[..., -1] == 0] = 1e10
   topk_idxs = np.argsort(object_dist_to_center, axis=-1)[:, :max_num_agents]
   ```
   之后 `np.take_along_axis` 只保留这 K 个（`base_dataset.py:653-658`），不足 K 的在尾部补零（`base_dataset.py:661-662`）。写进 H5 的 `obj_trajs` 已是截断后的结果（`base_dataset.py:136-145`）；截断外的 agent 不在缓存里。 [核实·代码]
2. **LOO 只读缓存**。`tools\experiments\loo_analysis.py:54` 的 Hydra override 是 `'use_cache=True'`；`base_dataset.py:53-54` 在 `use_cache` 为真时只取文件列表；`__getitem__`（`base_dataset.py:508-525`）从 H5 逐键读出记录后直接返回，其中没有排序或截断。 [核实·代码]
3. **屏蔽在 collate 之后**。`loo_analysis.py:119-123` 对 DataLoader 给出的 batch 调 `analyzer.analyze_scene(batch, ...)`；`loo_analyzer.py:314` 调 `build_loo_batches(batch)`，即 Q1 的两行赋值。 [核实·代码]
4. 在 `tools\`、`unitraj\analysis\`、`scripts\` 中没有任何一处在屏蔽后再调 `preprocess` / `process` / `get_agent_data`。 [核实·代码：这三个目录全部读过]

补充确认：
- **其余槽位是否移动**：不移动（Q1）。 [核实·代码]
- **置零还是清 mask**：两者都做（`loo_analyzer.py:146-147`）。 [核实·代码]
- **五个模型是否走同一条屏蔽路径**：是。`LOOAnalyzer` 不按模型分支，统一改 `input_dict`；五个模型读同一份缓存（`tools\build_cache.py:4-5` "All five models read one shared cache per dataset"；`README.md:48-49`）。 [核实·代码 / 核实·文档]
  - AutoBot、Wayformer、MTR 直接读 `inputs['obj_trajs']` 与 `inputs['obj_trajs_mask']`（`autobot.py:355`、`wayformer.py:163`、`MTR.py:220`）。 [核实·代码]
  - DeMo、ForecastMAE 的 Dataset 在 `collate_fn` 里预先算了 `demo_data` / `fmae_data`（`fmae_dataset.py:261-267`），它们来自**未屏蔽**的输入。但 `_stack_and_to_device` 返回的新 dict 只含 `batch_size` / `input_dict` / `batch_sample_count` 三个键（`loo_analyzer.py:474-478`），`_forward_sequential` 同理（`loo_analyzer.py:444`），于是模型落到回退分支，从屏蔽后的 `input_dict` 重新转换：`demo\trainer.py:90-95`（注释 "Fallback for non-FMAEDataset loaders (e.g. LOO analysis)"）、`fmae\trainer_forecast.py:90-92`。 [核实·代码]
  - 对 DeMo / ForecastMAE，被屏蔽 agent 经 `no_hist` / `x_key_padding_mask` 变成 key padding（`fmae_dataset.py:168-169`；`base_model.py:445-450`）。 [核实·代码]
- **一个会影响解读的细节**：DeMo / ForecastMAE 的格式转换把最后一个历史步距焦点超过 150 m 的 agent 也当作 padding（`fmae_dataset.py:167-169`，`too_far`；`base_model.py:440-444`）。LOO 的 skip 规则不看这一条（Q3），所以这类槽位仍会被"打分"，而全场景与屏蔽后的模型输入在该槽位上的 key mask 相同；其 Δ 是否恰为 0 未经运行验证。 [核实·代码 + 推断]

### Q3 哪些 agent 会被打分；截断规则

**结论**：只对进入 32 槽输入的 agent 打分；截断外的 agent 不在缓存里，没有分数。 [核实·代码]

- 循环范围是槽位 `range(self.n_agents)`（`loo_analyzer.py:140`），`--n-agents` 默认 32（`loo_analysis.py:36`）。 [核实·代码]
- 跳过规则 `loo_analyzer.py:115-123`：焦点槽位（`track_index_to_predict`）与全程 mask 为 False 的空槽。
  ```python
  for i in range(min(self.n_agents, obj_mask.shape[0])):
      if not obj_mask[i].any():
          skip[i] = True
  ```
  有效判定是"历史任一步有效"，不是"当前步有效"。 [核实·代码]
- K：五个 method 配置的 `max_num_agents` 都是 32（`configs\method\{autobot.yaml:26, wayformer.yaml:34, MTR.yaml:55, DeMo.yaml:30, forecast.yaml:25}`；`MAE.yaml:24` 为 15，是预训练配置）；缓存用 DeMo 配置建（`README.md:48-53`）；LOO 脚本再把 `cfg.max_num_agents` 设为 32（`loo_analysis.py:60`）。 [核实·代码]
- 焦点占槽位 0：`track_index_to_predict_new = np.zeros(...)`（`base_dataset.py:659`），焦点到自身距离为 0、排第一 [核实·代码 + 推断]。因此每个记录至多 31 个周围 agent。数据卡写 slot 列按到焦点的距离排序、1 为最近、slot 0 是焦点且不列出 [核实·文档]；`tools\make_croissant.py:20` 的字段说明为 "Distance rank of the masked agent in UniTraj's 32-slot input (1 = nearest)." [核实·代码]
- 截断规则：按最后一个历史步的 xy 到焦点的欧氏距离升序取前 32（`base_dataset.py:633-636`）；当前步无效的 agent 距离记 1e10、排最后（635 行）；历史全无效的 agent 在排序前已被去掉（`base_dataset.py:613-616`）。排序不按类别过滤，周围 agent 含各类对象；焦点类别受 `object_type: [VEHICLE]` 限制（`configs\config.yaml:41`；`base_dataset.py:687-689`）。 [核实·代码]
- 数据卡行数换算：AV2 2,685,450 / 114,895 ≈ 23.4，Waymo 5,573,080 / 220,290 ≈ 25.3（每条记录平均列出的周围 agent 数，上限 31）。有多少场景的合格 agent 数超过 32（即确有截断），代码与页面都没有给出。 [推断：由数据卡数字做除法] / [未找到]

### Q4 有没有替换、swap 或插入截断外 agent 的代码路径

**结论**：[未找到]。

- 搜索范围：整个 `ba_repo\`（排除 `.cu` / `.cpp` / `.h` 与 AGPL 全文）。关键词（大小写不敏感）：`swap`、`replac`、`insert`、`substitut`、`inject`、`dummy`、`add_agent`、`phantom`、`ghost`、`fake_agent`。
- 命中只有与本题无关的行：`sys.path.insert`（`loo_analysis.py:21-22` 等）、`DataFrame.insert`（`export_loo_scores.py:56,58`）、`np.insert`（`common_utils.py:442`）、`replace=False` 的无放回抽样（`loo_analyzer.py:203` 等）、DeMo rotary 层的 `rk_swap`（`rotary.py:113`）、一处注释 "replaces B×N_agent Python loop"（`fmae_dataset.py:31`）。 [核实·代码]
- 没有注释掉的 swap / 插入代码；`base_dataset.py:447-454` 有一段注释掉的 `remove_outliers`（按离车道距离清 mask），与 swap 无关。 [核实·代码]
- **"注入哑 agent"的稳定性检查**：项目页有数字（AV2 上与原排名的 ρ："0.47 (noise), 0.57 (dropout), 0.55 (dummy injection)"） [核实·文档]；仓库里没有对应实现。追加搜索 `noise|perturb|jitter|stabil|drop_agent|agent_dropout|robust`（范围 `tools\`、`scripts\`、`unitraj\analysis\`、`unitraj\datasets\`、`unitraj\configs\`、`unitraj\*.py`、`README.md`）无命中。哑 agent 的定义、放入哪个槽位、是否挤掉原有 agent，从公开代码与页面都无法判断。 [未找到]

### Q5 指标

- **minADE6**：6 个模态各自对全部预测步取平均 L2，再取最小（`loo_analyzer.py:46`、`:52`）。
  ```python
  per_mode_ade = (traj - gt_dev.unsqueeze(0)).norm(dim=-1).mean(dim=-1)  # [K]
  ```
  [核实·代码]
- **时域**：`future_len: 60`，注释 "6.0 s @ 10 Hz"；`past_len: 21`（`configs\config.yaml:35-36`）。method 配置里没有覆盖这两项（Grep `past_len|future_len` 于 `configs\method\` 无命中）。LOO 对预测的全部 T 步计算，没有 3 秒截取。项目页写 2 s 历史、6 s 未来。 [核实·代码 / 核实·文档]
- **未用有效性 mask**：LOO 的真值取 `gt_future[0, focal_slot, :, :2]`（`loo_analyzer.py:369`），`compute_all_metrics` 不接收 mask；而无效未来步在缓存里被置 0（`base_dataset.py:605`）。训练 / 评测日志里的 minADE 是按 `gt_traj_mask` 加权的（`base_model.py:249`）。两处定义不同；对未来步不全有效的焦点，LOO 的 minADE6 会把置零步计入。 [核实·代码]；对数值影响多大 [推断，未运行]
- **焦点 agent**：
  - Waymo：`--sdc-only` → `cfg.only_train_on_ego = True`（`loo_analysis.py:66-68`、`:86-87`），`base_dataset.py:322-327` 把 `tracks_to_predict` 设为 `sdc_track_index`。脚本对 waymo 固定加 `--sdc-only`（`scripts\run_loo_full_2datasets.sh:35`）。即 **WOMD 上的焦点是 SDC（ego）**。 [核实·代码]；`README.md:102` "Waymo uses the SDC as the focal agent (44,058 scenes)" [核实·文档]
  - AV2：不加 `--sdc-only`，走 `base_dataset.py:328-345`，用场景元数据里的 `tracks_to_predict`（没有时回退 `trajectory_filter`）。`README.md:102-103` "AV2 uses the dataset's focal agent (22,979 scenes)"。即 AV2 上的焦点不是 ego。 [核实·代码 / 核实·文档]
- **Top-1 指标**：
  - LOO 路径里没有。`METRIC_KEYS = ('minADE6', 'minFDE6', 'brier_minFDE6')`（`loo_analyzer.py:8`）；`compute_all_metrics` 不做按概率取模态。输出 pkl 只存三种 Δ 与三种 baseline，不存预测轨迹与概率（`loo_analyzer.py:420-432`），所以从发布的分数也推不出 Top-1 的 Δ。 [核实·代码]
  - 训练 / 评测日志里有：`base_model.py:260-262` 用 `best_prob_idx = np.argmax(predicted_prob, axis=-1)` 取 `ade1` / `fde1`，记为 `'minADE1'`、`'minFDE1'`（`base_model.py:268-269`）。这是全场景精度日志，不是 LOO 的 Δ。 [核实·代码]
- **Brier**：`brier_minFDE6 = minFDE6 + (1 - p)^2`，p 是 FDE 最小那个模态的预测概率（`loo_analyzer.py:48-54`）；与 `base_model.py:263-265` 的 `brier_fde` 同式。DeMo / ForecastMAE 的概率是对 `pi` 做 double 精度 softmax（`loo_analyzer.py:100`）。 [核实·代码]

### Q6 汇总：逐场景 max/min、"删后变好"的比例、oracle 式统计

**结论**：逐场景 max / min Δ、"Δ<0 的 agent 比例"、"最佳单删收益"这类统计量，在代码与三个页面里 [未找到]。

- 搜索范围 `tools\`、`unitraj\analysis\`、`scripts\`、`README.md`；关键词（大小写不敏感）：`max(`、`min(`、`argmax`、`argmin`、`best`、`oracle`、`helpful`、`negative`、`< 0`、`<= 0`、`improv`、`distractor`、`harmful`、`fraction`、`ratio`、`headroom`。
- 与"负 Δ"有关的命中只有三处： [核实·代码]
  1. 文档串 `loo_analyzer.py:253`："C_i < 0: removing the agent improves the prediction → distractor"（只是符号约定）。
  2. `loo_analyzer.py:205`：`neutral_idx = valid_idx[causal_vec[valid_idx] <= 0]`，用于定义 bottom-5 组（Q7）。
  3. `loo_analyzer.py:37` 的 "oracle K=6" 指 minADE6 对模态取最小，不是对 agent 取最优。
- 其余 `max` / `argmax` 命中是：LOO top-1 = Δ 最大者，即删后误差**上升**最多的 agent（`analyze_attention_vs_loo.py:139-140`；`causal_alignment.py:40`）；Jaccard@k 的 top-k（`cross_model_agreement.py:21-22`）；注意力张量尺寸；地图分组。方向与我们的 H_w（最大收益）相反。 [核实·代码]
- 项目页：工具返回"删后变好的 agent 比例""逐场景 max/min"均不在页面上；页面上的 "max" 是跨模型两两 ρ 的最大值。数据卡同样没有。 [核实·文档]
- 提醒：数据卡公开了逐 agent 的 `delta_minADE6`，第三方可以自行算出逐场景 min Δ（单删、minADE6 口径）。这是数据层面的可能性，不是作者报告过的统计量。 [推断]

### Q7 成组删除

定义在 `loo_analyzer.py:196-210`，k=5（`:185`），排序依据是 minADE6 的 Δ（`:383`）： [核实·代码]
- **top-5**：有效槽位按 Δ 降序取前 `min(5, n)` 个（`:198-199`）。
- **random-5**：`np.random.default_rng(42 + scene_idx)` 在有效槽位里无放回抽 `min(5, n)` 个（`:201-203`）。
- **bottom-5**：只在 Δ ≤ 0 的槽位里按 Δ 升序取前 `min(5, m)` 个；没有 Δ ≤ 0 的槽位时为空，三个 Δ 记 None（`:205-210`、`:212-218`）。
  ```python
  neutral_idx = valid_idx[causal_vec[valid_idx] <= 0]
  ```
- 计算：`_mask_agents_batch` 把组内槽位一次屏蔽，各做一次 batch=1 的前向（`:223-224`），与全场景 baseline 相减，输出三种指标的 Δ（`:229-231`）。
- 贪心删除、逐步删除、其他多 agent 组合：在 `tools\`、`unitraj\analysis\` 中 [未找到]（两个目录全部读过）。
- 小出入：`make_croissant.py:32` 与数据卡写"agent 不足时为 NaN"；代码里 top / random 组在有效 agent 少于 5 个时仍用较小的组计算，只有组为空时才是 None→NaN（`export_loo_scores.py:50-53`）。 [核实·代码]
- 项目页数字：top-5 > random-5 > bottom-5 的排序在 67%（AV2）/ 63%（Waymo）的场景成立，五个模型平均，随机水平 1/6。 [核实·文档]；算这个比例的脚本在仓库里 [未找到]。
- 另外，代码还对**地图车道走廊**做逐个屏蔽（`loo_analyzer.py:338-361`，至多 10 个，`loo_analysis.py:37`），README 表格没有单列这一项。 [核实·代码]

### Q8 统计

- **置信区间 / bootstrap / 显著性检验**：代码里 [未找到]。搜索整个 `ba_repo\`（排除 C++/CUDA 与 AGPL 全文），关键词（大小写不敏感）：`shapley`、`shap`、`permutation`、`monte carlo`、`bootstrap`、`confidence`、`wilcoxon`、`ttest`、`t-test`、`signific`、`pvalue`、`p_value`、`percentile`、`quantile`、`sem`、`resampl`。唯一相关命中是 `unitraj\analysis\failure_correlation.py:85` 的 `spearman_p = float(result.pvalue)`（跨场景"分歧度 vs 平均 minADE6"的 Spearman p 值）。另有逐场景 ρ 的标准差（`analyze_attention_vs_loo.py:205`、`:338`）。 [核实·代码]
- 项目页：工具返回主要结果没有置信区间、bootstrap 或显著性检验；仅一处跨数据集相关的 p 值（Pearson r = −0.97, p = 0.005）；验证图的须线是 min–max 范围。 [核实·文档]
- **训练种子**：`README.md:68` "All models were trained with seed 42."；`configs\config.yaml:12` `seed: 42`；数据卡同。 [核实·文档 / 核实·代码]
  项目页另有片段 "retraining each architecture with two additional seeds" 与 "15 Waymo checkpoints"。 [核实·文档]；对应的种子消融脚本与结果在仓库里 [未找到]。README 与项目页在这一点上说法不同，哪一个对应论文主结果需读正文。
- **跨模型比较**：`unitraj\analysis\cross_model_agreement.py`。对所有模型共有的场景与焦点（`:101-111`），每对模型在"两边都有效"的槽位上算 Spearman 与 Kendall（`:43-52`；有效数 < 3 或任一方方差为 0 记 NaN），Jaccard@5 取 Δ 最大的 5 个槽位（`:21-22`，未排除 skip 槽位），最后对场景做 `nanmean`（`:136-143`）。五个模型共用缓存，槽位一一对应。 [核实·代码]
  数据卡：平均两两 Spearman ρ（minADE6）为 AV2 0.026、Waymo 0.021。 [核实·文档]

### Q9 数值配置

- **batch**：DataLoader `batch_size=1`（`loo_analysis.py:97`；`cfg.eval_batch_size = 1` 于 `:62`），`shuffle=False`，`num_workers=4`。每个 batch 是一个（场景, 焦点）样本。 [核实·代码]
- **LOO 变体是否同批前向**：是。`build_loo_batches` 生成 1 个原始 + 32 个槽位变体（被跳过的槽位放原始 batch 占位，`loo_analyzer.py:140-149`），`_stack_and_to_device` 沿 batch 维拼成 33 条（`:462`），一次前向（`:316-318`）。五个模型都走这条拼批路径。 [核实·代码]
- 成组删除（3 次）与地图走廊屏蔽（≤10 次）是逐个 batch=1 前向（`:224`、`:361`、`:436-450`）。成组删除的 baseline 来自 33 条拼批的第 0 条，被屏蔽侧来自 batch=1 前向；两者批大小不同，是否带来数值差异未经运行验证。 [核实·代码 + 推断]
- **精度设置**：`torch.set_float32_matmul_precision('medium')` 只出现在 `unitraj\evaluation.py:18` 与 `unitraj\train.py:16`；`loo_analysis.py`、`extract_attention.py`、`loo_analyzer.py` 中没有这一调用，也没有 autocast / 半精度。 [核实·代码：Grep `set_float32_matmul_precision|deterministic|cudnn|autocast|precision\s*=|use_deterministic|half\(\)|bf16|16-mixed`]
- **确定性开关**：LOO 路径只调 `set_seed`（`loo_analysis.py:85`；`utils\utils.py:22-43`：torch / cuda / numpy / random 的种子与 `pl.seed_everything`）。`cudnn.deterministic = True` 只在 `datasets\common_utils.py:250-255` 的 `set_random_seed` 里，Grep 未见它被调用。 [核实·代码]
- `--seed` 的用途说明是 "Random seed for deterministic scene order"（`loo_analysis.py:38`）；缓存文件列表在读取时被 `np.random.shuffle`（`base_dataset.py:539-540`）。 [核实·代码]
- 推理态：`model.eval()`（`loo_analysis.py:108`；`loo_analyzer.py:292`）、`@torch.no_grad()`（`:288`）。 [核实·代码]

### Q10 代价

- 每模型每数据集的 LOO 时间（单张 RTX A6000 48 GB，一次验证集全量）：`README.md:73-77` [核实·文档]

  | 模型 | AV2 | Waymo |
  |---|---|---|
  | AutoBot | 3.3 h | 3.4 h |
  | Wayformer | 1.4 h | 2.8 h |
  | MTR | 4.3 h | 6.5 h |
  | DeMo | 2.5 h | 4.6 h |
  | ForecastMAE | 2.7 h | 5.0 h |

- 两张 A6000 并行跑完 10 个任务：约 10 h（AV2）+ 15 h（Waymo）（`README.md:94`；`scripts\run_loo_full_2datasets.sh:8`）。 [核实·文档]
- 批量化方式：每个样本一次 33 条拼批前向，另加 3 次成组前向与至多 10 次地图走廊前向（Q9）。即每个样本至多 14 次模型调用、至多 46 条前向样本。 [核实·代码；"46" 为按代码相加的算术]
- README 的时间是否包含成组删除与地图走廊，README 没有区分。 [未找到]
- 精确前向次数、每场景耗时：代码与页面里 [未找到]。

### Q11 注意力与 Shapley

**注意力**（`tools\experiments\extract_attention.py`、`analyze_attention_vs_loo.py`）： [核实·代码]
- 取法：给所有 `nn.MultiheadAttention` 打补丁，强制 `need_weights=True`、`average_attn_weights=True`（对头取平均，`extract_attention.py:59-62`），用 forward hook 存权重；Wayformer 的自定义注意力由补丁按 Q/K 重算并对头取平均（`:127-145`）。
- 层与汇总：
  - DeMo / ForecastMAE：场景编码器 `blocks.*.attn` 的全部层（`:194-197`），对层取平均（`:230`），取左上 32×32（`:232-233`）。
  - AutoBot：`social_attn_layers` 的 self-attn（`:198-199`），对时间步与层取平均（`:251`、`:258`）。
  - Wayformer：encoder 的 cross-attention（`:200-201`、`:285`），对 latent 取平均得到每个 token 的权重，取前 32 个 token，再广播成 32×32（`:295-300`）。
  - MTR：排除（`:202-203`；`README.md:115` "MTR has no dense agent-to-agent attention"）。
- 用法：取焦点所在行作为各 agent 的注意力重要度（`analyze_attention_vs_loo.py:117`），在有效且非焦点的槽位上与 LOO 的 Δ 算逐场景 Spearman，再报均值、中位数、标准差（`:194-205`）；有效槽位 < 3 的场景跳过（`:190`）。LOO 侧只用每个场景的第一个焦点（`:74`）。
- **疑似槽位错位**： [推断，未运行验证]
  - AutoBot 的 social attention 序列是"前置的 ego + 32 个槽位"共 33 个 token（`autobot.py:309`、`:363`）；提取代码写明 "Here we simply take the first n_agents"（`extract_attention.py:238-239`、`:260-261`）。按此，注意力第 c 列对应槽位 c−1，而分析脚本拿它与 LOO 的槽位 c 配对。
  - Wayformer 的 agent token 以时间为主序展平（`wayformer.py:130-131`，`[B, T, N+1, d] → view(B, -1, d)`），前 32 个 token 是第一个历史步的"ego + 前 31 个槽位"，同样与槽位差一位，且只覆盖一个时间步。
  - 若这一读法成立，项目页上这两个模型的"注意力 vs LOO"相关会受到影响；本条由静态阅读得出，需要运行或由作者确认。
- 项目页数字：四个模型内 Spearman ρ ∈ [0.003, 0.033]；按距离或按注意力排名与 LOO 的一致度约 0.20。 [核实·文档]；"按距离排名"的对照脚本在仓库里 [未找到]（Grep `rank_by_dist|distance_rank|dist_rank` 无命中）。

**Monte Carlo Shapley**：
- 代码：[未找到]（关键词与范围见 Q8）。
- 项目页：LOO top-1 与 Monte Carlo Shapley top-1 一致的场景占 49.4%（AV2）/ 48.9%（Waymo），随机水平约 4%，图注提到 "2,000-scene subsets"；排列数页面上没有。 [核实·文档]
- 排列数、Shapley 的参与者集合（是否限于 31 个槽位）、子集如何抽取：[未找到]。

### Q12 数据

- 划分：验证集。`loo_analysis.py:94` `build_dataset(cfg, val=True)`；`README.md:45`（AV2 与 WOMD v1.1 的 validation sets）。 [核实·代码 / 核实·文档]
- 场景数：Waymo 44,058（SDC 为焦点），AV2 22,979（`README.md:102-103`；数据卡同）。数据卡的 scene_summary 行数 114,895 = 5 × 22,979、220,290 = 5 × 44,058。 [核实·文档；乘法为本人核算]
- 有标注子集：项目页提到 41,095 个带 CausalAgents 标注的场景与 n = 7,135 的子集。 [核实·文档]
- 历史 / 未来：`past_len: 21`、`future_len: 60`、`starting_frame: [0]`（`configs\config.yaml:32-36`），两个数据集共用。 [核实·代码]
- AV2 地图预处理：100 m 裁剪、车道按 0.5 m 重采样（`configs\dataset\av2.yaml:9-12`）；Waymo 用 150 m（method 默认）。 [核实·代码]
- **nuPlan**：整个 `ba_repo\` 大小写不敏感搜索 `nuplan`，无命中。 [未找到]；数据卡、项目页、会议页也没有提到 nuPlan [核实·文档]。
- 仓库里另有 `configs\dataset\nuscenes.yaml` 与 `base_model.py` 的 nuScenes 评测分支（沿自 UniTraj），LOO 脚本与 README 的实验没有用到它。 [核实·代码]

### Q13 许可证与数据卡条款

- **代码**：`LICENSE:1-2` "licensed under GNU AGPLv3 or later version"；`:4-5` 商业许可联系 EPFL-TTO；`:7` 附加一句不得用于蓄意伤害他人；`docs\LICENSE.AGPL` 为 AGPLv3 全文。`README.md:134-135`：沿用 UniTraj 的 AGPLv3；MTR 部分遵循 Apache-2.0。GitHub API 的 "Other / NOASSERTION" 与 `LICENSE` 带附加语句、非标准文本相符 [推断]。 [核实·文档]
- **数据卡**：license 字段 `cc-by-nc-sa-4.0-and-waymo-non-commercial`；`av2/` 为 CC BY-NC-SA 4.0，`waymo/` 适用 Waymo Dataset License Agreement for Non-Commercial Use，下游使用与修改受该协议约束；仅限非商业用途；不含原始传感器、地图或轨迹数据；页面未见 gating。`tools\make_croissant.py:74-76`、`:82` 的元数据文字与此一致。 [核实·文档 / 核实·代码]
- **项目页**：网站内容为 CC BY-SA 4.0；页面没有单独写代码许可证。 [核实·文档]

---

## 3. 重叠与差异表

"它"指 commit `6432c59…` 的公开代码与三个公开页面；"没做"一律读作"在代码与页面里没有找到"，不代表论文正文没有。

| 行 | 它做了 / 没做 / 部分做了 | 证据 | 我们的设定 |
|---|---|---|---|
| 删除分量 | **做了**（单删，逐槽位，对真值误差计差） | `unitraj\analysis\loo_analyzer.py:140-149`、`:256-262`；`README.md:10-13` | 删除 o 的零扩展分量，作为 swap 的分解项与描述性对照 |
| 截断外补入（swap） | **没找到** | Q4：全库搜索 `swap|replac|insert|substitut|inject|dummy|add_agent` 等无相关命中；缓存里不含截断外 agent（`base_dataset.py:636`、`:653-658`） | swap (o,i)：删 o 后把截断外的 i 放入最后一个占用槽；动作集 K×max(N_w−K,0) |
| 逐窗 H_w（max） | **没找到** | Q6：无逐场景 max/min Δ 或最佳单删收益；LOO top-1 取的是 Δ 最大（误差上升最多）方向（`analyze_attention_vs_loo.py:139-140`） | H_w = max(0, max_a D_w(a))，对全部合法 swap 穷举 |
| F / F excess | **没找到** | 无补入动作，故无补入增量；最近的是成组删除里的 random-5 对照（`loo_analyzer.py:201-203`），对象是删除不是补入 | F = swap 收益 − 删除分量；F excess 相对同一 o 的随机补入 |
| 只读历史的策略兑现 | **没找到** | Grep `policy|selector|select_agent|abstain` 等于 `tools\`、`unitraj\analysis\`、`scripts\` 无命中；它评测的是注意力、距离排名与 LOO 排名的一致性（`analyze_attention_vs_loo.py:170-209`；项目页"约 0.20"），不是可部署的选择策略 | G_direct / SR-error 等选择器，报告策略收益 U 与动作率 |
| 区间推断 | **没找到**（只有逐场景 ρ 的 std 与一处 Spearman p 值） | Q8：`failure_correlation.py:85`；`analyze_attention_vs_loo.py:205`；项目页工具转述无 CI | vehicle-day 等权，日级 bootstrap 区间 |
| 数据集 | AV2 验证 22,979 场景、WOMD v1.1 验证 44,058 场景；无 nuPlan | `README.md:45`、`:102-103`；Q12 | nuPlan 重新训练；development 40 vehicle-day / 146 recording，confirmation 243 recording |
| 指标 | minADE6（排序用）、minFDE6、Brier-minFDE6；6 s 全时域；LOO 无 Top-1；WOMD 焦点为 SDC，AV2 焦点为数据集焦点 agent | `loo_analyzer.py:8`、`:46-54`；`configs\config.yaml:36`；`loo_analysis.py:66-68`；`base_dataset.py:322-345` | 主损失 ego Top-1 ADE（前 3 s）；次要 Top-1 FDE、minADE@6 |
| 删除语义 | **部分重合**：原位置零 + 清 mask，槽位不动，不压缩；K=32 槽（含焦点，31 个周围）对五个模型统一 | `loo_analyzer.py:146-147`；`configs\method\autobot.yaml:26`、`wayformer.yaml:34`；`base_dataset.py:659` | 去掉 o、其余保持顺序压缩、尾部补空（原生 K−1 输入）；AutoBot K=14、Wayformer K=31 个非目标槽 |

---

## 4. 可以写 / 不能写 / 待核

### 4.1 可以写的句子（都限定在"其公开代码"或"其项目页 / 数据卡"）

1. "其公开代码（commit 6432c59）对 UniTraj 32 槽输入中的周围 agent 逐个屏蔽：把该槽位的轨迹特征置零并清除有效性 mask，其余槽位不移动。"——依据 Q1（`loo_analyzer.py:144-148`）。
2. "在其公开代码（commit 6432c59）中，屏蔽作用于按距离截断之后的缓存张量；截断在预处理阶段完成，LOO 脚本不重新预处理，因此截断之外的 agent 不会补入。"——依据 Q2（`base_dataset.py:632-636`；`loo_analysis.py:54`；`loo_analyzer.py:314`）。
3. "其公开代码（commit 6432c59）只对进入 32 槽输入的 agent（每个焦点至多 31 个）计算单删分数。"——依据 Q3（`loo_analyzer.py:140`；`base_dataset.py:659`；数据卡 slot 说明）。
4. "其公开代码（commit 6432c59）的单删分数以 minADE6、minFDE6、Brier-minFDE6 三种指标在 6 s 预测时域上计算，排序用 minADE6；LOO 分析路径中未见按最高概率模态取轨迹的 Top-1 指标。"——依据 Q5（`loo_analyzer.py:8`、`:46-54`；`configs\config.yaml:36`）。
5. "按其公开代码与 README，WOMD 上的焦点是自车（SDC），Argoverse 2 上的焦点是数据集指定的焦点 agent。"——依据 Q5（`loo_analysis.py:66-68`；`README.md:102-103`）。
6. "在其公开代码（commit 6432c59）与项目页中，我们没有找到替换或补入截断外 agent 的操作，也没有找到逐场景最大单删收益一类的统计量。"——依据 Q4、Q6（须保留"没有找到"的措辞）。
7. "其公开代码（commit 6432c59）的成组删除只有三组：单删分数最高的 5 个、随机 5 个、分数不大于 0 中最低的至多 5 个，各做一次联合屏蔽前向。"——依据 Q7（`loo_analyzer.py:196-210`、`:223-224`）。
8. "其项目页报告 LOO top-1 与 Monte Carlo Shapley top-1 在约 49% 的场景一致；对应实现不在公开代码（commit 6432c59）中。"——依据 Q11（项目页；Q8 的搜索）。
9. "其 README 报告单张 RTX A6000 上每个模型每个数据集的 LOO 全量运行约 1.4–6.5 小时。"——依据 Q10（`README.md:73-77`）。
10. "其公开代码（commit 6432c59）与数据卡不涉及 nuPlan。"——依据 Q12。
11. "其代码以 AGPLv3（或更高版本）发布；逐场景分数以非商业条款发布（AV2 部分 CC BY-NC-SA 4.0，Waymo 部分适用 Waymo 非商业数据协议）。"——依据 Q13。

### 4.2 不能写的句子

- "该论文没有做 swap / 没有报告置信区间 / 没有 Top-1 指标 / 没有逐场景最优删除。"——把"代码与页面里没找到"说成了"论文没做"；正文未读。
- "他们的方法等价于（或不等价于）我们的删除分量。"——原位屏蔽与压缩补空在各模型上的数值关系未经验证（Q1）。
- 任何引用论文章节、表号、图号、正文数字的句子（例如数据卡提到的 "paper §5" 的内容）。
- "他们只训练了一个种子。"——README 写 seed 42，项目页另提到两个额外种子与 15 个 Waymo checkpoint（Q8）。
- "他们的注意力对照有槽位错位的 bug。"——Q11 的读法是静态推断，未运行。
- "他们的 LOO 是确定性的 / 逐位可重现的。"——LOO 路径未见 cudnn 确定性开关，也未实际运行（Q9）。
- "截断在他们的数据上影响了 X% 的场景。"——代码与页面都没有 N_w 的分布（Q3）。
- "哑 agent 注入相当于一种补入 / swap。"——其定义在公开材料里找不到（Q4）。
- "我们与其结果在数值上可比。"——数据集、K、指标、时域、删除语义都不同（第 3 节）。

### 4.3 待核事项

1. 论文正文与附录：swap / 替换、置信区间、种子消融、Shapley 的排列数与参与者集合、哑 agent 注入的定义、"约 0.20"的指标名、top-5 > random-5 > bottom-5 比例的算法。
2. Q11 的槽位错位读法（AutoBot 的 33 个 token、Wayformer 的时间主序展平）：需运行或向作者确认。
3. 原位屏蔽与压缩补空在 AutoBot / Wayformer 上的数值差：需在我们自己的模型上做一次对照前向。
4. DeMo / ForecastMAE 中距焦点超过 150 m 的槽位的 Δ 是否恒为 0，以及它对跨模型 Spearman 的影响（Q2）。
5. LOO 的 minADE6 不使用未来有效性 mask（Q5）对 AV2 焦点的影响面：需看数据。
6. AV2 验证集 22,979 个场景与官方验证集规模的差额来自哪里（README 未说明；可能与 `object_type: [VEHICLE]` 过滤或转换失败有关） [推断]。
7. 三个页面的引语是抓取工具转述的短片段，写进论文前应目视原页面核对。
8. README 的 LOO 耗时是否包含成组删除与地图走廊前向（Q10）。

---

## 5. 待裁定

1. **相关工作里如何表述差异**：是否采用 4.1 的第 2、6 句（"截断之后屏蔽、没有找到补入"）作为与本工作的主要区分点；这两句都带"其公开代码（commit …）"限定，是否还要等读到正文再定稿。
2. **是否设法取得论文正文**：任务书禁止访问 OpenReview。是否改由用户本人取正文，或等 camera-ready 公开后再补核 4.3 第 1 项。
3. **是否增加一个"原位屏蔽"删除变体**：我们的删除语义是压缩补空，它是原位留空。是否在 AutoBot / Wayformer 上加跑原位屏蔽的单删作为外部对照（只增加 K 次前向/窗），以便与其发布的分数在语义上对齐。
4. **是否使用其发布的逐场景分数**：数据为非商业条款（AV2 部分带 ShareAlike，Waymo 部分受 Waymo 协议约束）。是否用于外部对照，例如按 minADE6 口径自行计算逐场景最小 Δ；若用，许可证与引用方式需用户确认。
5. **是否参考或改写其代码**：代码为 AGPLv3（附加一句使用限制）。若我们的代码库借用其 `LOOAnalyzer` 的写法，是否接受 AGPL 的传染性；本次核对只阅读、没有复制代码进我们的仓库。
6. **是否就 Q11 的疑似错位联系作者**：若联系，由谁、以什么措辞；在得到确认前，我们的文字不引用其 AutoBot / Wayformer 的注意力相关数字，是否同意。
7. **K 的口径**：它对五个模型统一用 32 槽（31 个周围 agent），我们是 AutoBot K=14、Wayformer K=31。论文里对比时是否需要单列一句说明两边 K 不同。
8. **Top-1 口径**：其 LOO 没有 Top-1 的 Δ，且 pkl 不存预测轨迹。我们是否把"Top-1 ADE（前 3 s）vs minADE6（6 s）"列为与其不可直接比较的理由之一，并在次要指标 minADE@6 上给出一段可对照的描述。

---

## 附：升级词检查

用 Grep 在本文件中查了"一直、即可、意味着、就是、完整、复现、首次、证明"八个词：唯一的命中是本句对八个词的列举，其余各节没有使用其中任何一个，因此没有需要改写的句子。涉及判断的句子均已标注 [核实·代码]、[核实·文档]、[未找到] 或 [推断]，"没有找到"的表述没有改写成"没有做"。

---

## 附：主代理复核记录

本文件第 1–5 节由子代理静态阅读后写成。主代理（克隆仓库的一方）在子代理返回后，用命令行直接打印仓库文件，复核了下面几处；其余行号只有子代理一层核实。

| 复核项 | 主代理看到的内容 | 结果 |
|---|---|---|
| Q1 屏蔽写法 | `unitraj\analysis\loo_analyzer.py` 第 144–148 行：`new_trajs[:, i, :, :] = 0.0`、`new_mask[:, i, :] = False`，只覆盖 `obj_trajs` 与 `obj_trajs_mask` 两个键；成组屏蔽在第 153–162 行用同样两行 | 与正文一致 |
| Q2 截断位置 | `unitraj\datasets\base_dataset.py` 第 632–636 行：按最后一个历史步的 xy 距离 `argsort` 后取前 `max_num_agents` 个 | 与正文一致 |
| Q2 LOO 读缓存 | `tools\experiments\loo_analysis.py` 第 54 行：Hydra override `'use_cache=True'` | 与正文一致 |
| Q4 | 在 `tools\`、`unitraj\analysis\`、`scripts\` 的 `.py` 与 `.sh` 里搜 `swap|substitut|inject|dummy|insert_agent|add_agent`（不区分大小写） | 无命中 |
| Q12 | 全仓库 `.py`、`.yaml`、`.md`、`.sh` 里搜 `nuplan`（不区分大小写） | 无命中 |
| Q9 精度设置 | `set_float32_matmul_precision('medium')` 只在 `unitraj\evaluation.py:18` 与 `unitraj\train.py:16`；`cudnn.deterministic = True` 在 `unitraj\datasets\common_utils.py:254` | 与正文一致 |
| Q8 | 在 `tools\` 与 `unitraj\analysis\` 里搜 `bootstrap|confidence|ci_|wilcoxon|ttest|permutation` | 无命中 |
| 仓库未被改动 | `git status --short` 输出 0 行 | 工作树干净 |

没有复核的部分：三个公开页面的引语（子代理经抓取工具转述）、Q11 的注意力提取与"疑似槽位错位"、Q7 的成组定义行号、DeMo / ForecastMAE 的回退分支、许可证全文。Q2 调用链里"`__getitem__` 中没有排序或截断"与"三个目录里没有屏蔽后再预处理的调用"两句，主代理没有逐文件重读。

与上一轮文献检索（`..\lit_jerry_v2_cc\`）的关系：那一轮主代理直接取回项目页原文，字面匹配到 ρ ∈ [0.003, 0.033]、49.4% / 48.9%、"约 0.20" 与 Δ_i 的 minADE6 定义（见该目录 `VERIFY_LOG.md` 的 S6-01 一行），与本文件 Q11、Q6 引用的项目页数字一致。数据卡上的"平均两两 Spearman ρ 0.026 / 0.021"那一轮主代理没有匹配到，本轮也没有另行核对。
