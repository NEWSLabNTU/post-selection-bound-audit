# CL254 报告：训练集上的位移分布、模型偏差与偏差表

派发：`PROMPT_CL254_v1_1.md`（`fd7ce72c219f42d463aec1600ec06d958837d1af0656912745456ca7ef35c828`），审查方补充 01、补充 02（11-18，经用户转达）。规格：`SPEC_CL254_v1_1.md`（`a3828752ca8c4c3929af4e9a4affb68d9f4900c7c72cfc139c01fe61fdfabefb`）。执行：Claude Code 会话，2026-11-18（+08:00）。此前两份停工报告：`STOP_REPORT_CL254_01.md`（`2cbab1d1…b47e`，241 上没有训练 H5）、`STOP_REPORT_CL254_02.md`（`277e0fe2…4962`，前向路径核对超过原阈值）。

本报告只列定义、数值与核对。第 1 节的"判定"一栏是把数值代入规格第 6 节事先写定的读法得到的原话，不是本报告的解读。

与规格不同或规格未覆盖之处（都在正文相应位置写明）：

- 训练集部分在 243 上做，dev 部分在 241 上做（补充 01）。跨机器只传了偏差表与聚合量。
- 前向路径核对的判据由 1e-5 m 改为 1e-3 m（补充 02）。**判据是在看到核对结果之后修改的。**两种口径下的数值见第 4 节。
- 训练记录所属的录制得不到，TR 只有窗口等权一套，没有录制等权。
- 规格第 1 节写"TR 里没有几乎不动的 ego"。TR 中 v0 < 0.5 m/s（静止层）的记录有 4,585 条（见第 3 节）。这里只报告计数，没有据此改动任何层或表。
- T1 里有四个窗口数 ≤ 4 的 dev 格子，其分位数可以反解出逐窗的 u_x。本报告没有列出它们；真值运行写出的 `SUMMARY_DEV.json` 里原本有，已按用户 11-18 的答复删去；自动保存的 SSH 日志里的一份副本也按用户随后的指示抹去（见 2.1 开头）。本报告是此后重新渲染的第三版，前两版为 `734ed6da…a72b`、`94b37a69…8c61`，表格与数值三版相同。

## 1. 汇总

单位：收益 U 与 ADE 为 mm，位移与误差为 m。带为 `rep.mean_q` 的名义 98.75% 日级带。三个系统即三颗种子 20261006、20261007、20261008。TR = 51,814 条训练 ego 记录；dev = 2,915 个窗口（DEV-pass 2,132，DEV-exempt 783）。

### 1.1 规格 6.1：E_T

@@SUM_MAIN@@

规格 6.1 的条件：甲 = 带下端 > 0 且点值 ≥ 6.83；乙 = 带上端 < 6.83；丙 = 其余。

三个 U 的 6 格零扩展贡献（P3 层 × {DEV-pass, DEV-exempt}，三系统平均）：

@@SUM_CELLS@@

规格 6.1 要求单独写明 DEV-exempt 格子的份额：

@@SUM_EXEMPT@@

各格的带见 2.3。

### 1.2 规格 6.2：A

@@SUM_A@@

规格没有写明"三系统平均"是先平均再相除还是先相除再平均；上表两种都给，判定用第一种（见第 5 节实现细节 14）。

### 1.3 规格 6.3 第 1 条：位移分布是否偏移（中速层、高速层）

只有窗口等权一个均值，按规格用"TR 的 u_x(30) 均值是否落在 DEV-pass 该层三级均值的名义带内"判定。

@@SUM_SHIFT@@

静止层不判，并列如下：

@@SUM_STATIC@@

### 1.4 规格 6.3 第 2 条：偏差是否在训练集上存在

Top-1 的 e_x(30) 均值，TR（窗口等权）÷ DEV-pass（窗口等权），三系统平均：

@@SUM_BIAS@@

按规格 6.2，高速层的这一条须与 1.2 的 A 一并读。

### 1.5 规格 6.3 第 3 条：H9

@@SUM_H9@@

@@SUM_H9S@@

## 2. 规格第 2–4 节的全部表

### 2.0 各总体的窗口数

@@COUNTS@@

