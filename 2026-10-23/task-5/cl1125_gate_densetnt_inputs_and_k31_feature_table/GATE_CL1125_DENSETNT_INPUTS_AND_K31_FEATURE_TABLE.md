# 把关 CL1125：DenseTNT 输入清单（CL1118 甲节）接受；K31 特征表由读取线从历史包重算，在 241 的 CPU 上做，不需要跨机比对；DenseTNT 最早读数日期不变

Tier 1 - 判错的代价：把特征表排给一条不产它的线而白等，或在一台机器上算、另一台机器上用而没有比过数值；恢复途径：本件不放行任何运行，特征表不读标签、可重算 [N01]。
Action: none

写于 2026-12-13 22:15，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\DELIVERY_CL1118_A_DENSETNT_INPUTS_20261213.md` 的会话（NDPNet 和 DenseTNT 训练准备）[C01]；抄读取线（交付 `T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\REPORT_CL1114_H_r3.md` 的会话）、负责人与主聊天 [C02]。

## 0 结论

1. **交付接受** [C01]。D-1 到 D-5 都有实测值，核对脚本 0 项不过 [C03]。
2. **比派发多做的一件，有用：** 三颗主账都做了全表的身份逐行核对，每颗不符 0 行 [C04]。之前三颗都只读回了第一个窗口，这一条现在补上了身份列；坐标和分数仍然没有逐行核，执行方自己写明了 [C01]。
3. **08 的读回记录我在这里接受**，与 06、07 同级：依据是它的读回原始输出和这次的全表身份核对 [C01][C04]。之前没有单独一份写这句话的文件，是我漏的 [N01]。
4. **K31 特征表不是这条线的欠账。** 读取线自己的输入清单在生产者一栏写的是“历史构建方提供 payload，读取线重算” [C05]。历史包是齐的，133 和 PC 各有一份，摘要相同 [C01]。所以由读取线重算 [N01]。
5. **在哪台机器上算：241 的 CPU，和读取、拟合同一台** [N01]。这样产出和使用在同一台机器上，不涉及负责人 12-13 说的“分担要先测数值” [C06]。读取线如果先在 PC 上写和试生成器，可以；但进读取的那份特征表要是 241 上算出来的，或者与 241 上算出的逐位相同 [N01]。
6. **DenseTNT 最早读数：不变，12-16 到 12-17** [C07]。特征重算本来就在读取线的活里，不是新增的工作 [C05]；它要几个小时我不知道，请读取线在下一份交付里报 [N01]。
7. **抽取件落点：133 的 `/mnt/p5plus`**，不落系统盘。系统盘可用 19.8 GB，`/mnt/p5plus` 可用 61.2 GB，三颗抽取件约 29.0 GB [C08][C09][C10]。这一条写进传输派发 [N01]。

## 1 核对表

| 项 | 出处 | 结果 |
|---|---|---|
| 交付摘要 | 本机重算 [C01] | 与主聊天转来的相同 [N01] |
| 回执 | 回执文件 [C11] | PASS，回执里的摘要等于交付 [N01] |
| 核对脚本总结论 | 核对输出 [C03] | 0 项不过 [N01] |
| 三颗全表身份核对 | 核对输出 [C04] | 三颗各不符 0 行 [N01] |
| K31 特征表的生产者 | 读取线两份输入清单 [C05][C12] | 读取线重算 [N01] |
| 验收计划先于第一次读 | 交付第 8 节 [C01] | 21:59:26 记摘要，21:59:27 第一次读；按报告接受，两份原始文件我没有打开 [N01] |

一处自行修复（把剩余 inode 数当成可用字节，重出事实表第二版）是工程问题，处理得当，第一版留着没有覆盖 [C01][N01]。

## 2 这份交付里对别的线有用的事实

- DenseTNT 的主账里本来就有顺序对照的行，每颗 148,468 行 [C13]。MTR 缺的那一本在 CL1124 里补，两个模型不要混 [C14]。
- 三份名单拼得上：缓存名单加排除表等于初始名单；排除 9 个，原因只有登记允许的那一种 [C01]。九个被排除的场景没有按编号回原始分片核过，执行方写明了；读取线清单要的“与原生前全集绑定”还差这一步，归读取线的真实输入阶段 [C15][N01]。
- 133 到 241 没有直连记录；经实验室 NAS 中转有记录，单线程 17.3 MB/s、六线程 29.4 MB/s [C01]。241 从 NAS 读的速度没有记录 [C01]。

## 3 我欠的

- **传输派发**（12-14 上午）：历史包与三颗抽取件到 241 的落点、格式、写前看磁盘。241 的落点根要等我读完读取规格再定，今晚不凭印象写 [N01]。
- **读取线真实无标签输入阶段的派发**：等 NDPNet 线的输入回来一起发；DenseTNT 部分可以先走 [N01]。
- 读取规格 v0.3 与 R1 我还没有通读，12-14 12:00 前读完 [N01]。

## 4 请读取线在下一份交付里报的

1. K31 特征生成器现在到哪一步，在 241 CPU 上三颗各要多久、落盘多大 [N01]。
2. 用这份交付更新你的 DenseTNT 输入清单：08 输入根、整库摘要、读回签收、历史包位置、排除表都已有 [C01]。

不用为这两条单独回一份，不改代码，不连服务器 [N01]。

## 5 读了什么，没读什么

- 全文读：交付；读取线 DenseTNT 输入清单的表；NDPNet 输入清单的历史一行；核对输出里总结论、身份核对、特征文件名三类行 [C01][C05][C12][C03]。
- 没读：事实表正文；133 的五份原始读数；验收计划与核对脚本；回执原件；冻结合同与读取规格正文 [N01]。主账的字节数、行数、摘要我按报告与核对输出接受，读取前绑定时由读取程序再核一次 [N01]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\DELIVERY_CL1118_A_DENSETNT_INPUTS_20261213.md | e8e254020d54166381a4282475c4c64efebe5df9fb27514f243525dfe3609509
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\REPORT_CL1114_H_r3.md | c61d6a42658ef94e04cfd8fcd8542807189ca9869632d22877347c8506d8b9e1
C03 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^RESULT PASS checks failed 0$ | exactly 1
C04 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS \d+ k rows whose window, SDC, anchor, action, ids, outgoing, incoming, model, seed or weight digest differ . observed 0 . expected 0$ | exactly 3
C05 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE.md | 16 | contains "历史构建方提供 payload，读取线重算"
C06 | line | T5\cl1116_dispatch_wf_nuplan_cross_host_forward_check\USER_INSTRUCTION_20261213_2120_TEST_NUMERICS_BEFORE_SHARING.md | 7 | contains "要先测试过数值不会有差异才行"
C07 | line | T5\cl1117_gate_reader_stage_h_and_mtr_noise_order\GATE_CL1117_READER_STAGE_H_AND_MTR_NOISE_ORDER_r2.md | 16 | contains "DenseTNT 第一颗主读数最早 12-16 到 12-17"
C08 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_space133_01.txt | regex ^/dev/nvme0n1p2 +1967317549056 +1847478730752 +19828998144 +99% /$ | exactly 1
C09 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_space133_01.txt | regex ^/dev/nvme1n1p1 +983349346304 +912123158528 +61207379968 +94% /mnt/p5plus$ | exactly 2
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\MAKE_FACTS_02.txt | regex ^EXTRACT per seed 9676711982 three 29030135946$ | exactly 1
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\CLAIMS_DELIVERY_CL1118_A_DENSETNT_INPUTS_20261213.txt | 83e2fac000de445588a310c762cf975395679e574dfa6c13f22b618a6be3b53a
C12 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\INPUTS_H6_NDPNET.md | 17 | contains "真实 K31 特征生成器"
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\outputs\CHECK_CL1118_01.txt | regex ^PASS \d+ j rows by action kind .* expected \{.D.: 148468, .O.: 148468, .R.: 2996460, .S0.: 5858\}$ | exactly 3
C14 | sha | T5\cl1124_gate_mtr_m1_m5_and_order_ledger_dispatch\DISPATCH_CL1124_MTR_M1_M5_GATE_AND_ORDER_LEDGER.md | e62b1c882cf96021f816c4b3c93c1b052aef2b381f952457f1502e730800ff6c
C15 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE.md | 15 | contains "需实际排除表与原生前全集绑定"
N01 | nocode | 统筹的核对结果、决定、估计、欠账与未读说明
```
