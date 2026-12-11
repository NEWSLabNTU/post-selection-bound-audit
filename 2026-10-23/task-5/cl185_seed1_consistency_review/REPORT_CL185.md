# REPORT_CL185：种子 1、2、3 的训练与评估流程一致性复查

审查日期：2026-11-14。本报告只依据本机留存的配置、源码、派发、报告及核验记录；没有连接服务器、联网、运行训练/评估或读取真值、confirmation、sealed 数据。未修改任何原有文件。核对脚本和本次产物均在本目录。

任务文件 SHA-256：`b743a7c6606494bb5e0a027d28f721d798b7e6aa729839578e70e6bf9ab2e033`，与用户提供的首尾一致。下文 `T5` 为 `D:\Codex\2026-10-23\task-5\`；所有本机相对路径均相对于 T5。行号为本次读取版本的文本行号；JSON 使用字段名定位。甲包括改变数值、缺失应有结果的情形；涉及尚未执行草稿的甲项，明确写出触发条件，不冒充已发生的种子 1 运行结果。相同项归乙。

## 1. 一页结论

**问题一：不能认定三次训练严格“只差种子号”。** 三次实际入口是 **rev10 / rev11 / rev11**，不是 rev10 / rev12 / rev12。16 项模型/配置源码绑定、18 项依赖源码绑定、主要训练参数和 20 根、705,832 个样本的内容绑定一致。rev11 的实际启用分支没有发现额外改变训练数学的代码差异；rev12 未用于这三次正式训练。

- **甲 T-A1：跨宿主数值差异已经有同种子证据。** 243 与 241 的同种子诊断中，初始化 state 的 123 个张量有 1 个不同，为 `pos_encoder.pe`；147/2,688 个元素不同，最大绝对差约 1.43e-6。它是参与前向的、`requires_grad=False` 的注册参数，并非日志字段。对应的同种子训练比较中首 123 步 loss 全部不同。种子 1 在 243，种子 2、3 在 241，正式运行未统一加载同一初始 state，也未启用 rev12 的 CPU 数值环境控制。因此“宿主只是路径变化”不成立。已有裁定接受并披露此差异，但不使它成为数值相同。诊断用了 243 的 T8 初始 state，**不能把其 SHA 当作种子 1 正式 v3 的初始 state SHA**，也不能从这些记录量化最终权重差异中宿主的单独贡献。
- **丙 T-C1：种子 1 的最终完成状态与 epoch 100 checkpoint 尚不能确认。** 本机最后快照为 11-14 15:46，第 80 个 epoch 正在运行，完成 79 个；当前 v3 分支没有续训。须读 243 的 CL107 `job/terminal.json`、最终 `RUN_LINEAGE.jsonl`、该分支 `run_end_record.json` 及 lineage 指向的 epoch 100 文件，才能判定最终连续性、结束状态及 SHA。具体路径见 §5。

**问题二：CL181–CL183 不能按现文字无条件视为种子 3 全流程的原样重做。** 无标签运行、门、打分、CL167 补充包装、CL169 store、CL173 切片的核心定义和代码引用基本对应；已核的显式 SHA 没有发现不符。但存在以下甲项：

- **甲 E-A1：CL183 §1 的“原样跑”受 CL168 固定绑定阻断。** 脚本固定种子 2、3 的四个输入 SHA、种子标识和 H/Hdel 对账目标。仅传入种子 1 路径会在 SHA 检查失败，不能生成要求的 (1,2)、(1,3) 结果；草稿没有 CL167 那样的完整替换说明。
- **甲 E-A2：CL183 §4 对 CL176 的替换不完整。** 除迁移均值与种子 1 H̄，脚本还固定输入 SHA、两颗种子标识、两个自迁移目标、方向解析及 `SAME_A_TARGET=193`。仅按草稿指定的替换不能完成种子 1 两对的输出/对账。
- **甲 E-A3（条件性）：CL182 §4 的 B6 依赖说明错误。** B6 除 checkpoint 还读取缓存、账本等，完成时必须打开 §1 产生的描述量窗口表对账。若按“只依赖 checkpoint”直接并行、在窗口表出现前执行到对账，脚本会失败，缺失 B6 汇总。此项不表示正确等待后 B6 的公式有变化。
- **甲 E-A4（明确的范围差异）：CL182 §2 明确不重做 CL155/CL158 事后分析。** 种子 3 的 CL169 实际生成过这两批共九类表及两种读法；种子 1 草稿只复用 store。因此完整评估输出集合不同。草稿明确说明种子 1 未登记此重复；本项只记录事实，不评价或要求扩大范围。
- **丙 E-C1：种子 1 评估尚未执行，实际 checkpoint 绑定、全量账本、门及后续对账是否通过，本机不能确认。** CL181 的 241 目标目录及应读的账本/门文件见 §5。CL182、CL183 尚未固定全部输出子目录，不能编造它们的实际文件路径或 SHA。

另有乙类执行文本差异：243 只读文件范围与继承的源码核对/末 epoch 日志读取没有完全对齐；CL182 的“一条”真值记录与原流程的多次读取不同；继承的种子 2 包装回放测试与不读种子 2 结果条款冲突；B6 原流程两次重复核验与“不重跑”文字未区分。它们未显示计算定义或既有数值被改变，逐项列于 §4、§6。

## 2. 训练证据定位与三种子并列表

主要配置证据如下，后文用 C1/C2/C3 指代。三份各自的全文件 SHA 见末尾读文件清单；不是把 payload 模板中的字段说明当作实际取值。

- **C1**：`cl107_formal_v3/evidence/formal/status_read_07/attempt_01/files/d0fb4bcebd93d11d_formal-s20261006-v3.json`，实际配置；同目录 `51723eab93894b36_run_record.json` 和 `e655736809d6ba2d_run_events.jsonl` 为运行留存。
- **C2**：`cl128_seed2_launch_241/formal_241_corun/out/formal-s20261007-v1/job_payload.00000000_04_00.0.json`。
- **C3**：`cl129_seed3_launch_241/formal_241_seed3/out/formal-s20261008-v1/job_payload.00000000_02_00.0.json`。
- C2/C3 按 `job_formal_local.py` 的 template/common/run 合成规则对比。核对产物 `BINDING_COMPARISON.json` 保留全部共同字段及不同字段；启动时生成、未取得的冻结文件不伪造 SHA，而标为 `launch_generated_in`。仅未使用的模板字段仍显示 pending，不能据此说运行配置缺值。CL166 报告 23–26 行也专门区分了实际 `common.bound_source_sha256` 与模板说明。
- **R10/R11/R12** 分别为 `cl98_server_test_d0_tools/cl99_formal/rev10/src/`、`cl117_port_entry/rev11/src/`、`cl123_seed2_139_prep/rev12/src/`。`ENTRY_DIFFS.diff` 为本次逐字节生成的完整源码差异；`ENTRY_BINDING_CHECKS.json` 的 39/39 个入口绑定核对通过。

| 项目 | 种子 1（20261006） | 种子 2（20261007） | 种子 3（20261008） | 判定、证据 |
|---|---|---|---|---|
| 正式运行 | 243，formal-s20261006-v3 | 241，formal-s20261007-v1 | 241，formal-s20261008-v1 | 路径/运行名乙；数值宿主因素另列 T-A1；C1–C3 |
| 实际入口 | rev10 | rev11 | rev11 | 乙；13 个绑定逐项与本机源码相符；CL128 REPORT:92、CL129 REPORT:90–105 |
| rev12 | 未用 | 未用 | 未用 | 乙；CL123 rev12/REV12_CHANGES_FROM_REV11:61–63，CL123 REPORT:126 |
| UniTraj 模型/配置源码 | 16 项 SHA | 同种子 1，16/16 | 同种子 1，16/16 | 乙；C1–C3 `bound_source_sha256`，逐文件值见附表 |
| Python 依赖源码绑定 | 18 项 | 18/18 相同 | 18/18 相同 | 乙；`bound_import_sha256`；这不等于整个底层数值环境逐位相同 |
| 模型结构与损失 | AutoBot，6 modes，hidden 128，encoder/decoder 各 2，heads 16，dropout .1；entropy 40、KL 20、FDE/ADE 辅助损失开 | 相同 | 相同 | 乙；绑定 `autobot.yaml`:2–12 与 `autobot.py` |
| epochs / batch / accumulation | 100 / 128 / 1 | 相同 | 相同 | 乙；C1–C3，R10 train_entry:303–346、809 附近 |
| 每 epoch 曝光 | 705,832；5,515 步；尾批 40 | 相同 | 相同 | 乙；数据核验及 drop_last=false；不是丢弃尾批 |
| 学习率 | .00075，不按 batch 缩放 | 相同 | 相同 | 乙；C1–C3 `learning_rate`、`lr_scale_with_batch` |
| 优化器 | Adam；betas (.9,.999)，eps .0001，weight_decay 0；amsgrad/maximize/capturable/differentiable/decoupled_weight_decay false；foreach/fused None | 相同构造及依赖绑定 | 相同构造及依赖绑定 | 乙；autobot.py:386–390；种子 1 run_events:8 保存 resolved defaults |
| scheduler | MultiStepLR，[10,20,30,40,50]，gamma .5，按 epoch；只删 verbose 参数适配 | 相同 | 相同 | 乙；autobot.yaml:17–19，autobot.py:388–390，R10 entry_lr_adapter；CL135 REPORT:24、CL165 REPORT:26 末 epoch LR 均为 2.34375e-5 |
| 梯度裁剪 | norm 值 5 | 5 | 5 | 乙；同 SHA method YAML:23；种子 1 run_events:5 实测 gradient_clip_val=5 |
| **训练** precision / matmul | 32-true / **medium** | 相同 | 相同 | 乙；C1–C3；不要与评估 highest 混写 |
| 确定性 | algorithms true、warn_only false；cuDNN deterministic true、benchmark false；CUBLAS :4096:8 | 相同 | 相同 | 乙；R10/R11 entry_determinism 相同；C1–C3 required_process_env |
| DataLoader | workers=4；shuffle=false；SequentialSampler；drop_last=false；persistent_workers=false | 相同 | 相同 | 乙；C1–C3，R10 train_entry:334–337；显式 generator 使用本颗种子 |
| 数据使用 | use_cache=true；remove_outliers=false；20 根全部读，max_data_num=null，starting_frame=0 | 相同 | 相同 | 乙；C1–C3 train_roots；数据内容证据见 §2.2 |
| 数据顺序种子 | 无独立字段，来自 seed=20261006 | data_order_seed=seed=20261007 | data_order_seed=seed=20261008 | 乙（登记允许的差异）；R11 train_entry:548–551 的不等分支三次实际均未发生 |
| 顺序生成规则 | seed_all → 构建模型 → 各根 np.random.shuffle 一次 → 按根拼接 → 顺序取样；epoch 间不重洗 | 同左 | 同左 | 乙；R10:663–689，R11 同路径；SOURCE_AUDIT_C1_P1:24–68；不能误写成先打乱后建模型 |
| 其他随机源 | Python/NumPy/torch/Lightning=20261006；PYTHONHASHSEED=20261006 | 对应均为 20261007 | 对应均为 20261008 | 乙（只差登记种子）；entry_determinism:81–88；worker 派生 seed 规则一致，实际缓存取样/collate 无额外随机调用（SOURCE_AUDIT:72–108） |
| CPU 数值控制 | 无统一 cpu_numerics_env | rev11，无该字段；不强制统一 | 同种子 2 | **甲 T-A1**；CL125 RULINGS_2026-11-10_1144_seed2_launch_values:9–14 明确接受位置编码差异 |
| 宿主/驱动 | AMD Ryzen 9 9950X；诊断记录 driver 580.105.08 | Intel Core Ultra 7 270K Plus；driver 610.57.04 | 与种子 2 同宿主 | **甲 T-A1** 的环境证据；CL117 REPORT:77–80、CL123 INIT_DIAG_CROSSHOST:10。不能把 CPU、GPU driver 等每一项各自的贡献都说成已经隔离证明 |
| 设备/策略 | 单卡，逻辑 devices=[0]，strategy=auto，GPU0 | 单卡，逻辑 [0]，物理 GPU1/bus04 | 单卡，逻辑 [0]，物理 GPU0/bus02 | 乙（选卡）；C1–C3；没有 DDP/批大小更改 |
| 验证/保存 | num_sanity_val_steps=0，无验证集选模，monitor=None，每 epoch 保存 | 相同 | 相同 | 乙；C1–C3，CL135 REPORT:18；最终 epoch 规则一致 |
| 评估 checkpoint 规则 | epoch 100 | epoch 100 | epoch 100 | 乙（规则）；CL181:21–22，CL135:9–19，CL165:11–21 |
| 评估 checkpoint 实物 | 本机尚无完成证据 | epoch=100-b32f9d9371c094e85.ckpt；SHA e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645 | epoch=100-b64f61b32ff894cdf.ckpt；SHA 2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381 | **丙 T-C1** 仅种子 1；另两颗为已核报告所记实际文件，不是本次下载重算 |
| 当前正式分支重启/续训 | 本机 lineage 1 run_start、79 checkpoint_complete，resume_origin=null | 1+100，连续，完成551,500步 | 1+100，连续，完成551,500步 | 乙（已记录部分无续训）；种子 1 未完成部分为丙 T-C1；旧正式 v2 不是 v3 的 resume_origin |
| 共卡扰动 | 第七次状态快照记录他人进程，continue_disclose | disturbed=true；epoch10 1个、epoch11 50个他人PID | disturbed=true；epoch5 34个、epoch6 76个他人PID | 乙（按记录仅披露/继续，未改参数或重启）；CL135:26、CL165:28、CL107状态报告:106；不能把此记录当作反事实逐位相同的证明 |
| 预算/日志 | 中央账本、4 TB 地板 | local_budget，4 GiB quota、150 GB floor | 同种子 2 | 乙；实际未因预算截断，种子2/3完成；种子1快照预算通过。C1–C3、R11 entry_budget |

### 2.1 甲 T-A1 的证据与边界

`cl117_port_entry/REPORT_CL117.md:10–15` 的同种子比较：首 123 步的 loss 全不相同，而 lr、dtype、样本身份和顺序相同；241 首步 float32 loss 为 5925.71630859375，243 为 5925.67919921875。该报告指出种子 1 正式训练未保存 init state，所以初始化诊断借用了先前同路径 T8 的 243 文件。

`cl123_seed2_139_prep/INIT_DIAG_CROSSHOST.md:10–21,34–36,58–73` 报告：243与241同种子参数中仅 `pos_encoder.pe` 不同，147/2,688 个元素、最大绝对差约 1.43e-6、至多 128 ULP；139 的 AMD 在未设置 ATEN_CPU_CAPABILITY 时结果与 243 一致，而 241 的 Intel 结果不同；这不等同于显式设为 `default`（后者另改变58个张量）。两边都设 avx2 仍不完全相同。因此证据支持跨宿主数值差异，**不支持把 AVX 设置认定为已隔离的唯一原因**。

本次读到绑定的 `readonly_consumer_binding_20261026/originals/project/unitraj/models/autobot/autobot.py:114–130`：位置编码由 CPU 上 arange/exp/sin/cos 构造，126 行 `register_parameter('pe', nn.Parameter(pe, requires_grad=False))`，129 行加到前向输入。它不是随机种子选出的不同初始化，也不是纯记录差异；它改变前向数值及随后的训练计算。`CL125` 的 11-10 11:44 裁定接受并披露这一差异；没有要求正式种子 2、3 使用 rev12 或同一初始权重文件。三种子最终权重本来就因种子不同而不同，本审查不把总权重差异全归因于宿主，也不声称已有三份正式初始张量的直接逐项比对。

### 2.2 数据内容、搬运与顺序

`cl107_formal_v3/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md:15–28,46,58–69` 定义并记载：旧/重排 H5 的组名集合、dataset dtype/shape/逻辑值、根属性、file_list 的键顺序及非路径字段相同；重排只改变物理写入布局和路径。20 根全部通过。**旧根 H5 SHA 与重排根 SHA 不相同是预期现象，不等同于样本内容变化。** 全样本顺序身份核对为 705,832 个、0 mismatch；正式 v3 manifest `3ffda6be…` 与绑定旧 manifest 在排除 artifact SHA 后身份序列相同。

本次 `check_data_bindings.py` 核对了三次 launch 的 20 根 ID、H5 SHA、file_list SHA、样本数，以及 EQUIVALENCE_TABLE 引用的 40 份 done/verify 文件的 SHA；全部相符。0003、0006 使用 `-r2`，三次相同。新旧根的完整 SHA 见附表。

`cl125_transfer_139_to_241/tool/expected_h5.sha256` 与根表一致；`cl123_seed2_139_prep/evidence/verify_139.txt`、`cl125_transfer_139_to_241/evidence/verify_241.txt` 文本相同，均为 40/40 OK。CL116 的未完成 0002 不是最终训练副本：CL125 REPORT:88–92 记录它被替换；0001 经早先 243→241 直接传输，余下 19 根经 139→241，最终一起核验。CL118/CL125 报告记录 243→139→241 的路径及校验。

这些是**保存下来的全文校验和逻辑等价证据**，不是本次重新读取大 H5 的结论。启动读绑定检查采用已登记 SHA 配合 stat/mtime 与 file_list 校验，不等于每次训练读取都重新计算整个 H5 SHA。未发现三种子样本集合/内容差异。

### 2.3 与 T8、正式 v2 的关系

| 对照项 | T8 / 正式 v2 | 三次本次正式训练 | 判定及证据 |
|---|---|---|---|
| workers | T8=0；正式 v2=2 | 三颗均=4 | 乙（三种子之间一致）；`cl98_server_test_d0_tools/tpack_t8r2/run_t8.py:144`，FORMAL_RUN_APPLICATION_v2，CL107 CONFIG_DIFF_v2_TO_v3 |
| 训练长度 | T8 分段/回读测试，单次 max_epochs=1；正式 v2=100 | 100 | 乙（三种子一致）；T8 是诊断运行，不是三颗正式模型之一；run_t8:74–75 |
| 物理输入 | 旧 H5 布局 | 三颗均用同一批重排根 | 乙；逻辑等价及顺序证据见 §2.2 |
| LR/精度/batch | T8 .00075、不缩放、32-true、medium、128；v2同 | 同 | 乙；run_t8:144–145、C1–C3 |
| 根路径、运行名、预算、冻结绑定文件 | v2/243路径 | v3新路径；移植后241路径 | 乙；CONFIG_DIFF_v2_TO_v3、v3 APPLICATION:44；内容和算法另行核验，不由路径推断 |
| T8 的证明范围 | 单种子特定段/批次的比较 | 不能据此推出跨宿主100epoch逐位相同 | 乙（无新增流程差异，仅限定证据范围）；FORMAL_RUN_APPLICATION_v2:438；本次没有扩大执行任何测试 |

## 3. rev10 → rev11 → rev12：逐处代码差异判定

本次比较每版 `src` 的全部 18 个 .py 文件；每次升级恰有 4 个变更，14 个相同。rev10→rev11 为 19 个 unified-diff hunk，rev11→rev12 为 9 个；下表按实际逻辑改动拆为 21 与 11 项，覆盖这些 hunk。新行号对应目标版；全量差异在 `ENTRY_DIFFS.diff`。判定针对**三次实际运行**：未走的潜在改数值分支另写明，不能把“本次乙”理解为任意配置下都等价。

| rev11 项 | 文件与行 | 改动 | 判定 |
|---|---|---|---|
| 1 | entry_config.py:186 | GPU_BUS_RE 格式校验 | 乙，设备选择验证 |
| 2 | entry_config.py:187 | LEDGER_ONLY_FIELDS | 乙，预算字段验证 |
| 3 | entry_config.py:190–208 | H5 映射、本地预算形状校验 | 乙，路径/预算 |
| 4 | entry_config.py:323–332 | 新增 data_order_seed、h5_path_map、local_budget、gpu_bus_id 必填字段 | 乙，实际 seed 相等分支、路径和预算，见项19 |
| 5 | entry_config.py:345–346 | 新字段加入 S/F 阶段 | 乙，配置验证 |
| 6 | entry_config.py:444–445 | 判定 local_mode | 乙，预算后端 |
| 7 | entry_config.py:457–462 | 本地模式 ledger/test 字段须 null | 乙，配置验证 |
| 8 | entry_config.py:509–513 | quota=reservation；test 禁本地预算 | 乙，预算 |
| 9 | entry_config.py:612–613 | CPU 模式 gpu_bus_id 须 null | 乙，实际为GPU |
| 10 | entry_budget.py:138–212 | LocalBudgetBackend，空间授权及结算 | 乙，只决定可否运行/保存；已记录运行未因此截断 |
| 11 | entry_budget.py:262–276 | 后端地板替代固定地板，旧后端保持4TB | 乙，空间门 |
| 12 | entry_budget.py:311 | 写中 recheck 使用新地板方法 | 乙，空间门 |
| 13 | entry_budget.py:323–326 | 本地 after_save 增全局空间检查 | 乙，保存核验 |
| 14 | entry_budget.py:337 | post_complete 使用新地板方法 | 乙，保存核验 |
| 15 | entry_budget.py:485–487 | 选择本地/原账本后端 | 乙，预算 |
| 16 | entry_samples.py:12 | import posixpath | 乙，路径工具 |
| 17 | entry_samples.py:49–81 | 映射 H5 前缀，检查每根路径和数量 | 乙，已核内容相同，未改样本顺序或张量 |
| 18 | train_entry.py:381–395 | 核对逻辑0号卡 bus id | 乙，选卡 |
| 19 | train_entry.py:548–551 | 仅 data_order_seed != seed 时重设 NumPy seed | **乙（实际）**，种子2/3均相等，无额外RNG调用；不等分支会改变数据顺序，不能泛称该功能永不改数学 |
| 20 | train_entry.py:560–564 | shuffle 后、manifest 前调用映射并记事件 | 乙，路径/拒绝错误绑定 |
| 21 | train_entry.py:693 | allocator 后执行 bus 检查 | 乙，设备验证 |

依据：本次 diff:1–355；`cl117_port_entry/REV11_CHANGES_FROM_REV10.md:11–31`。模型构建、forward、loss、优化器、梯度路径、AMP/精度开关未在这次入口改动中改变。

| rev12 项 | 文件与行 | 改动 | 判定 |
|---|---|---|---|
| 1 | entry_config.py:211–212 | CPU 数值环境键与 capability 映射 | 乙，三次未用rev12 |
| 2 | entry_config.py:215–228 | cpu_numerics_env 形状及取值验证 | 乙，三次未用 |
| 3 | entry_config.py:353–357 | 新字段必填 | 乙，三次未用 |
| 4 | entry_config.py:371–372 | 加入阶段字段 | 乙，三次未用 |
| 5 | entry_determinism.py:48–78 | 环境/capability核验；null不读不改 | 乙，三次未用；映射分支涉及数值环境，不能当通用数学等价变更 |
| 6 | entry_launcher.py:7–8 | 文档增加环境行为 | 乙，文档 |
| 7 | entry_launcher.py:93–128 | 启动前设置 ATEN_CPU_CAPABILITY/MKL_CBWR，冲突拒绝 | 乙，三次未用；若启用可能改变数值，此处未发生 |
| 8 | entry_launcher.py:160,165–166 | 调用并记录上述环境 | 乙，三次未用 |
| 9 | train_entry.py:645–656 | 导入后核环境及CPU能力 | 乙，三次未用 |
| 10 | train_entry.py:661,666–667 | run_inner 调用并写记录 | 乙，三次未用 |
| 11 | train_entry.py:976–979 | 重型导入前核环境 | 乙，三次未用 |

依据：本次 diff:356–571；`cl123_seed2_139_prep/rev12/REV12_CHANGES_FROM_REV11.md:30–42,61–63`。rev11/rev12 的模板、测试夹具与静态检查允许名单也随字段变化，分别见两份 changes 文档的测试小节；它们不由正式训练入口执行，归乙。本次未重跑这些测试。

## 4. CL181–CL183 每一步与已执行流程对应

### 4.1 逐项表

| 草稿步骤（行号） | 种子3实际对应；必要时种子2对应 | 比较结论、分类 |
|---|---|---|
| CL181 §0:14–17：243读终态、搬最终ckpt | CL165 §1，241本机复制；CL135 §1同 | 乙：经本机中转与逐跳SHA不改权重；种子1实物待核为丙 T-C1 |
| CL181 §1:21–22：100epoch正常结束，链完整 | CL165 REPORT:11–21：101行连续、100文件、无.part、finished | 乙：规则相同；实绩丙 T-C1；不能把本地79epoch说成已通过 |
| CL181继承 CL165 §1.4：末epoch loss/LR | CL165 REPORT:24–28 读取 step_log、run_events | 乙：报告数据；与CL181:16列出的243可读文件未逐项对齐，详见4.3 |
| CL181继承 CL165 §2：沿用cache、名单、tools | CL165 REPORT:30–44，cache b3beef9b…，tools 914a27ae…；直接复用种子2只含输入的cache | 乙：不重建、核SHA，路径换种子1；输入定义未变 |
| CL181继承 CL165 §3：T1–T5/置换/批次翻转 | CL165实际用highest、deterministic、CUBLAS :4096:8；100窗口 | 乙：T5轨迹≤1e-5m、分数≤1e-6、Top1相同；置换/翻转轨迹≤1e-3m且Top1相同；超容差停止，未换阈值 |
| CL181:23、继承§4：403条并列顺序记录 | CL165 §4及CL135 §6；同 MAP_TIE_ORDER_403_RECORDS | 乙：同记录/判据，差异单列不阻塞 |
| CL181:23、继承§5：全量账本 | CL165 §5：batch128、highest、store full；2915窗，1,688,922动作，1+n_occ+14Lw | 乙：同定义，分片SHA、缓存绑定；同命令第二次校验并跳过是已有验收，不是再次选结果 |
| CL181:23：动作身份对种子2 | CL165实际逐窗比较(o,i)及顺序；不比较预测数值 | 乙：继承完整，seed1模型输出本应不同 |
| CL181:23、继承§6：T3补充 | CL143→CL165：423个不满员S0+1400删除状态；三类空槽扰动、相同批次位置、重复对照；逐位判据 | 乙：不是只继承早先未补充的T3；有差异报告不阻塞，规则相同 |
| CL181 §2:27：训练源码绑定对账 | CL166 §0补读实际payload，16/16同bound_seed2.json | 乙：要求同；seed1应使用C1实际训练绑定，lineage首行本身不含源码表。243读取范围问题见4.3 |
| CL181 §2：门前A1 | CL166 REPORT §3，CL149资格/权威51帧时间戳裁定；40recording/40天，覆盖缺口0 | 乙：继承同输入、同资格，不因模型表现删窗 |
| CL181 §2：门A2 | CL166 §4，matched共同子集795窗；只读S0 | 乙：同CL149门；Top1对CV、min6对K=6参照；配对vehicle-day bootstrap 10000次、PCG64 20261021；均值<0且双侧95%上界<0，两项均通过。purpose=minimum_usability_gate |
| CL181 §3–4:31–37：无人值守/选卡/门后停 | CL165→CL166曾分派，门后停；CL181合并前两部分 | 乙：人工交接时间变化不改公式，打分前仍需CL182审查；实绩丙 E-C1 |
| CL181 §5:41：报告、SHA | CL165与CL166分别报告 | 乙：合并交付文件 |
| CL182 §1:9–12：打分与描述量 | CL167主派发+SUPPLEMENT_01+cl167_wrap实际版本 | 乙：补充没有漏；wrapper从seed1 actions/windows/SUMMARY读取SHA、H/S0/min6及H>0计数；不硬填seed3结果 |
| CL182 §1：打分验收与门对账 | CL167 REPORT:35–60：2915窗、1,688,922动作，795 matched窗S0两个指标逐值及日均值对门 | 乙：对账目标换CL181本颗种子，定义不变 |
| CL182 §1：登记描述量 | CL167 REPORT §2–3，原cl152_desc不改；B1、B2指定项、B4、B5、B9及名义带 | 乙：8份数值/结构输出相同的seed2回放证据已记；RUN_CHECKS时间戳不同非数学差异；继承测试与禁读条款见4.3 |
| CL182 §1:13：真值记一条scoring | CL167实际第9条打分、第10条描述量；第8条另为seed2回放测试（REPORT:227） | 乙：用途同scoring，但访问记录数量不同；原描述量会再读真值，不能由“一条”推论合为一次读取 |
| CL182 §2:17–19：store_s1、共读或另记 | CL169 REPORT:28–41实际store及回放；CL173补充:7–13要求补seed1 store | 乙：补上了概率加权ADE来源；top1/min6逐值相同、动作身份/顺序校验；CL169 store还保存模态与参数指纹，切片核验沿用它 |
| CL182 §2:20：不做CL155/158 | CL169实际两批九类表，各读法甲/乙 | **甲 E-A4**：明确省略输出集合；不是打分公式改变，也不是偶然遗漏 |
| CL182 §3:24：B6 | CL178实际预检→run1→run2→逐字节比较；ego按账本首批重建，非ego按组名排序batch128，highest | 乙（计算定义/参数）；三种子算术平均为新增汇总；B6并行依赖另为甲 E-A3 |
| CL182 §3:24：B6真值用途 | CL178 REPORT:76：check_split(dev,scoring)，记录用途B6；读取全部33,678条的两种真值字段 | 乙：B6是记录用途，代码解锁purpose仍scoring；不只是30,763非ego，也读2,915ego用于对账 |
| CL182 §4:28：B6仅依赖ckpt，可并行 | cl178_b6.py:209–219,317必开描述量window_table；另需ledger/cache/bound/source等 | **甲 E-A3（条件性）**：先完成GPU前向可以并行，但整个脚本无等待窗口表逻辑；文件未就绪即失败 |
| CL182 §5:33–35：禁读其他种子/不重跑 | CL167补充测试1使用seed2；CL178各seed两次验重 | 乙：条文对继承验收的范围不清；详见4.3，不推断因此已改数值 |
| CL182 §6:39：三节验收和SHA | CL167/169/178分开交付 | 乙：交付合并；实际尚未产生为丙 E-C1 |
| CL183 §1:9：CL168补(1,2)/(1,3) | CL168原代码仅固定(20261007,20261008) | **甲 E-A1**：固定输入SHA/标签/对账；既有(2,3)结果可并列表，不构成seed1执行证据 |
| CL183 §2:13：B2第4项 | CL167因第三颗未到齐未出该量；冻结稿B2第4项 | 乙：三对绝对差均值和三值ddof=1标准差均先逐窗再三级日等权；三种子到齐才定义，增加该项不是换定义。SD按乙部通则只给点值 |
| CL183 §3:17：B7/B8 | CL172实际sampler e4afc1bb…、analysis60965bf6…、cl172_run；CLI有--seed | 乙：可传seed1；store/windows为输入、CPU；主读法沿用，原run也保留另一读法的输出，不可把它误报成重新选读法 |
| CL183 §4:21：补充说明6 | CL176原两种子、四方向/自迁移对账 | **甲 E-A2**：给定替换不足；还依赖§3的seed1 B7逐窗表，见4.2 |
| CL183 §5.1:25：Δ | 登记的三种子S0 Top1日等权均值算术平均×.01 | 乙：来源CL152/CL167/CL182全精度；不是用matched门均值，也不是把CL168的固定m改为Δ |
| CL183 §5.2:26：系统切片 | CL173补充01后的convert，top1/min6来自打分、pw来自store | 乙：转换器支持--system 20261006及--expect-*；不是原先缺pw的方案；同核验项 |
| CL183 §5.3:27：真实三系统组装 | CL173 assemble已合成测试，真实组装明确留待seed1到齐 | 乙：三份有效切片、真实标记、各来源SHA；新增共同产物是既定依赖，不是少复现seed3步骤 |
| CL183 §5.4:28：止于标签、不解锁策略 | CL173补充的v1.1及CL175两修复属于读表入口 | 乙：本步不调用真实读表/策略，未要求重做已有v1.1开发测试；不能把未使用CL175读表器说成已改变本步切片数值 |
| CL183 §6–7:32–38：CPU、不读真值、只报定义数字SHA | CL168/172/176/173同类输出已有store/打分来源 | 乙：边界相同；实绩丙 E-C1 |

### 4.2 甲类执行问题的具体机制

**E-A1（CL168）**：`cl168_cross_seed_s2_s3/cl168_cross.py:32–45` 固定四个输入 SHA、`SEED_S/SEED_T` 和两颗种子的 H/Hdel。`analyze:442–454` 在计算前强制核 SHA；CLI `main:474` 起未提供种子标识/对账常量的命令行替换。CL183:9 只有“原样跑种子对”，没有像 CL182:12 那样列明包装替换。按字面使用既定脚本和种子1文件会停止；若仍给种子2/3文件则是在重复旧种子对，不能算完成(1,2)/(1,3)。这是输出缺失/错误身份风险，**并非发现脚本会静默算出一个已知错误的 seed1 数字**。其 `M_MM=3.2495481599264366` 是既定定义，不因更换种子应自动替换；本报告未提出任何替换实现。

**E-A2（CL176）**：`cl176_cross_seed_additivity/cl176_cross.py:29–49` 固定 store、window_quantities、B7逐窗表、CL168 T3 共7项输入 SHA，`SEED`、`DIRS`、四个 `TARGET` 和 `SAME_A_TARGET=193`。`read_t3:330–343` 只认两条 20261007/20261008 方向；`run:375–403` 强制核输入和对账，`reconcile:317–325` 还要求same-oracle计数等于193。CL183:21 所写“迁移均值与种子1 H̄”没有覆盖这些绑定，也没涵盖另一颗种子的自迁移 H̄。仅换目标均值仍不能运行；即使另外绕过输入SHA，也会保留旧标签/计数判据。不能把这种不完整替换当成已适配的原样执行。原代码还检查 tied maxima=0；种子1是否满足是未来数据事实，本报告不猜。

**E-A3（B6）**：`cl178_b6.py:341–345` 的必需输入包括 cache、ledger、unitraj-root、bound-json、provenance、scorer等，不止checkpoint；`run:317` 无条件调用 `reconcile(egorows,a.window_table)`，后者 `:210` 立即打开该文件；失败前可能已经写出 records.csv，但尚未写出 `SUMMARY.json`（:332）。这里应当使用含 `S0_top1`/`S0_min` 的**描述量窗口表 `window_quantities.csv`**，不能误用打分器列名为 `J_S0_mm`/`minADE_S0_mm` 的 `windows.csv`。CL182 §3 正确要求换成本颗窗口表，而 §4 的“只依赖checkpoint”漏掉此依赖。CL167的打分/描述量实际是CPU步骤（REPORT:7），并非“另一张卡”本身能解除文件依赖。

**E-A4（省略的输出）**：CL169 REPORT:43–48 列出 CL155 六表、CL158 三表；§2起给两种读法结果。CL182:20 明确排除这些事后分析。CL169的store被保留，给CL173的pw来源也已接上，不能把“未跑两批分析”误报成“缺少pw或不能生成标签”。

草稿之间的实际数据依赖为：CL181最终checkpoint→无标签账本/核验→门→审查；CL182打分→门对账→描述量窗口表，打分之后生成store；B6最终对账依赖描述量窗口表；CL183 §1依赖打分，§3依赖store/窗口量，§4同时依赖§1和§3；Δ依赖三颗S0汇总；切片依赖seed1打分+store，三份切片均有效后才能组装。CL183本身按1、2、3、4、5顺序执行满足B7前置，但§4所述对账依赖清单不完整。

### 4.3 补充派发、真值访问与v1.1：乙类差异的限定

| 项目 | 精确差异与已执行依据 | 分类 |
|---|---|---|
| 243读取范围 | CL181:16列terminal、lineage、stderr尾、一个ckpt；:27又要求243训练源码绑定。CL166 REPORT:23明确lineage没有源码清单，实际读job payload；CL165还读step_log算末epoch loss。CL181:14给出了config路径，但未明确将其及所需日志加入:16文件范围。允许tail等命令与允许哪些文件不完全是同一概念，存在文本范围歧义；本机C1/运行记录已有源码证据，不是已证实源码不同。 | 乙，读证据/操作范围，不推断权重变化 |
| CL167包装测试 | CL182:9继承Supplement01:14–17的seed2回放；CL182:33又禁读seed2/3结果，仅B6均值例外。种子3实际做过此测试，8/9文件相同、第9仅时间戳；旧包装脚本不是漏掉了。 | 乙，验收范围冲突；没有据此认定科学输出变化 |
| scoring访问记录 | CL182:13“一条”；CL167 REPORT:227实际打分与描述量分开各读一次，另有seed2测试；CL182:18最多解决store与§1之间的共读/两次记录，未说明§1自身两个读取。 | 乙，记录条数不足以证明只读一次；用途仍scoring |
| store共读 | cl169_store是独立真值读取路径；草稿允许不能共读时如实记录两次，因此未强行要求未实现的共享内存机制。 | 乙，来源值由逐动作等值核验约束 |
| B6访问 | 原CL178既读ego也读非ego；代码purpose=scoring，访问备注B6。草稿“非ego访问”不是代码仅取非ego的证明。 | 乙，访问描述粒度 |
| B6重复核验 | CL178 REPORT:83为预检、run1、run2、逐字节比较；CL182:24“照CL178”与:35“不重跑”未区分预先规定的两次验重和结果后改定义重跑。 | 乙，验收次数文字冲突，无已知数字改变 |
| CL173补充01 | 真实流程用store取pw、每种子切片、三系统组装、真实标签独立解锁；CL182/183已经接上，不应按最初缺pw的派发判断。 | 乙，已继承实际修订 |
| v1.1 / CL175 | CONVERTER_BINDING:33仍列CL173的labels.py `20be73b6…dc2fc`；CL175 REPORT给修复版`8aaa2dfd…ae22`，diff只改读一次表头及真实表第一维须3。CL183引用的是转换/组装代码，且:28不读表运行策略；assemble自行写表头，不调用受修复的open_label_table。两份v1.1不能混称同一SHA，但本阶段无数值影响。 | 乙，后续读表版本不在本次执行范围 |

## 5. 丙类：本机证据止点及具体服务器文件

本表只是回答任务要求的缺失证据位置，**本次没有读取这些服务器文件，也没有要求执行额外测试**。

| 编号 | 本机不能确认的事实 | 服务器和具体文件 | 能判定的内容与边界 |
|---|---|---|---|
| T-C1a | seed1最终是否正常结束、是否后来重启/续训 | **243** `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/job/terminal.json`；`/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/RUN_LINEAGE.jsonl` | finished/100 epochs、run_start数量、prev链、resume_origin、最后checkpoint路径和SHA。不能由11-14的79epoch快照替代未来终态 |
| T-C1b | seed1当前分支最终结束记录、末epoch及完整曝光 | **243** `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/runs/067089d59cd14d7d871774d6019af63a/run_end_record.json`、同目录`step_log_rank0.jsonl`、`exposure_rank0.jsonl`、`run_events.jsonl` | 是否无controlled stop、末epoch5515步/尾40、曝光与manifest/学习率一致、实际配置/事件有无变化。若最终lineage出现新run_id，应按它的明确路径读，不猜新ID |
| T-C1c | seed1最终epoch100实物及搬运后绑定 | **243** 当前分支预期文件 `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/checkpoints/epoch=100-b067089d59cd14d7d.ckpt`；**241** 预定副本 `/home/thsxw/cl131/formal_s20261006/ckpt/epoch=100-b067089d59cd14d7d.ckpt` | 名字由已见lineage branch_id推得，**本机未确认存在**，最终必须以lineage的checkpoint_path为准；逐跳SHA是否相同、实际使用是否100epoch |
| E-C1a | seed1实际无标签产物是否绑定正确checkpoint和代码 | **241** `/home/thsxw/cl131/formal_s20261006/ledger/HEADER.json`、同目录`LEDGER.jsonl`；`/home/thsxw/cl131/formal_s20261006/code/bound_seed2.json`（继承CL165目录布局） | checkpoint/source/cache绑定、2915窗及动作索引；动作逐项身份需HEADER/索引指向的分片。这里是草稿预定布局，未声称已经生成 |
| E-C1b | seed1门实绩是否通过及matched对账来源 | **241** `/home/thsxw/cl131/formal_s20261006/gate/GATE_RESULT.json`（继承CL166 `s_a2.sh:17` 的实际布局）；CL181交付`REPORT_CL181.md`/逐窗S0文件及SHA清单 | 门两项统计、可计算性、共同子集和后续打分的精确对账目标；不以seed3的297.252…/121.735…冒充seed1值。CL166报告中的`results/`是本机交付路径，不应附到远端gate路径上 |

CL182/CL183尚未固定全部新子目录与seed1产物SHA，因此未来打分/store/B7/三系统表的“实际文件在哪、是否通过”只能由各自交付的SHA清单指向；本机没有足够事实填成已存在的绝对路径。本次甲 E-A1～E-A3是源码与派发可确认的执行条件问题，不依赖偷读这些未来结果。

证据能力边界：共卡 `disturbed` 是进程观测及继续/披露策略，不是数值被改的证据；现有记录支持“没有因此改变参数/切换训练路径”，不提供无扰动的反事实模型。读取日志能核运行事实，不能凭一个文件证明反事实权重逐位相同。同样，未保存的seed1正式init state不能从T8文件恢复为已知事实。这两点不被包装成能靠补读某个并不存在文件解决的丙项。

## 6. 乙类清单（每项一行）

- B01：rev11实际数据种子等于模型种子，没有新增NumPy重置；登记允许的种子与顺序不同。
- B02：rev11路径映射、GPU bus验证、预算后端、空间地板、日志与运行身份变化。
- B03：rev12未进入三次正式训练，相关代码/模板/测试变化不影响这三次模型。
- B04：三次16项UniTraj/配置绑定、18项依赖源码绑定一致；入口源码版本分别正确绑定。
- B05：100epoch、batch128、Adam、LR/scheduler、grad clip、32-true/medium、确定性开关一致。
- B06：workers4及其他加载设置一致；与T8/v2差异由三颗种子共同采用。
- B07：重排根物理布局与旧SHA不同，但已存逻辑等价/身份记录通过；三次同20根内容绑定。
- B08：243→139→241及首根直接搬运的路径差异；最终40/40校验一致，未完成旧副本已替换。
- B09：按记录共卡扰动只继续/披露，没有改批大小、优化器或已完成两颗种子的训练长度。
- B10：最终epoch规则相同，种子2/3均实际采用100；seed1未完成实绩另属丙。
- B11：CL181中转checkpoint、选卡、合并无标签与门的派发；核心判据和门后停止规则一致。
- B12：CL181源码/末epoch日志所需读取与243只读文件名单的文本范围未完全对应。
- B13：CL182继承了CL167补充及wrapper；时间戳差异、seed2回放测试禁读冲突属于验收/记录。
- B14：CL182 scoring、描述量、store、B6访问次数/备注与实际读取路径描述不完全一致，用途定义未变。
- B15：CL182 store与打分等值、动作顺序核验已包含；pw来源没有遗漏。
- B16：CL178预定的两次验重与CL182“不重跑”文字未区分；B6计算定义及batch128保持一致。
- B17：CL183的三种子B2、Δ、算术平均和真实组装是在三颗到齐后才定义/执行的既定共同输出。
- B18：CL172代码支持seed参数；CL173转换器支持系统参数，核验/三份切片及来源SHA路径已接上。
- B19：CL173/CL175 v1.1读表器版本不同，但CL183止于生成表、不运行该读表器或策略。
- B20：已核草稿显式SHA均匹配；报告拆合、输出新目录与文件名本身不改变数值。

## 7. 本机核验附表

以下附表由本次审查脚本从留存证据和实测SHA生成。它们不执行任何训练、评分、张量重算或服务器命令。

### 7.1 草稿显式 SHA 与间接代码绑定核对

显式引用12项、间接清单/转换器/配置7项均匹配。缩写SHA只按明确给出的前缀/后缀核对，不把它当完整64位；下表给出本机完整值。服务器上的H5、checkpoint及大型结果仅引用已有核验记录，没有声称本次重算其SHA。

| 文件 | 引用值 | 本机 SHA-256 | 结果 |
|---|---|---|---|
| `cl165_seed3_formal_labelfree/REPORT_CL165.md` | `0969b912…40cc` | `0969b912ecdc1455b16a81024e07fbffac5948eba27c252abe45c5c52c6440cc` | 乙，相符 |
| `cl166_seed3_usability_gate/REPORT_CL166.md` | `509871de…03e9` | `509871dea324d926bbdc0ed2a06dc5a32dbde05e077f6f9d26ced1e2bd3a03e9` | 乙，相符 |
| `cl167_seed3_scoring_and_descriptives/REPORT_CL167.md` | `206ef91b…8e35` | `206ef91b27ddb77fc5112517101221cedcf5990b01cf0a4b4fde56496b928e35` | 乙，相符 |
| `cl152_seed2_oracle_descriptives/cl152_desc.py` | `072fa085…` | `072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59` | 乙，相符 |
| `cl167_seed3_scoring_and_descriptives/cl167_wrap.py` | `cb7b0d38…` | `cb7b0d3826419ab6ecf28a53c1ec11a700c3cd76510d43f2b08fc5fa3b5668c4` | 乙，相符 |
| `cl178_b6_ego_vs_nonego/cl178_b6.py` | `ad152d17…` | `ad152d17a84eff6983999817a932c8e1cc4f05a0f99ed749408f31a296bba495` | 乙，相符 |
| `cl172_additivity_and_cheap_estimators/cl172_sampler.py` | `e4afc1bb…` | `e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08` | 乙，相符 |
| `cl172_additivity_and_cheap_estimators/cl172_analysis.py` | `60965bf6…` | `60965bf642cfe674b2268a7f3ab4c124f09b9b0658bae2557cbe2172f7ee6b0f` | 乙，相符 |
| `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_06.md` | `a4c6ea02658b71235dac9a874181b68ae86903753c13e86f16faae764adaf3d0` | `a4c6ea02658b71235dac9a874181b68ae86903753c13e86f16faae764adaf3d0` | 乙，相符 |
| `cl176_cross_seed_additivity/cl176_cross.py` | `20dabc5a…` | `20dabc5ac06602f08116a4d72be4981822ed92b9020c1e6b46f78057f0abfc0d` | 乙，相符 |
| `cl173_label_converter/CONVERTER_BINDING.md` | `69ba3bd8…` | `69ba3bd8fe64cb1b0ff0ade56685effc6d8e1f50daaa7e88fb54d065432c2acb` | 乙，相符 |
| `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd` | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd` | 乙，相符 |
| `cl168_cross_seed_s2_s3/cl168_cross.py` | `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902` | `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902` | 乙，相符 |
| `cl169_seed3_posthoc_replication/cl169_store.py` | `cfdd44d38d3f333d6e9de1602de4deee549ecbe1ae4d3cc7f5da5dd26914c959` | `cfdd44d38d3f333d6e9de1602de4deee549ecbe1ae4d3cc7f5da5dd26914c959` | 乙，相符 |
| `cl172_additivity_and_cheap_estimators/cl172_run.py` | `33310765ebf7c760e2b43209b7cb0bfe3d36da2ecc7dd99a6413ca333a78c449` | `33310765ebf7c760e2b43209b7cb0bfe3d36da2ecc7dd99a6413ca333a78c449` | 乙，相符 |
| `cl173_label_converter/code/cl173/convert.py` | `42e191d5d361abc8daef513d86e70f150009be4e76df1305f6ef87c58e643233` | `42e191d5d361abc8daef513d86e70f150009be4e76df1305f6ef87c58e643233` | 乙，相符 |
| `cl173_label_converter/code/cl173/assemble.py` | `abf4168400a9d90d2f6c3f0b5b654513c6a89911fe413c02e0bb502c3665aec1` | `abf4168400a9d90d2f6c3f0b5b654513c6a89911fe413c02e0bb502c3665aec1` | 乙，相符 |
| `cl173_label_converter/code/cl173/common.py` | `429a7af0e7da0a8430cf51a9e392b1d2b1341923e165e4fc03bc042372a11c50` | `429a7af0e7da0a8430cf51a9e392b1d2b1341923e165e4fc03bc042372a11c50` | 乙，相符 |
| `readonly_consumer_binding_20261026/originals/project/unitraj/configs/method/autobot.yaml` | `df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82` | `df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82` | 乙，相符 |

