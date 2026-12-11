# CL739 r2 补充 12：最终部署包第二版——看门狗结束组进程不取决于写超时记录；05 完成记录与清单原子发布

级别 2 - 写错的代价是冻结一个在真实运行里可能停住或让驱动崩溃的包；恢复途径是本补充只用合成收益，之后还有一次小范围 GPT 差异确认与负责人签字，都在任何真实读取之前。
Action: run [最终部署包 C02]
写于 2026-11-30 02:01，审查方。skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C04]，照附。收件：交付了 `DELIVERY_SUPP11_CL739.md` [C03] 的 Claude Code 会话（CL739 执行方）。负责人发出本文件即批准第 2 节第 2 条在 241 上运行。写入：本机 `T5\cl739_v1_3_and_stage0_dispatch\` 下新建 `v1_3_final2\`、新包与新记录；241 上演练目录下新建子目录。

## 0 依据

- GPT 一侧终审 [C05] 判 REVISE；审查方把关 [C01] 采纳其中 A、B 两条（看门狗、05 发布窗口），C 条的措辞由审查方改走查与证据。
- 最终包 [C02] 其余部分不动，07 副本仍是 07 冻结候选 [C06]。

## 1 要满足的性质（写法由你定）

1. **到时限时，结束组进程不取决于写超时记录是成功、失败还是阻塞。**
   - 超时记录尽力写；写不成时读数文件缺失，即 07 第 3 节第 9 项已登记的“缺失或不完整”。写成时内容照旧。
   - 必须失败的情形（都在 241 上、真实链的启动方式、合成表）：组进程挂在屏蔽信号的忙循环里，同时 (a) 写超时记录抛出 OSError，(b) 写超时记录阻塞超过余量；两种情形下组进程都要在时限加余量之内结束。现在的包在 (a) 下不结束（看门狗在发信号之前退出）[C07][C08]。
   - 冻结记录照实写限度：组进程卡在不可中断的 I/O 时，SIGKILL 要等那次 I/O 返回才生效。
2. **`DONE.json` 与 `MANIFEST.json` 各自原子发布，从不留下空的或半截的文件；字节与 r2 相同。**
   - 必须失败的情形：在发布这两份文件的过程中注入被杀，组目录里不出现半截的 `DONE.json` 或清单，驱动不因解析失败而崩溃 [C09]。
   - 清单里列有 `DONE.json`，次序不必改；“完成记录在、清单缺”的情形由文件本身可判，你在冻结记录里写明。
3. **正常情形不变。** 两项策略的恒等组：05 输出与 r2 逐字节相同（含 `DONE.json`、清单）；读数与最终包在 241 上的 `s11_final_*` 逐值相同。
4. **改动范围。** 与最终包相比，只改 `cl162/s07_watchdog.py` 与 `cl162/run_planted.py`；07 副本、驱动、读数模块与读数比较脚本逐字节不变。若做法要动别的文件，停下报告。

## 2 你要做的

1. 第 0 步：核本补充与 [C01]–[C10] 的摘要、本补充旁的原名回执以 `RESULT: PASS` 结尾且记的是收到的字节；不符就停下。
2. 建 `v1_3_final2\`、打包；在 241 上照真实链的启动方式跑补充 11 跑过的 30 项（P34 用 P34F）与第 1 节新增的必须失败情形，两项策略在 `syn_noise` 上的恒等组各一次，比较照第 1 节第 3 条。部署前只读核前提，新路径都不存在；部署回执与测试原始输出由 SSH 记录保留。
3. 写 `FREEZE_RECORD_v1_3_r2.md`（新文件，未签）：由 `FREEZE_RECORD_v1_3.md` [C10] 改出；取代说明改成新包与它对最终包的差异；“补充 09”一节里看门狗的处理次序照新代码写，并写上第 1 节第 1 条的限度与第 2 条的残余窗口；其余不改，附范围检查。

## 3 停下报告的情形

- 需要改 05、06、07 的字节或任何判据、读数、登记计数；需要改驱动、读数模块或读数比较脚本。
- 任何一步会打开真实收益或标签表。
- 检查第二次不过：不为通过而改检查，存原始输出，停下。

## 4 交付

`v1_3_final2\` 代码、新包与逐文件摘要、与最终包的差异清单；验收计划及首次运行前记下的摘要；241 的测试与比较原始输出；`FREEZE_RECORD_v1_3_r2.md` 与它对 `FREEZE_RECORD_v1_3.md` 的 diff；会话扫描。然后停下。

```claims
C01 | sha | T5\cl786_cl739_gate_cl785_review\GATE_CL785_CODEX_REVIEW_r2.md | 13d7480418040fee202de9cc9031774bcc80e37abd686454827e5fc4d22c7b9e
C02 | exec | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_final.tar | dc4a9af0c9d3e683737b0d536a19f673a8968393fd2ada54c096c5db471c5c48
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP11_CL739.md | 8a274c062d6e6b743cada95c807db1cc0ce2b84d19de328fcbc0a8d4b08e505c
C04 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C05 | sha | T5\cl785_cl739_final_review_gpt\REVIEW_CL785_CODEX.md | 11c44353e58f60fccb412be5aa249337446ad35ba2f2e698f8f2d70f1bb4368a
C06 | sha | T5\cl782_cl739_final_package_dispatch\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_v1_0_FREEZE_CANDIDATE.md | cc02811c4017b3248f4c3652f2016e68eb4a0e017924facf903f9c7953e34839
C07 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\s07_watchdog.py | 58 | contains "ours = write_new(final, rec)"
C08 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\s07_watchdog.py | 115 | contains "except BaseException:"
C09 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\driver_planted.py | 384 | contains "d = read_json(done)"
C10 | sha | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3.md | 8a1c184de41084ff45b148ae89246b21a2f9ec5125af566fce270ee8342a7449
```