层的定义：P3 为 v0 < 0.5（静止）、0.5 ≤ v0 < 5（中速）、v0 ≥ 5 m/s（高速）；a0 三档为 a0 < −0.5（减速）、|a0| ≤ 0.5（平稳）、a0 > 0.5 m/s²（加速）。窗口数为 0 的格子，统计量记作"—"。DEV-exempt 的若干格子窗口数很少（2、4、9），其均值与中位数照规格列出。

### 2.1 T1：位移残差 u = y − ŷ_CV 的 x 分量

TR 只有窗口等权（录制得不到）。

**窗口数 ≤ 4 的 dev 格子。** 有四个：DEV-exempt 中速（2）、DEV-exempt 中速 × 加速（同样的 2 个窗口）、DEV-pass 静止 × 加速（4）、DEV-all 静止 × 加速（同样的 4 个窗口）。这样小的格子里，q10、q25、q75、q90 四个线性分位数足以反解出每个窗口各自的 u_x；u = y − ŷ_CV，ŷ_CV 不依赖标签，所以这等同于写出这几个窗口的真值 x 坐标。下面的表里这四格的分位数与 HSM 记作"未列"，只给窗口数、均值、中位数与比例。冻结的代码照规格对每一格都算了，所以真值运行写出的 `SUMMARY_DEV.json`（`bc9d630124653061391a5133713b1cfd34360811e9d1f4c0d1bc9059b03c534b`）里原本有这四格的全部统计量。报告初稿（`734ed6da…a72b`）把这一点提请裁定，用户于 11-18 答复"去掉"。处理如下：

- 用 `strip_small_cells.py` 就地删去这四格在 t = 10、20、30 的 `q10`、`q25`、`q75`、`q90`、`hsm` 共 60 个数，并在每处加一个 `stripped` 标记。脚本先核对输入 SHA，并确认"读入再原样写出"与原文件逐字节相同，所以其余内容没有任何变化。241（`real/out/`，ssh_log #449）与本机（`results\dev\`）各执行一次，结果相同：`ee94bc8360416e0b90182ad3e7e2437168992e6fb0def833c2e0bcda5c130ab2`。本报告的全部数值都不依赖被删去的数（这四格的分位数在初稿里就没有列出），重新渲染后其余表格没有变化。
- 本机 `remote\waitdev.out`（取回时的原始输出，含未删版本的 base64）里那一行已替换为说明文字。
- SSH 日志里的副本：`T5\cl131_post_seed2_tools\phase_b\ssh_log\0447_10.4.42.241\stdout.txt` 是 `ssh_log.py` 自动保存的那次取回的标准输出，里面有未删版本的 gzip + base64。它在本任务目录之外，我先没有动它并提请裁定；用户随后指示处理。用 `redact_ssh_log_0447.py`（先核对文件等于 `meta.json` 记录的原件，并确认那一行解码后正是 `bc9d6301…`）把那一行（126,952 个 base64 字符）替换成一行说明；同一输出里的 `DEV_TABLE`、`RUN_CHECKS` 两段没有动。`stdout.txt` 由 `d3810131081ed4fb012393344a79ccdcca60ace9c9ce5d959751f22dd8fbedc5`（158,424 字节）变为 `8dabdaf168c0832732c6d30d80f073a85e198354f0d08fd231c3ba578ad3ec6d`（31,719 字节）。`meta.json` 顶层的 `stdout_sha256` 保留原值，另加 `stdout_redaction` 一项（原 SHA、新 SHA、修改时间、删去的内容与原因）；`index.jsonl` 没有改，其中第 447 行仍是原记录。这是本任务对任务目录与访问日志之外的已有文件所做的唯一改动，依据是用户的指示。
- 被删去的数没有另存。这些数在 241 的文件里从 11:12 存在到 11:23（241 时钟）；本机的副本从取回起存在到同一轮删去为止。

@@T1@@

### 2.2 T2：模型误差（e = ŷ_0 − y，e_mix = ŷ_mix − y，常速度外推的误差 = −u）

三系统平均 = 三个系统各自统计量的算术平均。

@@T2_AVG@@

**Top-1 ADE（前 30 帧，mm）的均值，按 P3 层**

@@ADE@@

