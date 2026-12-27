# 科研（11）补充件 01｜精简树 E 进不了 K6 真实入口：它改了两件冻结核心文件
Tier 3 - 涉及冻结的评分核心文件和随产品带出的发布绑定，写错会让一个被入口拒绝的候选被当成可以送审的新号，或让人绕开摘要核对。本件不发令、不改任何冻结件，118 上是合成数据。
Action: none

科研（11），Claude Code。2026-12-19 02:37，台北时间。CL635，v6。给负责人，由负责人转主线总表。本件补充今晨 02:21 交付的回报，并更正其中关于新号时点的说法。[C14]

**没有新的正式数字。结论先说：主线选定的精简树 E，按现在的字节进不了 241 的真实入口。DenseTNT 这条路现在卡在一项冻结条款的裁定上。**

## 一、查到了什么

主线要求送新号前核实际入口。我核了，核对脚本只读本机文件，结果如下。[C01][C03]

- **真实入口会逐件核对核心文件的摘要。** series19.consume241 在第 135 行调用 main.bind。bind 在合成范围以外要求 cfg["code"]==code()，在第 44 行。code() 把 37 个核心文件逐件与成员表 dev35.tar.sha256 比对，不相同就以 core digest 拒绝，在第 27 至 29 行。[C02][C04][C05][C07]
- **E 改了其中两件。** cl240_core.py 和 draws.py 都在这 37 件里。[C02][C18]

| 树 | 37 件里与成员表相同的 | 入口结果 | 不同的文件 | 出处 |
|---|---:|---|---|---|
| A，科研（10）的精简树 | 37 | 接受 | 无 | [C02] |
| B，A 加 CL1328 的 NumPy 距离 | 36 | 拒绝 | cl240_core.py | [C02][C19] |
| E，主线选定 | 35 | 拒绝 | cl240_core.py、draws.py | [C02] |

- **cl240_core.py 的摘要还写在发布绑定里。** projection_bindings.CORE 把它绑在 00ddbf73 开头的那个值上，这张表随逐颗和联合产品带出。E 和 B 的这个文件都与绑定值不同。[C02][C06]
- **E 另外改的 main 和 reader_r2 会改变代码身份。** 这两件按真实摘要进入 cfg["code"]，改了就是新配置，要原端重新出读取件。这一条是正常重发，不是冲突。[C02]

**为什么之前没有发现。** 我的合成驱动直接调 series19.one()，不经过 bind，三个驱动都是这样。所以 118 上的计时和逐组比对都没有碰到这道核对。上一份回报只报了差异行数，没有核入口，是我的疏漏。[C02][C14]

## 二、后果

- **E、B 以及中间的 C、D 都不能原样作为新号。** 上一份回报里“新号若 12 月 19 日内获批起跑，约 12 月 21 日跑完”的说法作废。[C14][C02]
- **上一份回报第六节的第 2、3 两项先不用定。** 新号近期起不来，不会挤 HP07，241 上谁先上的问题暂时不存在；我要的 241 权限等裁定后再说。第 1 项 GPU0 上他人队列的事仍然要办。[C14]
- **不受影响的：** a02 的判停结果，T1 的清单，都用原版文件。118 上的 107 组比对继续跑，它仍然是 E 与 A 结果相同的证据。[C02][C15]

## 三、入口肯接受的是树 A，它太慢

- A 的全尺寸 G 没有测过。我在 02:36:14 已在 118 起测，单进程，同机还有我两个小样进程，结果出来补一行。[C13]
- B 的全尺寸 G 刚出来：4,284.76 秒，结果单元与 C、D、E 逐字节相同。测的时候同机负载在 13 以上，数偏大。64 小时上限对应的 G 是 1,667.30 秒。A 没有任何距离提速，估计比 B 更慢。[C12][C17]
- 小样上 A 每组 153.8 秒，E 每组 35.4 秒。E 在 118 上的全尺寸 G 是 1,116.82 秒。[C15][C16]

## 四、新号入口的其余核对结果

这些是普通工程项，裁定之后我一次改完。[C08][C09]

- 旧的 48 小时限值有两处：budget21_r2.py 第 11 行，authority24.py 第 55 行。[C08][C10][C11]
- 停用入口一处：authority24.py 第 28 行无条件报 inactive。第 31 行写死了 a02 的号名。[C08][C11]
- 换成 64 小时并采用 E，68 个文件里要换 13 个，其余 55 个不变。menu28.so 现在不在任何清单里，要先入清单再让入口核摘要。[C08]
- 入口自己要求 70 GB 主存，另留不少于 24 GB，并占满 24 个核。它和 HP07 在 241 上本来就不能同开。[C08][C11]

## 五、要负责人和主线裁定的一件事

**这是冻结条款冲突，不是工程问题。** 两条出路：

