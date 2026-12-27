# CL1327 · 五模型论文读数与今晚接续 [C001][C002]
Tier 3 - Protect the one-time read and preserve the paired evidence.
Action: none

科研（10） · 2026-12-18 16:06 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

**本轮没有新增模型正式读数。** AutoBot WOMD 的单次替换相对同信息输出修正，W2 为 **+1.209 mm**。95% 配对区间 [−0.573, 3.070] 和 AF 带 [−0.986, 3.466] mm 均跨零，方向未定。上端均低于预设 3.789 mm，两个原判均为「丁」。不能据此认定等效或零收益。沿用已交汇总，未重开旧场景表。[C001][C005][C006][C007]

**下一项最接近的是 Wayformer WOMD。** 241 已具备断网后自主接续能力。15:57:43 原号仍在等待，上一项已知缺口为主机内存，GPU0 有 23,560 MiB 空闲，尚未占用唯一生产登记。原端可按实际条件接续至 **12 月 19 日约 09:58**。O 启动至交还原估 120–150 分钟，实际启动时间未定。原端收齐即交还 GPU，科研（10）随即合送代码冻结、时间戳、首读和论文汇总用途。[C008][C009][C010][C006][C001][C011][C012]

## 生产与验收进度 [C001]

| 主线 | 服务器实收，均为台北时间 | 原端下一步和时间依据 |
|---|---|---|
| Wayformer 顺序对照 O | 15:45:22 主存 55,578,890,240 B，须超过 61,531,095,568 B，差约 5.54 GiB。15:57 启动被动接续，15:57:43 核原受理、原等待与接续进程均在，未发 O。[C010][C013][C008][C014] | 原等待最迟约 21:16 新启。续单至明日 14:00，扣四小时与两分钟交还，最迟约 09:58 新启。已开即收到底，不到点重发。[C015][C011][C016] |
| Wayformer 正式首读 | [准备回执](D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log/9763_10.4.42.241/stdout.txt) 15:58:35，计算包已安装。16:03:54 父端及收表两件安装核符，未登记或首读。[C017][C018][C019][C020] | 两条收货路径均保留。须先实收 O 六路和外层退出、39 项绑定和交还，再合送一次。CPU 首读没有实测速率。[C021][C022][C001] |
| DenseTNT 统一 B 正控 a02 | [16:01:21 回执](D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log/9764_10.4.42.241/stdout.txt) 原进程 531296 在算，累计 CPU 89,001.83 秒，常驻 16.045 GiB，迄今峰值 19.666 GiB。初始化 615.420 秒，完整首组、预算、最终峰值和退出未收，未释放。[C023][C024][C025] | 241 原进程按已锁预算自动决定。当前没有可信完算时间。保留 HP07 互斥，真实决定到达后按下文分流。[C001][C026] |
| AutoBot HP07 多对象留出 | 241 额度适配四件共 18,983 B 已安装核回。15:47:18 有效主存 50.37 GiB，差 49.33 GiB。未预记、未开 H，首批动作数、速度及峰值均待实收。[C027][C028][C029][C030][C031] | K6 释放后重测。还需实收 MTR 06 并空卡、交清 O 排程、连续时段与真实额度达标。配对估计中速 30.38–30.48 卡时，慢速 56.88，另计装载、核验与收货。[C001][C032] |
| MTR WOMD 06 · 241 | 15:47:49 连续 5,228／5,858 窗，2,815,807／3,150,786 动作，余 334,979。近 50／200 窗分别 9.56／7.85 动作每秒。[C033][C034] | 同速估明日 01:32–03:39 完算。加两小时收尾的情景为 03:32–05:39。O 真正共卡后用重叠期间新增提交刷新。须核 F、C 回读、真实退出、全窗及原 32 窗才交卡。[C033][C001][C005] |
| MTR WOMD 07 · 139 | 15:45:10 已提交 2,665／5,858 窗，1,487,699 动作，区间 8.31 动作每秒。原号未见退出。[C035][C036][C037] | 同速情景为 12 月 20 日约 23:19 完算。原端核验 07、排除共性问题且资源放行后自主接 08。[C035][C036][C037][C038][C001] |