**比值表：Top-1 的 e_x(t = 30)，TR（窗口等权）÷ DEV-pass（窗口等权）**

"三系统平均"一行是三个系统的均值（或中位数）先平均、再相除。

@@RATIO@@

### 2.3 T3：训练集拟合的偏差表用到 dev

**U（mm，三级均值 [带]），全部 2,915 个 dev 窗口**

@@T3_U@@

**配对差（mm，三级均值 [带]）**

@@T3_PAIRS@@

@@T3_CELLS@@

**表的并列（展示）。** T10 的切点来自 TR 的 v0 十分位，dev 表的切点来自全部可替换 dev 窗口的 v0 十分位，两套切点不同，所以同一层号对应的 v0 区间不同；下表把两侧的区间都列出。"落入该层的 dev 窗口数"是 2,915 个 dev 窗口按 T10 切点分层后的计数。

@@T3_TABLES@@

**反向（描述）：dev 一次拟合的 P10 表用到 TR，与 TR 自己的表 T10 用回 TR 并列（TR 上的平均收益，mm，窗口等权）**

@@REVERSE@@

各层一栏是该层 TR 记录内的平均收益，不是零扩展贡献。@@REVMETA@@

### 2.4 各系统的 T2 明细

@@T2_SYS@@

## 3. 清点结果（第 1 步）

**三颗种子的 `job_payload` 根目录。** 种子 2（241，`56daae53…`）、种子 3（241，`2a9fb6be…`）、种子 1（243，`/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/job_payload.json`，`384d90ef237ee84729d2ea2f7c5faf86c9f1e8ebf4cbd5774e6e93cd7f8e5363`）的 `roots` 各 20 个，`root_id`、`artifact_sha256`、`h_count` 逐项相同，`file_list_sha256` 也逐项相同；样本数合计 705,832。种子 1 的清单按补充 01 第 6 条取自 243。

**ego 判定规则在 dev H5 上的验证（241，只读标识字段）。** dev H5 共 33,678 条记录，`center_objects_id` 等于缓存记录 `sdc_id` 的恰为 2,915 条，取值全部是 `ego`。训练 H5 用 `center_objects_id == 'ego'` 判定。

**`a3_783.csv` 与 dev 窗口的对应。** 按 `scenario_id` 对应，DEV-exempt 783、DEV-pass 2,132。

**训练记录所属的录制。** 得不到。H5 的标识字段只有 `center_objects_id`、`scenario_id`、`dataset_name`（值为 `nuplan`）；`file_list.pkl` 每条只有 `kalman_difficulty` 与 `h5_path`。所以 TR 只给窗口等权。

**20 个根目录里的 ego 记录数与只看历史的排除数**（243，无标签，不用 GPU；02:27:23–04:08:15，用时 1:40:56；只打开 `center_objects_id`，对 ego 记录再打开 `track_index_to_predict`、`obj_trajs_mask`、`scenario_id`；`INVENTORY.json` `43c66e4af88651bc572a8067b4591b80ad6d1f1a892372bdfa2904bb54dc81a8`）：

@@INV@@

ego 记录的 `scenario_id` 没有重复（51,814 条对应 51,814 个场景）。

**正式运行时的入选计数**（读了未来有效位之后）：

@@TRCOUNT@@

清点得到的"第 19、20 帧是否有效"与正式运行重算的结果不一致的记录：0 条。常速度外推不可算（有效历史帧少于 2）的记录：0 条。a0 不可估的记录：TR 0 条，dev 0 条。相邻历史帧时间步与 0.1 s 的最大偏差：TR 9.54e-08 s，dev 9.54e-08 s。`track_index_to_predict` ≠ 0 的 ego 记录：TR 0 条，dev 0 条。

**dev 的无标签核对**（241，正式运行内）：

@@LABELFREE@@

重算的 v0 与特征表 `dev.v0` 的最大绝对差为 0.0（阈值 1e-6）。

## 4. 前向路径核对、checkpoint 与 G_dev10 的核对

### 4.1 前向路径核对（补充 01 第 4 条的做法；补充 02 的判据）

