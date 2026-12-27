# CL1328 阶段复核｜Wayformer 正式首读与 241 接续

Tier 2 - A mistaken reading changes the paper claim or the resource plan. Recheck the original receipts and recompute from the recorded times.
Action: none

2026 年 12 月 18 日，台北时间。供负责人判断。本轮只核本机文件、241 与 139 的运行状态及行政记录，未读真值、标签、逐窗预测或私表，未发令、改任务或转发。本地只新增本次复核材料。原总报 SHA-256 `7e6dcb725b5c65bccd6939ac3ee5f1585a5c73164bed599b5a06023110f8aec1`，99 项引用逐件匹配。[C01] 7–15 [C02] 1–105 [C41] 1–75 [C42] 1–7 [C43] 16–21 [C44] 1

**Wayformer 已有预处理、06、07 三路的提交和退出记录。** 两颗各用 28 分 42 秒、29 分 56 秒。19:57:37，08 尚在计算，合并未开始，尚无已核收的第二模型数字。08 从 19:15:19 启动，比前两颗用时长，但同一进程在 19:45:55 至 19:57:37 之间仍累加约 542 秒 CPU 时间，未见 HOLD。这能确认在消耗算力，不能推定科学过门或提交成功。[C41] 87–115 [C44] 6–8 [C45] 76、114 [C54] 42、53–81

**目前无需新增签署。** 让 241 走完原首读。DenseTNT 先核预算中遗漏的耗时，仅在原号停且新方案可行时合送。AutoBot 取得首个合格时段，不能为另一个尚未获批的正控号空等。[C03] 7–11 [C18] 7–17 [C37] 24–42

## Wayformer WOMD 已经进入正式首读

我从本机原文件重新核对了总报所引 99 项摘要、冻结包内 81 件代码和 241 的 5 项启动凭据。顺序为 17:57:20 行政核收、17:58:25 冻结和本机时间戳、18:01:52 启动、18:16:40 进入 06。科学文本沿用 CL1311 登记。原 39 项核对和六路生产、回读都通过，C2 退出码仍为未知。收货程序的 0 只属于该程序。[C01] 11–15 [C02] 1–105 [C03] 1–11 [C04] 9–27 [C05] 16–30 [C06] 1 [C07] 1 [C08] 1–8 [C09] 1 [C46] 38–47 [C43] 16–53 [C44] 1–8 [C41] 87–110

**收表要核实真正的成功信号。** 18:18 的 `UNCONFIRMED` 只表示当时尚未收到终态。原查收程序在等待或外层失败的分支都可能正常返回。须有外层 0、无 HOLD、五路退出和用途核符，且确实产出 `WF_SUMMARY_ONLY`。原端可按已批用途直接交汇总，收表异常不重读、不重发。[C51] 1 [C15] 3–11 [C16] 23–49 [C14] 63–76、193–200 [C04] 23–27

**先判资格，再读收益。** 按 5,867 件、9 例外、5,858 成功窗核对。每颗原生减 CV 的配对带上端严格低于 0 才过门。至少两颗才合并，先逐窗等权，Δ 取通过种子的原生 S0 平均误差的 1%。一颗只单报，零颗保留门和缺格。W4 衡量方向修正相对冻结校准的增量，W2 衡量换对象相对 N6 的增量。两者相加才是 W1。相对原生还要加 B。原带只反映固定检查点下的场景抽样波动，不能把正负部分解或 R 写成因果效应。[C14] 75–117 [C17] 84–117 [C37] 18–20、48

末槽同输入对照共 3 × 5,858 对，首选切换为 0，前 30 帧单坐标最大差 0.032425 mm，全长 0.134468 mm。F 配置为 241 GPU1、上限 128、首行，O 实跑为同机 GPU0、按占用数 1–31、末行。两张 RTX 5090 的设备标识不同，Torch 2.11.0+cu128、FP32、highest 和同颗权重相同。只能描述这组条件下的数值差异。顺序动作仍全部保留，按原冻结不扣底、不筛窗，不把末槽零切换推广到其他顺序动作。[C01] 19–25 [C05] 17–27 [C10] 74–83 [C11] 3–104 [C12] 148–150 [C13] 52–76、116 [C17] 33 [C44] 4

