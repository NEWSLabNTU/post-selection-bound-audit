# CL739 r2 补充 08 r2 交付（本机部分）：v1.3 r4——05 完成记录先于 07 读数；丢掉单位的分母；07 摘要来自解锁

- 补充 `PROMPT_CL739_r2_SUPPLEMENT_08_R2.md`（49dc3ab5…）：原名回执以 `RESULT: PASS` 结尾、记的摘要等于收到的字节；同目录 `…_R4_FAILURE_AND_COUNTS.md` 是未发的 r1（C08），以 r2 为准。C01–C11 逐个相符（C10、C11 两行在 r3 驱动里原样存在）。有据的矛盾：无。
- 没有读任何真实收益或标签表；没有第二族运行；没有改 07、05、06 的字节；驱动、读数脚本没改；r3 及更早的树与包都没改，r4 是新树。没有用子代理或工作流。
- **241 上的确认（第 3 节）还没有做**：部署 #3134 在连接阶段超时、没有执行任何命令；之后 #3135、#3136（一次 VPN 重连后）、#3139、#3140（你重连 VPN 之后）都在 SSH 握手阶段超时——TCP 端口 22 可以连上（`Test-NetConnection` 为真）、ping 正常，但 15 秒内没有完成 SSH 握手，像是 241 上 sshd 响应过慢（此前演练时平均负载曾到 65）。#3138 一次是 ssh 包装器本机编号与并行会话撞号（包装器按文件夹数 + 1 编号，另一会话同时建了 #3138），没有连接，重试即过。r4 部署脚本 `remote/s_supp08_deploy_01.sh`（0da45705…）已写好、未执行；241 上 r4 的东西一样都还没有。

## 停下或待审查方定的事

1. **P28 第二次失败，我停在这里，没有第三次改检查**（与此前 P05.gate 的做法相同）。原始输出说明代码行为符合性质，失败是检查写法：
   - 第一次运行（`records/local_tests_supp08_run1.out`）：注入运行的 `CONFIG.json` 按设计记下 `test_inject`，检查把它当成 05 输出被改；断言在循环里，只跑到第一种注入。另有一项报错是我按名字导入了 r2 的 `P01DerivedEntry`，unittest 把旧类（旧解锁，无新键）也收来跑，r4 按设计拒绝。修订记录 `records/CHECK_SCRIPT_REVISION_02.md`（9129d33e…），新文件 `tests/test_cl739_supp08_r2.py`，摘要先记于 `records/acceptance_plan_digest_r7.txt`（19:21:07）。
   - 第二次运行（`records/local_tests_supp08_run2.out`，28 项：27 通过，P28 失败）：六种注入都跑了。载入→`load`、计算→`compute`、超时→`timeout`、内存不足→读数文件缺失，都按期望；驱动对六种都判 `complete`、不停链、一次尝试。两处不合是检查写法：(a) 我在修订里把“读数文件不算 05 输出”的过滤丢了，所以 `05_diff` 只列出 `supp07_readings.json` 本身；(b) 我给六种注入都设了 2 s 时限，夹具上真实计算约 3 s，写出、写到一半两种在到达写出之前就先到时限、记为 `timeout`。
   - 诊断（不是检查，只打印原始值）：`tools/diag_p28_write_partial.py`（1171b262…）以默认时限跑写出与写到一半：两种都 rc 0、`failed_stage = write`；05 输出除 `CONFIG.json` 的 `test_inject` 一键、`MANIFEST.json` 的 `CONFIG.json` 一行外逐字节相同；写到一半留下 `supp07_readings.json.partial`（`records/diag_p28_write_partial_run1.out`）。
   - 请审查方裁定：是否同意按上面 (a)(b) 再出一版 P28（只给 hang 设短时限、恢复读数文件的排除），或以诊断输出代替。
2. 241 确认要等 SSH 恢复。恢复后我只需执行已写好的部署脚本（在新子目录 `code_r4` 下跑测试、两项策略的恒等组与 r2/r3 比较、驱动下 SIGKILL 一次），无需改动。

## 本机结果（第一次运行后改了检查的那一项之外）

| 性质 | 检查 | 结果 |
|---|---|---|
| 1 05 完成记录与清单先于 07；05 输出与 r2 逐字节相同 | P27（两项策略 + 次序检查的必须失败） | 通过：两项策略 r2 的每个文件（含 `DONE.json`、`MANIFEST.json`）在 r4 里逐字节相同，r4 只多读数文件；`done` 在 `section 3 start` 之前 |
| 1 07 阶段各种结束方式不使驱动记失败 | P28（六种注入）、P29（驱动下 SIGKILL） | P28 见上（行为正确、检查写错）；P29 通过：组记 complete、一次尝试、无停链、读数文件缺失 |
| 2 丢掉的个数相对全体 | P30 | 通过：总数 = 全部录制 40、车日、相邻对；r3 的分母恰少数没有合格相邻对的 7 段录制 |
| 3 07 摘要来自解锁 | P31（含继承的 P01 五项，用带新键的解锁） | 通过：缺键在读数组前拒绝（数组删去也拒绝）、不符拒绝、相符时读数记解锁值；合成表写明测试值 |
| 4 第 7 项尺度全 0 无定义 | P32 | 通过 |
| P20–P26、P03 | `tests.test_cl739_supp07`、`tests.test_cl739_r2.P03FamilyOne` | 全部通过（P03：202 个文件与 v1.2 相同） |

## 交付物

| 文件 | SHA-256 / 说明 |
|---|---|
| `v1_3_r4/code/`（`V1_3_R4_FILE_SHA.txt`） | 与 r3 的差异（`records/compare_r3_r4.out`）：改 `cl162/run_planted.py`（b330a086 → 90c965f6）、`cl162/supp07.py`（95452607 → 2e7905a7）；新增 `inputs/addendum07_bound.md`（ece1c6bb，测试值）、`tests/test_cl739_supp08_r2.py`（f1f0e39a）；其余 41 个文件逐字节相同 |
| `V1_3_PACKAGE_CL739_candidate_r4.tar` | d31d131d20f489c49a645d5ba495b28ad5dea98e0d6644ad134882734fee70e3（45 个文件）。先打的一版含被取代的测试文件，存为 `records/superseded/V1_3_PACKAGE_CL739_candidate_r4_draft_with_superseded_test.tar`；被取代的测试 `records/superseded/test_cl739_supp08.py`（e1a76899，与原件同） |
| `ACCEPTANCE_PLAN_CL739_SUPP08.md` | 02c84fd3…；摘要 `records/acceptance_plan_digest_r6.txt`（10:26:07）；修订 `records/acceptance_plan_digest_r7.txt` |
| `FREEZE_RECORD_v1_3_CANDIDATE_r4.md` | 取代 r3；补充 08 一节写实际次序、状态记录、驱动对各种结束方式的判定；删去 r3“任何异常都被捕获”的写法；解锁新键写进“真实运行的前提”；不定稿 |
| 241 脚本（未执行） | `remote/s_supp08_deploy.template.sh`、`remote/s_supp08_deploy_01.sh`（0da45705…）、`remote/run_r4.sh`、`remote/driver_kill_r4.json`；工具 `tools/compare_readings_r3_r4.py`（1b5c54cb）、`tools/kill_under_driver.py`（4bfaa1bd） |