做法：在 241 上从缓存 `cache_v2` 取按 `window_id` 字节序排序的前 200 个窗口的 S0 输入字段（`s0_obj_trajs`、`s0_obj_trajs_mask`、`w_map_polylines`、`w_map_polylines_mask`、`w_track_index_to_predict`，按 H5 字段名存放），连同三本账本里这 200 个窗口的 S0 输出，打成 `pack200.h5`（24,420,664 字节，`d83701a0636dd78ea470662f7bddf4da75d05a77347e6fa0300b088483d8e908`；241、本机、243 三处 SHA 相同）。没有打开 dev H5，包里没有任何未来字段。在 243 上用训练集部分所用的同一个读取函数（`read_inputs`）与前向函数（`forward_batch` → `LabelFreeAutoBot.forward`）做 S0 前向，batch 128（两批：128 + 72），`matmul_precision='highest'`，`deterministic=True`，`CUBLAS_WORKSPACE_CONFIG=:4096:8`。只运行了一次（11-18 02:45）。

@@PATH@@

- 规格 v1.1 原判据为"轨迹最大绝对差 ≤ 1e-5 m 且 Top-1 相同"。我在运行前写进代码的口径是第 3 列（全部 6 个模态、60 帧的 x、y）。按原判据三颗种子都不过；按最窄的读法（第 4 列）种子 1 仍不过。当时按规格停工（停工报告 02）。
- 补充 02 把判据改为"轨迹最大绝对差 ≤ 1e-3 m 且 Top-1 相同（全部 6 个模态、60 帧）"，依据写的是 11-11 15:45 裁定的"置换与批内位置测试"容差。按新判据三颗种子都过。**判据是在看到核对结果之后修改的。**核对没有重做，代码里的常量 `PATH_TOL_M = 1e-5` 与 `PATHCHECK.json`（`c97fa5ea5be3b7517249ce4e68793752522a43039bb8fbe88c834fe7d3dfe8ca`）里的 `pass: false` 没有改，它们对应原判据。
- 本次与账本生成时的已知不同之处：机器不同（账本在 241 生成，本次在 243；两台都是 RTX 5090，torch 2.11.0+cu128、cuDNN 91900 相同）；batch 的组成不同（账本的 batch 不跨窗口；本次一个 batch 是 128 个不同窗口的 S0）。差异来自哪一项没有测。
- 2.288818359375e-05 = 3 × 2⁻¹⁷，是 float32 在 [128, 256) m 区间相邻两数间距的 1.5 倍。逐元素差值的分布没有保存，只有上表的最大值。
- 训练集正式前向的 batch 组成与这次核对是同一类（同一根目录里按文件地址顺序相邻的 128 条 ego 记录一批），与账本的 batch 组成不同。

### 4.2 checkpoint

@@CKPT@@

三颗 checkpoint 载入时算出的 SHA（上表）等于各账本头部（`HEADER.json`：`7feb17bc…` / `26583fe3…` / `9657d50f…`）记录的值。AutoBot 代码 `autobot.py` 为 `ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431`，243 上 `repos/UniTraj` 的 5 个被绑定文件与 `bound_seed2.json`（`f8ef0dcb…`）所列相同。每颗种子对每条 TR 记录做了一次 S0 前向（416 次调用，51,814 条）。除此之外的前向只有 4.1 的 200 条 × 3。dev 的模型输出取自账本已存的 S0 行，没有重新前向。

### 4.3 dev 运行内的核对

@@DEVCHECK@@

G_dev10 照 `cl248_run.py` 的代码路径重算（每个留出折一套 `build_prior` P10 / P3、`stratum_median`、`corr_gain`），与 CL244 的 `gain|C-med|P10`（逐窗文件 `2f6d5af0…` / `8c709db5…` / `d3835e5f…`）比较。三颗种子读出的真值逐字节相同。

@@META@@

两台服务器的时钟不同步：243 比 241 慢约 2.5–3 分钟（241 的运行在 241 时钟 11:12:14 结束，其后才发起的反向在 243 时钟上记为 11:09:42 开始）。本报告里 243 上的时间用 243 的时钟，241 上的时间用 241 的时钟。

## 5. 实现细节、测试、访问日志、写入与资源

### 5.1 新增的实现细节（规格未写明、由我决定的，逐条）