**首读已经接入正负部分解。** 冻结包先按每个场景和种子分开算，再汇总。净少损失＝h_N−h_S，净多改善＝W2−净少损失，R＝W2−h_N。R 比较 S 与逐窗事后挑选较好一臂的校准或 N6。即使 W2 为正，R 也可能为负。R 单列描述，无额外过门条件。状态阈值 Δ 用过门种子的 S0 均值计算，三档计数阈值 m 只用参照种子的 S0。[C52] wf16/parent.py 167–195、206–225，wf16/gain20.py 9–10、26–59，wf16/tables21.py 35–52 [C17] 88 [C14] 83–117 [C43] 32–36

## DenseTNT 下一步取决于原号的实测决定

19:51:33，a02 的原 PID 仍在计算，缓存就绪后已过约 8 小时 10 分，距 #9775 平均约 7.59 核，尚无预算决定和关闭记录。旧实现若继续走正常首组路径，预期将因预算停止。用缓存后观测时长替代首组实收 G 会混淆时钟和证据，须等原号记录。若为 stop，只收计时，不通过正控，不开放 T1。[C18] 3–17 [C19] 69–123 [C20] 142–159 [C21] 1 [C41] 82–85、116–128 [C44] 14–15

独立复算采用旧初始化 I＝615.420 秒，按 `ceil(I + 133.5 × G) + 7200` 秒折算。133.5 来自首组一次及其余 106 组各按首组的 1.25 倍计。预算值包含保守系数，不能当作完工时刻。48 小时要求完整 G ≤ 1,235.84 秒。若另批 64 小时，同一 I 下上限为 1,667.30 秒。两者还须满足实际已耗、有效期及资源条件。[C18] 7–13 [C19] 24–26、92–123 [C44] 15

| 以完整零档为单位的情景 | 公式折算小时 | 对决策的意义 |
|---|---:|---|
| 精简后用 NumPy 分块，限已测部分 | 140.69–146.09 | 超过两种预算 [C44] 15、19–27 |
| 再优化，限已测部分 | 47.10–49.16 | 低端仅容纳 24.26 秒未计开销，高端已超 31.27 秒 [C44] 15、19–27 |
| 另计每组 100 秒 | 50.81–52.87 | 48 小时不成立 [C44] 15、19–27 |
| 另计每组 400 秒 | 61.93–63.99 | 64 小时高端几乎贴线 [C44] 15、19–27 |
| 另计每组 500 秒 | 65.64–67.70 | 64 小时也不成立 [C44] 15、19–27 |

上表后三行是敏感性推算。每组未计入的 100 秒会使预算报价增加约 3.71 小时。尚缺供体构造、基线和先验训练、阈值、安慰剂及部分核验与持久化成本。不能把合成估计删去的 225 次训练直接从服务器已耗中相减。独算、四格交叉评分和 K1 身份检查仍须保留。[C01] 37–60 [C22] 1–10 [C23] 1–10 [C24] 1–3 [C25] 1–6 [C26] 1–9 [C27] 1–4 [C28] 1–7 [C29] 1–19 [C30] 1–13 [C31] 3–7 [C32] 165–178 [C33] 46–66 [C34] 74–88 [C47] 12–31 [C48] 2–17 [C49] 1–30 [C50] 1–3 [C43] 76–119 [C44] 16–30

**我的建议是只做会改变决策的工程工作。** 独立重拟合距离、主拟合及 K1 菜单打分、六路独算占已测开销约 76%–77%。在高端情景若另需 100 秒，只优化距离段要把 393 秒降到约 261 秒。若另需 300 秒，单靠该段要提速约 6.4 倍。优先用既有合成输入核清漏项量级，停止对小项反复改版。原号若因预算停止且新成本有依据，建议将新号全扫、每颗一次私表、首组计入 107、预算上限和自动停续一次合送。可考虑 64 小时，保持判据和 107 组。若高端漏项超过约 400 秒，需先给出实际节省量。若延长预算，须让预算上限与授权到期时刻一致，避免程序仍按旧到期时间停止。[C19] 69–73、92–10664 小时尚未经批准。新号不得占 HP07 首个合格时段。[C44] 19–30 [C37] 24–30、38–42 [C18] 7–17

## 241 与 139 的接续

