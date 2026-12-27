# CL1328 · Wayformer WOMD 正式首读及三线接续 [C001][C002]
Tier 3 - Preserve single-use observations, private records and matched support.
Action: none

科研（10） · 2026-12-18 18:20 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

**Wayformer 已完成 O 行政收货和代码冻结，241 正式首读已进入 06。** 18:18:47，五路中预处理已见提交、等待及退出记录，06 已开始，07、08 和合并未开始。没有终态或失败锁，暂未得到本轮论文数字。[C005][C006][C007][C008][C009][C010][C011][C012]

AutoBot WOMD 既有 W2 为 **+1.209 mm**，95% 配对区间 [−0.573, 3.070]，AF 带 [−0.986, 3.466] mm。方向未定，两项原判均为「丁」。本轮未再开原表，五模型结论仍开放。[C001][C013]

## Wayformer｜甲乙丙已按序接续 [C014][C015]

- 17:01:47 O 交还。17:47 核原窗格，17:57:20 原端完成甲项。三颗各 5,858 窗、148,468 动作，生产和回读六路、shell 及生产外层均为 0，39 项核符。**C2 的 %3、进程 3289404 退出码永久未知**。不能证明其打印完成行后正常退出。#9770 的 0 只属于收货程序，未借用 %4 或修改旧证。[C016][C017][C018][C005][C019][C020][C021]
- #9767 核回安装，复用 81 件计算包。17:58:25，先锁定 v0.6 对应三读代码、判句和容差，原字节复核后写入本机纳秒时间戳，交 241 留存。沿用 CL1311 科学文本登记，本次没有另作外部推送。仅第一次读获准，原 P7、九例外、训练私表及人工正控沿用。[C022][C023][C006][C007][C024][C025][C026][C027][C028]
- 18:01:52 原端一次派发。18:02:23 核实正式登记、受理及独占记录。保留 12 GiB 进程检查，CPU 用 20＋4 GiB，另覆盖 K6 未计增量最多 33 GiB 和其他 4 GiB。预算在登记前和受理时核算。241 自主执行，不依赖本机在线。只收已批准汇总，downstream_release=False。[C008][C029][C009][C030][C031][C032][C033][C034]

### 同输入摆放参照 [C017][C005][C035][C036]

F 首行使用 GPU1 配置、批上限 128。O 在 GPU0 逐窗按实际占用数 n 组批，1≤n≤31，同输入放在末行。两臂为 RTX 5090、Torch 2.11.0+cu128、float32 最高矩阵乘精度，逐颗绑定同一权重。原构建与权重的完整摘要在 F 记录及 #9770 第 25–27 行。三颗均为 5,858 对。下表位置差为单坐标绝对差最大值，末列为首选轨迹前 30 帧平均欧距的窗间最大值。仅供数值参照，保留全部顺序动作，不扣底或筛窗。[C037][C035][C005][C036][C038]

| 颗 | 切换 | 前30帧 mm | 全60帧 mm | 概率差最大值 | 首选间距 mm | 证据 |
|---|---:|---:|---:|---:|---:|---|
| 06 | 0 | 0.032425 | 0.134468 | 7.153×10⁻⁷ | 0.002631 | [C005] |
| 07 | 0 | 0.015259 | 0.063896 | 7.451×10⁻⁷ | 0.003285 | [C005] |
| 08 | 0 | 0.022888 | 0.042915 | 5.662×10⁻⁷ | 0.003085 | [C005] |

### 首读进度和收表条件 [C039][C040][C010][C011][C012][C041]

18:01:55 预处理开始，18:16:39 生成提交记录，18:16:40 生成等待和退出记录，历时约 14 分 45 秒。同秒进入 06。18:18:15 前台查收返回 UNCONFIRMED，未触及汇总。18:18:47 仅核行政标记，06 尚未提交。预处理与逐颗计算不同，不能据此推算结束时刻。[C039][C040][C010][C011][C012][C041]

**下一次可交数字的时点**为 241 按序完成三颗及合并，五路核收、外层退出 0 且无锁后。由原端收已提交汇总，不再开研究件。先核 5,867 件资格、九例外和 5,858 成功窗，再按原生减 CV 配对带上端严格小于零判门。零颗只交门和缺格，一颗单报，至少两颗才合并。八项原带、原生误差、执行支持和收益分解均待实收。[C001][C015][C042][C043][C044][C010]

