# 乙　随原域四种模拟的诊断登记 [C01][C572]

Tier 1 - 若复用错误示范或误套人工零底会扭曲恢复比。按原域准入和当次模拟来源分别交接，缺项留待原域 [C01][C187][C572]。
Action: none

## 0　登记状态 [C01][C02][C24][C25]

第零步已核两件派发字节、有效回执与两答，未见矛盾。仅将以下内容附入四格共用程序原域交接清单。AutoBot、Wayformer、DenseTNT、NDPNet 的 WOMD 各格各自待原域另有批准和执行手续。各自原岗负责本格支持与模拟输入身份，科研（11）负责共用口径，统筹衔接原批准单。MTR WOMD 另案。登记没有新增造样、训练、重抽、模拟、读取或外发 [C01][C02][C24][C25][C189][C272][C572]。

## 1　原域同次所需前件 [C01][C26][C185][C187]

- 每模型分开。原第五版第 90 行的空白、只有不换对象修正信号、只有位移信号、两者都有四种世界分开。每种沿正式先验结构和原有序支持、原排折，先验、示范、学生拟合和评分只认当次模拟。排除任何跨世界或携真标签的示范。按颗、外折 a、训练行 f 区分。外折预测始终排除 a，内行另排除 f，标准化、距离与选参沿已签规则。原训练内选择不扩称逐层独立 [C185][C187][C272][C506][C572]。
- 每模型每世界按原外折切点分最低三层、其余七层。每一组取本模型实际可换窗，关窗照入，无供窗照入。确认三颗完整的同景支持和组归属，先在景内等权，再按景归约。空组无定义。三颗掩码或组归属不能对齐则列差异，不擅自取交集、不让少颗景改权。不可使用甲的速度三档或近静止阈值替代 [C01][C187][C572]。
- 底为带门整段修正两轴和 N6 的实际执行量。每一路沿原两组非负权重，另四折可换窗训练，按窗合并误差与原继承、并列规则。底加本窗、底加学生均从底的起点分别学习，不能把新臂直接加到固定的底预测上。B、V、J 分别取底、底加本窗、底加学生的折外前三十帧平均平面误差，单位毫米。F 逐项保留 V 配方，只在 S 的位置放同一份学生位移，乘 V 的 S 路权重，不再过门。F 不取 J 的权重 [C181][C183][C187][C572]。

## 2　同次交接的四个描述项 [C01][C572]

同次若已有 S 执行位移 s、该折外学生位移 p、原 B/V/J/F 误差，就在原域内接这六项。方括号 E 表示上述景内三颗再按景平均。先逐窗取坐标均方，M0=E[mean(s²)]，Mp=E[mean((s−p)²)]。甲=E[B−V]，戊=E[B−J]。四个数的缺定义分开记，使用未舍入量 [C01][C81][C187][C572]。

|诊断 [C01][C572]|同次取法与边界 [C81][C187]|
|---|---|
|模仿降幅 [C272][C572]|1−Mp/M0，M0 为 0 时本项无定义，不填 0 [C01]|
|恢复比 [C272][C572]|先分别汇总戊和甲再相除。甲不正只让本项无定义，不从逐窗比取均值 [C01]|
|丁 [C187][C572]|E[J−V]，按相同支持核甲−戊，毫米 [C01]|
|同权重放回 [C181][C572]|E[F−V]，按同批可换窗，核丁=E[J−F]+E[F−V]，毫米 [C01]|

不得用模拟代价扣减真实偏差，不增验收门，不改原正控或论文判读。不另开任务取得缺失的任何一项 [C01][C272][C572]。

## 3　可复用接点及真缺口 [C80][C81][C506][C520]

- 28C 的 student28c.py 第 12–69 行可作随机特征、选参、重拟与排折的设置和实现依据。第 70 行起有人工例缓存接口，原域禁用缓存，必须从本模型、本世界、本颗、本外折的当次先验和示范重建并保持排折。run28c.py 第 28、36、55 行的合成对称复用和固定拟合数均不沿用 [C80][C81][C506]。
- run28c.py 第 44–46、60–63、81–83 行提供替位、误差列与两种模仿平方量的接口参考，未证明各模型原域有独立可用文件。原域只在同次已有量上归约。人工例的静止底与单活动臂求解器不能承担原设计多臂联合配权。不得沿用固定窗数、全窗即全可换、固定分母或正控构造断言，第 81、87–89、100–105 行的形状、正值断言及重抽路径均不照搬 [C80][C81][C187][C520]。
- 各格实际批准号与该次运行入口、同域先验及示范身份、原序原折和层切点、三颗支持、完整底及两套权重、未过门学生预测、同次六项可用性和出域手续在本单均未核实。若当次已有学生可按 V 重组 F，只在获准的原演练内计算。缺来源或缺手续就列缺。28C 专项及 28B 回读均不能替代 [C01][C181][C183][C187][C272][C520][C572]。

## 证据边界 [C24][C25][C26][C1800]

本清单为条件登记。无乙的新增试验计划或运行结果。本轮前提和命令扫描随 28D 主交接，原程序只静核定义和普通接口，不读取其试验存档 [C01][C24][C25][C26][C80][C81][C1800]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 原第五版和本单指定补充并用 [C185][C187]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 本单指定第九版 [C187]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 与指定签字附页合用，冲突以附页为准 [C181][C183]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt | 5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3
C24 | sha | T5\cl1329_keyan11\range_a04_28d\records\start28d.txt | 972fd621719b459c45970aca6775fa9a21b5ae9b1cec587e5956ea928c5ff028
C25 | sha | T5\cl1329_keyan11\range_a04_28d\records\scope28d.txt | d72950ed3cb02aefdf9fa1dd41ecb71327387b5ae54561ec254b1489629f4c00
C26 | sha | T5\cl1329_keyan11\range_a04_28d\records\sources28d.txt | 0ade2de07f75ad0b44abecb40e44f2cfda689a52a2873b719419d501638f17a7
C572 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/owner_A04_diagnostic_28d.json | d97dc02f01f1483523ef3f017c8268e33d032e14e1ae60f9409692219587045d
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C181 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C183 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C185 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C187 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C189 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md | a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b
C272 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.md | 12fcd8130428de0227e75764ced5c0f2fe7cc0698815d3644dad10407ea7174d
C506 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\PLAN_STUDENT_28C.md | 7f532855ce892393ea33690bf8573b48138a4d97a5a01950d92eb56096d7935f
C520 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\HANDOFF_STUDENT_28C.md | f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975
C80 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\student28c.py | e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca
C81 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\run28c.py | 3f9317482255ece0fb6b71f9e0860e4c5c5b529425bede9ceed924e30c28f7df
```