1. **两台机器的分工。** 243 上的 `cl254_train.py` 做清点、路径核对、TR 的读取与前向、T1 / T2 的 TR 部分、表 T10 / T3、反向；241 上的 `cl254_dev.py` 做 dev 的全部统计与 T3。243 → 241 只传 `TR_TABLES.json`（每个系统的 T10、T3：切点、每层 30 × 2 个中位数、每层条数）；241 → 243 只传 `DEV_TABLE.json`（每个系统"全部可替换 dev 窗口一次拟合"的 P10 表：切点、每层 30 × 2 个中位数、每层条数）。纯函数文件 `cl254_core.py` 两边是同一份。
2. **TR 的 e 留在内存里等反向。** 243 的主进程在写出表之后不退出，等 `DEV_TABLE_IN.json` 与带 SHA 的 `.ready` 文件，核对 SHA 后算反向；前向在子进程里做，子进程结束即释放 GPU。等待期间不占 GPU。
3. **训练 H5 的读取顺序。** 每个根目录的 `0.h5` 单进程顺序读，ego 记录按其在文件中的地址（`f.id.links.get_info(name).u`）升序；只打开 `track_index_to_predict`、`obj_trajs`、`obj_trajs_mask`、`center_gt_trajs_mask`，入选后再打开 `center_gt_trajs`、`map_polylines`、`map_polylines_mask`。统计量与读取顺序无关；T10 的中位数与条数也与顺序无关。
4. **前向的 batch。** batch 大小 128（账本工具的值）。同一根目录内按读取顺序相邻的入选记录组成一批，每个根目录的最后一批不足 128，batch 不跨根目录。三个系统对同一批输入各前向一次。
5. **训练 H5 的未来字段。** 真值 y = `center_gt_trajs[:30, :2]`，有效位 = `center_gt_trajs_mask[:30]` 全部为真，字段名与取帧同 `H5Truth` 加 dev 驱动里的写法。
6. **历史量。** v0、ŷ_CV、a0 及分档由同一个函数 `history_quantities` 计算，输入是中心对象那一行的 `obj_trajs`（21 × 39）与掩码；TR 取自训练 H5，dev 取自缓存的 `s0_obj_trajs`。dev 的 P3 层与 T10 层用重算的 v0（与 `dev.v0` 最大差 0.0，P3 层 0 个不同）；G_dev10 一路用 `dev.v0`，与 CL244 相同。
7. **HSM。** 稳定排序；h = ⌈n ÷ 2⌉ 写作 `(n + 1) // 2`；极差最小的一段用 `argmin` 取第一个（最靠左）；n ≤ 2 返回均值；空集返回 NaN。
8. **|u_x| < 0.1 m** 为严格小于。分位数用 `numpy.quantile` 默认的线性插值。
9. **加权分位数的推广**（`wquantile`）写了并通过了测试，但真实运行没有用到（没有录制等权）。
10. **dev 各格的三级加权均值**（T1 的 u_x(30)、T2 的各项、ADE）用 `rep.mean_q(where(格, v, 0), 格掩码)`，即规格写的"`rep.mean_q` 加层掩码"；T1 给带，T2 与 ADE 只给点值。
11. **6 格分解。** 每格 = `rep.mean_q(where(格, G, 0))`（全体窗口上的零扩展，不加掩码），6 格之和与总量之差的容许值 1e-9 mm。
12. **表 T10 用到 dev 时层的确定。** `stratum_p10(v0, T10 的切点)`。T10 的 10 层在 dev 上都有表，没有找不到层的窗口。`apply_table` 对表里没有的层给零修正并计数（实际 0 次）。
13. **三系统平均。** U、配对差与 6 格用 `rep.average`（与 CL244 相同）；T1 / T2 的描述统计与 TR 上的平均收益用各系统数值的算术平均。E_T 的情形由 `cl254_dev.py` 按规格 6.1 的三条判出。
14. **A 与比值表的"三系统平均"。** 取三个系统的均值先平均、再相除；各系统的比值并列给出。
15. **规格 6.3 第 3 条的 m。** 三个系统各自的中位数的算术平均；u 与系统无关，s 只有一个。
16. **反向。** dev 表 = `build_prior(E, v0, day, rec, repl, 'P10')` 的切点与层，每层取全部可替换 dev 窗口的 `stratum_median`；用到 TR 时按 dev 表的切点给 TR 的 v0 分层。
17. **路径核对的包。** 见 4.1；`cl254_pack.py` 只读缓存与账本。
18. **报告的渲染。** `make_report.py` 只读聚合 JSON，做的运算只有比值、差值、s = HSM − 中位数、s ÷ m 与规格第 6 节的阈值比较。它不在冻结的代码之内，冻结后写成；它不接触数据与模型。
19. **访问日志的编号。** 任务书写"上一条是 37"；并行会话已为 CL253 追加第 38 条，本任务编为第 39 条。
20. **留在 243 的逐记录标量。** `real/out/TR_RECORD_SCALARS.csv`（19,488,687 字节，`989fa360040414dd200a0dd63685c19a44a4fcd317289124fe7c571956328074`）：每条 TR 记录的根目录序号、H5 组名、v0、a0、a0 档、P3 层、u_x 与三个系统的 e_x（t = 10、20、30）、三个系统的 ADE。没有轨迹。只在 243 的任务目录里，没有取回，不在交付文件中。