## DenseTNT｜保留原号，暂不开新号 [C001][C045][C046]

18:19:39，#9775 核符原进程 531296，状态 R，常驻 16.886 GiB，累计峰值 19.666 GiB，未释放。主机当时可用 64.002 GiB。初始化 I＝615.419642186 秒。缓存后 23,877.713 秒为观测间隔，尚无完整首组 G、预算决定或退出回执。按 ceil(I＋133.5G)＋7,200≤172,800，G 至多 1,235.84 秒，另核实耗、剩余、有效期及资源。full107 继续，stop 只认计时，不认证正控或开放 T1。[C047][C048][C049][C050][C051][C045][C046]

**即使删去 225 次拟合并做 NumPy 分块，预算仍不足。** 下表按三颗、两视图合计，单位为每个完整零档的秒数。原耗时列用原实现，精简列含删除三类训练、NumPy 距离分块、同窗提取，再优化列换入本机单线程向量计算、批量世界坐标计算和局部计数缓存。三列均为合成情景。优化未接入 a02 或 T1。[C052][C053][C054][C055][C056][C057]

| 工作 | 原 | 精简及 NumPy | 再优化 | 实测基础、外推与缺口 |
|---|---:|---:|---:|---|
| G_direct / P_del / G_rank | 3,661–4,695 / 2,323–4,501 / 24,178–36,304 | 0 | 0 | Windows CPU 8 线程、每策略每颗第 11–110 步，按每策略 60×10,000＋15×[1,000,10,000] 步外推，只计更新。[C058][C059][C053] |
| 主拟合六次的自身与供体打分 | 3,124–3,273 | 702–761 | 232–251 | 每种菜单 15 窗，按 3,247 窗有供体，200 组先验。未含造表、岭回归及门选。[C060][C061][C062][C063][C064] |
| K1 三次同段 | 1,562–1,636 | 351–380 | 116–125 | K1 未传训练表。表仅另产外部增益，直接拷贝首次选择会丢掉独立核对，保留重算。[C065][C066][C053][C062] |
| 独立重拟合距离和选择 | 1,584.60 | 392.57 | 392.57 | 3,247 个合成窗循环实测 10.564→2.617 秒，按 487,050 次外推。[C067][C068] |
| 独立重拟合其余已测段 | 7.24 | 7.24 | 7.24 | 六次合成矩阵及模拟排序，未含末端核对。保留首次脚本命名错误。[C069][C070][C071] |
| 独立提取 | 52.82 | 37.17 | 37.17 | 热缓存六对实测 9.593→6.750 秒。按新路径字节量折算，旧值按同一耗时比，选中率未知。[C072][C073][C074] |
| 输入核对及坐标变换 | 86–92 | 86–92 | 86–92 | 密封内存合成菜单，含顺序动作。排除特征生成和真实竞争。[C075][C076] |
| 主算世界坐标误差 | 127–132 | 127–132 | 30–36 | 按三颗 9,897,762 动作外推，末列同窗分批。[C075][C076][C077] |
| 逐动作六轨迹独算 | 1,694–1,713 | 1,694–1,713 | 191–194 | 保留原坐标、独立首选、逐帧 hypot 和 fsum，核对 268,110 条合成轨迹。[C075][C076][C078] |
| 分组误差统计 | 174–181 | 174–181 | 35–43 | 满支持 234 列，6 列合成测试。每颗单独复用本矩阵的只读重数，冷建也计时。[C079][C080][C078] |
| 联合统计 144 列 | 101–121 | 101–121 | 21–26 | 原 16 列测 12.17 秒，末列用相同归约、独立新计数缓存的列耗时估算。[C081][C082][C079] |
| 交叉评分及其余核验 | 37.40 | 37.40 | 37.40 | 零档交叉 3.00，独验 6.32，联合独算 15.78，分解及投影比值 9.76，矩阵与摘要等 2.48，本机回执 0.060。非零四格用 11.99 替换 3.00。[C081][C082][C083][C084] |
| 三颗另建抽样矩阵与摘要、18 项比值 | 26–27 | 26–27 | 26–27 | 按联合实测单价外推，不与联合六项混算。[C077][C078][C053][C057] |
| **已覆盖必留小计** | — | **3,735–3,881** | **1,212–1,267** | 按未舍入分项相加，未给未测部分填零。[C054][C055][C056][C057] |

