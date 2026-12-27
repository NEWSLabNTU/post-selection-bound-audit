# 验收计划补充一：策略训练前先封存（入口 r6，科研（11），2026-12-23）

接 ACCEPTANCE_PLAN_T1_R5_20261223.md（9b1e5b6d…）。依据：SUPP02_NDP_T1_MEMORY_AND_EARLY_SEAL_20261223.md（ed9732bc…）第二节。本补充在第一次运行下列检查之前写成。只用本机自造数据。

被检对象（首跑前摘要）：entry36/seal36.py 71f3d54227f5e43151716b0b96ea326a0712f2e03f9bd8869a7a487807c86f63；entry36/entry36.py 785a348c0c31002517dfa4cc63ac870d3fbe529af92397f340e62d5d4542c7c8。
检查脚本：walk_t1_r12q.py 81be05b615efcdb21f64d918ccf864422a0ef798a31b13dbcdec6819658aab73；test_seal36_01.py fb1528fafbc2a342eda6f422d7311afa65cbd54c6e3d48ab71a2734c7c069ccc。对照输出：out_r11q_good01（同一批自造数据、入口 r5、无封存）。

| 行 | 性质 | 检查与期望值 | 必须通过的情形 | 必须不通过的单项违例 |
|---|---|---|---|---|
| S1 | 每颗在策略训练开始前封存；封存件齐、摘要自洽、不含策略对照 | test_seal36_01.py good：seal_log 三颗 sealed；封存在 policies.run 里发生；五个文件；SEAL.json 摘要等于文件摘要；compare.json ok | r12q 正常走查 | 任一颗缺件、摘要不符或含 controls 即 FAIL |
| S2 | 早封存 + 策略对照 == 最终写出的文件 | 同脚本独立比：两文件逐字节，seed.json 字典 final == seal + controls | 同上 | 见 S3 |
| S3 | 少一项、改一项、多一项都必须比不过 | 在一颗封存的副本上逐个删 seed.json 的每个键、改一个值、加进 controls、删一行、改 npz 一个字节，seal36.compare 每个都必须判不等 | — | 任一个被判相等即 FAIL |
| S4 | 封存失败只记缺口，不中断，不影响后面 | walk r12q sealfault（write_seal 直接抛错）＋ 同脚本 fault | 走查到底、三颗都记下失败、无封存件、S6 成立 | 走查中断或正式产物有字节不同即 FAIL |
| S5 | 封存件不放真值坐标和逐帧误差 | seal36.clean 对每个封存项为真；对加了 30 个数、30 对数、键 gt、(30, 2) 数组的副本为假 | 同上 | clean 放过任一注入即 FAIL |
| S6 | 有无这一步，正式产物逐字节相同 | early_seal/ 以外的全部文件与 r11q 逐字节相同、文件集相同 | 正常与出错两种走查 | 任一文件不同即 FAIL |

位置说明：封存放在 restricted/early_seal/<种子>/，不放 restricted/<种子>/，因为读本的 main.private 用独占方式新建 restricted/<种子>/，先放进去会让正式写出失败；导出程序和联合重拼只按名字读文件，不遍历 restricted。