### 7.2 三颗种子共同的模型/配置源码绑定

来源为C1、C2、C3的同名字段，逐项相等；表中SHA是三次共同声明并由入口核验的绑定值。这里没有将依赖入口文件的SHA扩大解释为全部二进制库相同。

| 绑定文件 | 种子1 = 种子2 = 种子3：SHA-256 | 判定 |
|---|---|---|
| `unitraj/configs/config.yaml` | `d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b` | 乙 |
| `unitraj/configs/method/autobot.yaml` | `df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82` | 乙 |
| `unitraj/datasets/__init__.py` | `0e80f3215659857ea89608bbacfd5a1917e890d8a0bd28997efea3eaac065485` | 乙 |
| `unitraj/datasets/autobot_dataset.py` | `620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41` | 乙 |
| `unitraj/datasets/base_dataset.py` | `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3` | 乙 |
| `unitraj/datasets/common_utils.py` | `f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a` | 乙 |
| `unitraj/datasets/types.py` | `ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850` | 乙 |
| `unitraj/models/__init__.py` | `b9f44e55ab7cf669c2e82d8c6d28092249593f34503b45c56cb9b4eeacb7e120` | 乙 |
| `unitraj/models/autobot/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 乙 |
| `unitraj/models/autobot/autobot.py` | `ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431` | 乙 |
| `unitraj/models/base_model/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 乙 |
| `unitraj/models/base_model/base_model.py` | `86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65` | 乙 |
| `unitraj/train.py` | `0deb418f88847c1cddd04e630124f66c94b258787a1009842f6a2ff8d2fa03e3` | 乙 |
| `unitraj/utils/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 乙 |
| `unitraj/utils/utils.py` | `a1e36373ad8509ecbf40999323375c9ecc7017962d60b7f7fd197a3d0ad0523a` | 乙 |
| `unitraj/utils/visualization.py` | `55b79348239c39584f79ebde3be220ab4757c659ffe7ec919da517e94c97fe80` | 乙 |

### 7.3 三颗种子共同的依赖源码绑定

来源为C1、C2、C3的同名字段，逐项相等；表中SHA是三次共同声明并由入口核验的绑定值。这里没有将依赖入口文件的SHA扩大解释为全部二进制库相同。

| 绑定文件 | 种子1 = 种子2 = 种子3：SHA-256 | 判定 |
|---|---|---|
| `lightning_fabric/connector.py` | `20029e057d725d42c0daf57ac16d7ac9c24c8a39f08cdeaa1f28a30817a6452d` | 乙 |
| `lightning_fabric/plugins/io/torch_io.py` | `40c114cad1c1c829f51d4fff9626fb7777875bfc671dd64d1c17681acab9f45c` | 乙 |
| `lightning_fabric/plugins/precision/precision.py` | `80c1b205dbdf888fa3ca6fd45dbb82f096165f91007efed8d2430651aa6897a6` | 乙 |
| `lightning_fabric/utilities/data.py` | `7cb74d78e5ea1ae3753ce7d78f88a833d743dc67c5230f93a5c91753905ffcb9` | 乙 |
| `lightning_fabric/utilities/seed.py` | `0e89e77a8f6a0e1718c84c417bfed22bb8932eb26d89165dd3bf9badb03dee00` | 乙 |
| `pytorch_lightning/callbacks/model_checkpoint.py` | `1762212dfbbe68b67e8d0edc698441c31133d0eae7489518002c4a57416a6798` | 乙 |
| `pytorch_lightning/plugins/precision/precision.py` | `9651372ff90383370474c5d0a8c3d0cbff7c19c7fb50608126e71da2cb731c70` | 乙 |
| `pytorch_lightning/strategies/single_device.py` | `c5448852fb1f7db40b100f295cf55d7b9dbc4f2cfb445d1629f4d44a4be57c48` | 乙 |
| `pytorch_lightning/strategies/strategy.py` | `15878959a9d552a5f15fe9ee0cba7ceac65bbf42ffdeef4bd2b6b42d848c1426` | 乙 |
| `pytorch_lightning/trainer/connectors/accelerator_connector.py` | `ec39fac7ea9597a638d982123cdb442494866728b227ea91b70ce304712c702e` | 乙 |
| `pytorch_lightning/trainer/connectors/callback_connector.py` | `e4f2e44de24ebd017a9ead8dd9c0ca33799d31ae7f8a6d4fb3359cbea888afeb` | 乙 |
| `pytorch_lightning/trainer/connectors/checkpoint_connector.py` | `db5f27d87dca3a8db777dfb2ecfb4bce2e763128d6c53663a0916e92b6b76a80` | 乙 |
| `pytorch_lightning/utilities/data.py` | `9da7c23ff296f47ffcce86698788414d3ed7176460beec1a802d38294af5ad39` | 乙 |
| `torch/optim/adam.py` | `7e5c8482c91b88e355a8bdf1d4b1930e8d961fb99f00c2179946b164a03652b6` | 乙 |
| `torch/optim/lr_scheduler.py` | `e5618b99182cb3fcbf6155e5b6f00fd471a0933272db098c375bdb90a64b2084` | 乙 |
| `torch/serialization.py` | `ce5bc5ca6a8faa2b5aee2c72ff1f1d4b02c2a2d82e96886de74ae9fc436a7f67` | 乙 |
| `torch/utils/data/distributed.py` | `95866f953c4d71f5b9cac5d6dafbea641c14de760cca69a2ddde39ff768d73b2` | 乙 |
| `torch/utils/data/sampler.py` | `817f818a4897f0c12569aa88edb951c3d9912cc20b4a47d62bff3b70cadf1ac5` | 乙 |

### 7.4 全部入口源码的差异覆盖

| 文件 | rev10→rev11 | rev11→rev12 | 本次实际分类 |
|---|---|---|---|
| `compare_runs.py` | 相同 | 相同 | 乙（实际路径） |
| `entry_budget.py` | 改变，见§3逐处表 | 相同 | 乙（实际路径） |
| `entry_checkpoint.py` | 相同 | 相同 | 乙（实际路径） |
| `entry_config.py` | 改变，见§3逐处表 | 改变，见§3逐处表 | 乙（实际路径） |
| `entry_determinism.py` | 相同 | 改变，见§3逐处表 | 乙（实际路径） |
| `entry_env.py` | 相同 | 相同 | 乙（实际路径） |
| `entry_launcher.py` | 相同 | 改变，见§3逐处表 | 乙（实际路径） |
| `entry_ledger.py` | 相同 | 相同 | 乙（实际路径） |
| `entry_lr_adapter.py` | 相同 | 相同 | 乙（实际路径） |
| `entry_samples.py` | 改变，见§3逐处表 | 相同 | 乙（实际路径） |
| `entry_stop.py` | 相同 | 相同 | 乙（实际路径） |
| `entry_verification.py` | 相同 | 相同 | 乙（实际路径） |
| `landlock_shell_candidate.py` | 相同 | 相同 | 乙（实际路径） |
| `ledger_migration_l2.py` | 相同 | 相同 | 乙（实际路径） |
| `lineage_check.py` | 相同 | 相同 | 乙（实际路径） |
| `settle_held.py` | 相同 | 相同 | 乙（实际路径） |
| `tpack_compare.py` | 相同 | 相同 | 乙（实际路径） |
| `train_entry.py` | 改变，见§3逐处表 | 改变，见§3逐处表 | 乙（实际路径） |

### 7.5 20根旧/重排内容绑定与传输核验

每行均满足：三次launch的root_id、重排H5 SHA、file_list SHA、计数相同；传输期望清单相同；139与241各两文件OK；逻辑等价记录通过，所引两份证据文件SHA匹配。完整布尔项见DATA_BINDING_CHECKS.json。旧SHA用于等价关系，三次正式训练都绑定重排SHA。判定均为乙。

| root_id | 样本数 | 旧H5 SHA-256 | 三次共同重排H5 SHA-256 | 三次共同file_list SHA-256 |
|---|---:|---|---|---|
| `train-s02-batch-0001-autobot-full` | 15772 | `0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486` | `80b83101e3b55f547a9bfa4750fc53b9fda1d9de6e725d9a0a5845bb91afa7d6` | `afd48d7c783d9f1111bb53b5681a2627c7487807ec4f84a665a612ca95bb9861` |
| `train-s02-batch-0002-autobot-full` | 37292 | `38ed09cc00e794cb1986c3a13587528a871bcabbe222d9012940e562da60a947` | `72d32ec75d5c551933ae5b660aa2af0ab41a25d1ac065d64b785c6abd3bd37ae` | `ae3ac09814fa379554229a42cae2d1d1565cc62874f74ec3fb5944a160150f95` |
| `train-s02-batch-0003-autobot-full-r2` | 37194 | `60718cd2d57408239337ff39e9febc63224de95c7ab81712c61fdfb0965ebcaf` | `2f426232db0a7c74725ed40d664f40e8a1197c546cdf83d271a451dc173185d5` | `417a0912a6fa581dddd68497a4490abb983ddc7d9bdf98e0b6e738c1a0361f8e` |
| `train-s02-batch-0004-autobot-full` | 33900 | `19e8ae355554d9c5b461841056af5414a744f1b5f8453eaca19989483d9920e8` | `012dea094aca338a051c0031023c4e9f8955674fa117456175095d523ac8e34e` | `32f2a5c2f1ec3e750aeed1378616034cc4b49da9f3495f99de58cfaa3742d54d` |
| `train-s02-batch-0005-autobot-full` | 34287 | `12e6bf9a6784efe83833bba313e19f2e6c03fbc1331ccb97f70f9908d5881b5d` | `ade78ece409b9cc571fd3f7600d30d4647cd8a6235199145f709d394a1848643` | `4b411b93906d101f097df27f7780a1a9cf8acae35f38be4e837f52566eeb3a58` |
| `train-s02-batch-0006-autobot-full-r2` | 41600 | `6949ea9a724f3640162f4eeff399ef47fbe067e3d43e87109a670fed048aca1f` | `ccfe9d419152ada1759e87f5f6eba1292021711d806027ac74f8add8ebd35468` | `d322c55f7a09641c96114b50dc7728b17645846cdcc516b4def0f842ec51e980` |
| `train-s02-batch-0007-autobot-full` | 38063 | `5d446292ce0b3f89aeb071783a497c9bae90d4e205fe5d4a69f78838947716fd` | `c6cb92d4edb8c69ed7bc82e49e5a8591296b5fee384915a291a4d8632a7e13af` | `de52a9c78cccdf943becacc50deea0ed08bbcd8afdaa27b725ebf437261e2770` |
| `train-s02-batch-0008-autobot-full` | 33590 | `1ed3a76415789c4c9e6076250f359c291c4a6f20c70e3a0e84342df97b208e68` | `2835d44699be00a6a2243b9492c28c7c364f58d3699d1b6eaefd3be44d969f22` | `844b3c8892a9ef975df4ed687822dfef4afdbfca80b6ad145879a9a300c45aa3` |
| `train-s02-batch-0009-autobot-full` | 35485 | `2dcb76cd108caaabe79b2d69d59cb43ae702c12b23105cf011223aa3adb8af15` | `285779e6e695cf30fee04b1028ece0dd6062129904414837c9b721f65e3fd75e` | `2f4408e666212051ddfbaaacbf40e34ae1f51487aa4e771e221b18d698d5df1f` |
| `train-s02-batch-0010-autobot-full` | 35179 | `1a20998144a0f8da93486a31efb8d4d97c2810f0175deac5c60c45ab71635936` | `f2fc214d2268c0565112d4b72b6fd1e9b930da6484dc5e1bf36de26b7cb62129` | `2b73fd466b148534708a6a7c3f6f8407eb86d1a6fd7b44d29b9de502b7b64785` |
| `train-s02-batch-0011-autobot-full` | 34902 | `9355374a45d41a55bd33e9bd799b2451373ebba80c93b90cc7417bcc161c41e3` | `1e1b00715d7065ddf8a487c51eb869981c19881a7b45fdebef62185f52c94c31` | `1d8499847a40e7ca7e9367a9c4d32f4d5ead7f6ee234a61f4441d158659dfa97` |
| `train-s02-batch-0012-autobot-full` | 35005 | `a3a46426b2e636afa3afaa61926c0dc4628d69678d913f10b8c8028d9c30d335` | `9082e910aaf8e7667197ff688c5042883e0741e9f2131ddc138c3e01972bcc46` | `b52ae5f87c4d3c6e922c3dae778bc023e547ecb040bd5bd7073f6a6e50a8f31c` |
| `train-s02-batch-0013-autobot-full` | 33947 | `fec0a79cb911902fba6881650ded54025b76cc541f78bf15a2fce6b376511d08` | `d4b53f92e97ca9a304d2d82ecd7c2883dcd4c97e673342a5990801fe06aa98cd` | `89943762b285cd48e7a5dfa0134b50e4dd90dea38b7a8e33fbff00bfe79443e8` |
| `train-s02-batch-0014-autobot-full` | 35426 | `45c39bd1c8f052c40b7cd025c346efb2dfa7ae3b23bcc258ab836a0a0fed1699` | `2c1b30108d1147f225694b7363c6209fced2fefeef72ef328f8a661c481c2a49` | `a1c9d83c8df6b8b97ecc50aeebd888036cdb95e56e88a44fc20edb1f0ce50bcb` |
| `train-s02-batch-0015-autobot-full` | 43764 | `d38b6bbf30b4f2e5a80585b23cc323f1cc23b80a4df2e0290f8d9919dd6ec426` | `7a321a9b283d1d908ee2d9758f60c400e95548de994033fe45b017143bd16bbc` | `6584a9b056fcd985ad0d144d80a092d281612ab43c352bf3a83d5bcd628b44cc` |
| `train-s02-batch-0016-autobot-full` | 31464 | `2a1ab746d405d59e9707f5b43d71a12387b2762c9e9bf77b8e9dcaff9e60f80d` | `02c09b2e25da64245d96eab7bfa387d603f68eaac1b8a132a9aeb73d8696ed1e` | `fb3b35ec70152f04c5f788bd80dc499f189f32f7df27f2556a227450f93d0994` |
| `train-s02-batch-0017-autobot-full` | 42567 | `28bcd6ca64537fa3f3d6a2142aaf1d5adac68f517b90bb34b04491df4f85885b` | `c1e0face8077923c48224837bb296814995972c146982162697b4a8d49ee7b13` | `1f6a3cc55cc42d793e8a005dee031218e55be9f40828793e7ab033fb8e922d7c` |
| `train-s02-batch-0018-autobot-full` | 37754 | `94e1e48cf90cd4e1413ecfa5fba0962e13a45a51eed778a9610e82a618c7812d` | `6acac6ebb6f2f074061377ef2f1e6f3a0c997691175c3bc5161e5cea8ccf91c0` | `548fca47956d9928bc50a577283b7c344d63e2cc38a75a164d53aa1aaa981469` |
| `train-s02-batch-0019-autobot-full` | 37185 | `fbc77d8e5537520bab9b34bdfceb6a215d780034481aa07c6ee44ede267f8a2c` | `98df8edd1a43e3cfe919f1b1ff599f207b08df391837d8fc302cc4071fde3f50` | `d02532ea5f0c4fbdf45e2a4845e33104969cce2a491be0c42be841c3a838abe8` |
| `train-s02-batch-0020-autobot-full` | 31456 | `7d5f4be2715490cf938d573eddbf6d867988a0c0148c319fcd9a8fe435398d37` | `4096423baba3aba4e338bbefae07299171f00deeb6347f798a4303dada5ef544` | `03699ef4a8c53f7d2fd4575208d2347600cd6a54707f1f08e2c7f3b5252c0f52` |

合计：705,832；20根；139与241核验记录各40/40通过，文本一致。

## 8. 读过的文件清单（路径与完整SHA-256）

以下路径均相对于 `D:\Codex\2026-10-23\task-5\`。清单含完整读入后只显示局部行的文件及本次核对产物，共 190 个。未读取的原始H5、checkpoint、store或真值数组不在本清单。目录枚举不计为文件内容读取。

目录外引用依据：冻结稿与补充说明6由CL182/183明确引用；FORMAL_RUN_APPLICATION_v2与T8 runner由CL107等已读报告引用；readonly_consumer_binding下的模型由SOURCE_AUDIT_C1_P1表定位，method YAML由该源树及C1–C3的method_yaml绑定定位。其余来源均在任务允许目录中。

报告本身和READ_FILES.json是输出/索引，不自嵌SHA以避免递归；报告最终SHA另附于SHA256SUMS_CL185.txt及交付回复。

| # | 路径（T5相对） | SHA-256 |
|---:|---|---|
| 1 | `cl104_repack/evidence/repack_status_pilot/read_02/attempt_01/files/93b57b5e4a8b1686_train-s02-batch-0007-autobot-full.json` | `1ba0ae663f34b368ea9ff52f6b6b398f0c753c3ac9c924cd336140bac29d8475` |
| 2 | `cl104_repack/evidence/repack_status_pilot/read_02/attempt_01/files/dc0fbae2f89b23ab_train-s02-batch-0007-autobot-full.jsonl` | `a2fa9b5b76d8e812941288e7bbb2e37c598caf0a373dea62d50af57ca7a988d8` |
| 3 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/1a05ac0bd280637a_train-s02-batch-0004-autobot-full.json` | `3e234dea4176e4f42beec87a59872a72ae81f8c304a8f4a45e81c4ffc4818020` |
| 4 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/25ece56d41cd3938_train-s02-batch-0006-autobot-full-r2.jsonl` | `92fbe10f2637299f7f8329a3f3ccb9e3c49fbd1d9987fb374b71c78958d54312` |
| 5 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/38cae7d305f1fd2a_train-s02-batch-0005-autobot-full.jsonl` | `411dfd1f3efcadfb8d6b22bfefc22bc2569b8958d88eb5916102aeb19e116fd1` |
| 6 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/527c892d7d96a40f_train-s02-batch-0009-autobot-full.json` | `5caa779f2a1aeb54d8e842e9490c6ce1b0e2cd3fc54e125ead1bc536e817b33a` |
| 7 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/544f182b50202aef_train-s02-batch-0001-autobot-full.json` | `37af0fd9b1f389357380bab74bfaa8fed4de8c35afafaf6c79b094a3d52f1287` |
| 8 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/5e7668b89a8ae54a_train-s02-batch-0001-autobot-full.jsonl` | `3449f7b6b83bce1812eadc44d5618db0771731b8f496706093669ccdb328cfbf` |
| 9 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/61416f7b99a2dde0_train-s02-batch-0002-autobot-full.json` | `62bf401bbc6e987f8f31c9674e1ff4516d4f9f7ecf17bdd1b794144b72da1bb2` |
| 10 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/76c6d5198d346bac_train-s02-batch-0012-autobot-full.json` | `e0a29cc179b59896a8e1130bf4112fdeba22fc269b8ccfec28c2af304f4212c9` |
| 11 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/8ff066b12b326c52_train-s02-batch-0004-autobot-full.jsonl` | `af4896dd9bc4270ab0b3d2bd8b27b0487d07f600f795bfed7dce5c0088eba2dd` |
| 12 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/aacb9c61f3231e41_train-s02-batch-0002-autobot-full.jsonl` | `832e09f6ab863a54aaf7e982408c8026de81701070ae4241d023b06ed5335ab9` |
| 13 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/ba7619e5f2fc6148_train-s02-batch-0008-autobot-full.jsonl` | `a072b95447426921a5b440f9b4d5cab72bb4116b14676bd7f7275a8febf0ddae` |
| 14 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/c5aeb8140ed377d4_train-s02-batch-0003-autobot-full-r2.json` | `534712d4d4e9524d971710411b4712ec5e8a0abff0c40923edf9149042dd9f5b` |
| 15 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/c73d51f36333cc85_train-s02-batch-0011-autobot-full.json` | `125d56fe849fc079e1b9ca8c05b048911f268b268d35e529d81e80c554aa34bd` |
| 16 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/c9fc6b98ecdc9e2c_train-s02-batch-0005-autobot-full.json` | `183d63547db80ff12a77733beba961c6fc3d66892401d4e1171a3838eceb6276` |
| 17 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/ca766b113e48f52c_train-s02-batch-0009-autobot-full.jsonl` | `342123ca54e4a6f9eaf3eafa062a6417d81c5691b74c7cee39ce184380a83639` |
| 18 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/d9dab9ad65eb8ed6_train-s02-batch-0012-autobot-full.jsonl` | `4a8b4dab12076669b9033e8cb11d9571649252f7e2155df78e3c9bed91384044` |
| 19 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e0266450d82a41c9_train-s02-batch-0011-autobot-full.jsonl` | `2de5e072bcb8a69cd0318e0bdbc32896184ced3828657a8ee0ee1f74ca2bbdb6` |
| 20 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e5c817b0cefd5290_train-s02-batch-0003-autobot-full-r2.jsonl` | `d1a7e07ffd18bb8052e4f2abc7945a9b2c470a81be6cf0faa4ac270e6a55961d` |
| 21 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e6a29b6135e90b76_train-s02-batch-0006-autobot-full-r2.json` | `782be089af50db49095074d7860002736acac80ffedf9d91652b2dde8ec843d3` |
| 22 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/e760b516b2a2d288_train-s02-batch-0008-autobot-full.json` | `75394c193a942e4535fdbc3f7197d0dfa1753df7dbd75bdda6d8fda9eed24b73` |
| 23 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/f0b0dca1c0c0098e_train-s02-batch-0010-autobot-full.jsonl` | `46c6e31ec9039e1be8281d20d9eccb39a854f0c51f81cf544bde9aa038a2abed` |
| 24 | `cl104_repack/evidence/repack_status_rest/read_02/attempt_01/files/f29cb0ab473006d2_train-s02-batch-0010-autobot-full.json` | `db53c700617b0949f3144ced272658bfef0663a47aab45dd1c5d073d5de45729` |
| 25 | `cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/3479b7f81d47591c_train-s02-batch-0013-autobot-full.jsonl` | `261197c2ccb4a0f545712bc540f2c31a1b5fb0bc5364ee52643b1ffa250dce33` |
| 26 | `cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/443049e66a8936ca_train-s02-batch-0015-autobot-full.jsonl` | `bb6ff521ecc84480b1a089ade10c283c03c35ed3f3e5fc6dcaa620d4a192532a` |
| 27 | `cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/5a59d227c182b160_train-s02-batch-0014-autobot-full.jsonl` | `aae12d13da420093dc038b3535de4566365f8ddaff3c763944f0c6c438ecf9be` |
| 28 | `cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/78e6dc1eae202474_train-s02-batch-0013-autobot-full.json` | `4f86092aa3482a68d3f1efa0a380c0f4cbde9a34c045ed2f3e539802c04b3f43` |
| 29 | `cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/b2a110504df5afdc_train-s02-batch-0014-autobot-full.json` | `e1e5fac82aa5be5d2375b1429dbb59c4b79aae9da2e0e9291a9d72951bb774a8` |
| 30 | `cl104_repack/evidence/repack_status_rest/read_03/attempt_01/files/e5229adef56effd1_train-s02-batch-0015-autobot-full.json` | `9205caafdd8b36f159b17f080544d646bfbe5256b3d0eaa8280e6c5f17500aa7` |
| 31 | `cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/22fc0f3718a4577b_train-s02-batch-0016-autobot-full.json` | `a0b641753dbb9f86c8814ca53f85959f320e82ee9f9b1526c641a2ddec2921ba` |
| 32 | `cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/2f524ce73bdd45f7_train-s02-batch-0018-autobot-full.json` | `f53ebc6ce6460705562e3c33a51c6dc301dafb2857d4081fa97beb018554fb29` |
| 33 | `cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/826b685d3c2dc133_train-s02-batch-0016-autobot-full.jsonl` | `d344752c1cfcac3ac05443d1a4f467a2a1d37b3d073a519ed2de65d67d20d81d` |
| 34 | `cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/979697fee6117bdd_train-s02-batch-0017-autobot-full.json` | `006f32d8ceb687efb1f7977b5a416d114da7f19f4c067eb4d64f90ebbc341979` |
| 35 | `cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/f01cc27c93f3997c_train-s02-batch-0017-autobot-full.jsonl` | `a20e519cc8c9b2fdbccbb1f8d4d23cb5734172ab34c59d8eaf4352286ad7e3a2` |
| 36 | `cl104_repack/evidence/repack_status_rest/read_04/attempt_01/files/fc97a7a43f7b6297_train-s02-batch-0018-autobot-full.jsonl` | `08760c4c800fc166a6ff3797bba62c4ea3257a5e06933426cdec0e3df0261d77` |
| 37 | `cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/49e257abc30273f3_train-s02-batch-0020-autobot-full.jsonl` | `209f759e495c83287989d6012f24acd0361bb067740eca7940c5c5cc047fc68f` |
| 38 | `cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/629adefbc12f6d29_train-s02-batch-0019-autobot-full.jsonl` | `40f1e0782f4ce6c52b603059d697cae6acd62c0951744f55be98f6e209c58af7` |
| 39 | `cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/84be2510357ba6d7_train-s02-batch-0020-autobot-full.json` | `bf741b9b2c3d2dcbcfaeb77697cb6f0c06ae354cb09f0619590e8788cfba617d` |
| 40 | `cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/f4bc6522a6685ad8_train-s02-batch-0019-autobot-full.json` | `a59884788535e8a5c9f454d7ae53f0e4613aa7e6ebc9a1fcd655ef288a0d5457` |
| 41 | `cl107_formal_v3/CONFIG_DIFF_v2_TO_v3.json` | `d2607af4d1d56ebb1385f679b23dd7934e894cbf063d7fd8517409e3b2bfdf44` |
| 42 | `cl107_formal_v3/DEVIATION_TRAINING_ORDER_A.md` | `39b042474ea8cb7392ae67a6a7b3e58ddf82bae0474c62b20b9eb38b6d578146` |
| 43 | `cl107_formal_v3/EQUIVALENCE_TABLE.json` | `2e57cd44ec5094f799434932118caf3f5a0feb8787a7b61d69ee51df87986587` |
| 44 | `cl107_formal_v3/FORMAL_RUN_APPLICATION_v3.md` | `76c9d2b7bec542fe16eda6aae121794d7b5aa0ffa8833438ea8468d15fdb2480` |
| 45 | `cl107_formal_v3/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` | `d847c1c52ce26729a75586ca9dff9173c72518420ba790ece2ff2964e217eee6` |
| 46 | `cl107_formal_v3/SOURCE_AUDIT_C1_P1.md` | `e5fb79633da4089cceab2dcce6be680c69df0ad2ff05cab38ec90023705f6960` |
| 47 | `cl107_formal_v3/evidence/formal/attempt_01/PAYLOAD.json` | `e222075394798db547fcc7301914707e7dce61118f5cd9d7c99dc925828601af` |
| 48 | `cl107_formal_v3/evidence/formal/status_read_07/STATUS_READ_07_REPORT_FORMAL.md` | `0dc762db642d6acf56d20e5af36be86026bfa1e1e40382225b57bdbafb7c2c4f` |
| 49 | `cl107_formal_v3/evidence/formal/status_read_07/attempt_01/files/51723eab93894b36_run_record.json` | `18e1998ff25bff9ed7b8553ff600fe905a92b00c9b668c7af9efed0387002c8b` |
| 50 | `cl107_formal_v3/evidence/formal/status_read_07/attempt_01/files/68c59cfd026ff560_RUN_LINEAGE.jsonl` | `f4e0be7489b861383eb1dacb7e440dc784aeff5b1bcf91545b74c5200eb88c41` |
| 51 | `cl107_formal_v3/evidence/formal/status_read_07/attempt_01/files/FILE_NAME_MAP.json` | `81f0d4769646d15a404724bd567a3324f819498d4d14dbaf3a5e7ae975f52b6a` |
| 52 | `cl107_formal_v3/evidence/formal/status_read_07/attempt_01/files/d0fb4bcebd93d11d_formal-s20261006-v3.json` | `bbbec2defc9eb5fc98851074b2cf41d2f731335c3c10eb368a34fa44e8253b63` |
| 53 | `cl107_formal_v3/evidence/formal/status_read_07/attempt_01/files/e655736809d6ba2d_run_events.jsonl` | `e89e04807901e8b0aa7035fafda538947834de840e48dfac3082d42c6de60caa` |
| 54 | `cl116_transfer_243_to_241/REPORT_CL116.md` | `5e92a9e8ef72e49a1b63bb1d0b222be0253e7bcc1d56dbfcde3ec5839227120b` |
| 55 | `cl117_port_entry/REPORT_CL117.md` | `ec250405f81dc7eeb004d3b3b1dfecc1f3126854eb03e286791efa432c18cec3` |
| 56 | `cl117_port_entry/REV11_CHANGES_FROM_REV10.md` | `b07b319bbbc28b3885eb155631f5969414982b82372288ef81157cb276969daf` |
| 57 | `cl117_port_entry/rev11/src/compare_runs.py` | `9b7b89cae402987851f33df12a0b2bcf426bba74669db3a2a59cc420a390e5c5` |
| 58 | `cl117_port_entry/rev11/src/entry_budget.py` | `98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219` |
| 59 | `cl117_port_entry/rev11/src/entry_checkpoint.py` | `c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400` |
| 60 | `cl117_port_entry/rev11/src/entry_config.py` | `b76d053c8725f068c0e6c4022af6288f42412d81a385d31d651454abce8a5d6d` |
| 61 | `cl117_port_entry/rev11/src/entry_determinism.py` | `62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e` |
| 62 | `cl117_port_entry/rev11/src/entry_env.py` | `9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9` |
| 63 | `cl117_port_entry/rev11/src/entry_launcher.py` | `efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884` |
| 64 | `cl117_port_entry/rev11/src/entry_ledger.py` | `5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c` |
| 65 | `cl117_port_entry/rev11/src/entry_lr_adapter.py` | `eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0` |
| 66 | `cl117_port_entry/rev11/src/entry_samples.py` | `3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd` |
| 67 | `cl117_port_entry/rev11/src/entry_stop.py` | `6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9` |
| 68 | `cl117_port_entry/rev11/src/entry_verification.py` | `69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be` |
| 69 | `cl117_port_entry/rev11/src/landlock_shell_candidate.py` | `7533297d59b44c651ae344b257fef9d2be28d6cc1fdc4a6cc55bfc2a706fdd34` |
| 70 | `cl117_port_entry/rev11/src/ledger_migration_l2.py` | `77557266d5518f5bb443a846acd85715fc6a57995cc178dfce28b901fe03ae04` |
| 71 | `cl117_port_entry/rev11/src/lineage_check.py` | `71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66` |
| 72 | `cl117_port_entry/rev11/src/settle_held.py` | `601285c5e780a6b8646d6dc8dff287f99ecd2d48a591e1ccdb17ccd9bbccd767` |
| 73 | `cl117_port_entry/rev11/src/tpack_compare.py` | `5e651fa6a48e5019b8607dea4b29942bddaa9714c6dd43ec7a0837167dfe2fc2` |
| 74 | `cl117_port_entry/rev11/src/train_entry.py` | `a93c60108867f9b2309cca907f1f9205826f9a92f055a42a175f978b16f71592` |
| 75 | `cl118_transfer_243_to_139/REPORT_CL118.md` | `712a86e160492da0c903ed828b40326e361a89515d35f7a848e98148fa9dc80f` |
| 76 | `cl120_port_probe_241/REPORT_CL120.md` | `1cc430b63fc6a5f4dd891ef171d959ccf878fc2ec816f2bc7aceb673cdac558b` |
| 77 | `cl121_trainspeed_241/REPORT_CL121.md` | `6cd951c48b74c9819439ab077b56c7d90904780ad47097292a458ec13db08fd4` |
| 78 | `cl123_seed2_139_prep/INIT_DIAG_CROSSHOST.md` | `0c7beb94815a4b3a60bdf872f3a965f82d638b9c8dc08bde73c7beb8068f7eac` |
| 79 | `cl123_seed2_139_prep/REPORT_CL123.md` | `a1f9935ffa2a3c1faa577d76dfd97f1183808967f0bdcb6027fe0299be61d103` |
| 80 | `cl123_seed2_139_prep/evidence/verify_139.txt` | `a0723170c61c07c8f7480f502173a6fab84d7204ff92f1ac9713608d028e2fed` |
| 81 | `cl123_seed2_139_prep/rev12/REV12_CHANGES_FROM_REV11.md` | `e9ce938848bc14e50d81e192c2d6e79011bac221d07487b2dd51c8b2b65a4e4a` |
| 82 | `cl123_seed2_139_prep/rev12/src/compare_runs.py` | `9b7b89cae402987851f33df12a0b2bcf426bba74669db3a2a59cc420a390e5c5` |
| 83 | `cl123_seed2_139_prep/rev12/src/entry_budget.py` | `98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219` |
| 84 | `cl123_seed2_139_prep/rev12/src/entry_checkpoint.py` | `c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400` |
| 85 | `cl123_seed2_139_prep/rev12/src/entry_config.py` | `5b271ecb0f769a8dbd02740d981f3268a4cd81dba61b088ef1c6631e5c98ae0f` |
| 86 | `cl123_seed2_139_prep/rev12/src/entry_determinism.py` | `d798fb5f2d8329b000cafbe43d884e76d970cb8d6aab7c928a01a0c541e2ddb8` |
| 87 | `cl123_seed2_139_prep/rev12/src/entry_env.py` | `9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9` |
| 88 | `cl123_seed2_139_prep/rev12/src/entry_launcher.py` | `7b268b6037bba6f109924ded77a65579468cf600e5d13b4b310d8d5fb1c25dde` |
| 89 | `cl123_seed2_139_prep/rev12/src/entry_ledger.py` | `5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c` |
| 90 | `cl123_seed2_139_prep/rev12/src/entry_lr_adapter.py` | `eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0` |
| 91 | `cl123_seed2_139_prep/rev12/src/entry_samples.py` | `3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd` |
| 92 | `cl123_seed2_139_prep/rev12/src/entry_stop.py` | `6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9` |
| 93 | `cl123_seed2_139_prep/rev12/src/entry_verification.py` | `69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be` |
| 94 | `cl123_seed2_139_prep/rev12/src/landlock_shell_candidate.py` | `7533297d59b44c651ae344b257fef9d2be28d6cc1fdc4a6cc55bfc2a706fdd34` |
| 95 | `cl123_seed2_139_prep/rev12/src/ledger_migration_l2.py` | `77557266d5518f5bb443a846acd85715fc6a57995cc178dfce28b901fe03ae04` |
| 96 | `cl123_seed2_139_prep/rev12/src/lineage_check.py` | `71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66` |
| 97 | `cl123_seed2_139_prep/rev12/src/settle_held.py` | `601285c5e780a6b8646d6dc8dff287f99ecd2d48a591e1ccdb17ccd9bbccd767` |
| 98 | `cl123_seed2_139_prep/rev12/src/tpack_compare.py` | `5e651fa6a48e5019b8607dea4b29942bddaa9714c6dd43ec7a0837167dfe2fc2` |
| 99 | `cl123_seed2_139_prep/rev12/src/train_entry.py` | `ee9232b3a93241bcac444c5c28eaae78c16a7e8ae66c7d7426e0131a77e54fef` |
| 100 | `cl125_transfer_139_to_241/REPORT_CL125.md` | `87335d3dad046afd7382c9b3c4d123a0246aa1f3c6e57a5bc9347516ae4ec7d7` |
| 101 | `cl125_transfer_139_to_241/RULINGS_2026-11-10_1144_seed2_launch_values.md` | `b520a59641dd2132653beb1b3cad96936aaaf0925ab17385bcdc28df40c3ecb7` |
| 102 | `cl125_transfer_139_to_241/evidence/verify_241.txt` | `a0723170c61c07c8f7480f502173a6fab84d7204ff92f1ac9713608d028e2fed` |
| 103 | `cl125_transfer_139_to_241/tool/expected_h5.sha256` | `5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db` |
| 104 | `cl128_seed2_launch_241/REPORT_CL128.md` | `3ebd5cde6ec9eff5aee0faa6333b1a4c1deaf5743e8956c8b09e76ab8e99102d` |
| 105 | `cl128_seed2_launch_241/formal_241_corun/job_formal_local.py` | `a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533` |
| 106 | `cl128_seed2_launch_241/formal_241_corun/out/formal-s20261007-v1/formal_application.json` | `a344bc5c65dd7545d67adbfd5921d5a0bb53f0e0fd98a6a4af159214f2f1be21` |
| 107 | `cl128_seed2_launch_241/formal_241_corun/out/formal-s20261007-v1/job_payload.00000000_04_00.0.json` | `56daae5355d35f654032bd525fec45e1247ad3375f4d8d443ca917303945693e` |
| 108 | `cl129_seed3_launch_241/REPORT_CL129.md` | `b29ffc1e9f900ba5e0fed037385d810857e74a64fc5cb4b4965b41225183ee83` |
| 109 | `cl129_seed3_launch_241/formal_241_seed3/out/formal-s20261008-v1/job_payload.00000000_02_00.0.json` | `2a9fb6bedcdbdc093475e48be9de8ffe5b932b85ad8911b8df42ea39d71244ce` |
| 110 | `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_06.md` | `a4c6ea02658b71235dac9a874181b68ae86903753c13e86f16faae764adaf3d0` |
| 111 | `cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd` |
| 112 | `cl135_seed2_formal_labelfree/REPORT_CL135.md` | `0f5ac15aa2dfee736d65f3f20d948a76fdbc5445ab0cfb9ba13969dd08a5d974` |
| 113 | `cl149_seed2_usability_gate/PROMPT_CL149_seed2_usability_gate.md` | `d0117138a8d4869b49797b4bbda49aaf5fce154d096c5a323815a858f1277202` |
| 114 | `cl151_seed2_dev_scoring/PROMPT_CL151_seed2_dev_scoring.md` | `c6404a1bb699ae4b54ea257b8d280a8454309777c4e0fbbb17dfde8280883d5c` |
| 115 | `cl152_seed2_oracle_descriptives/PROMPT_CL152_seed2_oracle_descriptives.md` | `c2de109e8d444b71a08edab54837549f2c20464a45059bbdfefabab4ad54ff19` |
| 116 | `cl152_seed2_oracle_descriptives/cl152_desc.py` | `072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59` |
| 117 | `cl165_seed3_formal_labelfree/PROMPT_CL165_seed3_formal_labelfree.md` | `a8db802cfa11515da0d452bb1814afe3d3179ff93837ca70303261e888b63525` |
| 118 | `cl165_seed3_formal_labelfree/REPORT_CL165.md` | `0969b912ecdc1455b16a81024e07fbffac5948eba27c252abe45c5c52c6440cc` |
| 119 | `cl165_seed3_formal_labelfree/s1_check.sh` | `118b5f3c94475acbe03142309a5b22d3ede9f782aec27a0373ad7d49ebd8f8b7` |
| 120 | `cl166_seed3_usability_gate/PROMPT_CL166_seed3_usability_gate.md` | `82d69c4b6baf7c293d2bba1fcaedeb6eb3cdacd6667ca3d618e3287f3dc0862d` |
| 121 | `cl166_seed3_usability_gate/REPORT_CL166.md` | `509871dea324d926bbdc0ed2a06dc5a32dbde05e077f6f9d26ced1e2bd3a03e9` |
| 122 | `cl166_seed3_usability_gate/s_a2.sh` | `44f2f3587933388d67a5643ee43bcbd2c7de8f44bb7b782cceb015f258dde3e8` |
| 123 | `cl167_seed3_scoring_and_descriptives/PROMPT_CL167_SUPPLEMENT_01.md` | `464f639b305f7738a3b6e9b520cf7e8bfb69ec7321c1ededf815de791b38827d` |
| 124 | `cl167_seed3_scoring_and_descriptives/PROMPT_CL167_seed3_scoring_and_descriptives.md` | `3c4a33195ccb7d9ac6d1c07c1a5503ff74665a97994a3a541eb1fbf80c879d3f` |
| 125 | `cl167_seed3_scoring_and_descriptives/REPORT_CL167.md` | `206ef91b27ddb77fc5112517101221cedcf5990b01cf0a4b4fde56496b928e35` |
| 126 | `cl167_seed3_scoring_and_descriptives/cl167_wrap.py` | `cb7b0d3826419ab6ecf28a53c1ec11a700c3cd76510d43f2b08fc5fa3b5668c4` |
| 127 | `cl168_cross_seed_s2_s3/SHA256SUMS_CL168.txt` | `0f883c4dc7e04f802284999d2444e11648a8cd7615c7cf6613b72b400391209f` |
| 128 | `cl168_cross_seed_s2_s3/cl168_cross.py` | `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902` |
| 129 | `cl169_seed3_posthoc_replication/PROMPT_CL169_seed3_posthoc_replication.md` | `9fcfe0e026edfe702016a4baa672c01923fa5612be9036700116e34dc499d500` |
| 130 | `cl169_seed3_posthoc_replication/REPORT_CL169.md` | `6237b372d9bb1bb8b53d2c2cd3eb5179470082d918208ed40437fa72515556b8` |
| 131 | `cl169_seed3_posthoc_replication/SHA256SUMS_CL169.txt` | `f428b8565e4f2884707a4b0354cb4b34a7b9895e81b51e0b66248bb62ede38be` |
| 132 | `cl169_seed3_posthoc_replication/cl169_store.py` | `cfdd44d38d3f333d6e9de1602de4deee549ecbe1ae4d3cc7f5da5dd26914c959` |
| 133 | `cl172_additivity_and_cheap_estimators/REPORT_CL172.md` | `4e71e829470c9b4253ba96df60bed892b9f97afcad91fe2a237e70573ab0df83` |
| 134 | `cl172_additivity_and_cheap_estimators/SHA256SUMS_CL172.txt` | `853342a5fe3c208069753a18e65018f14efa5acc274f642dfa21ec304ebb8c7a` |
| 135 | `cl172_additivity_and_cheap_estimators/cl172_analysis.py` | `60965bf642cfe674b2268a7f3ab4c124f09b9b0658bae2557cbe2172f7ee6b0f` |
| 136 | `cl172_additivity_and_cheap_estimators/cl172_run.py` | `33310765ebf7c760e2b43209b7cb0bfe3d36da2ecc7dd99a6413ca333a78c449` |
| 137 | `cl172_additivity_and_cheap_estimators/cl172_sampler.py` | `e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08` |
| 138 | `cl173_label_converter/CONVERTER_BINDING.md` | `69ba3bd8fe64cb1b0ff0ade56685effc6d8e1f50daaa7e88fb54d065432c2acb` |
| 139 | `cl173_label_converter/PROMPT_CL173_SUPPLEMENT_01.md` | `f46fb12cdbd1fa2999f95fc630148b91f6d8c1936642046b1f742345202c9f40` |
| 140 | `cl173_label_converter/REPORT_CL173.md` | `b14fbb8e5fa46828bf47d9d2d28159cb8bcfff3f7d7ee48980e7297289354f9a` |
| 141 | `cl173_label_converter/code/cl173/assemble.py` | `abf4168400a9d90d2f6c3f0b5b654513c6a89911fe413c02e0bb502c3665aec1` |
| 142 | `cl173_label_converter/code/cl173/common.py` | `429a7af0e7da0a8430cf51a9e392b1d2b1341923e165e4fc03bc042372a11c50` |
| 143 | `cl173_label_converter/code/cl173/convert.py` | `42e191d5d361abc8daef513d86e70f150009be4e76df1305f6ef87c58e643233` |
| 144 | `cl175_v1_1_two_fixes/DIFF_v1_1_CL173_to_CL175.patch` | `c7e2288f8c37e0c05eda3424164d4a6f30240e52e2ad97b4e09255cdc1776cfe` |
| 145 | `cl175_v1_1_two_fixes/REPORT_CL175.md` | `b6bd0b60e6cf7876b87e5b7b52ae8fd6d413ca83e2a775e4ac947b0a214d5b5e` |
| 146 | `cl176_cross_seed_additivity/REPORT_CL176.md` | `076dcd28ae433d816763fad11a27c30fa8216846a1882cf2476ec64af2aae073` |
| 147 | `cl176_cross_seed_additivity/cl176_cross.py` | `20dabc5ac06602f08116a4d72be4981822ed92b9020c1e6b46f78057f0abfc0d` |
| 148 | `cl178_b6_ego_vs_nonego/PROMPT_CL178_b6_ego_vs_nonego.md` | `7e863dd85ab3512aba099bfda9e388aab4bf1a450c6fdda91a093a759b62973d` |
| 149 | `cl178_b6_ego_vs_nonego/REPORT_CL178.md` | `4d5ed9573bf6c1bce29da967a948c027e1f1261a7111aca80237b5824125945f` |
| 150 | `cl178_b6_ego_vs_nonego/SHA256SUMS_CL178.txt` | `2eca1ef6b2e33edc45190a4c3243cae71ebcf51ad5be5c5b0ed762be16d37f49` |
| 151 | `cl178_b6_ego_vs_nonego/cl178_b6.py` | `ad152d17a84eff6983999817a932c8e1cc4f05a0f99ed749408f31a296bba495` |
| 152 | `cl181_seed1_labelfree_and_gate/PROMPT_CL181_seed1_labelfree_and_gate.md` | `436ebd72fd6fb2024b312443d58190b4b238bb02fff6d5180169bc187a08144f` |
| 153 | `cl182_seed1_scoring_store_b6/PROMPT_CL182_seed1_scoring_store_b6.md` | `9631e3f921e5ce7a3d5263f66469dd92625d0d8b5163a51097904cc81a6f05e6` |
| 154 | `cl183_seed1_cross_seed_and_slices/PROMPT_CL183_seed1_cross_seed_and_slices.md` | `a0de08a674a5ba25269fb7b7ea42da1d08278ff5d55bb9fe8b4743f39dc9f7bb` |
| 155 | `cl185_seed1_consistency_review/BINDING_COMPARISON.json` | `ba8b302d6ccad0249418cd57e91b1f822315dc1d033a6308d7fe0e175a652e3d` |
| 156 | `cl185_seed1_consistency_review/DATA_BINDING_CHECKS.json` | `de01a615d148ae40e2c1fe76d20a6f2be8542c3e958a7d6ddab5a6c9de3001b7` |
| 157 | `cl185_seed1_consistency_review/ENTRY_BINDING_CHECKS.json` | `9ffa183302568a21562803831e0511b6658bb4bcfe1efa06ee96d4e3dece4665` |
| 158 | `cl185_seed1_consistency_review/ENTRY_DIFFS.diff` | `8d54e4c77836a95c175abeaad7e39256512be3d48cc240357bd21f8742761803` |
| 159 | `cl185_seed1_consistency_review/EXTRA_SHA_CHECKS.json` | `dec4f9d313a580cfa473c6b45916c0d2529c6eb77fa7f58fdcdee4a7b68adf58` |
| 160 | `cl185_seed1_consistency_review/PROMPT_CL185_seed1_consistency_review.md` | `b743a7c6606494bb5e0a027d28f721d798b7e6aa729839578e70e6bf9ab2e033` |
| 161 | `cl185_seed1_consistency_review/REFERENCE_SHA_CHECKS.json` | `60914d09b2c8b4695ed1be90e759991423aa642ef774871f655b56f3a234af57` |
| 162 | `cl185_seed1_consistency_review/RULINGS_2026-11-14_1612_1617_four_tasks.md` | `e1613358001807739d57d79a849936c6ea5af3237d2ba404e964502ba35ee1de` |
| 163 | `cl185_seed1_consistency_review/audit_local.py` | `434a22523aeab3999862f574934826907758971d6d296bd59f05580414d20310` |
| 164 | `cl185_seed1_consistency_review/check_data_bindings.py` | `79d16dc216b3f1f67ebf7a47d96ad105834518004b563091dcb2257a0444ccf4` |
| 165 | `cl185_seed1_consistency_review/check_references.py` | `b32685a09d7dee304dbe9665e02d55a4fabc3e9655d8ec75972ef80dc56c0674` |
| 166 | `cl185_seed1_consistency_review/compare_bindings.py` | `c66d2b4eb7d30aa2877a4ee3e29354c26936dae103e8c3560784703ea5b8ecb9` |
| 167 | `cl185_seed1_consistency_review/finalize_report.py` | `1bb49b2278e6d3384d9b359f91600165df9de099eb266dd5e96154c6170c962c` |
| 168 | `cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md` | `943b222c44dcd980ab211456584a2e6970cb4f155de421428c3e92f317cea9a3` |
| 169 | `cl98_server_test_d0_tools/cl99_formal/rev10/src/compare_runs.py` | `9b7b89cae402987851f33df12a0b2bcf426bba74669db3a2a59cc420a390e5c5` |
| 170 | `cl98_server_test_d0_tools/cl99_formal/rev10/src/entry_budget.py` | `54f8e14aa1e5c7351a5028882a961351ca66ecddae17c3916f1804de0e58fadf` |
| 171 | `cl98_server_test_d0_tools/cl99_formal/rev10/src/entry_checkpoint.py` | `c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400` |
| 172 | `cl98_server_test_d0_tools/cl99_formal/rev10/src/entry_config.py` | `64a30feda386013f578d4cc7db5f25b2eacb790ede8699717bd9081865fdc55b` |
| 173 | `cl98_server_test_d0_tools/cl99_formal/rev10/src/entry_determinism.py` | `62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e` |
| 174 | `cl98_server_test_d0_tools/cl99_formal/rev10/src/entry_env.py` | `9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9` |
| 175 | `cl98_server_test_d0_tools/cl99_formal/rev10/src/entry_launcher.py` | `efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884` |
| 176 | `cl98_server_test_d0_tools/cl99_formal/rev10/src/entry_ledger.py` | `5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c` |
| 177 | `cl98_server_test_d0_tools/cl99_formal/rev10/src/entry_lr_adapter.py` | `eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0` |
| 178 | `cl98_server_test_d0_tools/cl99_formal/rev10/src/entry_samples.py` | `24295974a598970de1109a2dc9f94d517c6b73841a5a55cc64399cee468f5452` |
| 179 | `cl98_server_test_d0_tools/cl99_formal/rev10/src/entry_stop.py` | `6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9` |
| 180 | `cl98_server_test_d0_tools/cl99_formal/rev10/src/entry_verification.py` | `69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be` |
| 181 | `cl98_server_test_d0_tools/cl99_formal/rev10/src/landlock_shell_candidate.py` | `7533297d59b44c651ae344b257fef9d2be28d6cc1fdc4a6cc55bfc2a706fdd34` |
| 182 | `cl98_server_test_d0_tools/cl99_formal/rev10/src/ledger_migration_l2.py` | `77557266d5518f5bb443a846acd85715fc6a57995cc178dfce28b901fe03ae04` |
| 183 | `cl98_server_test_d0_tools/cl99_formal/rev10/src/lineage_check.py` | `71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66` |
| 184 | `cl98_server_test_d0_tools/cl99_formal/rev10/src/settle_held.py` | `601285c5e780a6b8646d6dc8dff287f99ecd2d48a591e1ccdb17ccd9bbccd767` |
| 185 | `cl98_server_test_d0_tools/cl99_formal/rev10/src/tpack_compare.py` | `5e651fa6a48e5019b8607dea4b29942bddaa9714c6dd43ec7a0837167dfe2fc2` |
| 186 | `cl98_server_test_d0_tools/cl99_formal/rev10/src/train_entry.py` | `4cb72ba63f6a0a5ef1d23b6c959936ef2eb5afe96509bb0301d9d20330ed3329` |
| 187 | `cl98_server_test_d0_tools/tpack_t8r2/run_t8.py` | `db435f9673f3efdc05fe76ebff646df870ce57500e0ee2627ba6182b7286ee3f` |
| 188 | `plan_2026-10-31_first_training/RULINGS_2026-11-03_1758_formal_values.md` | `90d61588ef09f95fd1a9908c709f31ac6c10f7ede8da571dd655ddfd34f2d46d` |
| 189 | `readonly_consumer_binding_20261026/originals/project/unitraj/configs/method/autobot.yaml` | `df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82` |
| 190 | `readonly_consumer_binding_20261026/originals/project/unitraj/models/autobot/autobot.py` | `ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431` |

本次核验结果：已记录文件重新读取校验无变动；任务文件首尾SHA相符；入口绑定39/39；显式引用12/12；附加绑定7/7；20根三次数据绑定一致、40份等价证据SHA相符、139/241各40/40通过。没有执行本文以外的实验或产出改进建议。