225 次训练合计折算 **30,163–45,499 秒**，小菜单的步耗时不可从服务器已耗中扣除。单线程向量计算在 WSL2、NumPy 1.21.5 上与原实现的 17,748,900 个 ADE 及配对输出逐字节相同。四线程不计入建议。计数缓存每份另用 937,280,000 B，只在单阶段使用，不能跨域代替独算。正式环境的极值、并列、缺供体、浮点归约版本、CPU 指令集及峰值仍需核实。[C058][C062][C064][C085][C079][C080]

用旧 I 作情景，已覆盖部分折算全程 **140.69–146.09 小时**，再优化到 **47.10–49.16 小时**。最乐观只余 24.26 秒，高端已超 31.27 秒，尚漏供体构造、基线与先验训练、阈值、安慰剂、投影包装、正式宽菜单额外校验、资源和持久化差异。每漏 100 秒增加 3.71 小时。未证明 48 小时可行。[C045][C046][C054][C055][C056][C057]

**下一步**优先保留单线程、同窗和独立核验，先在本机解决剩余耗时。若仍超限，最小科学改动是仅延长预算，保留 107 组、同抽同剂量打断、四格、衰减、联合恢复和全部失败判据。以 64 小时为敏感性情景，约能再容纳 400–456 秒，代价是最多多占 16 小时并推迟冲突作业。此处未调整预算或开新号。若需新号，原号退出后按真实 G 和新 I 合送全扫、三颗私表各一次、首组计入 107 和自动停续，不另试跑。[C001][C045][C046][C057]

## 资源及原线接续 [C001]

- **AutoBot HP07** 四件额度适配已安装，未登记或开 H。K6 实退即复测。17:43 的 66.80 GiB 加假定全回收 43.88 GiB 为 110.68 GiB，较 99.69 GiB 下限多 10.99 GiB，若首读仍需整笔 24 GiB 则差 13.01 GiB。按现场只扣未体现增量，不预支回收。还须 MTR06 验收后确认空卡、可用显存、额度、隔离与连续时段。首个合格时段交 HP07，至关闭排除新 K6。三颗 H 全过才按序开权重，分别交 H→O、O→U、H→U 和各 k 两项偏移界。不含 Q6。[C086][C087][C088][C089][C090]
- **MTR WOMD** 241 于 17:54:54 到 5,323/5,858 窗、2,866,008/3,150,786 动作。近 200、50 窗及较早区间分别估 12/19 03:52、04:19、05:54 完算。仍需 F/C 回读和退出、全窗及原 32 窗验收。139 于 17:55:17 到 2,841 窗、1,587,876 动作，区间 12.83 动作/秒估 12/20 03:45，近 32 窗估 12/19 23:08。07 验收且排除共性后由原端接 08。142 nuPlan 07 沿原跑，最近已有记录为 12/17 20:58 第 21 轮 batch 10,092，未得更新实收，08 不恢复。[C091][C092][C093][C094][C095][C096][C001]


## 核对所用版本 [C097][C055][C069]

SUPERSEDED-OK order.py 是实际摆放计算，order_origin.py 仅列来源身份。原清单同时绑定两件。[C036][C098][C097]

SUPERSEDED-OK F.json 是 F 配置，FILES.json 是包含它的文件清单。[C037][C097]

SUPERSEDED-OK cost28.py 提供基础成本计算，cost28b.py 和本轮合计脚本均导入前者。[C054][C099][C055][C056]

SUPERSEDED-OK partial28.txt 只保留首次命名错误的历史证据，计时采用 partial28_r2.txt。[C071][C069]


