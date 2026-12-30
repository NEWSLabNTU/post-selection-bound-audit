# 科研（11）四格共用学生专项事前验收计划 [C01][C02]

Tier 1 - 若误收会影响学生行判读。保全首份输出，隔离失败项，不重抽、不换线 [C01][C1800]。
Action: none

## 0　适用范围及第零步 [C01][C16][C17]

本轮仅接原单第 4 条在本机合成的新增检验。两份原单的字节、回执末行、登记摘要、亲答及签署依据已核，未见相反证据。原第十六版和签字附页合用，冲突按附页。此前开发试造和旧 24 列手例仅作背景，28B 处理回读量纲，均未用于本次验收。四格共用同一人工世界，不能宣称四份实物验收。MTR 另案 [C01][C02][C16][C17][C181][C183][C189][C190][C260][C271]。

## 1　独立样本和固定实现 [C10][C11][C12][C13][C14][C15]

样本 K11W4-28C-P4000-Z3-20261228。签字附页第 36 行的两个已知可替换规模分居 4000 两侧。取 4000 场景、每景一窗、三颗共用场景号和折。PCG64 种 280721091 打乱 2000 对，五折十层每格 40 对，先关后开。三颗依次用 280721113、280721139、280721177。相同二值门外，每对共用一个均匀先验 z∈[−1,1)，其余 27 个 F0 分量恒定。S 的 60 维先验固定为同一动作模板，速度层取 0 至 9。合成层号直接给定，不验证真实切点。所有窗可替换，两窗等权。未用原域样本或旧种挑选 [C10][C14][C15][C183][C271]。

正控只有二值门，开时目标与 S 同走固定的三十帧动作，帧向量 (3,4) 和 (−4,3) 毫米交替，关时二者都不动，底始终不动。难例一仅将门特征换成同对正负连续值，以 0 为界。难例二仅将步长乘 1+3z/4，始终保向。各例共享其余先验、抽号和算法，不根据难例改动设置 [C10][C12][C14][C271]。

输入 F0、S 先验、速度层，模仿实际执行的 S 含关窗。内拟合列减均值除总体标准差，常数列除 1。取标准化后不含对角的无序行对欧氏距离中位数，乘 1/2、1、2。固定种 280721243，先抽标准正态频率矩阵，再抽 [0,2π) 均匀相位，频率除带宽。只用 1200 列余弦乘 √(2/1200)，不拼原输入。中心化特征和目标，截距不罚，岭项按未除样本数的正规方程取 1/10、10、1000、100000、10000000。沿 cl298 到 cl259 到 cl253 的实际网格，参照 cl244 的正规方程 [C11][C18][C187][C271]。

外折 a 和待预测折 f 均剔除。允许折中最小编号作验证，其余作内拟合，按 60 坐标均方误差最小选，精确并列先小带宽倍数再大岭强度。在允许折全体重新标准化、重取中位数和拟合。每颗每例 25 个有向位置，允许训练集相同且先验、目标与折序固定的对称位置共用一次拟合，每颗每例独立缓存。真实跨外折输入若不同不得沿用此合成缓存 [C11][C12][C13][C187]。

两路分别在非 a 训练窗拟合非负权重，低三层与其余七层各一份。底不动，沿平面距离平均的凸目标取右导首次非负处，平底取最小系数，组间按原窗数合并，训练降幅不超过 1e-6 毫米则两组均继承 0。此处仅需一条活动臂，不检验一般多臂联合优化。外折每窗三十帧平面误差先按帧平均，再按三颗、场景等权汇总。B、V、J、F 分别对应底、底加本窗、底加学生、学生放回本窗位置。甲=B−V，戊=B−J，丁=J−V，F 使用 V 权重和同一份学生，关窗也照用 [C11][C13][C181][C187][C271]。

仅正控未舍入甲大于 0 且 10×戊≥9×甲才过，甲非正不判。另列 1−学生模仿均方误差/猜 0 均方误差，不据此决定。未过或不判只留检验依据，难例和学生相关行不判读。过后难例只列恢复比、丁和 F−V。另存同抽号场景配对核算，抽种 280721291，合成 2000 抽，固定训练权重，三颗景内平均后按场景有放回同抽，差先逐景计算，带取线性分位 1/40、39/40。带不入判线，不替代原域抽表 [C10][C11][C13][C185][C271]。

## 2　逐项验收 [C12][C13][C1800]

下列 P 是本单脚本日志定位，括号内为原性质。每行 [C12]、[C13] 分别指向文末 check28c.py、run28c.py 的路径与完整 SHA。浮点交叉核对绝对容差 1e-8，相对容差 0。字节、整数、是否达线各自精确判定。反例只动所列一个字段，预定拒绝只用于核对，不更改样本 [C12][C13][C1800]。

