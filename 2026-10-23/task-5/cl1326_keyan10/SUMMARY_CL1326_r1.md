# CL1326 · 五模型实收与交卡安排 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-18 15:24 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

**本轮尚无第二个模型的正式读数。** AutoBot WOMD 单次替换 S 相对同信息输出修正 N6 的 W2 为 **+1.209 mm**。95% 配对区间 [−0.573, 3.070] mm 和 AF 带 [−0.986, 3.466] mm 均跨零，方向未定。两带上端均低于预设 Δ_W = 3.789 mm，两项原判均为「丁」。这不能推出等效、收益为零或 N6 胜出。[C001][C005][C006][C007]

**最接近出数的是 Wayformer WOMD。** 241 原端已接管共卡排程。15:20:14 显存充足，主机内存还差 1.79 GiB。15:20:45 仍在等待，尚未发出 O 生产指令。原估启动后 120–150 分钟收齐对照，科研（10）随即合送正式首读。内存何时足够、首读何时出数均无可靠时间。[C008][C001][C009][C010]

## 主表与收益分解 [C007][C011][C001]

沿用[已交主表](D:/Codex/2026-10-23/task-5/cl1324_keyan10/AUTOBOT_MAIN.tsv)及[同支持分解](D:/Codex/2026-10-23/task-5/cl1324_keyan10/AUTOBOT_SWINGS.tsv)，没有重开旧场景表。下表均为 AutoBot，单位 mm。06、07、08 分别指 20261006、20261007、20261008。WOMD 逐颗 W1 沿用全分母贡献恒等式，W4 用同支持 W1 减 W2。合并用原未舍入值。[C007][C011][C012]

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

横线表示未列或该域未设。nuPlan 留出未设 W3，W2 两带都高于零且包含该域预设幅度，不据此判断跨域差异。和项没有原带时只列点值。逐颗原带见主表。原生 ADE／FDE、空集与弃权的缺项不补零。Wayformer、DenseTNT、MTR、NDPNet 尚缺本次同口径获准读数，八项、原带及分解均留空。以后随同次获准读取按同颗、同窗、同折、同支持报告。[C001][C012][C007]

| WOMD | h_S | h_N | p | q | 净多改善 | 净少损失 | 改善反向代价 | 避损反向代价 | 逐窗事后二选一 R | 原证 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 06 | +15.353 | +17.040 | +13.973 | +10.250 | +0.281 | +1.687 | +13.691 | +8.563 | −15.071 | [C011] |
| 07 | +16.401 | +17.994 | +13.944 | +10.997 | −1.662 | +1.593 | +15.606 | +9.405 | −18.063 | [C011] |
| 08 | +23.385 | +23.138 | +20.255 | +14.039 | +1.974 | −0.247 | +18.281 | +14.286 | −21.411 | [C011] |
| 等权 | +18.380 | +19.390 | +16.057 | +11.762 | +0.198 | +1.011 | +15.859 | +10.751 | −18.182 | [C011] |

W2 的 +1.209 mm 可分为净多改善 +0.198 mm 和净少损失 +1.011 mm。07 的净多改善与 08 的净少损失为负。R 用逐窗事后较优的原方案和 N6 作参照，负值保留。这些分解只作描述。[C011][C012]

## 生产、读取与资源交接 [C001]

下表时间均为台北时间。生产完成、验收与获准正式读取分列。[C001]


