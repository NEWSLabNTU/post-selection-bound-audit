# 审查方附页：v1.3 冻结记录（与冻结记录一起送审、一起签）

级别 3 - 写错的代价是冻结后有人照包内测试清单重跑、看到 P34 失败或读数里的 “test value” 字样而误判包有问题；恢复途径是本页与冻结记录 [C01] 一起交 GPT 一侧终审、一起签字，签字前可改。
Action: none
写于 2026-11-30 01:43，审查方。skills 发布 `T5\cl635_skills_release_active`。依据：负责人 2026-11-30 01:39 的安排（附页写这两件事，冻结记录本身不动）；把关记录 CL782 [C02] 第 3 节。

## 0 本页的地位

- 本页补充冻结记录 `FREEZE_RECORD_v1_3.md` [C01]，不改它的任何字节。负责人的签字记录同时点名两份文件的摘要。
- 解锁文件只绑定冻结记录本身：解锁键 `freeze_record_v1_3_sha256` 要等于派生入口收到的冻结记录文件的摘要 [C03]。本页不进解锁，它的绑定靠签字记录。

## 1 包内 P34 已被包外 P34F 取代

- 最终部署包 [C04] 里的 `tests/test_cl739_supp09_r3_fix1.py` 的 `P34NormalCaseVsR4` [C05] 拿恒等组读数与 r4 逐值比较，要求零差异。最终包换入 07 冻结候选之后，合成表读数的 `addendum07_sha256` 是包内副本的摘要 cc02811c…，r4 一侧是测试值 ece1c6bb…，这一项必然不同，所以这个测试按设计会失败。它留在包里不改、不运行。
- 取代它的是包外的 `tools/test_cl739_supp11_p34.py` 的 `P34FFinalVsR4` [C06]：同样比较两项策略的 05 输出与读数，只豁免 `addendum07_sha256` 一项，并核它等于包内副本的摘要。它在 241 上随最终包跑过，通过 [C07]。
- 放在包外的原因：补充 11 第 1 节第 1 条要求最终包与 r5 包只差两个文件 [C08]；放进包就成了第三个。
- 日后要在最终包上重跑测试的人：测试清单用补充 11 交付在 241 上跑的那 30 项，其中 P34 换成 P34F。

## 2 合成表读数的 `binding` 字段仍写 “test value”

- 读数文件的 `binding` 字段：真实表上记 “CL739 unlock key addendum07_sha256”，`addendum07_sha256` 取自已核过的解锁 [C09]；合成表上记一段固定文字，末尾写 “(test value until the frozen addendum 07 is bound)” [C10]，`addendum07_sha256` 取包内副本的摘要。
- 最终包换入 07 冻结候选之后，包内副本已不是测试值，这段固定文字不再准确。它只出现在合成表的读数里，不含摘要，真实运行不走这一支。
- 不改的原因：改它要动 `run_planted.py` 的代码字节（不只是注释），最终包就不再只差两个文件，241 上的验证要重做；而它对真实读数没有任何作用。

```claims
C01 | sha | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3.md | 8a1c184de41084ff45b148ae89246b21a2f9ec5125af566fce270ee8342a7449
C02 | sha | T5\cl782_cl739_final_package_dispatch\GATE_CL782_SUPP11_DELIVERY.md | 12cc24f0d051ae5b6afdaa16a24a7714e5ed8ff30147dcb352d1050c2a497b7f
C03 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\run_planted.py | 99 | contains "('freeze_record_v1_3_sha256', a.freeze_record)"
C04 | sha | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_final.tar | dc4a9af0c9d3e683737b0d536a19f673a8968393fd2ada54c096c5db471c5c48
C05 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\tests\test_cl739_supp09_r3_fix1.py | 96 | contains "class P34NormalCaseVsR4(S8Base):"
C06 | line | T5\cl739_v1_3_and_stage0_dispatch\tools\test_cl739_supp11_p34.py | 50 | contains "class P34FFinalVsR4(S8Base):"
C07 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_final\files\logs\tests_supp11.log | b2b525328e6910214481614f9500b758a91e26b938b794352749f3de8390199c
C08 | sha | T5\cl782_cl739_final_package_dispatch\PROMPT_CL739_r2_SUPPLEMENT_11_FINAL_PACKAGE.md | 85ec88de7d597b3b0fcb15324de2682b6f4a4423c8784ebcc75a22cb83158733
C09 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\run_planted.py | 116 | contains "'binding': 'CL739 unlock key addendum07_sha256'"
C10 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final\code\cl162\run_planted.py | 119 | contains "(test value until the frozen addendum 07 is bound)"
C11 | sha | T5\cl739_v1_3_and_stage0_dispatch\tools\test_cl739_supp11_p34.py | c92c75b2f401d5f36b15a0c3648552920e2730abbbe9e017ddf36ab1ba7b2acd
```
