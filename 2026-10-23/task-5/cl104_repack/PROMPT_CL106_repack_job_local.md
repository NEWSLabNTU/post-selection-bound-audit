# CL106：重排作业（账本预占 → 逐根重写 → 结算 → 全量核对），本地开发

依据：用户 2026-11-06 11:57 裁定（`plan_2026-10-31_first_training\RULINGS_2026-11-06_1157_repack.md`）；CL104 交付（`cl104_repack\FINAL_SHA_CL104.txt`，报告 `7d804c37…`）；账本恢复回报 `cl102_postrun\LEDGER_RESTART_REPORT_attempt_01.md`（`autobot_h5` 上限 1,100,000,000,000，已提交 573,636,825,088，已预占 1,073,741,824，固定开销 4,294,967,296；服务 PID 2830719）。

## 0. 工作要求（必须遵守）
1. 只建第 5 节列出的文件。不改 `repack_h5.py`、`verify_repack.py`、rev10、账本服务端代码或任何已有文件。
2. 代码短而直接；出错就抛出，写清哪个根、哪一步。
3. 不确定就停，写出证据（文件＋行号），不自选方案。报告里凡写「已验证」，注明真实环境还是替身。
4. 不连接服务器，不读真实数据。交付后停止。

## 1. 第一步：先查清 `autobot_h5` 的账本协议（只写报告第 1 节，查清后再写代码）
**注意：rev10 的 `entry_ledger.py` 不能用**——它只允许 `autobot_training` 一个阶段（该文件第 8 行「no way to name another stage」）。要找的是当初 H5 生产（串行驱动 v4.x，见 cl63／cl75／cl83／cl88_1 相关目录）在 `autobot_h5` 阶段预占与结算所用的客户端和约定。逐条写文件＋行号：
1. 客户端代码在哪、能否不加修改直接导入使用。
2. `reserve` 的参数：`task_id` 命名规则、`component` 取值、`output_root` 是否有路径前缀限制（含服务端配置 `123d9714…`／账本 `0ac22a28…` 中的检查）。
3. `commit` 的参数：`actual_allocated_bytes` 由谁计量（客户端报还是服务端按 `st_blocks×512` 量）、`artifact_path` 与 `sha256` 填什么。
4. 实际超过预占时服务端怎么处理；失败转 HELD 的调用方式。
5. 预占是否绑定发起进程（worker 身份、引用扫描）；如绑定，重写必须在同一进程内完成（以模块导入方式调用 `repack_h5`，不另起子进程）。
- 任何一项查不清，或客户端必须修改才能用：停下报告，不写代码。

## 2. 作业 `job_repack.py` 的行为（第 1 节全部查清后）
**2.1 预检（只读，不满足任一条就不写任何字节，终态 `stopped_precheck`）**
- 先 `nvidia-smi`；核对账本服务可应答 `status`。
- 读出 20 个原 `0.h5` 与 `file_list.pkl` 的实际占用（`st_blocks×512`），核对其 SHA 与冻结根表一致；核对 `sample_manifest.jsonl` 的 SHA 等于 `a5a28b88…`（完整值见 CL104 报告）。
- 额度：令 E＝Σ(原 `0.h5`＋原 `file_list.pkl` 的占用)，M＝单根余量（取最大根占用的 2%，向上取整到 MiB，再加 256 MiB）。要求 已提交＋已预占＋固定开销＋E＋M ≤ 上限。
- 磁盘：free − inflight − (E＋M) ≥ 4×10¹²。
- 输出目录 `P/data/h5_trainorder/` 下 20 个根目录都不存在。

**2.2 逐根（按冻结根表顺序 0001→0020，同一时刻只有一个预占）**
1. 预占：`autobot_h5`，字节＝该根原占用＋M，`output_root`＝该根新目录。
2. 重写：在本进程内调用 `repack_h5` 处理这一个根。
3. 量实际占用（`st_blocks×512`，含目录项）。超过预占 → 不结算，按第 1 节第 4 条转 HELD，作业停止（`stopped_overrun`）。
4. 结算 COMMITTED（按第 1 节第 3 条填参数）。重写失败或任何异常 → 转 HELD，作业停止（`stopped_root_failed`），不处理后续根。
5. 写进度行：根名、预占、实际、用时、MB/s、累计。
- COMMITTED 只表示空间已入账，**不表示数据已被接受**；报告与终态措辞照此写。

**2.3 全量核对（20 根都结算后）**
- 调用 `verify_repack.py`（照 CL104 的命令行用法，不修改），结果写入新文件。
- 不通过：新文件全部保留、不删除，终态 `verify_failed`；通过：终态 `completed_verified`（仍需用户签冻结等价登记才算接受）。

**2.4 其他**
- 脱离 SSH 的作业，模式同 T8／CL99（启动 runner、状态 runner、作业目录与终态文件）。不占 GPU（`CUDA_VISIBLE_DEVICES` 为空），不需要等卡。
- 检查时限：整体 86,400 s，只是检查时限，到时停止启动新步骤，不终止正在运行的步骤。
- 不发信号、不清理、不删除任何文件。

## 3. 预计时长（写进申请，标「推断」）
重写约等于一个 epoch 的随机读（参考 16,519 s）加同盘顺序写；全量核对需再读新旧两份，其中一侧为随机读。合计约 12–15 小时。

## 4. 测试（只写这 5 条，合成夹具与替身账本）
1. 预检额度不足 → 不预占、不写任何文件。
2. 两个根正常 → 两次预占、两次 COMMITTED，顺序正确，同一时刻只有一个预占。
3. 第 2 个根重写抛错 → 该根转 HELD，作业停止，不处理后续根。
4. 实际占用超过预占 → 不结算、转 HELD、作业停止。
5. 全量核对不通过 → 新文件保留，终态 `verify_failed`。

## 5. 交付文件（目录 `cl104_repack\`）
`job_repack.py`、`run_repack_start.py`、`run_repack_status.py`、`tests\test_job_repack.py`、`REPACK_EXECUTION_REQUEST.md`（批准行、stdin SHA、读写清单、退出码、预计时长）、`REPORT_CL106.md`（第 1 节协议事实，≤120 行）、`FINAL_SHA_CL106.txt`。
