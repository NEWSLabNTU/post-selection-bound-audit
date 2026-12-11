# CL417 M_X v2 终态核验与候选证据移交
Tier 1 - 终态误判会影响后续裁定，可从启动回执和终态原件复核。
Action: read-only

**M_X v2 通过 W4 的双字段终态核验，生产维持 HOLD。** 241 上的终态原件记录本次运行于台北时间 11 月 24 日 22:02:09 终结，`state=completed_finished`，`result.terminal_state=finished`，作业自报完成 100 个 epoch。22:47:45 的绑定 poll4 探测另见 `job=gone`、`entry=gone`、`terminal=present`、413,700 步、`watch_phase=none`。这份回报覆盖终态双字段和上述进程观测，100 个 checkpoint 逐项验收与后续启动条件仍未核。[C03][C04][C05][C06][C08]

## 第 0 步与原始证据

- 派发摘要与委派值、同目录回执一致，回执末行 `RESULT: PASS`。WALK、CL574 和 v5r3 交付逐份复核摘要一致。历史启动回执的启动脚本与 stdout 摘要一致，SSH 目标为 `thsxw@10.4.42.241`。进程回执绑定 `cl417-mx-s20261007-v2`、`mx_r2/code/job`、payload SHA 和 job PID 3011940。既有探测只报终态文件存在，未提供完整原件。[C01][C02][C03][C04][C05][C09][C10]
- 一次只读请求 SSH #2824 于 22:49:15–22:49:16 送达。远端退出码 0，stderr 空。远端核账户、真实目录、普通文件与属主、payload 摘要、保存的 job PID、严格 JSON、`started_runs` 和双字段。原响应、请求和元数据由 SSH 包装器保存，终态原件按返回字节解码并复核 SHA。本地回执检查共 13 项相等，读取器 SHA 执行前后相同。[C06][C07][C08][C11][C12]
- 验收计划以 W4 和启动回执为依据。预先冻结读取器和本机夹具脚本。双字段成功、外字段改变、内字段改变、重复键、非标准 JSON 常量、运行名改变、payload 不同七个用例均与预期相符。现场文件类型及属主由打开后 `fstat` 核实，夹具覆盖状态与身份判断。[C03][C09][C10][C11][C13][C14]
- 保留既有 300 秒 poll4 和事件等待器。首次终态事件于 22:37:38 记为事件 1，等待器已按 `poll4_run_02:1` 重挂。CL574 §5D 的 3600 秒静默等待属于正式放行后的流程。当前没有正式放行，未启动该计时，也未重复建立事件等待器。此回报记录当前 `watch_phase=none`。[C04][C05][C15][C16]

## A / B / C 证据索引

| 项 | 已有材料与实际版本 | 未核的现场条件 | 影响 |
|---|---|---|---|
| A | v5r3 最终候选四份 start 通过卡身份、空间、无效读数等检查，实机错误卡返回 STOP 且无部署。见 `final_package.txt`、`card.txt`。[C16][C17][C18] | 正确生产卡的资源门、真实 start 与分离 job 的连续交接。 | v3 的卡门到正式 job 启动（W5）。 |
| B | CL612 修订入口 `entry_rev11_cl612_r3` 的 r2 本机测试，真实 CPU torch、替身模型和数据，15 案。见 `revtest_02_output.txt`。[C03][C19][C20] | 真实 Lightning/GPU 拷贝、分配计数、首批记录和首次前向的实际生产顺序。 | v3 的首批初始化证据（W6）。 |
| C | v5r3 的 `final_receipt.txt`、`final_pass.txt`、`final_peak.txt`、`final_timeout.txt`。隔离 Linux 的真实子进程覆盖 entry→job 清理，峰值和时钟由夹具给出。[C16][C21][C22][C23][C24] | M_Y 的真实训练 entry 优先停止，以及真实路径上超峰值和四小时超时处置。 | M_Y 的 smoke 门（W9）。其独立放行还须等待 v3 完成和 1–100 轮比较验收（W8）。[C03] |

## 核对范围与操作扫描

本版更正首次本机报告草稿中 C09 和 C22 的两处摘要抄录，原始证据、远端输出和判定均沿用同一份记录。[C07][C09][C22]

前提文件为派发及回执、WALK、CL574、v5r3 交付、原 v2 启动记录与 stdout、SSH #2824 请求及输出、绑定 poll4 的启动和事件记录、表内列名的本机证据。工具为原 SSH 包装器、冻结读取器及两份本地核对脚本。背景为 11 月 21 日的重启记录及历史 CL574 只读回执。未重读完整 WALK 依赖链、候选安装器源码及未点名的现场记录。[C01][C02][C03][C04][C05][C06][C07][C09][C10][C11][C12][C14][C15][C16][C25]