| 现场 | 核到的进度 | 完算推算，另计验收 |
|---|---|---|
| 241，12/18 19:51，MTR WOMD 06 C | 整窗提交 5,466/5,858，2,934,588/3,150,786 动作。整 50 窗打印到 5,450 | 最近 50 和 200 窗分别 9.94 和 8.81 动作/秒，推至 12/19 01:52 或 02:38 [C41] 129–138 [C44] 10–12 |
| 139，12/18 本机 19:46，MTR WOMD 07 C | 2,980 窗，1,667,682 动作。未见退出或 HOLD | 相对 2,841 窗记录约 11.99 动作/秒，推至 12/20 06:07。验收并排除共性问题后接 WOMD 08 [C42] 8–24 [C44] 13 |

06 按原端 5,323 窗基数加后续动作增量。139 主机报时比本机慢约 3 分 39 秒，速度用同机间隔，预计完成时间从本机观察时刻起算。以上推算都不承诺放卡时间。MTR nuPlan 未在本轮重查。[C38] 5–10 [C39] 4–14 [C40] 1–4 [C41] 129–138 [C42] 1、8–27 [C43] 60–75 [C44] 10–13

**AutoBot 的实际阻塞是 241 的净资源与窗口。** 19:45 可用主存 55.24 GiB，假设只回收 K6 的匿名页和去重缓存，仍差约 0.445 GiB。19:51 可用 58.31 GiB，同口径加 43.93 GiB 后约 102.24 GiB，比 99.69 GiB 多 2.55 GiB，尚未扣除其他未体现承诺。GPU0 除 MTR 06 外还有另一进程。即使 MTR 进度达到 100%，也须看真实放卡。首读已占的内存不重复扣，K6 未退的不预支。K6 实退即测，MTR 全窗及原 32 窗验收、实际空卡和净资源满足即由服务器接 HP07，无需等正控科学通过。H 三颗同次全过再开权重，HP07 的无标签偏移界和 Q6 的真实收益分开。[C35] 28–30 [C36] 17–24 [C37] 38–42 [C41] 76–85、115–118 [C45] 76–81、114–116 [C44] 9

## 复核边界

初稿的同名检查拦下两项，已逐件与运行清单核对，第二稿漏标一行已有的预算复算出处，本版在每行列明，前稿保留。以下复核按 CL635、v6 核对本机原件和上述两台服务器。没有另核云端副本。第一次状态采样记录四项启动摘要，复算脚本要求五项，补采 CPU.parent27 后五项均与原回执一致。本文区分正式 a02 的计时代码和精简候选，两者文件同名、所在目录和摘要不同。静态接入只说明代码已在冻结包中，科学结果须以获准实际交付为准。[C09] 1 [C11] 3–104 [C20] 130–153 [C33] 43–66 [C41] 106–110 [C43] 32–50 [C45] 105–109 [C53] 10–22

SUPERSEDED-OK F.json 存放 F 的分颗配置，FILES.json 第 2 行绑定了该文件的完整摘要。[C11] 3–104 [C55] 2

SUPERSEDED-OK order.py 实现逐窗摆放，order_origin.py 只存来源身份。两份原件的摘要均与运行清单逐字一致。[C13] 52–76 [C55] 11–12 [C56] 1–2

## 证据索引

