# CL268 规格 v1.1：WOMD 训练集自车记录的 S0 前向、位移与误差（241；结果封存到补充说明 04 冻结）

写于 2026-11-18 12:1x（UTC+08:00），审查方。依据：WOMD 补充说明 04 骨架 v0.3（`5305fcec716cddabd71233431f662a64f49ff5e2eceec75557888a812b76baf7`，第 31 次推送 `449a4a89…`）第 12b、13 项；用户 2026-11-18 12:02 裁定（`RULINGS_2026-11-18_1202_baseline_and_sealing.md`，`f5a694b7…`）与 12:05 指示。上游：CL254（规格 `a3828752…`，报告 `b0e80f72…`）、CL211（报告见 `cl211_womd_train_repilot\`）、CL213、CL250。本规格在任何 WOMD 训练集前向做出之前写定。

v1.1 修订于 2026-11-18 12:3x，依据 Codex 复审（`cl271_codex_review_cl268\REVIEW_CODEX_CL268_v1_0.md`，`9d851e7a450cdc8623300a1e5bef3ed618b085be20b300d8b128909991775389`，21 条）；改动逐条见 `AMENDMENT_01_CL268.md`。修订时任务尚未派发，没有代码，没有任何前向。v1.0（`ad93ac85…`）已随第 32 次推送留档（提交 `9864e6eb3d42a7e96e3a01e9da63799162349b62`，12:11:41）。

## 0. 目的与封存

补充说明 04 的修正臂 C-train 要用一张只在 WOMD 训练集上拟合的偏差表，第 12b 项要一张训练集的偏差剖面。两者都只需要：训练集里以自车为中心的记录、三颗 WOMD 种子各一次 S0 前向、训练集自己的未来帧（属训练数据，冻结版第 2.1 节允许读）。

本任务把这些逐记录的量算出来存在 241 上，**不产出任何可读的误差或位移数字**：

- 封存的量：逐记录的 e、e_mix、u、ADE，以及由它们算出的任何统计（均值、中位数、分位数、表、图）。它们只写进第 4 节的封存目录，不进报告、日志、标准输出、对话，也不拷回本机。
- 可以回报的量：记录数与各排除条件的计数、v0 的分布与 a0 三档的计数（只来自历史帧）、第 3 节的两个是 / 否判定、文件 SHA、用时与显卡。
- 理由：补充说明 04 里有事先写定的预测涉及训练集的偏差；审查方与执行方都要在它冻结之后才看这些数字。
- 偏差表本身不在本任务里定义。它的分层与适用规则以补充说明 04 冻结版为准，届时由另一份派发从封存的逐记录数组算出。

不读、不列任何 WOMD 评估分片的文件；不涉及 nuPlan 的 dev、confirmation、封存集。

## 1. 数据、总体与被绑定的代码

**地点。** 241。训练缓存 `/mnt/evo/thsxw/womd_train/cache_v2/`（100 个根目录，每个 `0.h5` + `file_list.pkl`；CL211 报告：48,379 个场景、486,484 个样本，目标类型全部为 VEHICLE），转换后的场景 `/mnt/evo/thsxw/womd_train/converted_v2/`。这两个路径取自 `cl213_womd_training\config_actual_20261006.json`（`5650fa23…`）的 `train_roots`，写规格时没有在 241 上重新查询；执行方第一步做只读核实（第 5 节步骤 1），不符就停。

**训练根目录。** 三颗种子各自运行目录里实际使用的配置的 `fields.train_roots.value`（本机副本：`config_actual_20261006.json` `5650fa23968fdf334a376f26ccf08363070a80d288702a6ef634734302df44e8`、`config_actual_20261007.json` `06a67828b643647eb87760ad9cf0392aadf77bbb75c8cbcba353ae506af0b78d`；20261008 的取 241 上它的运行目录）。三份清单的 `root_id`、`artifact_sha256`、`h_count`、`h5_dir` 必须逐项相同，共 100 项，`h_count` 之和 486,484；不同就停。不对 H5 整体重算哈希。每个根的 H5 是 `h5_dir/0.h5`。根的顺序：`root_id` 按字典序升序，从 0 起编 `root_index`。

**训练自车记录（总体 TR_W）。** 一条 H5 记录属于 TR_W，当且仅当它的 `center_objects_id` 等于同一 `scenario_id` 的场景的 `sdc_id`。
- `sdc_id` 的来源：CL211 转换时每个分片写下的 `raw_identity.jsonl`（`convert_training_pilot.py` 第 44–82 行；每行有 `scenario_id`、`sdc_id`、`converted_file`），在 `converted_v2` 下与该分片的场景文件同目录。只读这个清单的 `scenario_id` 与 `sdc_id` 两个字段。**不打开任何场景 pickle**（它含全部对象的全部帧）。清单找不到、或某个根的清单里没有 H5 记录的 `scenario_id`，就停。
- 比较方式：H5 的 `scenario_id` 与 `center_objects_id` 都先按 `cl254_train.py` 第 76–81 行的 `dec` 取单元素并按 UTF-8 解码，再与清单里的文本比较。
- 分母：以各根 `raw_identity.jsonl` 里转换成功的场景为全集。每个场景的自车记录数取 0 或 1；出现 2 及以上就停。为 0 的场景（自车没通过 `trajectory_filter`，或该场景没有任何 H5 记录）按根计数，不停。
- 行序：根按 `root_index`；根内按 `cl254_train.py` 第 195–198 行的做法，以 H5 链接地址稳定升序。清点、抽查与落盘共用这一个顺序。
- 入选条件与读取顺序（照 `cl254_train.py` 第 309–325 行）：先用标量 `track_index_to_predict` 取中心对象的 (21, 39) 历史行与 (21,) 有效位，算历史量；再读 `center_gt_trajs_mask` 的前 30 个；「未来 30 帧全部有效」与「第 19、20 历史帧有效」两个条件分别计数，另记两者都不满足的条数；两者都满足之后才判常速度外推是否可算（`cv` 为 None 的另计）；全部通过才读 `center_gt_trajs` 前 30 帧的 x、y 与地图字段。

**量的定义。** 与 CL254 规格 v1.1 第 1 节"量的定义"逐条相同，用同一段代码：坐标系、v0、P3 速度层（0.5、5 m/s）、常速度外推、a0 与三档、真值 y（`center_gt_trajs` 前 30 帧的 x、y，有效位 `center_gt_trajs_mask`）、Top-1 与混合均值、e = ŷ_0 − y、e_mix = ŷ_mix − y、u = y − ŷ_CV、Top-1 ADE（mm）。

**模型。** 三颗 WOMD 种子第 100 个 epoch 的 checkpoint。路径与 SHA 取自各自运行目录的 lineage，核对方法照 CL250 的 B0（`terminal` 状态为 `completed_finished`、`checkpoint_complete` 恰 100 条、控制台里 out of memory / Traceback / nan / killed 计数为 0、checkpoint 实测 SHA 与 lineage 一致）。已核的两颗（`RUNTIME_BINDINGS_PHASE_B.json`，`7eadd5cd…`）：
- 20261006：`…/womd-s20261006-v2/checkpoints/epoch=100-bff8acaf18c8744c3.ckpt`，`6857f4393a3c3301e41baed28f105e649e34d89e7ce7b8bc362d8809613fe567`；
- 20261007：`…/womd-s20261007-v2/checkpoints/epoch=100-b5e9a8c4932ad491c.ckpt`，`980bb3dc41051df222b9a5234807eb039e18cac84e6d9aecc5d87e169f7cb67d`。
加载：`cl131.model_adapter.load_checkpoint_model(unitraj_root, bound, 路径, SHA, 设备, 'highest')`。`bound` 是一张「相对路径 → SHA」的平表，由该种子**训练配置**的 `fields.bound_source_sha256.value` 与 `fields.bound_import_sha256.value` 两张表合并而成（其中已含 `unitraj/configs/config.yaml` `d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b` 与 `unitraj/configs/method/autobot.yaml` `df0d98e9…`，`model_adapter.install_unitraj` 要这两个键）；调用前先按 `bound_source_sha256` 逐项核对 `unitraj_root` 下的源文件。`unitraj_root` 取训练配置的 `fields.unitraj_root.value`。工具目录 `/home/thsxw/cl131/formal_s20261008/code`，`tools_sha256` 须等于 `914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26`（`forward_cl250_r3.py` 第 213 行的常量）。加载后 `adapter.identity['epoch_completed']` 须为 100。不从评估目录（`/mnt/evo/thsxw/womd_eval/`）取任何绑定。常规批大小 128。

**被绑定的代码**（开工前核对 SHA-256；函数原样调用，不改写）：`T5\cl254_training_split_bias\code\` 下
- `cl254_train.py` `3a64d931162a7516dc5fbe8b340863501ee5ac13b2cc2335d3785e27376b6cf3`：只用 `dec`、`forward_batch`、`INPUT_FIELDS`、`TRUTH_FIELDS`；读取顺序照上文。它的 `FakeAdapter`、`synth` 与 `worker` 的异常处理不复用（原因见第 4、7 节）；
- `cl254_core.py` `e1457b229ba90e058362e79421c04207270e4c36fcec9d8fe7c874f270171ec0`：`history_quantities`、`model_quantities`、`HIST_NEED`；
- `cl240_core.py` `00ddbf73…f7af40`、`cl243_core.py` `5ed1a8ce…6616e8`、`cl244_core.py` `97c93bf4…cdb04c`、`cl247_core.py` `4234d407…65a4db`（完整值见 `SHA256SUMS_BOUND.txt`）。

新写的驱动只有三处与 `cl254_train.py` 不同：自车的判定（上文）、没有录制与日的层级（只有逐记录）、不计算也不输出任何统计表（第 0 节）。

## 2. 何时做

- 第一阶段（现在可做，只用 CPU）：步骤 1–4（只读核实、清点、工程干跑）。
- 第二阶段（前向）：三颗种子都通过上面的 checkpoint 核对之后才做，一次读取、每条记录对三颗种子各前向一次。第三颗没训完就在第一阶段结束后停下回报，不等待、不轮询；由用户之后再触发。
- 不为先做两颗而拆成两次前向。

## 3. 两个是 / 否判定（可以回报，只回报是或否）

1. **重复前向一致**（每颗种子）：按行序取前 200 条入选记录，缓存其输入。先以 128 + 72 两批前向，这次的结果就是落盘用的结果；再以四批各 50 条前向一次作复核。对齐同一条记录，比较 6 个模态全部 60 帧 x、y 的最大绝对差 ≤ 1e-3 m，且 Top-1 相同（登记修订 A4 的「改批组成」一类）。不过就停。通过后从第 201 条起以批大小 128 继续。除这 200 条的复核外，每条记录对每颗种子只前向一次。
2. **读取路径的合理性**（每颗种子）：遍历时按记录等权累计 Top-1 的 ADE 与常速度外推的 ADE（mm），遍历结束后比较两个均值。公开的只有一位布尔值（Top-1 的均值是否更低）；两个均值只写进封存文件。这是第 9 节「不计算任何统计」的唯一例外。为「否」不停，照实回报。

## 4. 输出

封存目录：241 `/mnt/evo/thsxw/womd_train/cl268_trbias/sealed/`（新建；写之前 `/mnt/evo` 可用空间须 ≥ 70 GB，照现行暂停线）。权限设为仅属主可读写。

- `RECORDS.npz`（逐入选记录一行，行序见第 1 节）：`root_index`（int64）、`group`（H5 组名，定宽 Unicode 原样保存）、其余为 float64 / int64：`v0`、`a0`、`a0_tier`、`tier_p3`、`u`（n × 30 × 2）；每颗种子 `e_<seed>`、`e_mix_<seed>`（n × 30 × 2）、`ade_<seed>`（n）。不存轨迹、不存真值坐标本身、不存场景标识以外的原始数据。
- `SEALED_SHA256SUMS.txt`：只列 `RECORDS.npz` 与 `GATE_VALUES.json` 两个文件的 SHA-256。
- 第 3 节第 2 项的两个均值写进 `sealed/GATE_VALUES.json`。

非封存目录 `…/cl268_trbias/open/`：`INVENTORY.json`（计数）、`V0_PROFILE.json`（见第 6 节）、日志、工程干跑的输出。

执行方写完封存文件后不再打开它们（算 SHA 除外）。日志与标准输出里不得出现 e、e_mix、u、ADE 的任何数值或由它们算出的量；实现上，封存量只经过"算出 → 存盘"一条路径，不经过任何 print、日志或异常消息的格式化。驱动里凡是接触过封存量的代码段，断言与异常一律只输出固定的错误码（不带回溯、不带变量值、不转发异常原文）；`cl254_train.py` 第 347–350 行那种打印回溯并转发异常原文的写法不得沿用。

## 5. 步骤

1. 只读核实：`nvidia-smi`；训练缓存与 `converted_v2` 路径存在；三份（或已有的两份）`train_roots` 一致；被绑定代码与工具的 SHA；`/mnt/evo` 可用空间。
2. 部署（本机打包，SHA 核对后放到 241 `/home/thsxw/cl131/cl268_trbias/`）。
3. 清点（CPU，不读未来字段，不打开场景 pickle）：每个根目录的记录数（须等于 `h_count`）、自车记录数、每场景自车记录数为 0 / 1 的场景数。
4. 工程干跑：测试文件自带的合成 H5、配套的合成身份清单与合成假模型，跑通全流程，核对输出的形状、行序与「日志里没有封存量」。合成数据须每场景至多一条自车记录（另备一份一场景两条的，只用于「应停」的用例）；合成假模型的模态概率不得依赖批内序号（`cl254_train.py` 的 `FakeAdapter` 第 130 行依赖，换批会改 Top-1，不能用）。
5. （第二阶段）checkpoint 核对；选卡（空闲卡优先，否则剩余显存 ≥ 8 GiB；不改批大小；OOM 即停；不动任何别人的进程）；第 3 节第 1 项；全量前向并写封存文件；第 3 节第 2 项。
6. 回报。

## 6. 回报（只含下列内容）

第一阶段 `REPORT_CL268_STAGE1.md`：步骤 1–4 的结果，即每个根与合计的记录数、自车记录数、自车记录数为 0 的场景数；只读核实与干跑的结果；部署包与新代码的 SHA。不含任何依赖未来有效位的量。

第二阶段 `REPORT_CL268.md`，另加：
- 每个根与合计：各排除条件的计数（照第 1 节的计数规则）、入选数。
- TR_W 入选记录的 v0 分布：P3 三层的计数与占比；v0 的分位点（1、5、10、25、50、75、90、95、99%）；v0 < 0.5 m/s 的条数；v0 ≥ 0.5 m/s 的记录的九个十分位切点。分位点一律用 `numpy.quantile` 的线性插值。
- a0：只报三档与不可估的计数，不报分位点。
- 第 3 节两项的是 / 否（每颗种子）。
- 封存文件的 SHA、大小、行数；所用显卡、同卡进程、用时。
- 与本规格不符之处。

## 7. 测试（只做这些）

1. 自车判定：合成数据上，`center_objects_id` 与 `sdc_id` 相等 / 不等 / 字节串与文本混用 / 一场景两条（应停）/ 清单里有而 H5 里没有的场景（计为 0）。
2. 入选条件的逐条件计数（含两个条件都不满足的交集）。
3. 封存量：e、e_mix、ADE 与 `cl254_core.model_quantities` 的输出逐位相同；u 与 y − cv 逐位相同（合成输入）。
4. 日志检查：干跑的标准输出与标准错误逐行按「允许的字段名及其类型」的白名单核对（白名单写进测试）；另造一个在接触封存量的代码段里抛出的异常，确认输出只有固定错误码。
5. 行序：两次干跑的 `RECORDS.npz` 逐字节相同。

## 8. 停止条件

第 1 节与第 3 节写明"停"的各项；任何未列出的异常；需要 sudo、需要终止或改动别人的进程、需要删除不是本任务创建的文件；VPN 断开后 `rasdial NEWSLAB442` 只试一次。停下时写 `STOP_REPORT_CL268_NN.md`，其中同样不得含封存量。

## 9. 不做什么

不训练；不读 WOMD 评估分片的任何文件；不读、不改 nuPlan 的任何数据；不计算偏差表、T1 / T2 表或任何由封存量导出的统计（第 3 节第 2 项的两个均值除外）；不把逐记录数组或场景标识拷出 241；不改写训练缓存与 checkpoint；不使用工作流（workflow）skill，不派生子代理，不做多代理编排。