## 今晚怎样接续，怎样把结果交到负责人手里 [C001]

**只保留一次生产机会。** [241 启动核收](D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log/9762_10.4.42.241/stdout.txt) 确认原受理 503574、C2 等待 3289404、被动接续 363595。旧等待的两次退出均保留。复核发现 K6 可能在两次预检后进入关账，早版仅完成安装，未启用。现版在交接时遇到这一过渡，同次最多等 90 秒，重核退出、资源及余时。不得提前认领回收量。[C039][C040][C013][C008][C041][C042][C043]

C2 仍在就由它处理。只在 C2 确因到期或核清的登记前资源问题退出，原进程消失、原受理有效、未登记未发令且无冲突时，接续端才接管。已登记、异常锁停或状态不明均不重登。两次现场资源检查保留。GPU0 需空闲至少 14,336 MiB。主存按 K6 的 70 GiB 减已计匿名页和去重缓存，加 Wayformer 24 GiB 及波动预留 4 GiB。K6 完整退出后重测，须超过 28 GiB。无需等待 06 交卡。[C001][C016][C044][C011][C043]

**首读与收表分开核权。** O 每颗核 5,858 窗和 148,468 动作，沿用原卡、构建、权重、精度和批摆放。列两臂环境及 O 末槽对 F 首行 S0 的 30／60 帧偏差、分数和首选变化，不扣底、不筛窗。两套布局按真实登记和会话收货。[C001][C021][C022]

[父端](D:/Codex/2026-10-23/task-5/cl1327_keyan10/cpu_parent/issuer27.py)和[域内接收端](D:/Codex/2026-10-23/task-5/cl1327_keyan10/cpu_parent/receive27.py)以独立受理事件绑定真实登记子进程。签发前仍需原端供给真实 O 收货、独立核准、有效租约和获批用途。首读复用 WF9、人工正控与训练私表，三颗各一次。按 5,867 件资格、九例外、5,858 成功窗核数。逐颗模型减 CV 的配对带上端严格低于零，才使用该颗训练表及 12b。零颗留缺、一颗单报、至少两颗按原规合并。[C045][C046][C047][C048][C049][C001]

保留 downstream_release=False。仅在汇总用途单独绑定、真实退出及五路提交链完整后，从五份已提交汇总生成域内收表件。原端仅交批准的资格计数、逐颗过门量、八项及原带、原生六模态最小 ADE、首选及最小 FDE、空菜单／非空弃权／实际执行、收益分解和 R。原始键、逐窗数值和私表留在原域。没有自动公开权限。[C046][C045][C021][C047][C048]

单颗拟合前主要数组约 6.95 GiB，不含对象及临时量。CPU 作业先按至少 20 GiB 加 4 GiB 余量核现场，另扣未反映承诺。保留原 12 GiB 进程检查，五阶段分别记提交时峰值，不把分阶段峰值相加。真实峰值和检查能否全程通过待首读实测。与 HP07 只错开冲突高峰。[C050][C022][C051][C001]

## DenseTNT 的时间花在哪里 [C052][C001]

原号 a02 未换代码。按 ceil(I ＋ 133.5 × G) ＋ 7,200 秒不超过 172,800 秒，I 实收 615.419642186 秒，完整 G 最多 1,235.839553242 秒，另核实际已耗、剩余预算、资源和有效期。到 16:01:21，缓存后已过 15,579.955 秒。**这段间隔不等于 G。** 若以此作情景，需节省约 14,344 秒，即 92.07%，约需提速 12.61 倍。没有回执就不据此签发停续。[C023][C012][C026][C001]

**本机已实测两处节约。** 以下用获准合成数据，WSL2、Python 3.10.12、NumPy 1.21.5。各只比较同段前后。[C053][C054][C055]

