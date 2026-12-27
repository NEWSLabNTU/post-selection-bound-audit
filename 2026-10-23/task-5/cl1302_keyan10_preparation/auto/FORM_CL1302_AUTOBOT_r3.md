# CL1302 · AutoBot 无标签配对 · 一次性操作申请（供审阅，未生效） [C01]
Tier 3 - An incorrect decision could compromise the one permitted read. Hold execution and retain evidence.
Action: none
Kind: ruling

科研（10） · 2026-12-15 22:12 台北 · T5 / cl635_skills_release_active · v6 · research-core、research-analysis · 仅供审阅 [C02][C03]

## 审阅结论

科学范围、双带、小格及扩展触发已经裁定，不再送签。只申请将来按确切绑定完成同一项全菜单配对的必要操作。现阶段可以审范围和资源，暂缺旧锚合法通道、实际输入白名单、执行器和受限写端的最终摘要。空格未填或条件有缺不签启动。执行方保持原分工。[C01][C04][C05][C06]

## 申请范围

1. 仅限 241，MTR WOMD 06 的执行与核验占用实际结束、原看守明确释放并由协调方确认后，GPU0 第一顺位，单卡按 06、07、08 串行。一个外层作业、各颗一个受控进程、每个旧批一次 O、每行一次 U。保留相同批长一的自然对照。最多另补 36,729 个仅 U 新组合行。无额外测速、对照实验或自动补跑。[C01][C07][C08][C09][C10]
2. 申请 INPUTS 第 2–6 行列明的无标签输入按白名单一次使用。第 7–8 行的原单换和组合锚单独确认合法来源和获准方式。优先由已获许可保管端作域内核对，只传最小投影进入受控比较，同一读取周期内完成独立复核。不得把曾经读过当作再开许可，不开放永久禁用区域，任何必要旧件无合法通路均在占卡前停。没有原锚不能把 O→U 冒充原判读敏感性。[C11][C12][C13][C14][C15]
3. 申请一个独立受限输出根，原件只读。逐行输入摘要和批次索引、逐窗决策变化的受限汇总及必要环境、完整退出和签收凭据分区存放。两条路径的预测、F0、拟合字段、逐窗轨迹和界验证中间量留内存。外发只限另经复核的合法汇总，不发键、单窗、真实时序或隐私内容。不得打开真值、旧评分表、Q6 误差文件，不读 H5，不评分。不含正式服务、部署、删除、再开等权限。[C11][C16][C17][C01]

## 数量、卡时和时间窗

三颗共 14,451 系统窗、9,419,724 单动作。原组合 27,459 次使用，26,709 个不同键、9,439 批。O 及 U 各 9,446,433 行起，含新增 U 总数最多 18,929,595。O 单动作批数只能由总数界为 73,592 至 87,929，执行时须照真实逐窗分拆，不能用下界代替。[C07][C18][C10][C19][C20]

旧单动作账 69,445,445,520 字节，缓存 3,985,589,386 字节，旧决策三包和原多换三包约 118 和 106 MB，未含模型和其余元数据。O、U 输出仅按六路 60×5 加六分 float32 算，共最多约 136.75[C802] GB 的内存流量，非落盘需求。逐颗若全留 H 与缓存，原资料约 27.1[C803] GB，三版首选菜单约 4.52[C804] GB，另有模型、临时量、索引和容器开销。建议受控端按至少 48 GiB 可用主存先核实际峰值，显存待核。每对摘要位预留 96 字节、每系统窗 8 KiB、日志 128 MiB，合约 1.16[C805] GB，建议新根预留 2 GiB，定长模式和实际余量须在定版时核明。无旧账复制。[C12][C21][C13][C10][C19][C22]

卡时推算＝旧单动作 14,721 秒除以 3,600，加上〔9,439 × 原组合每批毫秒 ＋（9,446,433 ＋ 新键数）× 单行毫秒〕除以 3,600,000。假设原组合 20 ms、单行 10 ms，约 30.38[C806]–30.48[C807] 卡时。改取 10 和 5 时约 17.24[C808]–17.29[C809]，取 40 和 20 时约 56.67[C8010]–56.88[C8011]。每行 U 多 1 ms 增约 2.62[C8012] 卡时，两版逐行核验若均额外 1 ms 增约 5.25[C8013] 卡时。当前逐行设备回传和摘要、CPU 决策、加载、存储及签收均未实测。旧 5.05[C8014] 只留历史。[C10][C19][C07][C23]

排期从确切启动 T 起算。中情景为 T 加约 30 小时 29 分再加未知开销，慢情景为 T 加约 56 小时 53 分再加开销。建议以一份全菜单工作量限定次数，申请资源规划 64 卡时，取慢情景加约 7 小时余量，非实测上界。若另定硬限须写清停线方式，不按均速自动重启。首段随正作业记实测，不另排测速。准备工时估计为源端与摘要接入 1–2 人日、旧锚合法通道落实后独审及差异验收 0.5[C8015]–1 人日，审批、排队和整机约束另计。[C16][C10][C01][C02]

