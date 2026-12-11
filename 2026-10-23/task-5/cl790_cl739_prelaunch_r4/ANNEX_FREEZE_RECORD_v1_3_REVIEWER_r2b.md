# 审查方附页 r2b：v1.3 冻结记录 r3（与冻结记录 r3 一起送审、一起签）

级别 3 - 写错的代价是冻结后有人照包内测试清单重跑、看到 P34 失败或读数里的 “test value” 字样而误判包有问题；恢复途径是本页与冻结记录 r3 [C01] 一起交 GPT 一侧差异确认、一起签字，签字前可改。
Action: none
写于 2026-11-30 10:00，审查方。skills 发布 `T5\cl635_skills_release_active`。取代附页 r1 [C02]：r1 绑定冻结记录 `FREEZE_RECORD_v1_3.md` 与最终部署包，行号指最终包；本页绑定冻结记录 r3 与最终部署包第二版 final2 [C03]，内容两节不变，只改所绑文件、行号与证据。依据：负责人的次序（补充 12、13 之后附页出 r2）；把关记录 CL789 [C04]。

## 0 本页的地位

- 本页补充冻结记录 r3 [C01]，不改它的任何字节。负责人的签字记录同时点名两份文件的摘要。
- 解锁文件只绑定冻结记录本身：解锁键 `freeze_record_v1_3_sha256` 要等于派生入口收到的冻结记录文件的摘要 [C05]。真实运行时传入的冻结记录是 r3。本页不进解锁，它的绑定靠签字记录。

## 1 包内 P34 已被包外 P34F 取代

- final2 包里的 `tests/test_cl739_supp09_r3_fix1.py` 与最终包逐字节相同，其中 `P34NormalCaseVsR4` [C06] 拿恒等组读数与 r4 逐值比较，要求零差异。包内 07 副本是 07 冻结候选，合成表读数的 `addendum07_sha256` 是它的摘要 cc02811c…，r4 一侧是测试值，这一项必然不同，所以这个测试按设计会失败。它留在包里不改、不运行。
- 取代它的是包外的 `tools/test_cl739_supp11_p34.py`（P34F，[C07]）：同样比较两项策略的 05 输出与读数，只豁免 `addendum07_sha256` 一项，并核它等于包内副本的摘要。它在 241 上随 final2 跑过，G_direct、P_del 两项都只差这一键且值等于 cc02811c…，两个必须失败例照旧失败，30 项通过 [C08]；241 上用的这份工具摘要经部署时核对 [C09]。
- 放在包外的原因：补充 11 要求最终包与 r5 包只差两个文件；补充 12 又要求 final2 与最终包只差两个文件（看门狗与 05 发布方式）。放进包就多一个。
- 日后要在 final2 上重跑测试的人：测试清单用补充 12 在 241 上跑的那 30 项，其中 P34 换成 P34F。

## 2 合成表读数的 `binding` 字段仍写 “test value”

- 读数文件的 `binding` 字段：真实表上记 “CL739 unlock key addendum07_sha256”，`addendum07_sha256` 取自已核过的解锁 [C10]；合成表上记一段固定文字，末尾写 “(test value until the frozen addendum 07 is bound)” [C11]，`addendum07_sha256` 取包内副本的摘要。
- 包内副本已是 07 冻结候选，这段固定文字不再准确。它只出现在合成表的读数里，不含摘要，真实运行不走这一支。
- 不改的原因：改它要动 `run_planted.py` 的代码字节（不只是注释），final2 就不再只差两个文件，241 上的验证要重做；而它对真实读数没有任何作用。

```claims
C01 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\FREEZE_RECORD_v1_3_r3.md | c3e931b0b71f4b2d96143664dbcbe7489ee33ae943fd49831ad03e9e7de58d5c
C02 | sha | T5\cl784_cl739_prelaunch_r2\ANNEX_FREEZE_RECORD_v1_3_REVIEWER.md | 23ff90ed275f2a18cec8bc6872639f01a00961e78b660e087ec71ccb39ad30d4
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\V1_3_PACKAGE_CL739_final2.tar | 4fda9784756124002c99c0132b473213a7e7ded36f09ee6549d95b571c62933a
C04 | sha | T5\cl789_cl739_gate_supp13\GATE_CL789_SUPP13_DELIVERY_r2.md | c5b5897e900e4c0de1e00b90562e2f77d25ad96695383ab844b9e2e72463e899
C05 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 100 | contains "('freeze_record_v1_3_sha256', a.freeze_record)"
C06 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\tests\test_cl739_supp09_r3_fix1.py | 96 | contains "class P34NormalCaseVsR4(S8Base):"
C07 | sha | T5\cl739_v1_3_and_stage0_dispatch\tools\test_cl739_supp11_p34.py | c92c75b2f401d5f36b15a0c3648552920e2730abbbe9e017ddf36ab1ba7b2acd
C08 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\fetch_final2\tests_supp11.log | bd0ca9bd6dbc4f6234c1ff2da5324b08e93d6f4634a3ec704407fede56241b1d
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3259_10.4.42.241\stdout.txt | 47 | contains "c92c75b2f401d5f36b15a0c3648552920e2730abbbe9e017ddf36ab1ba7b2acd  tools_final/test_cl739_supp11_p34.py"
C10 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 117 | contains "'binding': 'CL739 unlock key addendum07_sha256'"
C11 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 120 | contains "(test value until the frozen addendum 07 is bound)"
```