| 工作 | 已有实证 | 谁接手、还差什么 | 下一时间点与依据 |
|---|---|---|---|
| Wayformer WOMD 顺序对照 O | 15:20:14 启动调度。15:20:45 [原端回执](D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log/9752_10.4.42.241/stdout.txt)确认进程 3289404 在等待，尚未登记生产、发令或占卡。 | 原端核两次余量、原号未用和独立签发。共卡后的 06 速度、O 峰值、用时和数值差异待收。 | 最迟约 21:16 前须满足条件，预留四小时。启动后暂按 120–150 分钟估计，净前向约 11 分钟。[C001][C009][C013][C014][C008][C010] |
| Wayformer 正式首读 | 15:21:57 [准备包已在 241 安装](D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log/9753_10.4.42.241/stdout.txt)，回执明确未发令。 | 科研（10）在 O 验收交还后合送。原端待独立注册、实际资源和正式授权。 | O 若在 21:16 前启动，按原估计最晚一档约 23:16–23:46 交还。共卡时长及首读完算时间尚无实测。[C001][C009][C015][C016][C017][C018][C019] |
| DenseTNT WOMD | [15:16:46 原号](D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log/9749_10.4.42.241/stdout.txt) a02 运行中，CPU 累计 82,834.83 秒，常驻 17.09 GiB，迄今峰值 19.67 GiB。 | 241 原端自主判预算。完整首组、决定、最终峰值、真实退出和释放均未收。 | 原号缺分段计时，不能可靠预报首组结束。[C020][C021][C022][C023] |
| AutoBot HP07 | 已安装原受理入口。三颗 H 未开，未使用权重，首批动作数、实速、峰值和预计完算时间均待测。 | 科研（10）、241 原保管端和 CL253 核内存、连续空卡、实际隔离与原号。 | 最早取 MTR 06 验收放卡、K6 全部退出释放、O 排程交清和资源足额的交集。暂无可确认的开件时间。[C001][C012][C024][C025][C026] |
| MTR WOMD 06 · 241 | 14:49:52，连续 5,159/5,858 窗，2,779,184/3,150,786 动作。 | 原端仍须 F/C 回读、退出、全窗与原 32 窗验收，核实际空卡。 | 共卡前近 50／200 窗为 8.35／7.45 动作每秒，条件估计 12/19 03:11–04:41 完算，另假设两小时收尾至 05:11–06:41。[C027][C028][C001] |
| MTR WOMD 07 · 139 | 14:48:09，2,603 窗，1,459,253 动作。F 已收，C 在算。 | 139 原端按终态收货、科学验收、排除共性问题及资源核验后自主接 08，按颗顺排。 | 约 6.00–6.10 动作每秒，估 12/21 19:50–21:11 完算，另计收尾。[C027][C029][C030][C001] |
| 其余主线 | 142 MTR nuPlan 07 自然完训，08 不恢复。Wayformer 7b 三令暂停。 | 243 NDPNet 保留原 V，噪声暂停，无噪声主读独立准备。 | 没有新发令日期。133 不跨数值环境换机，辅助只用剩余卡。[C001][C012][C031] |


## 241 何时可以接手 [C001][C026]

**Wayformer。** 15:02 原协调进程在正式登记前退出 47，15:08 的只读检查通过，未证实此前的失败原因。15:13 第二个协调进程也在登记前结束，当次未见退出码，15:20 回执补证为 47。[归一化错误位置](D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log/9747_10.4.42.241/stdout.txt)指向可用主存检查，26 项锁和标记均未出现。两次都保留旧窗和原注册，没有重发生产。[C032][C033][C034][C035][C036][C037][C038][C008][C039]

15:15 的主机可用量为 52.05 GiB。K6 的匿名页与三份缓存已计入占用，70 GiB 仅剩 26.16 GiB 未计承诺。计入 Wayformer 24 GiB 和我为其余负载增长预留的 4 GiB，仍差 **2.11 GiB**。14:49 到 15:15 可用量已下降约 8.60 GiB，现场无交换分区。显存空闲 23,576 MiB，按 O 8,192、增长 4,096、余量 2,048 MiB 预排。批长 31 的历史外推为 5.93–6.24 GiB，不充当实测。[C040][C026][C025][C009]

我将本次调度有效期定为 12/18 15:18 至 12/19 01:18，留出 4 小时工作和 2 分钟交接。241 在余量不足时每分钟自查，满足后隔 5 秒复核，再核原号、进程和资源，才可登记及唯一签发。15:20:14 可用 56,186,392,576 B，须超过 58,104,463,888 B，实际还差 1,918,071,313 B。未发令时不占卡，过期或异常停止，不自动重发。电脑断网不影响服务器等待和接续。HP07 仍按原空卡规则。[C041][C042][C043][C044][C010][C008]

