# CL v0.97 G3b 只读取回报告

结论：**计划 §4.3 的通过条件三项同时成立：驱动实际 rc 0、报告 PASS、实际 ACCEPTANCE 内容与绑定逐字段相符。当前树核对也成立。工具退出 0。**

本报告只陈述这些读数，不写「已验收」：G4 本地登记未做、未批，CL94 D0 也没有动。工具已停。

## 1. 依据与执行

- 批准附言 `APPROVAL_NOTE_CL_v0_97_G3b_execution.md` 030c3a6de4e2a32cadcbc85c9c045f5018fee1ca6bbe23885c6a02fad482d54d；时间补充 `APPROVAL_NOTE_CL_v0_97_G3b_timing_amendment.md` 85b145678104845d33f55d91b8b1a4c21e8a892915d65845cfcefcc8d8bd7744（撤销 18:00 条件）。执行前核对绑定的 G3a 报告、申请、runner、公共部分、stdin，全部相符；交付清单 32/32。
- 18:00 定时已在核对前取消，没有触发。
- 用户现场确认原文（逐字，已记入 `PAYLOAD.json`）：「确认，VPN已连接，其他会话和限制终端都已经处理」。
- **SSH 恰好一次：** 本机 2026-10-31 17:36:58–17:37:05，rc 0，stderr 0 B，stdout 62 行（6,386,122 B），全部可解析，末行是 `done`，`remote_completion_unknown` = false。等待上限 7,200 s，实际约 6.5 s。
- stdin 061a80d27019176f90037c931ad4fe2d2b6ec0552fd23e3e1ca1f6a819636b52。门脚本没有写入代码。服务器时钟 17:33:03 +0800，比本机慢约 4 分钟。

## 2. 状态与身份

状态 `EXIT_RECORDED`，原因 `exit_record_identity_fits`。

| 项 | G3a 回执 | 本次服务器读数 | 结果 |
|---|---|---|---|
| wrapper | PID 1577108，start_ticks 691252844 | 相同 | 相符 |
| 驱动 | PID 1577109，start_ticks 691252845 | 相同 | 相符 |
| boot_id | 7658771b-7493-4a22-b3c4-0ed353b1a808 | 相同，未重启 | 相符 |
| wrapper 文件 | 绑定 696bc011… | 取回实算相同，0444 | 相符 |
| 配置、载荷、wrapper、脚本绑定 | `launch_spec` | `started`、`exit_record` 相同 | 无矛盾 |
| 读取时进程 | — | 驱动和 wrapper 都已不在 | 没有运行中的残留身份 |

**退出记录：** `driver_exited`，rc 0，无信号。

## 3. 通过条件

| 条件 | 结果 |
|---|---|
| 驱动 rc 0 | 成立（退出记录，真实 rc） |
| 报告 PASS | 成立：`result` PASS，`problems` 空 |
| ACCEPTANCE 内容与绑定相符 | 成立：31 个比对项全部相符，见 `G3B_JUDGEMENT.json` 的 `section_4_3_fields` |
| 当前树（附言第 4 条） | 成立：本次重读 25a1e50d071e7ad4f3c81e647ca3f5eca0f082b21ccb257f83a98dd5708ae6a0，只 stat |

### ACCEPTANCE 记录（2,653 B，2a3c203d4ab23724fc4dcadccf5672763925502b696f2726e660005de256cf85）

| 字段 | 值 |
|---|---|
| schema / result | `cl75-acceptance-v1` / PASS |
| token / batch | 675f6a5dba724b13a7c382cb01884083 / `train-s02-batch-0001` |
| task / artifact | `cl63-train-s02-batch-0001-autobot-full` / 26266035a907499eadc49cc20947376d |
| `h5_sha256` | 0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486（等于 `checker_plan` 绑定值） |
| `provenance_sha256` | 7d70c5130e75ba8dbed4fef8d9b1561837c769a21f3c573fe706e8811e65c742 |
| `expected_set_sha256` | fa77fe07d6fbc759025e2929659839b9295d6c54908421942ff1358af456c979（等于取回文件实算） |
| `verification_report_sha256` / 版本 | e8d611ee7cd8ee5c3f96b05b8909239170abc092aaafaaac707c209e0732d03d（等于取回文件实算）/ v2.2 |
| `report_sha256` | 05e65b8670b49ba40905214dc011c318a076e20d47599602b61670c059038d4e（等于取回文件实算） |
| counts | S 15,772；A 15,772；class_I 0；class_II 0；reverse 0；unclassified 0；membership_mismatch 0；numeric_out_of_rule 0；released_by_ruling 0 |
| ruling | null |
| 规则 / 合同 / 驱动 | `cl74-v0.74-rev1200-b1022060` / b1022060a1adb66e87be511e8bb704ac4bda384154d34aaae02ff974ccd0f005 / `cl75-serial-v4.1` |
| 配置 | 629c34730bef8e2bc186ffc88a54b88fee7f13ccd1be55d2b19dfd01e8daeea2 |
| 验收时账本行 | CLOSED_RESIDUAL，actual 10,810,093,568 B，task 与 root 相符 |
| `decided_at` | 2026-10-31 16:32:52（服务器时钟） |

### 报告与外壳（来自取回的文件）