沿用 CL244 / CL247 / CL248 做法的部分（`load_env`、`paired`、`mean_q`、单折键上的 `build_prior`、`corr_gain`、`stratum_median`、`cv_pred`、`a0_est`、`y_mix`、`top1_xy`、`ade_mm`）都是原样调用被绑定的文件，SHA 见 `CODE_FREEZE_CL254.md`。

### 5.2 测试

只做了任务书列出的测试，共 10 项：HSM 4 项（奇数个、偶数个、并列极差、n ≤ 2）；加权 3 项（等权时加权中位数等于 `numpy.median`，照搬 CL247 的 wmedian 测试；q25 / q75 的手算例；录制等权均值的手算例）；偏差表 2 项（零表 → `corr_gain` 为 0；T10 的切点与每层中位数对手算）；6 格之和等于总量 1 项（≤ 1e-9 mm）。本机（Python 3.9.13，numpy 2.0.2）、243、241（Python 3.10.22，numpy 2.2.6）都是 10 / 10 通过。

代码审查结论：`cl254_dev.py` 中 dev 的未来字段只在第 149、162 行经 `cl131.scoring.H5Truth`（构造时先 `check_split`）读取；脚本不导入 `h5py`，没有对 dev H5 的其他打开。

冻结前另有两次空跑（不是测试项，不读真值、不做真实前向）：243 用合成 H5 与 numpy 替身模型走通清点 → 前向 → 表 → 等待 → 反向；241 用替身真值走通 dev 驱动（不构造 `H5Truth`）。详见 `CODE_FREEZE_CL254.md`。

### 5.3 代码冻结

`CODE_FREEZE_CL254.md`。冻结于 11-18 10:14，在训练集正式前向与 dev 真值读取之前；之后没有改代码。真值运行只做了一次，rc = 0。

### 5.4 dev 真值访问日志

`T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md` 第 39 条，读取之前追加（10:50 启动前），用途"训练集偏差表与位移分布，规格 a3828752"；运行结束后追加了补记（时间、rc、查看的文件）。每颗种子构造一次 `H5Truth` 并逐窗 `get` 一次，沿用 CL240–CL248 的评分解锁文件（`a9b85f65…` / `b41769c9…` / `861dbfbb…`），没有新建解锁文件。dev 的逐窗 e、u 与真值坐标只在 241 进程内存中，没有写入任何文件；写出的是聚合量，其中四个窗口数 ≤ 4 的格子的分位数可以反解出逐窗的 u_x，事后已从文件与 SSH 日志副本中删去（经过见 2.1 开头），这些也已补记进日志。

### 5.5 两台机器的查询结果与选机（补充 01 第 1、2、6、8 条）