1. **甲：在 E9 正控范围内，经正式批准替换这两件冻结核心文件。** 连带要换成员表和发布绑定表，T1 不动。代价是正控和 T1 用的距离例程字节不同，要靠等价证据连起来。现有证据：全尺寸零档结果单元在 B、C、D、E 之间逐字节相同；小样上已比的 12 组 E 与 A 相同，107 组约 06:20 比完。我建议再加一道运行内核对：真实运行时对一部分调用同时算原式，逐位不同即停。[C12][C15]
2. **乙：冻结文件一个字节不动，用树 A。** 那就要改预算上限或者改成多进程，这两样都是已登记设计的变更。A 的 G 出来后我给出具体小时数。[C13]

**我的建议是甲。** 理由：评分量本身没有变，变的是同一算式的实现，等价性可以逐位核。乙按 B 的 G 看已经远超 64 小时。但甲动的是冻结件，必须由您和主线明确裁定，裁定之前我不制作任何替换件，也不改 E。

**第三个模型：** DenseTNT 路线在这项裁定之前没有可送审的新号。MTR WOMD 路线不受影响，时点见上一份回报第五节。[C14]

```claims
C01 | sha | T5\cl_mainline_next_keyan11_timing_20261219\NEXT_KEYAN11_TIMING_20261219.md | 49c911f5bb52b654479288155d5c6fd6edd1cc8b0e4dc45ac8061c2d9a2704bb
C02 | sha | T5\cl1329_keyan11\newnum\CORE_GATE_CHECK_01.txt | 1543a80f3c4e484fe4a59da3f15266b482df301b6a2a6f5d0a6b22dd8bd08782
C03 | sha | T5\cl1329_keyan11\newnum\core_gate_check_01.py | b07beef6c42cab66d5277a1cb6cd91c35a4623e5d175c99e52ca1434fd5e4408
C04 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | ddbbb97939d45eee55732c912ffdd601bccae112066bd08edbac49439f3b3c8c
C05 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35.tar.sha256 | 76cbd8a2b672acb73d195019c764e55a5df3358e42a368f7b6cab6bdeca1721e
C06 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\projection_bindings.py | 411072d55dd7c39f8d36411cc29e78c778a5c7feacc45e7dffd229cb57a5877c
C07 | sha | T5\cl1327_keyan10\dense\k6r3\series19.py | 2db37581577595ba56c093c074aca9c1ea4acbb85ae5027d08479ea8f53d3b2f
C08 | sha | T5\cl1329_keyan11\newnum\NEWNUM_SCAN_01.txt | f749dd2ea38252ceff95318e5e89ce90577477b2a9b2feb040472edba2fa166b
C09 | sha | T5\cl1329_keyan11\newnum\newnum_scan_01.py | 2857515996b8f192e30604a1f374424e317fc710eaf603b7e199c66e56733415
C10 | sha | T5\cl1327_keyan10\dense\budget21_r2.py | 0ea94553938f88a2fa7472746fd1f2a8dac0078709ea4ea6af9e5e61d12c3319
C11 | sha | T5\cl1327_keyan10\dense\authority24.py | 8794e667913cb0d9a7e02830b20781c35e4d8dda0c6e6bcbb106671da5bc1211
C12 | sha | T5\cl1329_keyan11\k6sim\records\wait118_B02_r2.out | 8cddf91381a125f7123d0a55ef7b19c1572213ec5bdfa91744c67ae3fa14ad48
C13 | sha | T5\cl1329_keyan11\k6sim\records\launch118_A01.out | c4d62e4a82beb4f15abb7467a15228bd718a6ed6a6ee40487afbffef8a0098ec
C14 | sha | T5\cl1329_keyan11\REPORT_E_REVIEW_SUCCESSION_KEYAN11_20261219.md | 96757966a029ab9c185d8d1f8afa63c6faf8f18aa6aa97f4e2b10f0f1de041ae
C15 | sha | T5\cl1329_keyan11\k6sim\records\waitcmp_118_01.out | e520cddbdfeff5cf0870841f75d7a77d5fd60f3c9ed6f2dd345b815fcc7f3b56
C16 | sha | T5\cl1329_keyan11\k6sim\BUDGET_CDE_01.txt | 3753195db0259ad9c2e50ffbe151d70914537c77996d7238bd6a8be99533a134
C17 | sha | T5\cl1329_keyan11\status\A02_CLOSE_02.txt | 41b85bbf7e0bd7766b4ec5b8c610c441746aefed445bb44a25d4800e04e5f229
C18 | sha | T5\cl1329_keyan11\k6sim\equiv\DIFF_A_TO_E_01.tsv | c0110e86926e49273229ede1aef788f4e58b660882b177977bd464b0a0123e98
C19 | sha | T5\cl1329_keyan11\k6sim\treeB.manifest.tsv | f229891cafe54a5e9595da450b84426698a7dc54be7fb07861ff2eda44dec125
```