- 第 b 层：`product_references` 为空，也就是驱动自己的引用扫描没有命中，wrapper 没有造成拦截。
- EXPECT：rc 0，退出证明通过，回执 clean；判定 PASS。
- VERIFY：rc 0，退出证明通过，status PASS，版本 v2.2。
- 数值：比对 114,832 条轨迹，超规则 0；`moving_distance` 有 4,011 条在容差内，最大绝对差 2.84e-14。成员不符 0。
- 验收前后身份完全相同（`identity_before` = `identity_after`）。

## 4. 时长

由驱动日志和记录的时间戳计算：EXPECT 约 293 s，VERIFY 约 39 s，从 run 目录时间戳到退出记录共约 341 s。日志里只有 EXPECT 外壳的一次心跳，记录 `memory_current_max` 6,291,787,776 B，`swap_current_max` 0。这只是这一批的观测，不是预测。

**断连后的表现：** 退出记录的时间比 G3a 的最后一行（SSH 结束前）晚约 222 s，且 VERIFY 外壳是在这段时间内启动并完成的。这说明**本次** wrapper、驱动和 `user@` 下的外壳都撑过了那次 SSH 结束。这是一次观测，不是对 linger 或 logind 策略的证明。

## 5. 写入范围（计划 §4.5，只登记）

| 比对 | 结果 |
|---|---|
| `acceptance` 目录新增 | 只有 TOKEN 目录和 `ACCEPTANCE_TOKEN.json`，没有预期外项目，没有删除 |
| `CTRL` 顶层 | 相对 G3a 启动前无新增、无删除 |
| TOKEN 目录 | 恰好一个 `run-1793435231731302525` 和 launcher 目录；条目都在读写清单内 |
| TOKEN 目录文件合计 | 4,761,140 B（只登记，不作判据；未含 2,653 B 的 ACCEPTANCE 记录） |
| `OUT` 树 | 等于期望值，9 条目、8 文件 |
| `CODE` | 全部绑定 SHA 相符 |
| 账本行（本次 RPC） | 仍是 CLOSED_RESIDUAL，actual 10,810,093,568 B |

文件体积：`expected_set.json` 4,704,003 B，`verification.json` 18,663 B，报告 10,245 B，均未超上限；所有文件完整取回，SHA 由本地核验。`/tmp`、`/dev/shm` 是外壳私有挂载，这里没有读。

## 6. 这份报告不能说明的

- **G4 未做：** 本地登记簿 `cl74_contract_revision\ACCEPTANCE_LEDGER.jsonl` 没有改动。
- **证据层级：** 结论来自驱动和验证器按既定规则计算的结果，经取回文件的 SHA 与字段核对。本工具没有独立重算 EXPECT 或 VERIFY，也没有读 `0.h5`，当前树只是 stat。
- **数据内容：** `section_1_1` 是 NOT_APPLICABLE（`compare=false`，只跳过样本逐值对比）。这是本批既定路径，不是逐样本内容检查。
- **其他 HELD 行：** 生产账本里 token 973eb53b…（batch-0001 sample gate）的 1,073,741,824 B HELD 行，G3a 读到过，本工具没有处理，它不在本批准内。
- **WRITE 的 -9：** 原因仍未定。本次验收外壳正常退出，不说明那次的原因。
- **external 总量与磁盘闸：** 仍未证，启动前的未知值保留。

## 7. 证据

`evidence\g3b\read_01\attempt_01\`；同一读再跑退出 4，再读须另批。取回的文件在 `files\`。

| 文件 | SHA-256 |
|---|---|
| `stdout.jsonl` | 635866496407e2a5ed970ed0009a9e9b1616cfaa2d382f499e4fe6c3a43abf71 |
| `G3B_JUDGEMENT.json` | 5cf41596f35d7476e740da3adc18cd91f4f392bb03c0e4d5e55c7622534ac421 |
| `SSH_EXIT.json` | f3bbf77095c1b9da03188048b9e7108c4d7ada2a6b99583745c31a9823df3abb |
| `attempt.json` | fd7438638859faa495522629fc2d6c97bb03e4e090da9479da14ec7a0a3c2df0 |
| `PAYLOAD.json` | 3d0fa45d046c88cc7df914c94a944a9298e369cea8d0ea0d0aab5ed1d0e49b67 |
| `stdin.sha256` | c57f252f21bec825620ca493f57daca2c2ea04ba55c2aa032ed679bb2a1d0f02 |
| `stderr.txt` | 空 |
| `files/ACCEPTANCE` | 2a3c203d4ab23724fc4dcadccf5672763925502b696f2726e660005de256cf85 |
| `files/ACCEPT_RESIDUAL_REPORT.json` | 05e65b8670b49ba40905214dc011c318a076e20d47599602b61670c059038d4e |
| `files/expected_set.json` | fa77fe07d6fbc759025e2929659839b9295d6c54908421942ff1358af456c979 |
| `files/verification.json` | e8d611ee7cd8ee5c3f96b05b8909239170abc092aaafaaac707c209e0732d03d |

确认前的列示：`evidence\local_scan\g3b_scan_20261031T093446.589734.json` 21b705a7c28276b1a1bf79fd4502d73d14c92dfaf4650881a1737cda832f751f。