- **独立重拟合中的距离计算**占此前抽样循环用时约 97.28%。将候选按 128 行分块，保留双精度、坐标运算和 30 帧求和顺序、八系数、首个最大值及效用。3,247 个合成窗、每窗 930 项替换的配对用时 **10.564 → 2.617 秒，省 75.23%**。距离和候选值各 24,157,680 项，选择、分数与效用各 25,976 项，均逐字节一致。非适用布局沿用原算法。[C056][C054][C057][C055]
- **独算提取**只在同一窗复用一次已核字节，仍分别取原行及替换行首选。15 模板循环至每视图 5,858 窗，选中 2,344 窗。三颗双视图整窗核验合计 49,212 → 35,148 次。六对结果逐字节一致，用时 **9.593 → 6.750 秒，省 29.63%**。这是热缓存计时。[C058][C053][C055]

按本机同宽菜单等比例放到 487,050 次窗循环、3,896,400 个系数组合，独立重拟合该段约由 1,584.6 降至 392.6 秒，仍占 G 上限约 32%，其余约 843.3 秒须覆盖主拟合、重拟合其他步骤、提取、额外对照、独算、联合及回执。真实菜单分布和 241 速度未证，不能把两段降幅相加或承诺完整首组过关。[C054][C055][C012][C059]

[待批组合](D:/Codex/2026-10-23/task-5/cl1327_keyan10/dense/OVERLAY_r2.json)核符 65 件。原精简设计每组少 225 次额外拟合。首组在原 18 大段内按三颗双视图分记主拟合、独立重拟合、提取共 18 个子段，子段不再加到 G。保留四格交叉评分、独算、同抽同剂量打断、衰减、联合恢复及故障判据。未启用，未以末七组替代。[C005][C060][C061][C052][C062][C055]

若原单 full107 则按原单继续并核完整回执。若 stop 则只交计时，正控未认证。以正式 G 算出至少要节省的秒数，再按剩余成本一次合送精简新号全扫、三颗私表各一次、首组计入 107 组、预算与自动停续条件。若必做部分仍放不下，先列最小变更与科学代价。实测获验再送 T1 和对应私表用途，T1 保留完整对照及原 12 GiB 进程检查。[C001][C005][C026][C063]

## 资源交接与其他模型 [C001]

HP07 由科研（10）、原保管端及 CL253 用同一份现场额度依据受理。已查专用目录、同卷可写、普通账户可用 1,278,825,250,816 B、观察端描述符余 1,021 及隔离工具。实际准入再扣未计承诺和一分配块，与更紧额度取小，至少留 2 GiB。三类额度查询返回 ESRCH，沿用已裁定口径。[C027][C029][C064][C031][C065][C066]

15:47 以 107,045,211,160 B 为最低系统内存要求，实有 54,079,762,432 B。若 K6 已计的 43,569,696,240 B 全释放且其他不变，仍差 **9,395,752,488 B，约 8.75 GiB**。最早在 K6 含替代号退出后复测，争取在 06 交卡后首个满足条件的连续时段开件。没有已核实能补足的本组冗余空间。优先错峰和减少副本，不清系统缓存。[C029][C031][C012][C001][C005][C032]

两项齐备先 O。O 实质受阻且互斥核清时先接已就绪的 HP07。HP07 登记到关闭不与新 K6 重叠，不等正控科学通过。沿用逐件验字节，三颗 H 同次 CPU 核验全过才依次用权重和全菜单。开件报时，首批报动作数、速度、峰值与完算时间。分列 H→O、O→U、H→U，并独算 k＝2、3、5 两项偏移界。Q6 另批。[C001][C006][C032]

MTR 的本机候选核符 30 件，在 F 过门后用同次首选损失分列 S0 和实际选择的原生 ADE／FDE、空菜单、非空弃权与执行数。证书 C 只按冻结选择作敏感性对照。尚未正式读取。142 的 nuPlan 07 按自然完训安排，08 不恢复。Wayformer 7b 三令与 NDPNet 原 V、噪声暂停保持，无噪声主读独立准备。133 不跨数值环境换机，辅助仅用主线用不上的卡。[C067][C068][C069][C070][C012][C001][C038]

