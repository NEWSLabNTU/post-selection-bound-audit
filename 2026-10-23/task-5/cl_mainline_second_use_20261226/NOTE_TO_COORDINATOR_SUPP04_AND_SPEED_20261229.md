# 给统筹：补充 04 已签，另开一岗实现；P06 的磁盘线可以按写入量改；机制读取可逐格放行

Tier 1 - 若这里有错，丢的是一次排期与准入判断；原件都在，可重核 [N01]。
Action: none
写于 2026-12-29 10:36，主线总表（二）（Claude 对话）。收件：负责人；由他决定转不转统筹 [N01]。这是意见，不是派单，也不是任何读取的许可 [N01]。不含研究数值 [N01]。

## 一　P06：挡路的 200 GB，来处是走查里的一句安排

- 台北 10:26 核收的实测里，241 的 home 卷比 200 GB 少 5.94 GB，被记为停 [C01]。最新派单写着“禁改地板” [C02]。
- 这条线最早写在 12 月 26 日的走查里：“真读之前再看一次空间，不到 200 GB 就先停” [C03]。它挂的标签是“我的安排或承诺” [C04]，不是负责人的裁定，也没有给推导 [N02]。后来的件把它转写成“原底线” [C05]。
- 118 原岗自己的估算：一次判定每卷约 0.27 GB，控制项另加 0.07 GB；一次打分主卷 31.8 GB，备卷 21.3 GB [C06]。同一次实测，home 剩 194.06 GB，evo 剩 166.96 GB [C07][C08]。
- 它护的东西是真的：开标签以后若两卷都写不下，这次就花掉了 [C09]。所以该改成有推导的线，不是取消 [N02]。

**建议的线** [N02]：每卷扣掉已承诺写量后，净余不少于 100 GB。来由：最大的一步写 31.8 GB，取三倍再进位；写完自己的以后还剩约 68 GB，给别人的写入。两次全量演练里，整程最长 6.6 小时 [C10]，约合别人每小时写 10 GB 也撑得住。临启前照旧现量，双卷、写速、设备核对都不变 [N02]。别人写得比这快，就先停 [N02]。

- **作用：** 去掉 home 卷不足这个停点 [N02]。
- **会改什么：** 不改分数、名单、判据；只改能不能起跑 [N02]。
- **花费：** 改一个常数，补一正一反两例 [N02]。
- **不做会丢什么：** home 是共用盘，等它自己涨回去没有期限；或者要动永久删除，那得负责人批 [N02]。

磁盘属工程与资源，在统筹的代批范围内 [C23]。改了以后，把新线和当时实测写进 06 判定的请批件，让负责人看得见 [N02]。

## 二　补充 04：负责人 10:27 的签字条件已满足

- 签的是第五版 [C11]，原话另存 [C12]。补充 04 自己写明：单独模块、单独验收，不耽误补充 02、03 [C13]。
- **请另开一岗**，不占科研（11）、两个 P12 原岗、118、142 与 CL812 [N02]。只在本机用造的数做，不接站，不碰真实账本与标签 [N02]。
- 先交两样，再写其余 [N02]：
  1. 性质 38：只准 κ = 0 时，三条臂与 S、CG(F0)、S_donor 逐窗逐位相同 [C14]。这一条过了，新旧臂才只差“看几份未来”。
  2. 全尺寸、无真值替身，量一格的用时和内存 [C15]。超过一天，先报瓶颈，不自行减份数 [N02]。
- 然后是性质 39 到 50 [N02]。旧函数从这份冻结代码里取，不重写 [C16]。
- 已知要补的一处：折外排除只建到三折的键，调参最深处要四折 [C17]。

## 三　机制读取可以逐格请批，不必等四格

- 设计第五版写的是“逐格读取由负责人批” [C18]。所以哪一格先齐，就先请哪一格 [N02]。
- 一格要齐的 [N02]：P12 演练过了；补充 02、03 的程序验收过了；走查与易逝证据清单两件交了。补充 04 若还没验收完，等不等由负责人定 [C19]。
- **四格的规矩必须是同一版，第一格读之前全部冻结** [N02]。读过一格以后不改任何一条 [N02]。
- 走查、证据清单和放行那句话由我写 [C18]。请在 P12 第一格的监督端定稿时，把入口、写出清单和起跑命令一起交出来，我好同时开工 [N02]。

## 四　接下来的次序

| 线 | 眼下缺的 | 谁 | 到正式数还要负责人批的 |
|---|---|---|---|
| P12 → 四格机制读取 | 监督端；无标签成员的逐件登记 [C20] | 科研（11）与两原岗 | 每格一次读取 |
| P06 → MTR nuPlan 开发 | 磁盘线（见一）；包外四个模块与环境核对 [C21] | 118 原岗 | 06 判定、06 评分、07 判定、07 评分 |
| P09 → Wayformer nuPlan 留出 | 写端接真实的生产方；领取到撤回之间的并发缺口 [C22] | 142 原岗、CL812 | 一次评分 |
| 补充 04 | 实现与计时 | 新岗 | 随机制读取 |

四条线同时走，互不等待 [N02]。请每条线只报三件事：到哪一步，被什么挡住，下一次要负责人批什么 [N02]。

```claims
C01 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_late29i.txt | 132 | contains "home deficit bytes 5944422400 expected 0 for live admission only HOLD"
C02 | line | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_RUNTIME_PRIMARY_29I.md | 5 | contains "禁改地板"
C03 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | 56 | contains "真读之前再看一次空间，不到 200 GB 就先停 [N02]"
C04 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | 124 | contains "我的安排或承诺"
C05 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md | 23 | contains "保留原 /home 低于 200 GB 即停"
C06 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 46 | contains "单次评分主 31788548096、备 21289803776，判定各 268435456"
C07 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_late29i.txt | 114 | contains "sample home free bytes 194055577600"
C08 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_late29i.txt | 121 | contains "sample evo free bytes 166962868224"
C09 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | 31 | contains "两份都写不下"
C10 | line | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md | 43 | contains "6.6 小时"
C11 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a
C12 | sha | T5\cl_mainline_owner_20261227\OWNER_SIGN_SUPP04_R5_1027_20261229.txt | 3877ae7aa4517760a280385bb83c2982442b3049c71b732667641019915a0eaa
C13 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 253 | contains "单独一个模块、单独验收"
C14 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 233 | contains "只准 κ = 0 时"
C15 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 251 | contains "先用不含真值的全尺寸替身量一格的用时"
C16 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C17 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 160 | contains "Z.all_keys(3)"
C18 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 169 | contains "逐格读取由负责人批"
C19 | line | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 253 | contains "等不等由负责人定"
C20 | line | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\HANDOFF_AB_LIVE_AND_S0_29I.md | 28 | contains "真实阶段仍待原保管方的无标签逐件登记"
C21 | line | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_RUNTIME_PRIMARY_29I.md | 5 | contains "包外四个模块"
C22 | line | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_RUNTIME_PRIMARY_29I.md | 7 | contains "并发缺口"
C23 | line | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | 4 | contains "工程、排期、资源和验收你代批"
N01 | nocode | 本件的定级、收件与性质
N02 | nocode | 我的判断、建议与安排
```