## 最终签署时填写

| 分开核准的操作 | 必填身份与范围 | 负责人签署 |
|---|---|---|
| 无标签输入 | 执行方、限定白名单及摘要、拟合投影、三颗权重、一次生命周期 | ______ [C01][C11] |
| 原单换锚 | 已有合法依据、保管端、确切对象及次数、字段、同次核验 | ______ [C01][C11] |
| 原组合锚 | 原清单到三份文件的核签链、范围及次数，限原有字段 | ______ [C01][C11] |
| 受限输出 | 唯一路径、创建、上限、持有人、留期、披露、停线保全 | ______ [C01][C11] |
| GPU 与前向 | 实际 UUID、作业号、资源条款、执行入口及配置摘要、独审与验收摘要、互斥释放证据、时间 | ______ [C01][C11] |

独立草稿的 run_in_memory 接口见 X09，只调用内存算法。调用者仍须实现 three、受限历史字段解码、逐批环境与分母采集、reducer 和原始退出。ACCEPT 为逐项验收设计，执行方将脚本、应得值来源、应过例及单字段反例在首次运行前绑定。身份、授权、完整性、对账或独立复算失败即保留原号并停报，不追加、不降格。现有资料不能确认真实输出权限或正式可用性。[C22][C08][C09][C24][C25][C11][C16][C01]

首稿预算未逐句挂接小数，退件留档。显示值由 X13 据 X07 计算，详见 X12。[C26][C27][C28]

第二稿受限输出签署行缺少逐行出处，现逐栏补明同一份申请范围。[C29][C11]

## 来源与摘要

行号从 1 起，T5 是本机项目根。

G00 [C01] · H91 [C02] · H92 [C03] · G24 [C04] · X11 [C05] · V77 [C06] · G04 [C07] · X01 [C08] · X02 [C09] · X07 [C10] · X05 [C11] · A21 [C12] · A27 [C13] · A42 [C14] · A52 [C15] · X06 [C16] · H16 [C17] · G05 [C18] · X08 [C19] · A23 [C20] · A25 [C21] · X09 [C22] · L01 [C23] · X03 [C24] · X04 [C25] · X12 [C26] · X13 [C27] · X14 [C28] · X15 [C29]

