# CL1301 · MTR WOMD 06 · 正式批与单行证书进度，待全窗验收 [C300]
Tier 3 - A mistaken interpretation could affect an irreversible read. Hold execution and preserve the evidence.
Action: none

科研（10） · 2026-12-15 21:41 台北 · 研究协调审查稿 · T5 / cl635_skills_release_active · v6 · research-core、research-analysis [C491][C492]

## 进度凭据

本次只沿用 CL1286 的状态脚本。T06 第 1、5–17、29 行是 12 月 15 日台北 21:38:54 已获回执。F 于 19:44:16 原回读通过，5,858 窗、3,150,786 动作，F_VERIFIED 和 EXIT 0 齐，T09 逐件对照四摘要与 C 引用的 F_READBACK_BOUND。C 于 20:12:14 接续，首片 931 动作已过实际下游试读。原 241 GPU0 进程仍在，C 最后记录 21:38:36，215 窗、140,635 动作。未见 C 原回读、C_VERIFIED 或 C 自身终态。F 与 SSH 返回不计作 C 完工。[C417][C418][C420][C421][C422][C409][C1706][C1709][C1701]

从进入 C 至该计数的时间除以动作数约 36.85 ms，乘目标动作总数，从起点外推到 12 月 17 日 04:28 左右。STATUS.tsv 列各前缀。此为计算速度情景，未计后续中断、工作量构成与末次原回读，不能据此放卡。[C1701][C1703][C1704][C1706]

## 已有与待核

同一模型、输入、同精度下，正式 F 的窗内连续 128 和实际尾批与 C 每批一行动作配对。highest 关闭两项 TF32。T10 保留旧实测，三个超线栏按首选、实际保留六路按位、全部 64 路同编号计，严格大于 1 mm 的单坐标绝对差按动作去重。A 为首选帧均欧距的动作均值，W 为该帧均量的窗内动作最大再按窗平均，单位 mm。[C409][C422][C1007][C1208][C1710]

| 来源 | 三类超线 | 首选／次序／集合变化 | A／W |
|---|---|---|---|
| 241 同机旧 32 窗，medium | 1,244／7,352／21,357 | 6／88／31 | 0.250626／16.772206 [C1208][C1038] |
| 同一批旧 32 窗，highest | 0／0／4 | 0／0／0 | 0.001012／0.002434 [C1208][C1031][C1703] |
| 历史 medium，241 同机 718 窗 | 未算 | 162／1,927／581 | 0.361924／21.587158 [C1210][C1212][C1710] |
| 历史 medium，F 241、C 133 混机 5,140 窗 | 未算 | 1,367／12,096／3,864 | 0.402653／23.686291 [C1210][C1212][C1710] |
| 本次 241 同机 highest 全窗及相同 32 窗 | 待收 | 待收 | 待收 [C1706][C1711] |

原抽样框仅为前 718 个同机窗。M31 原逐窗计数的四类摘要、A、W 已与 U08 回算相符。当前 T06 第 19、28 行为同一窗 214 的重复输出，仅计一次。该窗十个字段与原样本一致。动作 170，三元组 (2,28,3)，查询 40，零基帧 29，x，绝对峰值约 1.654 mm，未触及两侧首选和保留六路。不能推断其他窗一致，不能据进度日志没有打印就填零。[C1031][C1038][C1703][C1704][C1706][C1707][C1711][C1208]

## 全窗到件后的验收

REVIEW_PLAN.tsv 给证据顺序。H21 第 9、72–76 行与 H22 第 180–188 行须同时满足，含证书四件摘要、comparison、formal_pins、同模型、逐窗同序、无标签、每动作一批和真实退出。原先 H20 第 8–10 行仅给筛选行及尾部，不能凭它替代完整诊断，需原执行线在原许可内交行政结果。[C1702][C420][C421][C422]

**明细覆盖边界。** H22 第 122–136、138–153、286–295 行三类计数独立，但 above1 只收同编号 64 路超线的动作。若各侧首选不同或六路重排，按位超线可落在该集合之外。按窗以首选和六路各自总数减去已列动作中 winner_mm 或 six_mm 超线的个数。差额正即列未覆盖窗，不将两类缺数直接相加。另按是否触及任一首选、仅保留路、其他路分类，保留全部受影响查询和首个绝对峰位。原件没有逐坐标有符号全表。只有确有短缺才报最低补证范围，不自行复读。[C422][C1702][C1712]