| 项目 | 243（`newslab-server243`） | 139（`newslab-server139`） |
|---|---|---|
| 训练 H5 目录 | `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder`，449G | `/mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder`，449G |
| 20 个根目录 | 都存在，各含 `0.h5` 与 `file_list.pkl` | 都存在，各含 `0.h5` 与 `file_list.pkl` |
| `root_id`（目录名）、样本数、文件清单 SHA | 20 / 20 一致：`file_list.pkl` 的 SHA 等于种子 2 `roots` 的 `file_list_sha256`；清单条数与 `0.h5` 的组数都等于 `h_count`（合计 705,832）；键名都符合 `key_pattern` | 同左，20 / 20 一致 |
| 三颗最终 checkpoint | 都在，SHA 等于各账本头部的值：`backup/nuplan_formal_ckpt_2026-11-17/s2026100{6,7,8}/` | 没有找到（`/mnt/wd/thsxw/unitraj_av2_v1` 与 `/home/thsxw` 下深度 8 内没有 `.ckpt`） |
| AutoBot 代码 | `repos/UniTraj`：`autobot.py` `ab3e1f1e…`、`base_model.py` `86ff41e6…`、`common_utils.py` `f26f3866…`、`config.yaml` `d26a1f3f…`、`autobot.yaml` `df0d98e9…`，与 `bound_seed2.json`（`f8ef0dcb…`）所列相同 | `isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch` 下的 `autobot.py` 为 `ab3e1f1e…`；其余文件没有查 |
| Python 环境 | `unitraj_cu128`：Python 3.10.22，torch 2.11.0+cu128，CUDA 12.8，cuDNN 91900，numpy 2.2.6，h5py 3.16.0，omegaconf 2.3.1 | 同左，各版本相同 |
| `nvidia-smi` | 1 张 RTX 5090；01:50 已用 19,761 / 32,607 MiB | 1 张 RTX 5090；01:52 已用 17,920 / 32,607 MiB（一个 VLLM 进程） |
| 剩余空间 | `/mnt/disk1` 6.1T，`/home` 219–298G | `/mnt/wd` 2.6T，`/home` 849G，`/` 275G |
| 种子 1 的 `job_payload` | 有，`384d90ef…5363`，`samples` 705,832 | 没有 |

- **选 243**。依据是补充 01 第 2 条的第一种情形：243 上 20 个根目录全部一致，三颗 checkpoint 都在且 SHA 正确。没有拷贝 checkpoint。
- 没有对 `0.h5` 整体重算哈希（规格第 1 节）。`artifact_sha256` 本身没有独立核对，只核对了清单 SHA 与样本数。
- 两台的只读查询都用 BatchMode、`nice -n 19 ionice -c2 -n7`，没有在远端写文件。139 的第一次清点调用因本机参数传递出错只执行了一条 `sha256sum`，重跑一次。此后没有再连 139。

### 5.6 拷贝的文件与 SHA

| 方向 | 文件 | SHA-256 |
|---|---|---|
| 本机 → 243 | `deploy_cl254_train_v1.tar`（只用于清点） | `fabef2dc8f493ee050c7bbb4fcada7a9cdf3189d6ba614dbb119481494acd442` |
| 本机 → 243 | `deploy_cl254_train_v2.tar`（冻结版） | `4f48a886a435e0bb46bdc6f8a920af96b0342f6c359f7df23c8c093b23e48ef1` |
| 　其中 | `cl131` 工具 12 个文件 | 各文件 SHA 与 241 上的相同；243 上重算 `tools_sha256` = `914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26` |
| 　其中 | `cl240_core.py` / `cl243_core.py` / `cl244_core.py` / `cl247_core.py` | `00ddbf73…` / `5ed1a8ce…` / `97c93bf4…` / `4234d407…`（与 `SHA256SUMS_BOUND.txt` 相同） |
| 　其中 | `bound_seed2.json` | `f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6` |
| 本机 → 241 | `deploy_cl254_dev_v2.tar`（冻结版，含 `a3_783.csv` `b40aafc4…`） | `95d04754d6a67ef8d395e249c471b6eef4bfa73b6e427dad0f7ec8433bf6f99d` |
| 241 → 本机 → 243 | `pack200.h5`（200 条 dev 记录的无标签输入与账本 S0 输出） | `d83701a0636dd78ea470662f7bddf4da75d05a77347e6fa0300b088483d8e908` |
| 243 → 本机 → 241 | `TR_TABLES.json`（训练集偏差表） | `562e0370f6b98d34c94eb2e0948e3aa77cc3893ace30171244ce749fd339cf72` |
| 241 → 本机 → 243 | `DEV_TABLE.json`（dev 一次拟合的 P10 表） | `@@DEVTABSHA@@` |
| 空跑用 | 243 合成空跑的 `TR_TABLES.json`（`56b1577a…`，合成数据）→ 241；241 空跑的 `DEV_TABLE.json`（`ac069f24…`，替身真值）→ 243 | 不含真实结果 |

