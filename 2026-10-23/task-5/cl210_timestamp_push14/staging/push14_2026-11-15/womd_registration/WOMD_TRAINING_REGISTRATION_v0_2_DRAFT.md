# WOMD 训练与评估登记稿 v0.2（草稿，未冻结）

审查方起草，2026-11-15；v0.2 于 12:3x 并入 11:19、12:20 的裁定与 CL204、CL206 的实测（改动见文末第 7 节）。冻结前不得开始数据处理以外的任何一步；冻结后打时间戳再开训。本稿只写"在 WOMD 上训练的 AutoBot"这一条复现线。

## 0. 定位

- 本研究的确认性结论只由 nuPlan 上的 AutoBot（K = 14，三颗种子）承担。WOMD 线是**跨数据集复现**：在 WOMD 上从头训练同一 AutoBot、用同一套定义重做 oracle 层的量与 CausalAgents 标注对照。不做策略阶段，不设 sealed 的确认集，不与官方榜单比较（2026-11-14 裁定）。
- 投入依据：探路规则 v1.0 的决定一落在"其余情况"，按用户 2026-11-14 23:43 在第二阶段结果之前写定的比例（10%）投入。种子数依据研究设计，不依据探路结果（2026-11-15 10:44）。
- 论文用法：作为单独一节的复现结果；结论只写"在 WOMD 上训练的 AutoBot 上，……"，不外推到其他模型或全量 WOMD。

## 1. 绑定的依据（冻结时逐项核 SHA）

