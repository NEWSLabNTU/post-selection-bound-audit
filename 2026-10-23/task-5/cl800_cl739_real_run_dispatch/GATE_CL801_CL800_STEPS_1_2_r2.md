# CL801 把关（r2）：CL800 第 1、2 步交付（241 只读核对、部署与配置）

级别 3 - 写错的代价是启动后才发现解锁、配置或监视有错，真实表已读；恢复途径是启动之前，第 1、2 步都不读标签。
Action: none
写于 2026-11-30 11:31，审查方。对象：交付 [C01]；派发 [C02]。

## 1 结论

接受第 0–2 步。启动前只改一处：恒等组那一段的轮询间隔照签字附页改为相邻开始相隔不超过 60 s（裁定 `RULING_CL800_POLL_AND_START.md`，同目录）。卡被别人占着不阻挡启动，理由见第 3 节。

## 2 核对表

| # | 项 | 来源 | 我的核对 | 结果 |
|---|---|---|---|---|
| 1 | 三次 SSH 的请求是交付的脚本 | #3305、#3306、#3307 的 meta.json 与脚本摘要 | 请求摘要分别等于 step1、step2_r2、poll 脚本；rc 都是 0 | 符 |
| 2 | 表头与切片 | #3305 stdout 第 31–32 行 [C16] | 851b774a… 与三个切片摘要，等于解锁 [C04] | 符 |
| 3 | 运行根目录当时不在 | #3305 stdout 第 50 行 [C15] | `real_v13 absent` | 符 |
| 4 | 部署 49 个文件 | #3306 stdout | 49 行 OK，无 FAIL | 符 |
| 5 | 配置逐键差异 | 我用脚本比较 [C05] 与 [C06] | 改、加、删的键正是派发点名的各键；`delta`、`parallel`、`threads`、`env`、`stage0_draws` 等不变 | 符 |
| 6 | 包装与启动 | [C07][C08] 逐行读 | 启动前五道门（空间、文件不在、无本账号进程、无 MPS、配置摘要），包装摘要相符才启动；退出码先写临时名再改名 | 符 |
| 7 | 轮询只读、只打印允许的东西 | [C09] 逐行读 | 不打开选择记录、进度行、驱动输出、readout、组输出；恒等组名 `F1_d00_G_direct_main_k00`、`F1_d00_P_del_del_k00` 与 `planted.LEVEL0_FORM` 一致 [C10]；`system` 标记的写法见 [C11] | 符 |
| 8 | 访问日志开始前登记 | 日志末尾 | 目的、计数（每组每次尝试各读一次）、状态“尚未启动”都在 | 符 |
| 9 | 轮询间隔 | 交付“我做的取舍”第 1 条；附页 r6 [C12] | 交付在第二个 `system` 标记之前每 5 min、之后一次结束后再等 60 s；附页签字字节写“至多每 60 s” | 不符，裁定改 |
| 10 | 执行方自己的两处过程问题 | 交付“过程中的事” | 命令行探查、删去自己一份只有语法错误回溯的输出：都只涉及它自己的工具，没有碰到运行与 241 | 记下，不追加处理 |

## 3 卡被占时启动的判断（推断，未测）

- B 的决定看第 1 阶段的实际墙钟：外推值超过 168 h 才把 B 从 19 减到 9。按机时文件 [C13][C14] 与满档的第 1 阶段（G_direct 10 组、P_del 5 组），第 1 阶段实际墙钟超过约 38.8 h 才会触发 B = 9；第 1 阶段的名义工作量折合约 13.6 h。
- 也就是说，相对机时文件的口径，第 1 阶段要整体慢到约 2.85 倍（按并排 2 组都满效计，再乘以并排的实际效率）才会减 B。首轮真实运行与别人同卡时实测的放慢是 2.777 倍 [C14]；驱动每次起组都挑空余最多的卡，两个并排组很可能分在两张卡上。
- 结论：现在启动，B 保持 19 的余量不大但有，等卡的时长无从估计。若负责人更看重 B = 19 的把握，可以等到至少一张卡空出来再回“开始”；这不改任何冻结字节。

```claims
C01 | sha | T5\cl800_cl739_real_run_dispatch\STATUS_CL800_STEPS_1_2.md | 543782e8c81f58f797fdf23abe40cca39333313a6589065de8d424838018a56f
C02 | sha | T5\cl800_cl739_real_run_dispatch\PROMPT_CL800_CL739_REAL_RUN_r2.md | 3428ad0d7f126164df68eff4739f80cd349966e7344759fb0410a74e74066951
C04 | sha | T5\cl800_cl739_real_run_dispatch\UNLOCK_CL739_PLANTED_v1.json | 30222c6c1f6d15d7956aa50f985ef2fc5bf89ec179814b90d9e5550ad1105ac8
C05 | sha | T5\cl800_cl739_real_run_dispatch\exec\remote\driver_real.json | 4ef0201a5e6a91bab793d1dc8d81ff94a8f6ec7ac32ec9eecefc1967e2897985
C06 | sha | T5\cl739_v1_3_and_stage0_dispatch\remote\driver_rehearsal_r3.json | cf06e7e23f85e0037847550d70b19208de3d977255382f63fecf7934a03bf61f
C07 | sha | T5\cl800_cl739_real_run_dispatch\exec\remote\s800_step3_launch.sh | 05ea9ce5e11688919bb691089170248d21e50207f5dd2c76d2e3ed280fa37465
C08 | sha | T5\cl800_cl739_real_run_dispatch\exec\remote\launch_driver.sh | e332f7509c7d301ffc4313f4d5ae4a8db764ab88b69e9e300083129adcd9e5af
C09 | sha | T5\cl800_cl739_real_run_dispatch\exec\remote\s800_poll.sh | e56dcb2496d348b6c03de3ccff8685b7ffae852ea6da2b37d7e54b3c8d55c3c1
C10 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\planted.py | 52 | contains "LEVEL0_FORM = {'G_direct': 'main', 'P_del': 'del'}"
C11 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 381 | contains "mark('system %d %s' % (sysv, a.policy))"
C12 | sha | T5\cl797_cl739_gate_cl796\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r6.md | c9d1e4a34b3a3b115c33486b8faa2bd3ce53f715d10bbcb44ad282a54853ede3
C13 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\inputs\cost\cost_sets_cl730_run1.txt | d178d2f499a7fc50641937fcd7146793ed8973bf1868bc2cb72f8d171ae4513a
C14 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\inputs\cost\cost_levels_cl709_run1.txt | ac3230e583149128e095c432eb31d97d02cecc554dd8ca8f64bda784eea8da19
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3305_10.4.42.241\stdout.txt | 50 | contains "ITEM4_real_v13 absent"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3305_10.4.42.241\stdout.txt | 31 | contains "851b774a4dac14dede299e3cfe7ac3c372fc7bb7c2175010e36ee805eb5e0149"
```
