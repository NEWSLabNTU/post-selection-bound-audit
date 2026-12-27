# 验收计划 r11：第三次复核以后

Tier 1 - 若本件有错，会让负责人按错的话放行，或为一份补充记录停下一颗；本件的运行都用造的真值，可以重做。
Action: run（本机和 241 上的造数测试；不碰标签，不写账本）

代替 ACCEPTANCE_PLAN_r10.md（留着）。K1 至 K22 照旧，kept_try51 换成 kept_try52，mutants_r2 换成 mutants_r3。K14 改：`F_decision` 不再放宽，处置与 13:24 交付的那一版相同。上一轮（tk3，82 份结果都与该有的相符）的程序和测试原样留在 records/as_run_tk3。
写本计划之前，已在副本上跑过 plain、五个 beside 场景、kept_try52、查看脚本的测试和 mutants_r3 的后五种。

| 号 | 性质 | 用什么查 | 期望，和它的来处 | 必须通过的一例 | 必须不通过的一例 |
|---|---|---|---|---|---|
| K23 | C 断掉时停下来的问话，写明放行的是哪一份 F，不论那一段是第一次的还是重算的 | run41.py 的 beside_gone（07、08）、beside_again（06） | 交接出去的文件夹是 stage_01 就写“先封存的”，是 stage_02 就写“重算的”（第三次复核第 1 条） | beside_dies 的 08 | mutants_r3 第 26 种（从 0 数），一律写“先封存的” |
| K24 | `F_gain`、`F_pick` 封存以后坏了、没了或没有日志行，收尾不问人；名字写进交接，查看脚本印出来 | beside_gone 的 06，封存以后改掉一个字节 | judged 是 none，changed 是 F_gain，验收退出码 0（件第二节第 1 条，性质二） | 场景 review 照旧 | mutants_r3 第 24 种 |
| K25 | `F_decision` 重算后不同，仍停下等人，与 13:24 交付的那一版相同 | beside_gone 的 08 | F_differs，differs 是 F_decision（主线件第一节第 2 条，每颗那一段不改） | beside_C，只有 F_gain 不同时不停 | mutants_r3 第 27 种 |
| K26 | 重算的那一段缺 `F_gain` 而先前那一段有时，查看脚本写明它封存过、到先前的文件夹里找 | beside_again 的 07；watch/test_watch41.py | 两段的 F 摘要相同，F_gain 在 stage_01 | 从来没有写成的那一种（beside），只写缺了 | 测试里逐字比 |