AFTER_COMPLETION.py 是无文件、无网络的内存对账草稿，只作静态检查。输入须为原执行线已获准交付且来源已验的完整逐窗诊断、原样本与汇总。核逐窗分母、明细覆盖、原样本逐字段和变化清单。它不能代验签发、退出、原回读或原始坐标，当前未用全量结果运行。[C1712][C1702][C1031][C1706]

## 对论文的影响与下一步

原样本说明提高精度在这些同机窗减少了离散差异，同时仍有未进入保留输出的查询超线。若全窗差异局限在未保留路，可把异常限于这些原始输出，仍须保留登记调查，不能说逐位一致。若触及首选、保留路或原选择相关动作，则影响实际执行的可比性。M19 第 78–139 行要求支持与键相同、按 F 已选动作比较，C 有自己的 S0，不由 C 重新挑赢家。未经授权评分，不能推断论文收益、显著性或现有方向句发生改变。[C1019][C417][C422][C1208][C1706]

历史 medium 暂不补算。它只可补旧分布尾部，不能为混机部分分离卡、构建和摆放，不能决定新同机最高精度主读的收益。除非论文要定量声称旧三类超线率相对新精度在同机全覆盖下降，否则无必要。即便补做也只有同机匹配的 718 窗能支持该限定比较。CL1296 第 31–33 行历史 CPU 方案约 20–40 分钟是代理量，未执行。[C409][C1212][C300]

07 历史同机已有首选切换，08 还含跨机段。若全窗支持精度改变能消除实质性的保留路不稳定且论文需要三颗统一的执行条件，倾向另审 07、08 同构建 F/C。若仍有会触及执行的异常，先解释 06，避免直接复制问题。若只需报告局限且不影响拟写主句，不据单颗自动重算。原计划 139 GPU0，按各自 34 窗动作耗时外推，07 约 3.91 加 26.92，08 约 2.52 加 26.90，合计约 60.25 卡时，另计回读、存储与等待。下一步只收 06 完整回执并按上述顺序验收，原许可不重签。两颗均待验收及负责人另裁。[C1212][C1213][C1708][C1713][C1704][C1706][C300]

## 原件定位

行号从 1 起。短码与文末 SHA-256 声明的对应关系如下，T5 为本机项目根。

Q00 [C300] · H91 [C491] · H92 [C492] · H17 [C417] · H18 [C418] · H20 [C420] · H21 [C421] · H22 [C422] · H09 [C409] · T06 [C1706] · T09 [C1709] · T01 [C1701] · T03 [C1703] · T04 [C1704] · M07 [C1007] · U08 [C1208] · T10 [C1710] · M38 [C1038] · M31 [C1031] · U10 [C1210] · U12 [C1212] · T11 [C1711] · T07 [C1707] · T02 [C1702] · T12 [C1712] · M19 [C1019] · U13 [C1213] · T08 [C1708] · T13 [C1713]