人工扫描来源为本 Codex 回合的文件编辑和命令记录，从核对派发到本报告。远端动作一项，SSH #2824 使用 `read_terminal_241.sh` 做只读核实。本地写入为新建本任务目录、脚本、检查输出和报告，以及包装器自己的请求与回执日志。远端写入、删除、覆盖、发信号、部署、启动训练、评分与 GPU 演练均为零。既有 poll4 的定期探测继续独立记录。[C06][C07][C11][C15]

```claims
C01 | sha | DISPATCH_CL417_V2_TERMINAL_READONLY.md | 1fe441cdfe87e9a58145d41ea40b2a82374a25494fd0caf72ee93bccbff6a62a
C02 | output | CLAIMS_DISPATCH_CL417_V2_TERMINAL_READONLY.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | cl613_cl417_cl612_gate/WALK_CL417_v3_MY_20261124.md | 411471eaf101cc5f474808bb532034a4d4cb59decdddc6859fd0617c7a017ae3
C04 | sha | cl574_cl417_my_prelaunch/RULING_CL417_STEP4_PRESEND_QUERY.md | f406950a0d3613e4215e1d13d999652358fae3dc63e65bbfbc3f7b342aa04b1c
C05 | sha | cl417_exposure_retraining/checks/20261123_cl534/part5/poll4/frozen/records/poll4_run_02/tick_00003.txt | a91a2e47631bbf714ece60b1744ef0315f680a174cd50807e8dc848e168e2bbb
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2824_10.4.42.241/meta.json | 64fed94c31b4c371600f05c8a7e59ddc00e5a63f81de5c505a7e0154c379341d
C07 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2824_10.4.42.241/stdout.txt | db26bc88bcd2dabfe602139c11640433a22c359c811ff77433771e6732e491ff
C08 | sha | cl417_exposure_retraining/checks/20261124_v2_terminal_readonly/records/terminal.json | 0105fc461562d03a95837f71df551b4d76f235924e429ae989ec363c40e96ebd
C09 | sha | cl417_exposure_retraining/evidence/start_mx-v2/run_record.json | 75f4a39e2ca265beb858b33cbef3920ca23742185e5e075fd2d17866bf74e6d9
C10 | sha | cl417_exposure_retraining/evidence/start_mx-v2/stdout.txt | 3455760f94ec6538fb98ee5956a6ffb56909101c84a19333fc9b46789cc5766d
C11 | sha | cl417_exposure_retraining/checks/20261124_v2_terminal_readonly/read_terminal_241.sh | 60a45ae963e80b6780ccba6a128dfd62a5031248479655a182018b98e4bcf9c0
C12 | sha | cl417_exposure_retraining/checks/20261124_v2_terminal_readonly/records/receipt_checks.txt | 5d378c3e2c0d53476423cf0809d6e773811c299585a53b0a0921f4df00fa5852
C13 | sha | cl417_exposure_retraining/checks/20261124_v2_terminal_readonly/records/reader_fixture_checks.txt | 76c299329589b894d092d28923d80537d2d822be1cf15c1465d298bc0ad6855d
C14 | sha | cl417_exposure_retraining/checks/20261124_v2_terminal_readonly/validate_reader.py | 9ca5875d6e99f10b6badb96d95442411336aeece53c3fc706a0f0cd653785021
C15 | time | cl417_exposure_retraining/checks/20261123_cl534/part5/poll4/frozen/records/poll4_run_02/event_00001.txt | 1 | contains "2026-11-24T22:37:38+08:00"
C16 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/DELIVERY_CL417_WATCHER_v5r3.md | 22213049b0f9dfc12d9ca3b1d6ebf4b2c8512def6a84841e628bbdf63dd44d1e
C17 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/final_package.txt | f62eb2289779ac521f04008fb5c8e6f00316d67c99fca5af5124883976b65b07
C18 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/card.txt | 4daf5d8e63979e17ecb98d443602a13a680d15a1d65d41c4754dd1eb7e56fca7
C19 | sha | cl417_exposure_retraining/checks/20261123_cl612/records/revtest_02_output.txt | e12aa9297329d3ce3c5a8e566952f32d1176f24a4d1784543b307bf055cbd6cc
C20 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/train_entry.py | c67875a05117c72e4c4f9bf57bcddf7272551c1ba300ddd64da2b4037c0fcd25
C21 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/final_receipt.txt | aaecfcde7389f3b6aee6e1921886f70deaab460d063a4b31575d950cc9032c36
C22 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/final_pass.txt | b748fd2daf118578c3c4f9bfc4845eb46867562936c6959c9ffbcab1700067ee
C23 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/final_peak.txt | cdba702a74632717ccd2c55c46b90020bd0cb634f52deee5a23ca2fe151d58de
C24 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/final_timeout.txt | 1030510ee8c487d259c683915406c92f67d660a18c1c803f04440a73da9ad308
C25 | sha | cl417_exposure_retraining/checks/20261124_v2_terminal_readonly/verify_receipt.py | 44d8c59dbd4997c1de747e705a4df1c607cfd5bbdf67f5415b05f833ebb4df10
```