## 已有论文数字与缺格 [C007][C071][C005]

[原主表与逐颗带](D:/Codex/2026-10-23/task-5/cl1324_keyan10/AUTOBOT_MAIN.tsv)及[收益分解](D:/Codex/2026-10-23/task-5/cl1324_keyan10/AUTOBOT_SWINGS.tsv)均为 AutoBot 已交汇总。以下单位 mm，06、07、08 为种子尾号。WOMD 逐颗 W1 沿用全分母贡献恒等式，W4 为同支持 W1 减 W2。合并用未舍入值。[C007][C071][C005]

| 数据与种子 | B | W3 | B−W3 | W4 | B＋W4 | W2 | W1 | B＋W1 | 原证 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| WOMD 06 | — | — | — | +13.589 | — | +1.968 | +15.558 | — | [C007] |
| WOMD 07 | — | — | — | +14.258 | — | −0.070 | +14.189 | — | [C007] |
| WOMD 08 | — | — | — | +18.371 | — | +1.727 | +20.098 | — | [C007] |
| WOMD 合并 | +6.536 | +6.821 | −0.285 | +15.406 | +21.942 | +1.209 | +16.615 | +23.151 | [C007] |
| nuPlan held-out 06 | +16.272 | — | — | +1.587 | +17.860 | +5.001 | +6.588 | +22.860 | [C007] |
| nuPlan held-out 07 | +15.697 | — | — | +2.866 | +18.563 | +4.545 | +7.411 | +23.108 | [C007] |
| nuPlan held-out 08 | +10.822 | — | — | +3.136 | +13.958 | +1.837 | +4.973 | +15.795 | [C007] |
| nuPlan held-out 合并 | +14.264 | — | — | +2.530 | +16.794 | +3.794 | +6.324 | +20.588 | [C007] |

| 合并项 | WOMD 95% 配对或 nuPlan 名义 98.75% 日带 | WOMD AF 或 nuPlan 名义 98.75% 聚类带 | 原证 |
|---|---:|---:|---|
| WOMD B | +5.254 至 +7.820 | — | [C007] |
| WOMD W3 | +5.554 至 +8.110 | +5.265 至 +8.404 | [C007] |
| WOMD B-W3 | −1.036 至 +0.470 | — | [C007] |
| WOMD W4 | +13.007 至 +17.788 | +12.513 至 +18.208 | [C007] |
| WOMD W2 | −0.573 至 +3.070 | −0.986 至 +3.466 | [C007] |
| WOMD W1 | +14.385 至 +18.889 | +13.876 至 +19.376 | [C007] |
| nuPlan held-out W4 | +0.396 至 +4.663 | +0.738 至 +4.321 | [C007] |
| nuPlan held-out W2 | +1.981 至 +5.607 | +1.755 至 +5.833 | [C007] |
| nuPlan held-out W1 | +3.973 至 +8.675 | +3.287 至 +9.361 | [C007] |

横线为未列或未设。和项不以分项带拼接。nuPlan 留出未设 W3，W2 两带在零以上且含该域预设幅度。未获原生 ADE／FDE、空集或弃权的格子保留缺失。另四模型暂无本轮正式同口径数字，待同颗同窗同折同支持首读。[C007][C005][C001]

| WOMD | h_S | h_N | p | q | 净多改善 | 净少损失 | 改善反向代价 | 避损反向代价 | 逐窗事后二选一 R | 原证 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 06 | +15.353 | +17.040 | +13.973 | +10.250 | +0.281 | +1.687 | +13.691 | +8.563 | −15.071 | [C071] |
| 07 | +16.401 | +17.994 | +13.944 | +10.997 | −1.662 | +1.593 | +15.606 | +9.405 | −18.063 | [C071] |
| 08 | +23.385 | +23.138 | +20.255 | +14.039 | +1.974 | −0.247 | +18.281 | +14.286 | −21.411 | [C071] |
| 等权 | +18.380 | +19.390 | +16.057 | +11.762 | +0.198 | +1.011 | +15.859 | +10.751 | −18.182 | [C071] |