| 项 | 文件 | SHA-256 |
|---|---|---|
| 探路规则 | `cl194_external_view_womd_probe\WOMD_PROBE_RULES_v1_0.md` | dd82985c4d6b8d0b0dd2333028eec9b09fd196e51b2c6f3ace4c0988ce005fb8 |
| 探路第二阶段报告 | `cl197_womd_probe_stage1\REPORT_CL197.md` | dc6f0316094190e9903fd52666224f7863f055db6d26bac43ef5de96c1896836 |
| 第二阶段派发及补充 01–04 | `cl197_womd_probe_stage1\` | 主派发 2204aa60…aab7f；补充 01 f8e7aa9b…c669d；02 b2e69970…fa4b；03 2911b6b0…1380；04 c313a5cf…af390 |
| 训练比例裁定 | `cl197_womd_probe_stage1\RULINGS_2026-11-14_2343_training_fraction.md` | 2b847d0bdbe34fd3f7aec888d929f209938afb107f87e5b68c3dc7c264e90a4f |
| 训练范围裁定 | `cl202_womd_train_shards\RULINGS_2026-11-15_1041_womd_training_scope.md` | 1c0837c0ac31f5cf7f783192cb1ee0dc0cb606eca0a8b5cf77f51ec5f95e08ae |
| 种子数裁定 | `cl202_womd_train_shards\RULINGS_2026-11-15_1044_womd_seeds.md` | 7477ffd81ea12ad16e9434fa30f520f7a9aaccc6607cdcd9832fcc9fd020218c |
| 窗口规则与磁盘裁定 | `cl202_womd_train_shards\RULINGS_2026-11-15_1111_window_rule_and_disk.md` | 22eaf3f11f7143794c6aed67665a7afa41fb716a35ade6db5401794bc9824789 |
| Q1、Q2 裁定 | `cl205_womd_training_registration\RULINGS_2026-11-15_1119_Q1_Q2.md` | 0b04b5240163c11fc104669048a4e14aae0614f4bd061c67d6a494bf5d98fa50 |
| 删除副本与跳过规则裁定 | `cl205_womd_training_registration\RULINGS_2026-11-15_1220_delete_copy_and_skip_rule.md` | e7ff36fedb14d5db0764d892a67cd3afcd350008105e4fb5157887a94a7fea90 |
| 单分片实测 | `cl206_womd_train_pilot\REPORT_CL206.md` | c62145d2e33775acae87cfa26a855638f627cea23fc8a4ea0862b170368d56a7 |
| 训练分片清单 | `cl202_womd_train_shards\TRAIN_SHARDS_v1.txt` | 1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4 |
| 训练原始分片哈希清单（241） | `/mnt/evo/thsxw/womd_train/raw/training/SHA256SUMS_RAW_TRAIN.txt` | a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c（用户截图转录，执行方重算） |
| nuPlan 正式训练配置（种子 3） | 241 `…/task_CL129_formal_s20261008/configs/formal-s20261008-v1.json` | 27b0ff96ce106289c77d9bd3433bc6f5c7142ae6538a5293e74cecc1c73d8791 |
| nuPlan 正式训练入口 | rev11（CL117；种子 2、3 在 241 上所用的部署副本） | 执行方从 CL128/CL129 的部署清单绑定 |

## 2. 数据

### 2.1 训练

- 分片：`TRAIN_SHARDS_v1.txt` 的 100 个分片（规则：SHA256("womd-train-v1|" + 五位序号) 最小的 100 个）。执行方先在 241 重算原始哈希清单，并核对 100 个文件名与清单一一对应。
- 转换：与探路第一阶段（CL196）相同的转换工具、版本与环境（241 `env_stage0_py39_plan2`）；唯一差别是按 ScenarioNet 标准流程调用 `SD.update_summaries` 生成 `object_summary`（冻结的 `trajectory_filter` 读它；CL206 `convert_training_pilot.py:72`）。训练分片的未来帧属训练数据，可以读。
- 样本：**与 nuPlan 正式训练完全相同的做法**：每个场景一个窗口，`starting_frame = 0`，历史 21 帧、未来 60 帧，`trajectory_sample_interval = 1`；窗口内所有通过冻结 `trajectory_filter` 的对象各作一个预测目标（`only_train_on_ego = False`，与 nuPlan 训练相同）；`max_num_agents = 15`；地图与其余预处理配置一律取自绑定的 nuPlan 正式配置。WOMD 场景为 91 帧，窗口只用第 0–80 帧。与 nuPlan 的对应关系：nuPlan 训练锚点按 2 秒间隔取、窗口长 8.1 秒；WOMD 每个场景 9.1 秒，按同样的间隔一个场景只容得下一个窗口。
- 原生预处理对某个场景抛异常：按 UniTraj 上游批量入口的原生行为跳过（`base_dataset.py` 第 124–135 行）。**只接受两类已知异常**——`get_kalman_difficulty`（common_utils.py:349）的 `TypeError: 'NoneType' object is not iterable`，与 `find_true_segments`（common_utils.py:197）的 `IndexError: index 0 is out of bounds for axis 0 with size 0`；跳过并按类别计数，不设比例线。其他任何类型、消息或位置的异常即停（12:20 裁定）。单分片实测：4/472 跳过（TypeError 3、IndexError 1）。
- 写出格式：与 nuPlan 训练所读的原生缓存格式相同（每个根目录 `0.h5` + `file_list.pkl`）；每个训练分片一个根目录，根目录顺序按分片序号升序。样本身份清单（根目录、记录键、顺序）写出并取 SHA。是否按训练顺序重排：241 为 NVMe，不重排；训练入口读取方式照 rev11。
- 单分片实测（CL206，分片 00008）：472 个场景、跳过 4、1,801 个样本（每场景 3.8 个，nuPlan 为 10.2 个）、每样本 684,433 B。外推 100 个分片：约 47,200 个场景、约 180,100 个样本（约为 nuPlan 训练 705,832 个的 25.5%）、缓存约 123.3 GB、转换后场景约 33.2 GB、处理约 2.2 小时（串行）。**论文须写明 WOMD 模型的训练样本约为 nuPlan 模型的四分之一**；训练比例 10% 不改（在探路第二阶段结果之前写定）。
- 全量处理（CL208）：写到 `/mnt/evo/thsxw/womd_train/cache_v1/` 与 `converted_v1/`；分片 00008 的产物须与 pilot 逐字节一致。须在 241 上的 nuPlan 副本删除（CL207）之后开始。

### 2.2 评估

- 评估分片：WOMD v1.1 验证集 150 个分片中，排除 20 个探路分片（`PROBE_SHARDS_v1.txt` 3654dad4…839d）后，按 SHA256("womd-eval-v1|" + 五位序号) 取最小的 20 个：**0, 3, 5, 16, 19, 26, 40, 49, 53, 57, 71, 74, 78, 81, 98, 124, 128, 133, 135, 143**。与探路分片无交集（已核）。
- 窗口：与探路第一阶段相同的规则（每场景一个以自车为中心的窗口，锚点第 20 帧；候选、排序、截断照 CL196 的 `windows.jsonl` 生成逻辑）。
- 原生预处理失败的窗口：照补充 03 排除并计数（只接受同一种空掩码异常，其他异常即停；上限 1%）。
- 标注：CausalAgents 标注文件同探路（`causal_labels.tfrecord`，6,072,957 B）；关联与口径照 CL197。
- 评估分片已下载：241 `/mnt/evo/thsxw/womd_eval/raw/validation/`，哈希清单 SHA-256 995706ef6eac575565f8d33a76c5b8efca4c21e9eed4a895b3095a99ed6e341e（用户截图转录，执行方重算）。任何评估窗口的未来真值在三颗种子全部训练结束前不读。评估集转换照 CL196 的做法（不调用 `update_summaries`）。

## 3. 训练

- 配置：**除数据路径与本节明确列出的差异外，全部取自绑定的 nuPlan 正式训练配置**（100 个 epoch；单卡；批大小 128；累积 1；学习率 0.00075 不缩放；优化器与学习率计划照配置；`precision 32-true`；训练用 `float32_matmul_precision = medium`；严格确定性；不建验证集、不做验证；每个 epoch 保存；取最后一个 epoch；lineage 与 checkpoint 规则照 rev11）。执行方把绑定配置与 WOMD 配置逐键比较，列出全部差异；本节未列的差异出现即停止。
- 允许的差异（仅限）：训练数据根目录列表、各根目录的 `max_data_num`（≥ 该根目录样本数）、`starting_frame` 列表长度（每个根目录一个 0）、运行身份与输出目录、种子。
- 种子：20261006、20261007、20261008，按此顺序；三颗全部跑完，不设日期截止（10:44 裁定）。
- GPU：按 2026-11-14 00:35 的共用规则——空闲卡优先；否则剩余显存 ≥ 8 GiB 的卡（参考：CL121 实测训练峰值 8,489.5 MiB，不含 CUDA 上下文）；不为装下而改批大小；OOM 即停。两张卡都满足时可两颗种子并行。
- 运行方式：照 CL197 补充 01，在 241 上脱离会话运行；每个 epoch 结束写 lineage；查看进度只读、间隔不短于 1 小时。
- 不训练其他配置、不调参数、不按任何结果挑种子或 checkpoint；某颗种子失败（非 OOM 的异常），停止并报告，重跑须另行裁定。

## 4. 评估与分析（每颗种子；全部照 CL197 的定义与补充 02–04）

1. 不读标签的核对：S0 与原生输出逐位一致；重复前向（容差 1e-5 m、1e-6、Top-1 一致）；写回往返；槽位与 Track.id 对应。
2. 最低可用性门：模型对常速度外推的配对比较（与 nuPlan 相同判据）。不通过的种子：其误差类量只存档、不解读。
3. oracle 层的量：E；H（仅替换，含不动作，补充 02）；Hdel；W；随机替换；边界替换；H/E；中位数与最高 5% 份额；Hcomb 并列（不进任何判读）。
4. 窗内可加性：全表 R²、留出 20% 单元格的预测 R²、交互残差、只含换出 / 换入项的误差（CL197 第 3 节 C）。
5. 候选数对齐：D、U1、U32、Uall 及相邻差（CL197 第 3 节 D）。
6. 顺序对照（CL197 第 3 节 A）。
7. 跨种子分析：三个种子对 (1,2)、(1,3)、(2,3)，用 nuPlan 上冻结的跨种子包装（CL189：`wrap_cl168.py` 2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301、`wrap_cl176.py` 73866feb3d791da302740d5d19af0adf165c57a78e8d34d688c072a647ce1dbf），只替换数据取值，不改计算。
8. CausalAgents 标注对照：照 CL197 第 3 节 E 的全部统计与信号等级（每侧、每颗种子）。**主量有两个，并列（11:19 裁定 Q1 = b）**：带符号的配对概率，与绝对效应的配对概率（均以距离名次匹配后的版本判信号等级）。后者是在看过探路第二阶段结果（零样本模型上两侧均偏离 0.5）之后提出的；评估分片与探路分片无交集。
- 统计单位：场景，场景等权；区间：按场景重抽 2,000 次的百分位区间，`PCG64(20261115)`，三颗种子共用同一批重抽索引。
- 与 nuPlan 的比较只并列报告，不设判读线；不做 WOMD 与 nuPlan 之间的显著性检验。

## 5. 存储

- 241 上的 nuPlan AutoBot 训练 H5 副本（481,355,460,738 B）按 12:20 裁定删除（CL207）；主副本在 139（CL204 核查 40/40 OK）。删除后约剩 640 GB，WOMD 全量约 156 GB。
- 原始分片与转换后的场景在训练数据写出并验证后是否保留，冻结时定。

## 6. 待裁定

- Q1、Q2：已裁定（11:19），见上。
- **Q3 原始数据与转换后场景的保留**：训练缓存写出并验证后，原始训练分片（41 GB）与转换后场景（约 33 GB）是否留在 241。
- **Q4 冻结前的跨家族审阅**：建议发给 Codex 审一次（只给登记稿与必要背景，不给倾向）。

## 7. v0.1 → v0.2 的改动

- 绑定表加入 11:19、12:20 裁定与 CL206 报告。
- 2.1：转换加 `update_summaries`；写明与 nuPlan 2 秒锚点间隔的对应；跳过规则由"超过 1% 即停"改为"只接受两类已知异常、不设比例线"；加入单分片实测与外推（样本约为 nuPlan 的 25.5%）；加入全量处理的位置与确定性核对。
- 2.2：评估分片哈希清单；评估集转换不调用 `update_summaries`。
- 4.8：Q1 = (b) 写入，并注明提出的时间顺序。
- 5：存储改为删除 241 上的 nuPlan 副本。