```claims
C01 | sha | T5\cl1302_keyan10_preparation\OWNER_CL1302.txt | cfeb307b6447c2a39d04cbacc21898a1f5f1bac69bf9de6510eba3c14348153e
C02 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C03 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C04 | sha | T5\cl1302_keyan10_preparation\RULINGS_CL1302.tsv | a4a0b614fdec890c7923e02d1279f2d9b2412a438bd95c07a3453ed83a2c188e
C05 | sha | T5\cl1302_keyan10_preparation\auto\DESIGN_MENU_20261215.md | 852ef12bf08a230d47fa78475145f5cdefe1f5f625a970074cd0099bb85e7288
C06 | sha | T5\cl1302_keyan10_preparation\auto\CLAIMS_DESIGN_MENU_20261215.txt | 94c0d36f781761298df646d85da7c04fdafa4d8d0d7bca5bcb0450d87ac411b9
C07 | sha | T5\cl1301_keyan10_mainlines\autobot\SCALE.tsv | 1725728c4b22e67ebc166283ae0563331ae1e3567bf2e485aafdad57cc68b6d0
C08 | sha | T5\cl1302_keyan10_preparation\auto\pair.py | 8394bf2be397501152105554867340db5e8f98de4e748a52b051de8a7de023c5
C09 | sha | T5\cl1302_keyan10_preparation\auto\policy.py | e4bd6603fd75806b7d8eb921569522bd844d70c3f05971f5f27556522190c006
C10 | sha | T5\cl1302_keyan10_preparation\auto\BUDGET.tsv | cb0b90206310ddbeb940d108ecc04fdab4effa912faef96b73eefbd5bdc4e001
C11 | sha | T5\cl1302_keyan10_preparation\auto\INPUTS.tsv | bf71f7493d70b0200f2104a4847bf3ff496608b89bd7aefebc0ff760d923e6ef
C12 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\H1_READONLY.txt | 461ab5454ae5dce97a88108256c3767b4a50a973ac4f43c85def8d4a4f89a336
C13 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\records\P1_END.txt | 3cd607aed54cff24a7f858f5026a9aba8f0aa0d7c67d638ab9870ed400f3da36
C14 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C15 | sha | T5\cl1225_owner_q6_and_boundary\DRAFT_CL1225_CL1208_Q6_AND_SCOPE.md | 9e342039cd208910345f6b08f4a67541b65c30adc82da0bace5ef6dab89c12c5
C16 | sha | T5\cl1302_keyan10_preparation\auto\ACCEPT.tsv | c68e9c5daf6e59761f3abcb89c97b9dfabb8b2dbaef26508b4238b685dcfb003
C17 | sha | T5\cl1235_q6_owner_record\OWNER_CL1235.txt | e54b331e8bd5579c1d7c632c65e3ea0a4a926deb00aa54cda355d00fb0d2cc98
C18 | sha | T5\cl1301_keyan10_mainlines\autobot\ARMS.tsv | 7ce236bf9516d69210a469ee615824cfce9139d6cdb188543d93689d8df81d93
C19 | sha | T5\cl1302_keyan10_preparation\auto\sizes.py | de81411cdc67c5d15f2f507e17e251f70f5152780be4a17f22733793927c24da
C20 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\st_main_11.txt | dd38b1bee51b4434b103090d92172777ee42893a408f4ce1cf33ae4c3f01a074
C21 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\ref\server\cl999_ho7b_decision\code_r3\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C22 | sha | T5\cl1302_keyan10_preparation\auto\observe.py | 40501ad0559324df3a4b06dbffc49338ac490410695a301615d9688716d27148
C23 | sha | T5\cl1301_keyan10_mainlines\autobot\REVIEW_CL1301_AUTOBOT_r2.md | 207b4017c75934954bfba5d3b1ae229144a69cdf778dacb2efb5e934e670498d
C24 | sha | T5\cl1302_keyan10_preparation\auto\bounds.py | a35e8f4040eea376da33bd30395ca3ca4bbd523c546e5feea96b49ce9103b9d6
C25 | sha | T5\cl1302_keyan10_preparation\auto\independent.py | 458e1f1f09fd874615bdcde2962932e0b80538e67f71158e1225f5a579ba51f6
C26 | sha | T5\cl1302_keyan10_preparation\auto\QUOTED.tsv | bee6e1edf740c61b0aab355ed3013d9b096717ddce6031aef8764dae07c03cf1
C27 | sha | T5\cl1302_keyan10_preparation\auto\display.py | 9f7cf3ad25ecdc8ff7261e39ef3bbd461f6d1d381bc4d5a8fa7163f8839c714c
C28 | sha | T5\cl1302_keyan10_preparation\auto\CLAIMS_FORM_CL1302_AUTOBOT.txt | 918a987842fb206ab180855e7f5a72995d1a1f558a0798c4871a5b2168565262
C29 | sha | T5\cl1302_keyan10_preparation\auto\CLAIMS_FORM_CL1302_AUTOBOT_r2.txt | 8741f8f0e67f563204cb963b929d9ef3a907f6a7962adbcf1e1277a04f8298b5
C802 | value | T5\cl1302_keyan10_preparation\auto\QUOTED.tsv | 2 | ^[^\t]+\t([0-9.]+)\t | 136.75 | exact | single
C803 | value | T5\cl1302_keyan10_preparation\auto\QUOTED.tsv | 3 | ^[^\t]+\t([0-9.]+)\t | 27.1 | exact | single
C804 | value | T5\cl1302_keyan10_preparation\auto\QUOTED.tsv | 4 | ^[^\t]+\t([0-9.]+)\t | 4.52 | exact | single
C805 | value | T5\cl1302_keyan10_preparation\auto\QUOTED.tsv | 5 | ^[^\t]+\t([0-9.]+)\t | 1.16 | exact | single
C806 | value | T5\cl1302_keyan10_preparation\auto\QUOTED.tsv | 6 | ^[^\t]+\t([0-9.]+)\t | 30.38 | exact | single
C807 | value | T5\cl1302_keyan10_preparation\auto\QUOTED.tsv | 7 | ^[^\t]+\t([0-9.]+)\t | 30.48 | exact | single
C808 | value | T5\cl1302_keyan10_preparation\auto\QUOTED.tsv | 8 | ^[^\t]+\t([0-9.]+)\t | 17.24 | exact | single
C809 | value | T5\cl1302_keyan10_preparation\auto\QUOTED.tsv | 9 | ^[^\t]+\t([0-9.]+)\t | 17.29 | exact | single
C8010 | value | T5\cl1302_keyan10_preparation\auto\QUOTED.tsv | 10 | ^[^\t]+\t([0-9.]+)\t | 56.67 | exact | single
C8011 | value | T5\cl1302_keyan10_preparation\auto\QUOTED.tsv | 11 | ^[^\t]+\t([0-9.]+)\t | 56.88 | exact | single
C8012 | value | T5\cl1302_keyan10_preparation\auto\QUOTED.tsv | 12 | ^[^\t]+\t([0-9.]+)\t | 2.62 | exact | single
C8013 | value | T5\cl1302_keyan10_preparation\auto\QUOTED.tsv | 13 | ^[^\t]+\t([0-9.]+)\t | 5.25 | exact | single
C8014 | value | T5\cl1302_keyan10_preparation\auto\QUOTED.tsv | 14 | ^[^\t]+\t([0-9.]+)\t | 5.05 | exact | single
C8015 | value | T5\cl1302_keyan10_preparation\auto\QUOTED.tsv | 15 | ^[^\t]+\t([0-9.]+)\t | 0.5 | exact | single
```