```claims
C001 | sha | T5\cl_mainline_next_after1327_20261218\NEXT_KEYAN10_AFTER_CL1327.md | feebbc708148b71600cda9e39ad79acef692a1885104bbed8a8fa742fc25b8d2
C002 | sha | T5\cl_mainline_next_after1327_20261218\CLAIMS_NEXT_KEYAN10_AFTER_CL1327.txt | 897344189f1680e9dc6cc192930e1b86cfce535fa347ed83e4b5f0f4b170d935
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9770_10.4.42.241\stdout.txt | f5b69ffc2dc0093b732a14e2d08eb9a931694059c1a998549cfec5b9548250db
C006 | sha | T5\cl1328_keyan10\wf\freeze28.json | f1d86178f6a5e55453ea12062045b8b45f5c64450c135240dbebe22f7d544fc6
C007 | sha | T5\cl1328_keyan10\wf\timestamp28.json | 077e91a743cc631f2e1b8888faf6d3a7846589ecae6b2ef7b4ee19b52f682435
C008 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9771_10.4.42.241\stdout.txt | 1d13935b8355580e48745dfd517b0292fabfeba75257fec27187488714d4f657
C009 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9772_10.4.42.241\stdout.txt | ba67b668e3242a43bb13163fcd6734eb73351a5f154d6fcf7abf71e9cb37b8b9
C010 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9774_10.4.42.241\stdout.txt | abf121d6752c4e75489989acbddc57a63827b4af61559bb6d9304e1f483e2a07
C011 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9774_10.4.42.241\meta.json | fc8969ab409698d7a0acd1e111721b571cc9ee191cab983474426b00433e1235
C012 | sha | T5\cl1328_keyan10\wf\progress28.sh | f08cc5be43e334ace2baf2c1792b3fc43324fd24ae5683f9969734136d19eea0
C013 | sha | T5\cl1327_keyan10\SUMMARY_CL1327_r2.md | 9d272db464c2ee03694f488ef746bcf7aca96d98acf0e5b4508aeb46110e6472
C014 | sha | T5\cl1328_keyan10\OWNER_WF28.txt | 464b85bdaa708985fbd841a416c53c26c117ded71d389a3165c0c9b8288a66c6
C015 | sha | T5\cl1328_keyan10\REQUEST_WF_CL1328_r2.md | cefdc5b876a7d0e1daca7089464af500e3bf4a945f0ee63fcf120bfa12c2edad
C016 | sha | T5\cl_mainline_next_after1327_20261218\C2_ORIGINAL.txt | 5c521498aea0c4f92e66cb498b5b7fed683245fc8935c93b1297a9affdaad212
C017 | sha | T5\cl_mainline_next_after1327_20261218\C2_CHAIN.txt | 7cde68815ddd7548b925cc45dc12e2c5c827857320f80eec5f80b5edf92de526
C018 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9766_10.4.42.241\stdout.txt | 440945b171c400cddd8b4ea6c27ca4fde13c310815191984b1cb14e96bf03dce
C019 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9770_10.4.42.241\meta.json | dedf04a90004fe73727bac940b39a8a169f638f5e07c0b51f30922fa4068e878
C020 | sha | T5\cl1328_keyan10\wf\delta_r2.diff | 63f97e3551f1ef8c1f9b0b6a133c767b5251c1e6146f093c694aa80c67c88b29
C021 | sha | T5\cl1328_keyan10\work\review.txt | 5f2be658254e12861340b77a05db53bfab153c2c9ae0391b5aae71f9333cde98
C022 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9767_10.4.42.241\stdout.txt | d3772f9d5d6c22f9bcc75040c6ae2d90072ac4d9b99a98e73c3aad619acec095
C023 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9767_10.4.42.241\meta.json | 2c59804bd83900d9e4c674ddeea8b077e6777772dc8002bcdfb65ceea6321323
C024 | sha | T5\cl1328_keyan10\work\freeze28.py | cfb42531e9fb20c312ff6b3cd5d98a9df8f7be04786fc00706770b9968bba469
C025 | sha | T5\cl1311_keyan10\FREEZE_WF_CL1311.md | 1cb79c731bb68b36619530ca02a5e4e39025860b212bb6a5833ad3fa23a26fbb
C026 | sha | T5\cl1327_keyan10\cpu\wf24\WF_AB_DRAFT.json | 2065b3e99ebca190ac392f43fb5e6eb88f3388a19de2ec54231bacf7d355cce7
C027 | sha | T5\cl1328_keyan10\work\grantreview.txt | 40734f00a9992e247b836acff4a92eed88d1d386687a6b5bac5aebf88b0c06e4
C028 | sha | T5\cl1313_keyan10\WF-PC-CL1313-a01\result.json | 7d65db8d1c2e44186a3f2ef63ba5f40bda41c76c3fdbb6f5f2ed6426c16702d3
C029 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9771_10.4.42.241\meta.json | 5e24cadac18554ec135f2018573d98a443c01525aaae59e00b0162553e68270f
C030 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9772_10.4.42.241\meta.json | 4ef20b9fd7c2bbc0a0e88fa7683820e2439e21e239e94936826a5b2df7ec1087
C031 | sha | T5\cl1328_keyan10\work\issue28.py | acea6fff36cf0c15aa750300626394fd490a7618618c8cf6aac5118f395988ee
C032 | sha | T5\cl1328_keyan10\work\outerreview.txt | 8fba829fc828b7d26eac9d451ea3417cb1d3b199a5fe061e9a9cbb4836ebc289
C033 | sha | T5\cl1328_keyan10\work\boundreview.txt | cec761f55d764a7aa4b221d1651fc77ecbfb4e4fbb2a94240a09959955e00795
C034 | sha | T5\cl1328_keyan10\wf\control24.py | d7407056757e17068142eef4dbed3a611fe42f824e8b22ed128c54e34997a8a5
C035 | sha | T5\cl1314_wfo\entry\parent.py | e4c5303ddad13462dd62de06bb786867f1010eb80ce962991a077b36b5504869
C036 | sha | T5\cl1314_wfo\entry\wayformer\order.py | 6bb831479004d28767e19d98f6d7a6b0fbfa13a2e01792557db7a71b0b048b4c
C037 | sha | T5\cl1314_wfo\entry\F.json | 02a50f672f30d8b7a92e2a2db90cf532145707a75098df613c78bb734248464e
C038 | sha | T5\cl_mainline_review_1327_20261218\REVIEW_CL1327_r2.md | afd0034235eef7092f036fa16da377bd7026b750eb2ca317488b8995acc99289
C039 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9773_10.4.42.241\stdout.txt | 81d0d0175de6ce218f51d5ee1a5bc225275db3622aa7a1117ef910aeb8968120
C040 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9773_10.4.42.241\meta.json | ed02cde42f6a85e25942fdfa05363ccd68548d20c3ea604fdd1308ba8e589b45
C041 | sha | T5\cl1328_keyan10\wf\receive28.sh | 84a09e5be2e17ebcc020cff0e18f39f1165e96e05ebf72d3e0e8b06e01abee5b
C042 | sha | T5\cl1327_keyan10\cpu_parent\receive27.py | daf9396f6141134b5a74795f5c02eb495b3288c6c518def28e727e551018f35d
C043 | sha | T5\cl1328_keyan10\work\terminalreview.txt | f81dc33ac7bf1750ef4c1e490b17a8e1b4ab5cd5b334c3cf785a6228554597bf
C044 | sha | T5\cl1328_keyan10\wf\terminal28.sh | a299d1699dd4884eadbfdda8143c7b53c93c1791014fef31c0cec85260a43783
C045 | sha | T5\cl1324_keyan10\OWNER_E9_A02.txt | d2a33da4605c3139f1130398c370cc40760c72404ddf1ce5fd49fc88d609f30d
C046 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\budget21_r2.py | 454af4eb3849f0c97e69e46c05374e49416fccf9ce9989982b2a6c5ab2573873
C047 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9775_10.4.42.241\stdout.txt | 504a28b6a7ce0bd81c8beacc936fbb2105f57d0a64e627426f13f7f43b4c5975
C048 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9775_10.4.42.241\meta.json | a17c0401432812488b20adaa3f6c36461ca16384d1e39e68b93c9af2e95754a2
C049 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\cl1326_close241.sh | ef9ede12d0472de8c0370f528bf84bc30e26ffb6ddd07f94d5a6eab496268ffb
C050 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9768_10.4.42.241\stdout.txt | 8c40f980a4c4f1b5fcd774093c30e3ea01a3bb8b4d3aedb0e0b621a78915e59d
C051 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9768_10.4.42.241\meta.json | 96ebdd7efce21ddac742fdd0cd64c76f42474aca4c63e37406813dc9645d3f94
C052 | sha | T5\cl1327_keyan10\dense\k6r3\series19.py | 2db37581577595ba56c093c074aca9c1ea4acbb85ae5027d08479ea8f53d3b2f
C053 | sha | T5\cl1327_keyan10\dense\k6r3\capture19.py | fa7260915feb8f7fb2ba8f370c672ef21a3ef933b93b1e0d4c6c1ac404a5e6dc
C054 | sha | T5\cl1328_keyan10\work\cost28.py | 7a105c1eb3c62b983e9d79497c86a00294536bc290e0c2cfbffcd7c101cb280f
C055 | sha | T5\cl1328_keyan10\work\cost_full.py | 391308d98edbdc2af1b283aca5a69a5a2a62416152455ef9a9dddd7b61e7475f
C056 | sha | T5\cl1328_keyan10\work\extra28.py | 8f4dd920e7bcd897b2a3ab8cf13185f735d1867313557d30f126bc2e1d12a88f
C057 | sha | T5\cl1328_keyan10\work\more.txt | 0155ba88580c24095f94621829632d9ccca09fa48eb7a43ce33149fddabb1913
C058 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1328_dense\train28.txt | 01794e4485d43c282f466c52a928302e15995c558b622ea820973570cc77574f
C059 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1328_dense\train28.py | c2ca25fc310e3b40ba88da3bce73026cc50a5106d3e8d65155244ddfe047816d
C060 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1328_dense\compare28.txt | b3ee6ecf7d2b25d75ca4eb35811238a16761c1d61773ad3440ec8cc8c5bad9ac
C061 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1328_dense\compare28.py | e7ce0a698f7f0ef0ed2e655ae48fb64ac9c255880b0ed975a54a1a2d8d9fd1d6
C062 | sha | T5\cl1328_keyan10\dense\measure28.txt | 42bf18d42e80761c49718cc2a468373a50ea4ecf1b8dcbe800ee1909eea67bab
C063 | sha | T5\cl1328_keyan10\dense\menu28.c | 395f4d8000aa57024d13e7e542d9d3dd839a9ea9745d9dac0a81e0a207de77c4
C064 | sha | T5\cl1328_keyan10\dense\test28.py | 43aed0b50449067b9d91f46df872874dcce69e41b736e1d8b308721728903e37
C065 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | 86a21dc86c56e60a3065a674b97ef1758e834a86cc1b1b23cbd851f6accc9707
C066 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\policies\policies.py | 23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455
C067 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1327_dense\refit_xy\compare_xy27_01.txt | 7e42279b9a2a66ae866109538215c48e9a9e6251b2867723f8eefd79ac3367cc
C068 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1327_dense\refit_xy\compare_xy27.py | 563f766a8d5444cbb1f669d6f22c1194ac0dc9e73f098cfb35877ea9d89feaad
C069 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1328_dense\partial28_r2.txt | 60e2fe480a35101d72cb0f0f834e846eb281bf8c2832fcc1111c1885483e45a9
C070 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1328_dense\partial28_r2.py | ed3ee282f082d6dcda21aab08fe8a4b54f95d2872362019e4a0362c0d396c3ce
C071 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1328_dense\partial28.txt | 341f1a4583987107ec93dbc66283812cd5d07e2e8de972a54c60112a1130bfbf
C072 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1327_dense\timing27_01.txt | abbeda3538d4b2bea01fd947287f78b0f29797307659d7a950d7462e4e5c7b9d
C073 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1327_dense\timing27.py | 99ecd46e3ef4ae6693b5f374bf264ec8c8709dcebe92841f4c20d58b91fd924d
C074 | sha | T5\cl_mainline_review_1327_20261218\CHECK27.txt | 73071ec0f804894b1bfff99d986c13cf7622c7d2ba2a5c42dd85a24ae7205b9e
C075 | sha | T5\cl1328_keyan10\dense\input28.txt | d49996ab20752d569f2ad53a7d6e5d83df373e4c40a6fa423824eaef0c3c6b11
C076 | sha | T5\cl1328_keyan10\dense\input28.py | 321aa54f515e71ae95d1c9f2c6050076eb865a8ff2096d15d09d85c0fce79c72
C077 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd
C078 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_CL1318.py | ddbbb97939d45eee55732c912ffdd601bccae112066bd08edbac49439f3b3c8c
C079 | sha | T5\cl1328_keyan10\dense\columns28.txt | e2fe0b199c3fcf82bb0a3b3480853e5511580a16e363e95b7b38f359ac16a51f
C080 | sha | T5\cl1328_keyan10\dense\columns28.py | 785d7bf09ad1af64366be4811ef7e83760cb801913cf781f8b14bb0320c928e1
C081 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1328_mt\cost01.txt | da179f963a0f2e585159f93cbcdc35adab89dea35a479845840a235cb5906f8f
C082 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1328_mt\cost02.txt | a19416597ba59209aaed812b78f7193031d433e671e5ececde5ace481c34fda2
C083 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1328_mt\bench.py | d9dfc3cf6421ca48a0eeb658dda61bf3604c165ac48ddd5874479e9b3149e681
C084 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1328_mt\joint28.py | 46211f8cbf47a11f8c1b37cf5aa2b17e1e40fd69db8076043f7a29376d5452e4
C085 | sha | T5\cl1328_keyan10\work\menucheck.txt | 49bbf835e0f372025280fb1bf36f8e660e675b6293a7479d8fdff13a7892b124
C086 | sha | T5\cl_mainline_next_after1327_20261218\RESOURCE241.txt | d82237e68e3274711932d826dc92ec972115eff3af386c3eb8d6bd6f2ba40238
C087 | sha | T5\cl1324_hp_origin\budget24\amounts.tsv | 8f06b0810af11db84a46c090da16d846265cf8dac1f2c31f1b3c56a649339c5e
C088 | sha | T5\cl1328_keyan10\work\hpclose.txt | a8a6e9a31e4c72a7a80d445c42532a38f3a1314af7338e3b43aa6e4de617bfc3
C089 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9756_10.4.42.241\stdout.txt | a9357dddd2e2f773c37d9f953ce138b3b399cdf30e6e6bede1ad133af8838d1d
C090 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9757_10.4.42.241\stdout.txt | 72c6aebbedd3fcbc4900368b6859201106fb730e5688a6d7614cb8c70ffba495
C091 | sha | T5\cl1328_keyan10\work\mtstatus.txt | fa398cf6a6a712189e4975d6d9e0364459293e1e1e699c78096dd5201bcadf3d
C092 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9769_10.4.42.241\stdout.txt | c42e62fd68e9d64d19dad6a6bef6963b1ef31b1d3153f568f777cbf959bf940e
C093 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9769_10.4.42.241\meta.json | 7c238d9488bb527d514d05936e0ce86eeed700b1fedd4b2a48f0bd4158397b03
C094 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312018_139.out | adf2a94c9cb56a6226d47a13e8c9eacc731320e983bb981280d02dc070427a6e
C095 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07c1312018.out | 3aebcbd2778a49555629d541a439c96d217551c32b9bd377beed45741cfda1d3
C096 | sha | T5\cl_mainline_review_1318_20261217\OBS_CL1318.txt | c008ba2dd4dfb8409ded9caa8eaf31b048b2bddc10aef6bba128132529baf2a3
C097 | sha | T5\cl1314_wfo\entry\FILES.json | 1b34aed14ec80fe887a1ed63cb9af2860e5c0913ed2cf07f66c6963004422b5f
C098 | sha | T5\cl1314_wfo\entry\wayformer\order_origin.py | 896c634d259e2fc41e96587e5601e5ba8090c023a57a8af27c123a1290acc133
C099 | sha | T5\cl1328_keyan10\work\cost28b.py | cf63eea7823b50520a8fbc919e59eacb8ee7fa045d2a41b6965437418237eeb7
```