固定卡、构建、权重、精度、确定性、分配和批摆放。06→07→08 各用独立进程生产和回读，各验 5,858 窗和 148,468 动作。逐颗报告 O 末槽对 F 首行 S0 的两臂环境、30／60 帧偏差、分数和首选变化，不扣底、不删行、不加门。六路与外层真实退出、39 项绑定和交还核符即释放，随后合送冻结、时间戳、正式首读与表用途。[C001][C045][C046]

**CPU 首读。** 已备共卡收货适配，首读 81 件中 78 件保持原字节。原 WF9、人工正控、训练表沿用。实际峰值未测，保留 12 GiB 进程检查，若确需调整随首读一次合送。获批后每颗同次核 5,867 件资格、九例外和 5,858 成功窗。仅 CV 配对带上端严格小于零者用训练表及 12b。零颗留空，一颗单报，至少两颗才按原规合并。[C001][C015][C047][C012][C048][C017]

**AutoBot 多对象留出。** 15:15 的可用量距 107,045,211,160 B 仍差 51,154,283,544 B。仅按 K6 匿名页与缓存逻辑长度全回收、其余不变算，仍差约 3.80 GiB。14:49 的同类情景曾余 4.83 GiB，仍不足与首读约 6.94 GiB 新增数组叠加。以 K6 所有号退出后现场实测为准，内存足则并行。共用缓冲少保留的 42,229,316 B 已计，未找到可安全释放的本组闲置占用。没有清系统缓存、删件或移到个人电脑。[C026][C025][C049][C050][C009][C051][C052]

原私有目录在 /home 同一 ext4，普通账户余 1,280,048,128,000 B，三类额度查询均返回 ESRCH。按[有限额度计算](D:/Codex/2026-10-23/task-5/cl1326_hp_origin/quota26.py)扣一分配块和未反映承诺，与更紧站点净额取小，至少 2 GiB。观察进程描述符余 1,021，隔离工具可执行，实际受理仍核描述符、隔离及连续时段。[C053][C054][C026][C055]

新额度适配已在本机打包、通过独审，尚未部署。受理前以同一份现场额度证据生成订单并独立核验摘要，证据新增落盘也计入未反映承诺。[C056][C057][C053][C051]

K6 含替代号须全部退出，直到 HP07 关账不并发，不要求 K6 科学通过。O 若实质受阻则让已就绪的 HP07 先行。科研（10）在 241 独立预记并对账，CL253 供核。三颗 H 同次 CPU 通过后才按序用权重，分列 H→O、O→U、H→U 及 k＝2、3、5 的两项偏移界。真实 Q6 另批。[C001][C051][C024]

## DenseTNT 的时间约束 [C001][C022]

原号 a02 从统一 B 读取，保留 a01 失败及此前交接证据。服务器按 ceil(I ＋ 133.5 × G) ＋ 7,200 秒核算，另核实耗、有效期和资源。I 为 615.419642186 秒，48 小时最多容纳 G 为 1,235.839553242 秒。15:16:46 距缓存就绪 12,904.780 秒。假设用这段间隔作成本情景，需节省约 90.42% 时间。**间隔不能代替完整 G，也不能用它签发停止或继续。** [C022][C058][C020][C059][C052]

原号没有组内分段，未改在跑程序。精简候选只分离 G_direct 及其派生、P_del、G_rank 三项重复训练，每组省 225 次拟合。单是三颗双视图独算仍有 3,896,400 个窗与超参数组合，未测这些必做步骤占时，不能承诺提速。若独算占主导，先评估同次独算中复用已校验整窗字节，仍须独立取首选和核替换，不能借主算结果。[C060][C061][C023][C062][C063][C064]

[精简候选](D:/Codex/2026-10-23/task-5/cl1326_keyan10/dense/delta.diff)已加首组 18 段计时，含主算、额外对照、交叉评分、独算、联合及回执。各段相加为 G，部分段含检查和收尾。只在原预算决定落盘后写分段，不用非零档反调预算。已过差异静审，未运行。保留 N6、S、CV、H_cv、K1／K2／K7、W4／W2 四格、同抽同剂量打断、衰减、联合恢复和故障判据。19 个零档极差只筛查，未改成末七组。[C065][C066][C067][C068][C069][C070][C001]

