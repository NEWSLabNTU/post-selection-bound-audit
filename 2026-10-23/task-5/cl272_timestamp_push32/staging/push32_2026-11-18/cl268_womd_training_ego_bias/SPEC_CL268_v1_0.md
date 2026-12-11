# CL268 规格 v1.0：WOMD 训练集自车记录的 S0 前向、位移与误差（241；结果封存到补充说明 04 冻结）

写于 2026-11-18 12:1x（UTC+08:00），审查方。依据：WOMD 补充说明 04 骨架 v0.3（`5305fcec716cddabd71233431f662a64f49ff5e2eceec75557888a812b76baf7`，第 31 次推送 `449a4a89…`）第 12b、13 项；用户 2026-11-18 12:02 裁定（`RULINGS_2026-11-18_1202_baseline_and_sealing.md`，`f5a694b7…`）与 12:05 指示。上游：CL254（规格 `a3828752…`，报告 `b0e80f72…`）、CL211（报告见 `cl211_womd_train_repilot\`）、CL213、CL250。本规格在任何 WOMD 训练集前向做出之前写定。

## 0. 目的与封存

补充说明 04 的修正臂 C-train 要用一张只在 WOMD 训练集上拟合的偏差表，第 12b 项要一张训练集的偏差剖面。两者都只需要：训练集里以自车为中心的记录、三颗 WOMD 种子各一次 S0 前向、训练集自己的未来帧（属训练数据，冻结版第 2.1 节允许读）。

本任务把这些逐记录的量算出来存在 241 上，**不产出任何可读的误差或位移数字**：

- 封存的量：逐记录的 e、e_mix、u、ADE，以及由它们算出的任何统计（均值、中位数、分位数、表、图）。它们只写进第 4 节的封存目录，不进报告、日志、标准输出、对话，也不拷回本机。
- 可以回报的量：记录数与各排除条件的计数、v0 与 a0 的分布（只来自历史帧）、第 3 节的两个是 / 否判定、文件 SHA、用时与显卡。
- 理由：补充说明 04 里有事先写定的预测涉及训练集的偏差；审查方与执行方都要在它冻结之后才看这些数字。
- 偏差表本身不在本任务里定义。它的分层与适用规则以补充说明 04 冻结版为准，届时由另一份派发从封存的逐记录数组算出。

不读、不列任何 WOMD 评估分片的文件；不涉及 nuPlan 的 dev、confirmation、封存集。

## 1. 数据、总体与被绑定的代码

**地点。** 241。训练缓存 `/mnt/evo/thsxw/womd_train/cache_v2/`（100 个根目录，每个 `0.h5` + `file_list.pkl`；CL211 报告：48,379 个场景、486,484 个样本，目标类型全部为 VEHICLE），转换后的场景 `/mnt/evo/thsxw/womd_train/converted_v2/`。这两个路径取自 `cl213_womd_training\config_actual_20261006.json`（`5650fa23…`）的 `train_roots`，写规格时没有在 241 上重新查询；执行方第一步做只读核实（第 5 节步骤 1），不符就停。

**训练根目录。** 三颗种子各自运行目录里实际使用的配置的 `train_roots`（本机副本：`config_actual_20261006.json` `5650fa23968fdf334a376f26ccf08363070a80d288702a6ef634734302df44e8`、`config_actual_20261007.json` `06a67828b643647eb87760ad9cf0392aadf77bbb75c8cbcba353ae506af0b78d`；20261008 的取 241 上它的运行目录）。三份清单的 `root_id`、`artifact_sha256`、`h_count`、`h5_dir` 必须逐项相同，共 100 项，`h_count` 之和 486,484；不同就停。不对 H5 整体重算哈希。

**训练自车记录（总体 TR_W）。** 一条 H5 记录属于 TR_W，当且仅当它的 `center_objects_id` 等于同一 `scenario_id` 的转换后场景的 `metadata['sdc_id']`（都按字符串比较）。
- `sdc_id` 的来源：`converted_v2` 里该场景的 pickle 的 `metadata['sdc_id']`。只取这一个字段；不取场景里任何对象第 21 帧及以后的状态。CL211 转换时写下的逐场景身份清单若覆盖全部场景，可以用它代替逐个打开 pickle，但须先在一个根目录上核对两者对全部场景一致。
- 每个场景至多一条自车记录。出现两条及以上就停。没有自车记录的场景（自车没通过 `trajectory_filter`）计数，不停。
- 位置核对（抽查）：按 `root_id` 升序、根内磁盘顺序取前 200 条自车记录，记录的 `center_objects_world` 的 x、y 与转换后场景里自车第 20 帧的位置相差 ≤ 1e-3 m。字段不存在就写明并跳过这项核对，不停；存在而超差就停。
- 入选条件（与 CL254 相同）：评分用的 30 帧（未来的前 30 帧，即第 21–50 帧）全部有效；第 19、20 两个历史帧有效；常速度外推可算（`history_quantities` 返回的 `cv` 不是 None）。不满足的逐条件计数后排除。

**量的定义。** 与 CL254 规格 v1.1 第 1 节"量的定义"逐条相同，用同一段代码：坐标系、v0、P3 速度层（0.5、5 m/s）、常速度外推、a0 与三档、真值 y（`center_gt_trajs` 前 30 帧的 x、y，有效位 `center_gt_trajs_mask`）、Top-1 与混合均值、e = ŷ_0 − y、e_mix = ŷ_mix − y、u = y − ŷ_CV、Top-1 ADE（mm）。

**模型。** 三颗 WOMD 种子第 100 个 epoch 的 checkpoint。路径与 SHA 取自各自运行目录的 lineage，核对方法照 CL250 的 B0（`terminal` 状态为 `completed_finished`、`checkpoint_complete` 恰 100 条、控制台里 out of memory / Traceback / nan / killed 计数为 0、checkpoint 实测 SHA 与 lineage 一致）。已核的两颗（`RUNTIME_BINDINGS_PHASE_B.json`，`7eadd5cd…`）：
- 20261006：`…/womd-s20261006-v2/checkpoints/epoch=100-bff8acaf18c8744c3.ckpt`，`6857f4393a3c3301e41baed28f105e649e34d89e7ce7b8bc362d8809613fe567`；
- 20261007：`…/womd-s20261007-v2/checkpoints/epoch=100-b5e9a8c4932ad491c.ckpt`，`980bb3dc41051df222b9a5234807eb039e18cac84e6d9aecc5d87e169f7cb67d`。
加载方式与 CL250 的 `forward_cl250_r3.py`（`c293f250…`）第 222–225 行相同：`cl131.model_adapter.load_checkpoint_model(unitraj_root, bound, 路径, SHA, 设备, 'highest')`，`bound` 由该种子配置的 `bound_source_sha256`、`bound_import_sha256` 与 yaml 的 SHA 组成；工具目录 `/home/thsxw/cl131/formal_s20261008/code`，`tools_sha256` 须等于 CL250 阶段 B 记录的值。批大小 128。

**被绑定的代码**（开工前核对 SHA-256；函数原样调用，不改写）：`T5\cl254_training_split_bias\code\` 下
- `cl254_train.py` `3a64d931162a7516dc5fbe8b340863501ee5ac13b2cc2335d3785e27376b6cf3`：只用 `read_inputs`、`forward_batch`、`INPUT_FIELDS`、`TRUTH_FIELDS` 与 `worker` 里逐记录的读取顺序（先读输入与历史量，再读真值有效位，入选后才读真值）；
- `cl254_core.py` `e1457b229ba90e058362e79421c04207270e4c36fcec9d8fe7c874f270171ec0`：`history_quantities`、`model_quantities`、`HIST_NEED`；
- `cl240_core.py` `00ddbf73…f7af40`、`cl243_core.py` `5ed1a8ce…6616e8`、`cl244_core.py` `97c93bf4…cdb04c`、`cl247_core.py` `4234d407…65a4db`（完整值见 `SHA256SUMS_BOUND.txt`）。

新写的驱动只有三处与 `cl254_train.py` 不同：自车的判定（上文）、没有录制与日的层级（只有逐记录）、不计算也不输出任何统计表（第 0 节）。

## 2. 何时做

- 第一阶段（现在可做，只用 CPU）：步骤 1–4（只读核实、清点、工程干跑）。
- 第二阶段（前向）：三颗种子都通过上面的 checkpoint 核对之后才做，一次读取、每条记录对三颗种子各前向一次。第三颗没训完就在第一阶段结束后停下回报，不等待、不轮询；由用户之后再触发。
- 不为先做两颗而拆成两次前向。

## 3. 两个是 / 否判定（可以回报，只回报是或否）

1. **重复前向一致**（每颗种子）：按 `root_id` 升序、根内磁盘顺序取前 200 条入选记录，以批大小 128 与批大小 50 各前向一次；轨迹最大绝对差 ≤ 1e-3 m 且 Top-1 相同（登记修订 A4 的"改批组成"一类）。不过就停。
2. **读取路径的合理性**（每颗种子）：全部入选记录上，Top-1 ADE 的均值低于常速度外推 ADE 的均值。只回报"是 / 否"，两个均值本身封存。为"否"不停，照实回报。

## 4. 输出

封存目录：241 `/mnt/evo/thsxw/womd_train/cl268_trbias/sealed/`（新建；写之前 `/mnt/evo` 可用空间须 ≥ 70 GB，照现行暂停线）。权限设为仅属主可读写。

- `RECORDS.npz`（float64 / int64，逐入选记录一行，行序 = `root_id` 升序、根内磁盘顺序）：`root_index`、`group`（H5 组名）、`v0`、`a0`、`a0_tier`、`tier_p3`、`u`（n × 30 × 2）；每颗种子 `e_<seed>`、`e_mix_<seed>`（n × 30 × 2）、`ade_<seed>`（n）。不存轨迹、不存真值坐标本身、不存场景标识以外的原始数据。
- `SEALED_SHA256SUMS.txt`：封存目录内各文件的 SHA-256。
- 第 3 节第 2 项的两个均值写进 `sealed/GATE_VALUES.json`。

非封存目录 `…/cl268_trbias/open/`：`INVENTORY.json`（计数）、`V0_PROFILE.json`（见第 6 节）、日志、工程干跑的输出。

执行方写完封存文件后不再打开它们（算 SHA 除外）。日志与标准输出里不得出现 e、e_mix、u、ADE 的任何数值或由它们算出的量；实现上，封存量只经过"算出 → 存盘"一条路径，不经过任何 print、日志或异常消息的格式化。

## 5. 步骤

1. 只读核实：`nvidia-smi`；训练缓存与 `converted_v2` 路径存在；三份（或已有的两份）`train_roots` 一致；被绑定代码与工具的 SHA；`/mnt/evo` 可用空间。
2. 部署（本机打包，SHA 核对后放到 241 `/home/thsxw/cl131/cl268_trbias/`）。
3. 清点（CPU，不读未来字段）：每个根目录的记录数（须等于 `h_count`）、自车记录数、每场景自车记录数的分布、位置核对。
4. 工程干跑：用 `cl254_train.py synth` 生成的合成 H5 加假模型跑通全流程，核对输出的形状、行序与"日志里没有封存量"。
5. （第二阶段）checkpoint 核对；选卡（空闲卡优先，否则剩余显存 ≥ 8 GiB；不改批大小；OOM 即停；不动任何别人的进程）；第 3 节第 1 项；全量前向并写封存文件；第 3 节第 2 项。
6. 回报。

## 6. 回报（`REPORT_CL268.md`，只含下列内容）

- 每个根目录与合计：记录数、自车记录数、各排除条件的计数、入选数；没有自车记录的场景数。
- TR_W 入选记录的 v0 分布：P3 三层的计数与占比；v0 的分位点（1、5、10、25、50、75、90、95、99%）；v0 < 0.5 m/s 的条数；v0 ≥ 0.5 m/s 的记录的十分位切点；a0 三档与不可估的计数。
- 第 3 节两项的是 / 否（每颗种子）。
- 位置核对的结果（最大差，或"字段不存在"）。
- 封存文件的 SHA、大小、行数；所用显卡、同卡进程、用时；部署包与新代码的 SHA。
- 与本规格不符之处。

## 7. 测试（只做这些）

1. 自车判定：合成数据上，`center_objects_id` 与 `sdc_id` 相等 / 不等 / 一场景两条（应停）。
2. 入选条件的逐条件计数。
3. 封存量与 `cl254_core.model_quantities` 的输出逐位相同（合成输入）。
4. 日志检查：干跑的日志与标准输出里，除计数、路径、SHA、时间外没有浮点数行（用固定的正则判定，正则写进测试）。
5. 行序：两次干跑的 `RECORDS.npz` 逐字节相同。

## 8. 停止条件

第 1 节与第 3 节写明"停"的各项；任何未列出的异常；需要 sudo、需要终止或改动别人的进程、需要删除不是本任务创建的文件；VPN 断开后 `rasdial NEWSLAB442` 只试一次。停下时写 `STOP_REPORT_CL268_NN.md`，其中同样不得含封存量。

## 9. 不做什么

不训练；不读 WOMD 评估分片的任何文件；不读、不改 nuPlan 的任何数据；不计算偏差表、T1 / T2 表或任何由封存量导出的统计；不把逐记录数组或场景标识拷出 241；不改写训练缓存与 checkpoint；不使用工作流（workflow）skill，不派生子代理，不做多代理编排。