|定位与来源 [C01][C187]|正例与预期 [C12][C13]|单错反例须拒 [C12][C13]|
|---|---|---|
|P1 配对 [C10][C12][C13][C271]|每折每层 80 窗，同对折和层相同|改首窗折|
|P2 正控 [C10][C12][C13][C271]|关窗目标 0，开窗逐帧长度 5，甲 5/2|一关窗首坐标置 1|
|P3 难例 [C10][C12][C13][C271]|连续特征保符号，变长例按正倍率逐坐标一致|变长首开窗一坐标翻号|
|P4 基函数 [C11][C12][C13][C271]|独立距离及显式公式复原 1200 列|末尾多拼一个输入列|
|P5 岭解 [C11][C12][C13][C18]|随机二维 60 目标的对偶解与原解相等，均值保留|改一个预测坐标|
|P6 折隔离（16）[C11][C12][C13][C187]|改 a 真值权重不变，改 f 教师其预测不变，内、外矩分别核|允许训练名单加回 f|
|P7 选参 [C11][C12][C13][C18][C187]|小账独立对偶 15 损失及赢家，主例逐位置核集合和选中项|改首个损失|
|P8 二维（17 中本单权重部分）[C11][C12][C13][C187]|两个正交残差组得 2 和 5，误差 1，微小改善继承|高组系数换成低组|
|P9 同轴 [C11][C12][C13][C187]|平台 [2,7] 取 2，负向和静止均取 0|改取右端点|
|P10 判线 [C11][C12][C13][C271]|甲 10 戊 9 通过，戊减一个浮点步不过，甲非正不判|负甲的判定改通过|
|P11 放回（18、37）[C11][C12][C13][C181][C187]|删评价 S 不改 J，F 不过门，回读逐窗重算四误差并核三角界|将首关窗学生位移抹去|
|P12 归并（11、19、37 的相关式）[C12][C13][C185][C187][C181]|抽号 (1,1,2) 得 4，主例按计数独核每抽，丁=甲−戊=(J−F)+(F−V)|首抽号改 0|

## 3　前提和扫描口径 [C16][C17][C18][C1800]

前提为两派发、签署文本、亲答及网格静读。工具为两技能、纪律和本单本机脚本。原样本生成输出仅记输入，不含试验结果。既往开发和 28B 属背景。最终交接附本轮可见命令底单与破坏性扫描，范围截止和未覆盖项单列。无站端命令 [C01][C15][C16][C17][C18][C260][C1800]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 原设计与指定补充合读 [C185][C187]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 本单按指定的第十六版和签字附页合读 [C181][C183]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.md | 12fcd8130428de0227e75764ced5c0f2fe7cc0698815d3644dad10407ea7174d
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.txt | b363e19dac743b8636aa6e1ed9826af70551a0a60ea040253d9d56ca1a0e8a51
C10 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\sample28c.py | 19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365
C11 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\student28c.py | e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca
C12 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\check28c.py | 56bb667cf512a0f030900c4a9173f78d75c3dd3907dbb63f2c611e09ebe334b3
C13 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\run28c.py | 3f9317482255ece0fb6b71f9e0860e4c5c5b529425bede9ceed924e30c28f7df
C14 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\sample28c.npz | 8a8cb70effab3fb41072f3a56aee9c5a88a6705d0d204af5f2ca1942c622d657
C15 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\sample28c.txt | 1fbeede3f3ba5513393f796675f06a0892fb3007483b91627d0c98095b0bcabc
C16 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\start28c.txt | 5b2badb0b0f2c5b125181536cf5a9b74a1a70dd605371c30ed6f7215b1d2ae72
C17 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\scope28c.txt | 10ad42ba70413414f17cd4ab026526fdd6e178ced4c605fb9aae0e74ad2bdf60
C18 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\grid28c.txt | ae1642ba31fbce0192884e1a815d2cca3df4161ad14cdd689da3811845a36d61
C181 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C183 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C185 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C187 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C189 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md | a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b
C190 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.txt | 6f86d153b9863742abc0a16bd24df571361928c950e37106b2e0189234b25b1f
C260 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\HANDOFF_R16_READBACK_28B.md | 86b3d938cb804694a9056680b9b2d4c5aa17379eceec990539fdf56c2db6f402
C271 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/owner_student28c.json | adab2c06d40894fcbafee094fbebea9d6fa01a2a7df4236568082bbe9446245a
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