```claims
C300 | sha | T5\cl1301_keyan10_mainlines\REQUEST_CL1301.txt | ddcee5e6fa31ce272cf1f11dbf7e664cf734bdef491db4987d5f93eaf6b1b840
C491 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C492 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C417 | sha | T5\cl1286_mtr06_highest_certificate\OWNER_CL1286.txt | 86f400b2000381f4942bba0cc64ca802dd9f9292e7b84448a3ebac15391e1998
C418 | sha | T5\cl1286_mtr06_highest_certificate\RELEASE_CL1286_C06.md | adb2bcabe01be703c3097a8ff81fe337471e8380c6716865c27965bb87e015fa
C420 | sha | T5\cl1286_mtr06_highest_certificate\status86.sh | 04328fa72cfb9f262239f7e6748558ff9adf7efa6afc9234b822af9888365974
C421 | sha | T5\cl1286_mtr06_highest_certificate\run86.sh | 7222e794e5d9ea642ddaea356ed2df43dd2346417b84bc4677748310f338ae24
C422 | sha | T5\cl1286_mtr06_highest_certificate\produce86.py | 7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1
C409 | sha | T5\cl1296_mtr06_transition\STAGE1_CL1296_MTR06.md | f6cdd0d41f68b9572333feb9a16fb243d6fa8d17d0ee8119798b843cef317827
C1706 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9469_10.4.42.241\stdout.txt | 06fd4e067c300d2e6d3fdc9f1911008774ea8655137246db5bcd7438debcb568
C1709 | sha | T5\cl1301_keyan10_mainlines\mtr\F_BOUND.tsv | 4bd00db35f56791d3dd6c93092a96ce4640c2a728e28f66edc9e787520505364
C1701 | sha | T5\cl1301_keyan10_mainlines\mtr\STATUS.tsv | c8abdcf5e4e3646f0ab9915fa917879b3d4208ed861157a569049f39ed4af79b
C1703 | sha | T5\cl1301_keyan10_mainlines\mtr\status.py | 804485f9c2dcbb5da106ee5d9aa58a6c4ae4d5000184ef64d22199ee3a47b578
C1704 | sha | T5\cl1301_keyan10_mainlines\records\mtr.txt | a420cf0bb8e80022516f8b84b39251b91fc79bc9298d4e897dd46bd26da538ce
C1007 | sha | T5\cl1282_mtr06_same_device\high82.py | eb5dc08dcd9ee92739d2535d0d4cff33a75982327390295afbf342bd6fd4b311
C1208 | sha | T5\cl1282_mtr06_same_device\SUMMARY_CL1282.tsv | c09b978ef8580599cb3d7752071abceca6f53010e2a915407912070ef6481944
C1710 | sha | T5\cl1301_keyan10_mainlines\mtr\PAIRS.tsv | c33ca074252f54bb8c4b70bb7575bdbe0a9e5f43a26947aa1cc5f6524eadb7f6
C1038 | sha | T5\cl1282_mtr06_same_device\PLAN_CL1282_MTR06_DECISION_r2.md | 06bf7e5d5002c327b9d724ca5ad72d91cbbb5d9b25de7442a3f61a7872e57c97
C1031 | sha | T5\cl1286_mtr06_highest_certificate\sample_HC.json | 8d1e1cd4706993d714fc060d63523bda67e132f7503251e680d7057545713ff9
C1210 | sha | T5\cl1280_environment_evidence\FLOORS_CL1280.tsv | 946fbb7bbfb7f82f17be12875e34ff48ba0dbce3560c88cd4600bf262de15d52
C1212 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_SOURCES.tsv | 552120e70d9629c131827bb1e42f990168e50ab96273df9e0ff7c2e5717df5f4
C1711 | sha | T5\cl1301_keyan10_mainlines\mtr\SAMPLE_REVIEW.tsv | 4767a5c20c6a8083cac1512366f4f61ce4bf5b1076aa1ac7c44f9cd107fc84c1
C1707 | sha | T5\cl1282_mtr06_same_device\sample82.json | c00ca27faca5b4fa18b989736a1bb7a3ba56a56fcc98894123c83be26fa2fd02
C1702 | sha | T5\cl1301_keyan10_mainlines\mtr\REVIEW_PLAN.tsv | cacad41ebf270a3390073fb7f630329b9431449dc538b51f1836a73e58861b9d
C1712 | sha | T5\cl1301_keyan10_mainlines\mtr\AFTER_COMPLETION.py | eddb0cc5da4e885672cd865defb2e3c775d400f639a4146112ff572f884b18bb
C1019 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\mtr\paired_mtr.py | 89a0ae8501b96d78528e67f6e83860e109e06faf9e2a7574dea748c186cd2f6b
C1213 | sha | T5\cl1284_mtr06_highest_full\REPORT_CL1284_F_AND_C06.md | 207eb330e34a2fb17f557a2ea3a337d1e058f31b1cfb251e7be58f976ca18c33
C1708 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\times.tsv | 00747f0259ac9e955142ac114e59b2aef7ecca61f53047745bc41022c0080e85
C1713 | sha | T5\cl1301_keyan10_mainlines\mtr\COST.tsv | b318857391a5561c02e960b0617a8cbf0085617a347e4086b74e686969813bea
```