每次拷贝后都在目的端核对了 SHA。没有复制训练 H5，没有复制 dev H5，没有跨机器传任何未来字段或逐记录量。取回本机的只有聚合 JSON（`results\` 下，SHA 见 `SHA256SUMS_CL254.txt`）。

### 5.7 服务器上的写入

- 243：只在新建目录 `/mnt/disk1/thsxw/cl254_trainbias/` 下写（243 上没有 `/home/thsxw/cl131`，`/home` 已用 94%，所以放在 `/mnt/disk1/thsxw` 下）：`v1/`、`v2/`（部署包与两次合成空跑）、`inventory/`、`pack/`、`real/`、`tmp/`。合计约 @@DU243@@。
- 241：只在新建目录 `/home/thsxw/cl131/cl254_trainbias/` 下写：`v2/`（部署包与空跑）、`pack/`、`real/`、`tmp/`。合计约 @@DU241@@。`/mnt/evo` 上没有写。
- 139：没有写。
- 本机：只在 `T5\cl254_training_split_bias\` 下创建文件，并向 `DEV_TRUTH_ACCESS_LOG.md` 追加了第 39 条及其补记。本会话的记忆目录里更新了一个备忘文件（不在 T5 下）。两处的其他已有文件没有改、没有删，唯一的例外是按用户指示抹去 SSH 日志 `0447_10.4.42.241` 里的一行并在其 `meta.json` 里加记（见 2.1 开头）。

### 5.8 资源

- **GPU（243，唯一的一张 RTX 5090，GPU0）。**
  - 路径核对：02:45:20 检查，空闲 13,238 MiB，未等待；同卡进程 PID 3987923（magicdrive，5,238 MiB）、512987（minddrive，7,194 MiB）、627302（CarlaUE4，6,301 MiB）；运行 2 分 19 秒。
  - 训练集正式前向：10:14:41 检查，空闲 14,286 MiB，未等待；同卡进程 PID 1621179（minddrive，7,352 MiB）、1633249 与 1622505（magicdrive，5,242 与 5,174 MiB）。本进程（PID 2027238）占 4,386–4,390 MiB，10:14:41 – 约 10:47 结束前向并释放。运行期间同卡的 minddrive 进程由 7,352 MiB 增至 16,476 MiB，整卡已用最高记到 31,380 / 32,607 MiB（10:24:41）；没有出现显存不足。batch 大小 128，没有改动。
  - 241 上没有用 GPU（dev 部分 `CUDA_VISIBLE_DEVICES=` 为空）。139 上没有用 GPU。
- **CPU 与 IO。** 线程上限 4（`OMP_NUM_THREADS` 等）。训练 H5 的读取用 `nice -n 19 ionice -c2 -n7`，单进程顺序读。清点 1:40:56（最大常驻内存 234 MB）；正式运行的读取与前向约 33 分钟。241 的 dev 运行用时 @@DEVTIME@@（`nice -n 19`）。
- **进程。** 没有碰任何已有进程，没有动 `nvidia-cuda-mps-server`，没有用 `sudo`，没有向已存在的终端发送输入。没有训练。没有读 confirmation、封存集、非自车目标的真值或 WOMD 文件。
- **SSH。** 241、243 经 `ssh_log.py`（逐次编号，记录在 `phase_b/ssh_log`）；139 用 `ssh -o BatchMode=yes`，请求与输出记在 `remote\ssh139_*`。VPN 没有断过，没有用 `rasdial`。
- 没有使用工作流 skill，没有派生子代理。

## 6. 文件清单

`SHA256SUMS_CL254.txt` 列出本目录的交付文件与取回的聚合结果的 SHA-256。本报告自身的 SHA-256 不在其中（见回复）。