净多改善 +0.198、净少损失 +1.011，合计 +1.209 mm。07 的净多改善与 08 的净少损失为负。R 以逐窗事后较优的原方案和 N6 作参照。这些分解只作描述，保留负值和原判。[C071][C007][C005]


```claims
C001 | sha | T5\cl_mainline_next_after1326_20261218\NEXT_KEYAN10_AFTER_CL1326_r2.md | e7a3a04b8517b701d4027cd45fd2eb76caec3c7364cde0385a6f1d3cb3b953d8
C002 | sha | T5\cl_mainline_next_after1326_20261218\CLAIMS_NEXT_KEYAN10_AFTER_CL1326_r2.txt | a290c8dc9eef2fda56c20c33c4b78ca306cd17f6280465a48db0e99015c370a6
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl1326_keyan10\SUMMARY_CL1326_r1.md | 2493c45a10d4f066a81f317bc467a3a29752a78319feeee0174f04956c65295a
C006 | sha | T5\cl_mainline_next_after1325_20261218\NEXT_KEYAN10_AFTER_CL1325.md | 04c3c07a98faf65ed54323183f77b3aeed9a528babd7ce99a7372b5d06c012f8
C007 | sha | T5\cl1324_keyan10\AUTOBOT_MAIN.tsv | 748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090
C008 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9762_10.4.42.241\stdout.txt | 5a4684fb8ba8fac01ad146dbee27c166225f82c788ccde5b95f673eab66112e0
C009 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9762_10.4.42.241\meta.json | 9fc17d4dd25ecb66304c54243491d42c56cb446bebf941ad9a8b4f0914a4df12
C010 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9754_10.4.42.241\stdout.txt | 37303b75f60c2a36a08fb44254f696425dca813dd1c92b9c59e1f968d2a403e5
C011 | sha | T5\cl1327_keyan10\coord\event26.json | 095b8400896b606142c5705c5641e2946cf8f8847eb7e07456008162f2a65cd2
C012 | sha | T5\cl1327_keyan10\work\checked27.txt | 2e93131b3b9d70f6e45aa869190cc2225bb705b3461fd8495f8581623b6c2566
C013 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9761_10.4.42.241\stdout.txt | b2815feba1f7629caf3571f1dadefaa1ca0fcd88351f71fc651eb7619ca08cb6
C014 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9761_10.4.42.241\meta.json | 236b313df4c90b305d3c0266c456be152596d027cc881d712720a82565b7d388
C015 | sha | T5\cl1326_keyan10\work\orderC.py | 4c937e97baef8cc97c9063abcef71c2a7819105b2464adf14312c733642e18ee
C016 | sha | T5\cl1327_keyan10\coord\registrar_r3.py | 06416aa1e0beff8d98920bb3aa8fc23e77caddc204eb158227b70df8ae16bab8
C017 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9763_10.4.42.241\stdout.txt | 11c1f8551d7f643d521ab223af7c686e9bf334735abcc8440233c8968dbc84d5
C018 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9763_10.4.42.241\meta.json | c9ddc165b1a18950b0949761bba89946dd6bd309fba9dcc72586f00a114c45bb
C019 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9765_10.4.42.241\stdout.txt | caa2ee3709144759711f49ef3015c61fd523ca803ae9d77da0def5ebbf3f819d
C020 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9765_10.4.42.241\meta.json | 9f0d826fe8e9bb8aaf5b505287082e484b3ebe957be8b7ce736181e55a8c5673
C021 | sha | T5\cl1327_keyan10\cpu\wf24\control24.py | a1d90fb22dd4cda9920303fa29064243bca2ca7da77881f5b2bad3c5266b23e9
C022 | sha | T5\cl1327_keyan10\work\cpupass.txt | bc0790691c3ec9810318dfa29653d7cbb2f1e384a84ee3e4605ee1477953fa78
C023 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9764_10.4.42.241\stdout.txt | 5f9563ec558e34939c54f683cc16631becd7646cf8f741114408aeac856deef1
C024 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9764_10.4.42.241\meta.json | 1fced7d1595f479ec1ad678c8c2e62e3ef50c26fc27f5b7b2ae3f3b352353930
C025 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9755_10.4.42.241\stdout.txt | 5431bb9f33365f61fdeb26eb94df11e278f80ee9d2769dc01c9c9937ba6cc321
C026 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\budget21_r2.py | 454af4eb3849f0c97e69e46c05374e49416fccf9ce9989982b2a6c5ab2573873
C027 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9756_10.4.42.241\stdout.txt | a9357dddd2e2f773c37d9f953ce138b3b399cdf30e6e6bede1ad133af8838d1d
C028 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9756_10.4.42.241\meta.json | 1b84eb4442d6c91229724b569993a0f0cb5e21ccfe6b689d540fab55ac7a770b
C029 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9757_10.4.42.241\stdout.txt | 72c6aebbedd3fcbc4900368b6859201106fb730e5688a6d7614cb8c70ffba495
C030 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9757_10.4.42.241\meta.json | 8762f3458f26a311a7ec3502380eff63a13aea8021afbd0ea2da257480f5cf42
C031 | sha | T5\cl1327_keyan10\work\hp_site.txt | c747cf1323e4c3344b75d3aa8ad3421cf45c899634d89996c31a441823630be8
C032 | sha | T5\cl1324_hp_origin\budget24\amounts.tsv | 8f06b0810af11db84a46c090da16d846265cf8dac1f2c31f1b3c56a649339c5e
C033 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9758_10.4.42.241\stdout.txt | 9a245452dcbd67abb89c94a7862a242729220b7b94b0967b24fdae6dfa02d87b
C034 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9758_10.4.42.241\meta.json | 4041c2f6010cc4ebb0bff1768cda85fd904b8ccbfa83354dbfd88c3ba617d42e
C035 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312017_139.out | 014e3c78cd4fa75eb6d19490ff6bb61a66a3a1e8117d0f59481e6e6dbdfb77f5
C036 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312016_139.out | 2f5562154570d0214e9d6891eb08700a69e2f12d3faaf6474ac98899cf8e2b4a
C037 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312017_139.json | 6ff6def5e6db9b48d4af2f1cd376fa3dd9b637d8a5d38448a46d0740b9ea1560
C038 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C039 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9759_10.4.42.241\stdout.txt | 6b2b7b6707aadd8390ae31bdb99dc0164c05c7217b60cd0819a89a5f76fc9184
C040 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9760_10.4.42.241\stdout.txt | 1d7e0bcbee935094197c2da4d43e1d7302024cc7b61214364f0a1130d584f97c
C041 | sha | T5\cl1327_keyan10\work\rv0.txt | 586fb262b7e4935d9b3f0d3f730b6fb8a07673cd11fa030f85131ac8b8c7b0f6
C042 | sha | T5\cl1327_keyan10\work\rv.txt | eaa091914451289f42b4ad84e440abade0dd4f7f1212ac2ed641670a1d6347bd
C043 | sha | T5\cl1327_wf_origin\r3\bridge26.py | be73a74cb687b665a44fa7172c8305119d9bd1759e37b9c48e1dcd83fa2c70ee
C044 | sha | T5\cl1327_wf_origin\r3\LAYOUT.json | b300ee98766fd336c94d2c76bf71330e62f71759e6dc982ddf8b60defe6aab55
C045 | sha | T5\cl1327_keyan10\cpu_parent\issuer27.py | b3291ad6930a5ae550e24fc272318cae5c2bd2b7ba237dd7336f4b7a7889d8fd
C046 | sha | T5\cl1327_keyan10\cpu_parent\receive27.py | daf9396f6141134b5a74795f5c02eb495b3288c6c518def28e727e551018f35d
C047 | sha | T5\cl1327_keyan10\work\recpass.txt | 67de00e5c951a7802ce8f9e50a2e8547a4a74447b37eb4028ec049ed609dc5b7
C048 | sha | T5\cl1327_keyan10\work\issuerpass.txt | 8b30bf8b75f939962062335351493db88407de6ccb919a0817181529f5c5fa5f
C049 | sha | T5\cl1315_keyan10\REQUEST_WF_CL1315_r2.md | 257401b2a6a4c477f7d6653f986a06ec34686d1eac9d9071d3020970c2f78684
C050 | sha | T5\cl1327_keyan10\work\cpu_initial.txt | 91b16d8c5f12d63565827b692ab0a9856f149046bbcd311bf5d39d22a557da7b
C051 | sha | T5\cl1327_keyan10\cpu\MANIFEST.json | fdb2170a523ddc22dd1e39cefb5443a7e1097f1e1a28708202142feeb66ceb28
C052 | sha | T5\cl1327_keyan10\dense\OVERLAY_r2.json | 9fb63d33e1e296e942de7127ce5db8cb00f323fef2ec92cfda2363512ab93a09
C053 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1327_dense\timing27_01.txt | abbeda3538d4b2bea01fd947287f78b0f29797307659d7a950d7462e4e5c7b9d
C054 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1327_dense\refit_xy\compare_xy27_01.txt | 7e42279b9a2a66ae866109538215c48e9a9e6251b2867723f8eefd79ac3367cc
C055 | sha | T5\cl1327_keyan10\work\xyreview.txt | e0410832066c9fc391c37247ee0aa144fb90c758e454d195aa31f64a9fdefd41
C056 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1327_dense\refit_cost27_01.txt | 3cb45149ed078ea81807ab0a3f93ca17067754c7bb0d1ee743261ee5504cc7dd
C057 | sha | T5\cl1327_keyan10\dense\k6r3\refit19.py | 0bb0052d5991b0137100177c2dcd852166afe0fc6dc9acf44629cdfba52e325e
C058 | sha | T5\cl1327_keyan10\dense\k6r3\fixed19.py | b177bca95ed7159073c696d2b664f1cb39f0b886d7409c34603ec9fd760fbff7
C059 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\refit19.py | e24dafdb8d20774ec25ce4048a435971403dc2e5ee4b315f5bc3bc53243acd1e
C060 | sha | T5\cl1327_keyan10\dense\k6r3\series19.py | 2db37581577595ba56c093c074aca9c1ea4acbb85ae5027d08479ea8f53d3b2f
C061 | sha | T5\cl1327_keyan10\dense\k6r3\capture19.py | fa7260915feb8f7fb2ba8f370c672ef21a3ef933b93b1e0d4c6c1ac404a5e6dc
C062 | sha | T5\cl1327_keyan10\dense\authority24.py | 8794e667913cb0d9a7e02830b20781c35e4d8dda0c6e6bcbb106671da5bc1211
C063 | sha | T5\cl1324_keyan10\dense\t1_prepared\entry24_isolated.py | 6be66bfe2fdbd26b15f8609f7f3602e0b474c08a1c55f92a419e2655d725c856
C064 | sha | T5\cl1326_keyan10\hp\disk26.py | 9713d3dd26d2b7c9a24e115d38045a7b78b2a9058f9fae1236108cc34955c01a
C065 | sha | T5\cl1327_keyan10\work\hp_review.txt | 8e54d096004c7a056ed4cc6c192b6136ec6310e33a867630643e5d12af926faf
C066 | sha | T5\cl1326_keyan10\work\hpCpass.txt | dc4557f3fe90939ff08219bf3b43e9a285f29b4826160c6c33937fa4b7577137
C067 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\OVERLAY.tsv | 23c72c5b700a86541079bcc6f6e62f8924063827f61db0122e1a8ad0e2092a6a
C068 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\main.py | f05d723efd0b2a14948c38abc7befefafead5feaab3373e2dce2c1e67fc1733e
C069 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\three.py | 3980904011fd071c1afdbbff5d710a01f958a276ccc037749bb7e0817b1a481a
C070 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\fitted\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C071 | sha | T5\cl1324_keyan10\AUTOBOT_SWINGS.tsv | 9731577c2ba3efc9c657434a9c701f193036e2a018501a8a8e9306a807cf968f
```