```claims
C01 | sha | T5\cl1328_keyan10\SUMMARY_CL1328_r2.md | 7e6dcb725b5c65bccd6939ac3ee5f1585a5c73164bed599b5a06023110f8aec1
C02 | sha | T5\cl1328_keyan10\CLAIMS_SUMMARY_CL1328_r2.txt | c54378993a55a617437ff5ed080b0dc5ab1758db3c3a3e14b4342ab25be9b4fb
C03 | sha | T5\cl1328_keyan10\OWNER_WF28.txt | 464b85bdaa708985fbd841a416c53c26c117ded71d389a3165c0c9b8288a66c6
C04 | sha | T5\cl1328_keyan10\REQUEST_WF_CL1328_r2.md | cefdc5b876a7d0e1daca7089464af500e3bf4a945f0ee63fcf120bfa12c2edad
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9770_10.4.42.241\stdout.txt | f5b69ffc2dc0093b732a14e2d08eb9a931694059c1a998549cfec5b9548250db
C06 | sha | T5\cl1328_keyan10\wf\freeze28.json | f1d86178f6a5e55453ea12062045b8b45f5c64450c135240dbebe22f7d544fc6
C07 | sha | T5\cl1328_keyan10\wf\timestamp28.json | 077e91a743cc631f2e1b8888faf6d3a7846589ecae6b2ef7b4ee19b52f682435
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9771_10.4.42.241\stdout.txt | 1d13935b8355580e48745dfd517b0292fabfeba75257fec27187488714d4f657
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9772_10.4.42.241\stdout.txt | ba67b668e3242a43bb13163fcd6734eb73351a5f154d6fcf7abf71e9cb37b8b9
C10 | sha | T5\cl_mainline_next_after1327_20261218\C2_CHAIN.txt | 7cde68815ddd7548b925cc45dc12e2c5c827857320f80eec5f80b5edf92de526
C11 | sha | T5\cl1314_wfo\entry\F.json | 02a50f672f30d8b7a92e2a2db90cf532145707a75098df613c78bb734248464e
C12 | sha | T5\cl1314_wfo\entry\parent.py | e4c5303ddad13462dd62de06bb786867f1010eb80ce962991a077b36b5504869
C13 | sha | T5\cl1314_wfo\entry\wayformer\order.py | 6bb831479004d28767e19d98f6d7a6b0fbfa13a2e01792557db7a71b0b048b4c
C14 | sha | T5\cl1327_keyan10\cpu_parent\receive27.py | daf9396f6141134b5a74795f5c02eb495b3288c6c518def28e727e551018f35d
C15 | sha | T5\cl1328_keyan10\work\terminalreview.txt | f81dc33ac7bf1750ef4c1e490b17a8e1b4ab5cd5b334c3cf785a6228554597bf
C16 | sha | T5\cl1328_keyan10\wf\terminal28.sh | a299d1699dd4884eadbfdda8143c7b53c93c1791014fef31c0cec85260a43783
C17 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C18 | sha | T5\cl1324_keyan10\OWNER_E9_A02.txt | d2a33da4605c3139f1130398c370cc40760c72404ddf1ce5fd49fc88d609f30d
C19 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\budget21_r2.py | 454af4eb3849f0c97e69e46c05374e49416fccf9ce9989982b2a6c5ab2573873
C20 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\series19.py | 7d824dba106d9ded8785845cba078cad32a369b8037c70a18bf691e0f8eee231
C21 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9775_10.4.42.241\stdout.txt | 504a28b6a7ce0bd81c8beacc936fbb2105f57d0a64e627426f13f7f43b4c5975
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1328_dense\train28.txt | 01794e4485d43c282f466c52a928302e15995c558b622ea820973570cc77574f
C23 | sha | T5\cl1328_keyan10\dense\measure28.txt | 42bf18d42e80761c49718cc2a468373a50ea4ecf1b8dcbe800ee1909eea67bab
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1327_dense\refit_xy\compare_xy27_01.txt | 7e42279b9a2a66ae866109538215c48e9a9e6251b2867723f8eefd79ac3367cc
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1328_dense\partial28_r2.txt | 60e2fe480a35101d72cb0f0f834e846eb281bf8c2832fcc1111c1885483e45a9
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1327_dense\timing27_01.txt | abbeda3538d4b2bea01fd947287f78b0f29797307659d7a950d7462e4e5c7b9d
C27 | sha | T5\cl1328_keyan10\dense\input28.txt | d49996ab20752d569f2ad53a7d6e5d83df373e4c40a6fa423824eaef0c3c6b11
C28 | sha | T5\cl1328_keyan10\dense\columns28.txt | e2fe0b199c3fcf82bb0a3b3480853e5511580a16e363e95b7b38f359ac16a51f
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1328_mt\cost01.txt | da179f963a0f2e585159f93cbcdc35adab89dea35a479845840a235cb5906f8f
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1328_mt\cost02.txt | a19416597ba59209aaed812b78f7193031d433e671e5ececde5ace481c34fda2
C31 | sha | T5\cl1328_keyan10\work\menucheck.txt | 49bbf835e0f372025280fb1bf36f8e660e675b6293a7479d8fdff13a7892b124
C32 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455
C33 | sha | T5\cl1327_keyan10\dense\k6r3\series19.py | 2db37581577595ba56c093c074aca9c1ea4acbb85ae5027d08479ea8f53d3b2f
C34 | sha | T5\cl1327_keyan10\dense\k6r3\capture19.py | fa7260915feb8f7fb2ba8f370c672ef21a3ef933b93b1e0d4c6c1ac404a5e6dc
C35 | sha | T5\cl1324_hp_origin\budget24\amounts.tsv | 8f06b0810af11db84a46c090da16d846265cf8dac1f2c31f1b3c56a649339c5e
C36 | sha | T5\cl1328_keyan10\work\hpclose.txt | a8a6e9a31e4c72a7a80d445c42532a38f3a1314af7338e3b43aa6e4de617bfc3
C37 | sha | T5\cl_mainline_next_after1327_20261218\NEXT_KEYAN10_AFTER_CL1327.md | feebbc708148b71600cda9e39ad79acef692a1885104bbed8a8fa742fc25b8d2
C38 | sha | T5\cl1328_keyan10\work\mtstatus.txt | fa398cf6a6a712189e4975d6d9e0364459293e1e1e699c78096dd5201bcadf3d
C39 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9769_10.4.42.241\stdout.txt | c42e62fd68e9d64d19dad6a6bef6963b1ef31b1d3153f568f777cbf959bf940e
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312018_139.out | adf2a94c9cb56a6226d47a13e8c9eacc731320e983bb981280d02dc070427a6e
C41 | sha | T5\cl_mainline_review_1328_20261218\LATEST241.txt | 7b0de8bf744cfcd092823ed0dbc98638c653dcf6ca184fc937a0e40123ef6912
C42 | sha | T5\cl_mainline_review_1328_20261218\SITE139.txt | ed1578ff6aba6643868c0163ec9d849a0cb669d3bec7bc2238f7024a5e07461a
C43 | sha | T5\cl_mainline_review_1328_20261218\check28.py | 7c8a8663d21e834c7fc72089b148b2938f91f711265f9754bc60d1c259844795
C44 | sha | T5\cl_mainline_review_1328_20261218\CHECK28.txt | fcf3ebba8635080bd19cecd10b831853cef6bb5d63b80fca3b0991d2a08b9a7d
C45 | sha | T5\cl_mainline_review_1328_20261218\SITE241.txt | ee37e36afe7509e2d973064a0e7c289080c477b870204605e7400959b7b7cf1b
C46 | sha | T5\cl1328_keyan10\work\freeze28.py | cfb42531e9fb20c312ff6b3cd5d98a9df8f7be04786fc00706770b9968bba469
C47 | sha | T5\cl1328_keyan10\work\cost_full.py | 391308d98edbdc2af1b283aca5a69a5a2a62416152455ef9a9dddd7b61e7475f
C48 | sha | T5\cl1328_keyan10\work\extra28.py | 8f4dd920e7bcd897b2a3ab8cf13185f735d1867313557d30f126bc2e1d12a88f
C49 | sha | T5\cl1328_keyan10\work\more.txt | 0155ba88580c24095f94621829632d9ccca09fa48eb7a43ce33149fddabb1913
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1328_dense\compare28.txt | b3ee6ecf7d2b25d75ca4eb35811238a16761c1d61773ad3440ec8cc8c5bad9ac
C51 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9773_10.4.42.241\stdout.txt | 81d0d0175de6ce218f51d5ee1a5bc225275db3622aa7a1117ef910aeb8968120
C52 | sha | T5\cl1328_keyan10\wf\cpu28\wf24\WF21_tree.zip | eb3acc7df12c3aecb36641156a791922e5615cbbaa0489c70e029b717cd60871
C53 | sha | T5\cl1328_keyan10\work\issue28.py | acea6fff36cf0c15aa750300626394fd490a7618618c8cf6aac5118f395988ee
C54 | sha | T5\cl_mainline_review_1328_20261218\WF241_J.txt | 3e88d788827a8c7266554fdc763cd42700e085da53c00fa85539696943670c35
C55 | sha | T5\cl1314_wfo\entry\FILES.json | 1b34aed14ec80fe887a1ed63cb9af2860e5c0913ed2cf07f66c6963004422b5f
C56 | sha | T5\cl1314_wfo\entry\wayformer\order_origin.py | 896c634d259e2fc41e96587e5601e5ba8090c023a57a8af27c123a1290acc133
```
