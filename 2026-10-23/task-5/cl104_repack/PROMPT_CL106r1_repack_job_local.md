# CL106r1：重排作业（先单根试点，再其余 19 根），本地开发

取代 `PROMPT_CL106_repack_job_local.md`（29f9b818…，保留不用）。依据：用户 11:57 裁定（`plan_2026-10-31_first_training\RULINGS_2026-11-06_1157_repack.md`）、13:58 同意的复审修订；跨家族复审 `cross_review_01\response.md`（bc36dd64…）；账本恢复回报 `cl102_postrun\LEDGER_RESTART_REPORT_attempt_01.md`。**本作业依赖 CL104r1 的接口（`--max-allocated-bytes`、`OverrunStop`、`verify_repack.py --order-only / --root`）；CL104r1 未交付前只做第 1 节。**

## 0. 工作要求（必须遵守）
1. 只建第 6 节列出的文件；不改 CL104r1 的工具、rev10、账本服务端或任何已有文件。
2. 代码短而直接；出错就抛出，写清哪个根、哪一步。不确定就停，写出证据（文件＋行号），不自选方案。
3. 不连接服务器，不读真实数据。交付后停止。

## 1. 第一步：查清 `autobot_h5` 账本协议（只写报告第 1 节；任何一项查不清或客户端须修改才能用 → 停）
注意：rev10 的 `entry_ledger.py` 不能用（第 8 行：只允许 `autobot_training`）。查当初 H5 生产（串行驱动 v4.x，cl63／cl75／cl83／cl88_1）在 `autobot_h5` 的客户端与约定，逐条写文件＋行号：
1. 客户端位置，能否不改直接导入。
2. `reserve`：`task_id` 规则、`component`、`output_root` 路径限制（服务端配置 `123d9714…`、账本 `0ac22a28…` 的检查）。
3. `commit`：实际字节由谁计量、`artifact_path` 与 `sha256` 填什么。
4. **超额**：实际超过预占时服务端如何记账；转 HELD 后多出的字节是否计入。若无法保证计入，本作业必须靠写入中的超额保护在超过预占前停写——写明结论。
5. 预占是否绑定发起进程（worker 身份、引用扫描）；如绑定，重写须在同一进程内以模块导入方式调用。
6. **回复丢失**：`reserve`／`commit` 已在服务端生效但客户端没收到回复时，旧驱动如何按 `task_id` 用 `status` 对账；照搬该约定。

## 2. 两个阶段（同一作业脚本，`--phase pilot` 与 `--phase rest`，各自另批）
**2.1 共同预检（只读；不满足即 `stopped_precheck`，不写任何字节）**
- 先 `nvidia-smi`；账本服务应答 `status`；读 20 个原 `0.h5`、`file_list.pkl` 的占用与 SHA（须等于冻结根表），清单 SHA 等于 `a5a28b88…`（完整值见 CL104 报告）。
- 调用 `verify_repack.py --order-only`（不读 H5）；不通过即停。
- 输出目录 `P/data/h5_trainorder/` 下：本阶段要写的根目录都不存在；已存在的根目录必须是本作业先前记录为「COMMITTED 且单根核对通过」的根，否则停。

**2.2 单根流程（试点与其余各根相同；同一时刻只有一个预占）**
1. 预占前读 `status`，核对：已提交＋已预占＋固定开销＋本根预占 ≤ 上限，且 free − inflight − 本根预占 ≥ 4×10¹²。本根预占＝原占用＋M，M＝原占用的 2% 向上取整到 MiB，再加 256 MiB。
2. 预占（按第 1 节约定）；回复丢失按第 1 节第 6 条对账。
3. 本进程内调用 `repack_h5`，`--max-allocated-bytes` 设为本根预占；`OverrunStop` 或任何异常 → 按第 1 节转 HELD，作业停止。
4. 量实际占用，结算 COMMITTED；回复丢失按第 1 节第 6 条对账，不盲目转 HELD。
5. 调用 `verify_repack.py --root <本根>`，结果另存；不通过 → 新文件保留、不删除，终态 `verify_failed`，作业停止。
6. 写进度行：根名、预占、实际、各步用时、MB/s、核对结论。COMMITTED 只表示空间入账，不表示数据被接受。

**2.3 试点阶段（`--phase pilot`）**
- 只处理根 0007（与 I/O 诊断同一根，可对比）。走完 2.2 后做**真实路径吞吐对比**：
  - 先驱逐缓存：顺序读其他原根（不含 0007）共 ≥ 90 GiB 的 `0.h5`；用 `mincore`（ctypes）测新、旧 0007 `0.h5` 的页缓存驻留比例，须均 < 10%，达不到就如实记录并照常继续。
  - 用 rev10 的数据加载路径（同 io_diag 的做法），workers 2、batch 128、`SequentialSampler`，按训练顺序读 0007 的前 20,000 个样本：先在新文件上测，再驱逐一次缓存，在原文件上测同样 20,000 个样本。记录每秒样本数、MB/s、`__getitem__` 中位数与 P90、Cached 变化。
  - 终态 `pilot_completed`，作业停止，等用户裁定是否继续。
- 试点不读任何 GPU。

**2.4 其余阶段（`--phase rest`）**
- 按冻结根表顺序处理其余 19 根，每根走 2.2。
- 检查时限 129,600 s（36 小时，只是检查时限）：到时若有根在处理中，完成该根的结算与核对再停，终态 `deadline_after_<根>`；不在根中途停止。
- 全部完成：终态 `completed_verified`（仍需用户签冻结等价登记才算接受）。

**2.5 其他**：脱离 SSH 的作业，模式同 CL99（启动 runner、状态 runner、作业目录与终态文件）；不占 GPU；不发信号、不清理、不删除任何文件。

## 3. 预计时长（写进申请，标「推断」）
单根：随机读原文件约 26–30 分钟（按每秒 22.6–29.8 个样本、约 3.5 万个样本），加顺序写与单根核对，约 1–1.5 小时；试点另加缓存驱逐与吞吐对比约 30 分钟。其余 19 根约 20–30 小时。

## 4. 测试（只写这 8 条，合成夹具与替身账本）
1. 预占前额度不足 → 不预占、不写。
2. 试点单根正常 → 一次预占、一次 COMMITTED、单根核对通过、终态 `pilot_completed`。
3. `OverrunStop` → 转 HELD，作业停止。
4. `reserve` 回复丢失 → 按 `status` 对账识别已生效的预占，不重复预占。
5. `commit` 回复丢失 → 对账识别已 COMMITTED，不转 HELD。
6. 单根核对不通过 → 新文件保留，终态 `verify_failed`。
7. 截止时间到时有根在处理 → 该根完成结算与核对后停止，终态 `deadline_after_<根>`。
8. 重启时已有「COMMITTED 且核对通过」的根被跳过；存在未记录的根目录 → `stopped_precheck`。

## 5. 申请
两份执行申请：试点、其余 19 根，各含批准行、stdin SHA、读写清单、退出码、预计时长。

## 6. 交付文件（目录 `cl104_repack\`）
`job_repack.py`、`run_repack_start.py`、`run_repack_status.py`、`tests\test_job_repack.py`、`REPACK_PILOT_REQUEST.md`、`REPACK_REST_REQUEST.md`、`REPORT_CL106r1.md`（第 1 节协议事实，≤150 行）、`FINAL_SHA_CL106r1.txt`。