若收到 stop 和一致退出，只计时，不认证。用实测 G 反算所需降幅，再合送精简首个完整零档、新号全扫、三颗私表各一次、费用及自动停续条件，避开 HP07。若 full107 则核原域完整预算、回执及判据。正控实测获验后再合送 T1 与对应私表用途，保留完整对照及原 12 GiB 检查。[C001][C022][C058][C071][C072][C012]

## 现在需要负责人决定的事项 [C001]

当前没有新增申请。Wayformer 收齐或 DenseTNT 有真实预算决定时，按先到顺序各合送一次。[C001]


```claims
C001 | sha | T5\cl_mainline_next_after1325_20261218\NEXT_KEYAN10_AFTER_CL1325.md | 04c3c07a98faf65ed54323183f77b3aeed9a528babd7ce99a7372b5d06c012f8
C002 | sha | T5\cl_mainline_next_after1325_20261218\CLAIMS_NEXT_KEYAN10_AFTER_CL1325.txt | 60ef3d8e97a1d93d95f6a097e6976714b288f17bb2dab1859654fa62fe239660
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C006 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C007 | sha | T5\cl1324_keyan10\AUTOBOT_MAIN.tsv | 748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090
C008 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9752_10.4.42.241\stdout.txt | 3008047d8b9e09d4f535655a8fc5e3fa48d8c80873129895b0d14d75ee1c7282
C009 | sha | T5\cl_mainline_review_1325_20261218\REVIEW_CL1325.md | 4a2ee3a7ef331b998cc1d3f604959b817083b0d48adadef233ddcf28ce7bca86
C010 | sha | T5\cl1326_keyan10\coordC\event26.json | 24b1c2cd41f3004003ef15553f788e7b6903a36a797cd0a3a94e80dd8096ff6c
C011 | sha | T5\cl1324_keyan10\AUTOBOT_SWINGS.tsv | 9731577c2ba3efc9c657434a9c701f193036e2a018501a8a8e9306a807cf968f
C012 | sha | T5\cl1325_keyan10\SUMMARY_CL1325_r2.md | ed1e61298246bdc94306199f1374512b0854eb46953977f614b584942579dcb2
C013 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9750_10.4.42.241\stdout.txt | 2c715eef5ce36ad0ca9bc3deb3819cacfa87a40721acfb3097eb0a11881a1898
C014 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9751_10.4.42.241\stdout.txt | d2d4ecb68f81a59637f48f9a80431de982cf6cc48fe65c8b54787cc83e891fc8
C015 | sha | T5\cl1326_keyan10\work\cpu_review26.txt | d56a6de5d42352820b507cffa25ff280f6fbda1bd087b47dad2f2de50cd9252a
C016 | sha | T5\cl1326_keyan10\firstC\MANIFEST.json | e8d43667a95d8e499791fed5c1c856e7c66bf5c760ff1e31c190e8b8b2ea8c88
C017 | sha | T5\cl1326_keyan10\work\cpuCpass.txt | 3ac51d2fc55859176a035f0d6708abeffcb3ce7c95cc68e39c22d74b79b5ffe5
C018 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9753_10.4.42.241\stdout.txt | ae0fa682e67de17e7ba66ca1ab3029d4880779fd6f4a5e605f8d15afc5ab36de
C019 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9753_10.4.42.241\meta.json | cb612e7d4b4e6b188221324e40f4fb14a350fa7b19a0fc438725833476395b72
C020 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9749_10.4.42.241\stdout.txt | cf8934968e502b02cc8f2cf116753529de25c95407d8f511863bb4a3fbadad04
C021 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9749_10.4.42.241\meta.json | 6772f6ce467447934c6b0303d53b6136d26ec62b1a55e511aa838ec1912e3cc9
C022 | sha | T5\cl1324_keyan10\OWNER_E9_A02.txt | d2a33da4605c3139f1130398c370cc40760c72404ddf1ce5fd49fc88d609f30d
C023 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\series19.py | 7d824dba106d9ded8785845cba078cad32a369b8037c70a18bf691e0f8eee231
C024 | sha | T5\cl1325_keyan10\work\holder25.txt | b3542f94a455004fa0a225fd10ea232049c05d0b7f2530d407fdf0d99ad99bc3
C025 | sha | T5\cl1326_keyan10\work\hostC.txt | 80df4a74ecbc77a2f85941af910ec9c6ae591e874b1488185b7b2c6fd354886f
C026 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9748_10.4.42.241\stdout.txt | 1efa6c1d93a943fa59690b3a6f92269fd35a41341ac8cdd53b7257456c0c60c7
C027 | sha | T5\cl1326_keyan10\work\mt26.txt | aa613a41345e354b8c2a50b0a3492f82a8dae0a34de0c98e6ad530134d574b74
C028 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9739_10.4.42.241\stdout.txt | 096585ef34266ec3d05e54f1cb1e5190db4dd55041877e3254b7c04dc5d6a7cf
C029 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1312_139\c1312016_139.out | 2f5562154570d0214e9d6891eb08700a69e2f12d3faaf6474ac98899cf8e2b4a
C030 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C031 | sha | T5\cl_mainline_next_after1324_20261218\NEXT_KEYAN10_AFTER_CL1324.md | 05110cfef21b5a98638f2a6f7024be246b48dfe20a5fcd709a8a4b1a878ad567
C032 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9741_10.4.42.241\stdout.txt | 87d1cf57546f3b128a523a16dd4e178023e077dcd4b3cc3663b0a1162ab00def
C033 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9742_10.4.42.241\stdout.txt | 2c94961f83c24f17007649497c4dd29f7562f8765671768dee8154548897659c
C034 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9743_10.4.42.241\stdout.txt | 4842da02cbed8d2e3698d4407a9081639bccccc2dcc86cb9ca5008e196c6da89
C035 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9744_10.4.42.241\stdout.txt | dcdfd56711e011d5024b5ba51066b530cb2583b94dbb6f81d887d451b3d32ba4
C036 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9745_10.4.42.241\stdout.txt | de32d4094039f604b85032c5cfa701997ee72492c44594d610e74e88647e5b8d
C037 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9746_10.4.42.241\stdout.txt | 6da5056cba8e09f1d17b3d5f9b87ada48a5a7c0d2c9ccb9e794b82513ca169c3
C038 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9747_10.4.42.241\stdout.txt | c49e21dfbf5b6a0859b9abd18911b75cd89e584eae7f922ffdddd59eab380f05
C039 | sha | T5\cl1326_keyan10\coordB2\registrar.py | 1375239251ad69f46c737d8c14913f51ba7986bea56dd7b7730f826132c3e613
C040 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9738_10.4.42.241\stdout.txt | fa8395fbf151d2e1f8ee57a240403efe36a1abab076980385212ece7cc8d4d89
C041 | sha | T5\cl1326_keyan10\coordC\registrarC2.py | caa46129adfcc132cafdc1d53f2afe8911bbdd04537f10bbecf50756e30552a1
C042 | sha | T5\cl1326_wf_origin\C2\bridge26.py | 9eacba36a373a953a9946667ae0246650797d9bc3c71e7e03bfc0c99364e9086
C043 | sha | T5\cl1326_keyan10\work\rvC.txt | cb4923ba49f5ae405e095922ae749d75af429b8421b9be512f73dfe356e07de1
C044 | sha | T5\cl1326_keyan10\work\mtC.txt | 592036f9de63c56f43709fd8fc6c9df834f4b6e4a249ca12e3acaeed5f765eae
C045 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C046 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C047 | sha | T5\cl1326_keyan10\first\first.diff | e8c05cddca472c8037a212753b3720aef50784b002f7e8b50a9ee93e5f90d789
C048 | sha | T5\cl1326_keyan10\firstC\wf24\control24.py | 6d6294b81a5aa06d657d8013bae098b4ecc268a349faba74586766333baf4ccb
C049 | sha | T5\cl1326_keyan10\work\host26.txt | 68748178c6fd234eadb5cb39e8e3b4e433fc593e4939bad611fad053f0522db6
C050 | sha | T5\cl1326_keyan10\work\cl253first.txt | 67779ed68ae958aa22d01a16040c9e31ce0abcc86c9c45d5e99a5d38953a2aab
C051 | sha | T5\cl1325_keyan10\coord_r2\hp25.py | c6d9608f2ce0522d409227636b0bcdc7f8af1411940af1650ec31005f7a15a69
C052 | sha | T5\cl1326_keyan10\work\quantC_01.txt | ab3439126f25500f990948ba6e9d2c30f4d45cb906a515a8d47009934586c93b
C053 | sha | T5\cl1326_hp_origin\quota26.py | b31bdf1973e80823a2cc77cb77af8670d1331b62db74461c2ae13fbf582a23db
C054 | sha | T5\cl1326_keyan10\work\quota_review26.txt | b88aa309f40fcfae2fd69e7e8ff518dcc15bdfc4736992a908b65b19861f244d
C055 | sha | T5\cl_mainline_review_1325_20261218\FS_241.txt | a4acc93ed2a7cf4b05a96043606149efa10029a120fea70f00f993c1988ff5c8
C056 | sha | T5\cl1326_keyan10\hp\disk26.py | 9713d3dd26d2b7c9a24e115d38045a7b78b2a9058f9fae1236108cc34955c01a
C057 | sha | T5\cl1326_keyan10\work\hpCpass.txt | dc4557f3fe90939ff08219bf3b43e9a285f29b4826160c6c33937fa4b7577137
C058 | sha | T5\cl1325_keyan10\dense\closed_k6_25.py | ea30db4d304d069a85987b824ede14b6f0f32c345317326839cf85fa65f2ae56
C059 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\budget21_r2.py | 454af4eb3849f0c97e69e46c05374e49416fccf9ce9989982b2a6c5ab2573873
C060 | sha | T5\cl1325_keyan10\dense\k6r3\capture19.py | 879f8eccb8482805b78c9deb735098480c6883a1c23a157dd09e56c946eecbfb
C061 | sha | T5\cl1325_keyan10\work\cross25_01.txt | 034a5cbe2a7dfa0856d7798b2b697659af413d68b4b141c1c14f419285a55fcd
C062 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\refit19.py | e24dafdb8d20774ec25ce4048a435971403dc2e5ee4b315f5bc3bc53243acd1e
C063 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\k6r3\bank19.py | 8c8aca011b5de95f48ab8ddf290e669f4180df668e71181c5a2eb6ee2fab84b1
C064 | sha | T5\cl1326_keyan10\work\quant26r2_01.txt | f9b90cb40c4e02182f5daab772997adf1aaa6f93cb5c1215a682038815d393c8
C065 | sha | T5\cl1326_keyan10\work\clock_review26.txt | 65b2c8e2b9385a39a99b8cd98c04e0765b0bb1c9a604845cdd586e3085e9612d
C066 | sha | T5\cl1326_keyan10\dense\k6r3\capture19.py | c78f5bc07dd2cfdc42d5ab45852a325f11525dfffb35f1451ca7bb53a32cc778
C067 | sha | T5\cl1326_keyan10\dense\k6r3\series19.py | e0439e4fe7200d34817843cfc2e3d305649284162f951f98ffa5070215e8e4b3
C068 | sha | T5\cl1326_keyan10\dense\authority24.py | 25b97f67398afe68f6cb50a22be5b936ded7f90c25c940515f8cd5f555fc8726
C069 | sha | T5\cl1326_keyan10\dense\OVERLAY.json | f1b1970025481d9f29e19f3166725cb87ab9db09550d6f69a429e4a47b2d2016
C070 | sha | T5\cl1326_keyan10\dense\delta.diff | 7c9754c6cee8414885d4a13a26552fe95e7a452ce60255630efb9644ce7070a2
C071 | sha | T5\cl1324_keyan10\dense\t1_prepared\entry24_isolated.py | 6be66bfe2fdbd26b15f8609f7f3602e0b474c08a1c55f92a419e2655d725c856
C072 | sha | T5\cl1324_keyan10\dense\t1_prepared\registrar24_isolated.py | 6a9cc0120a091e6f156fa3ef3212bb61864a2231a821f94812c2106a79b80ff1
```
