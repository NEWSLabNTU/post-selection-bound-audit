# 学生没有学到的东西，究竟能扣多少

Tier 1 - 供组会和论文讨论。只用已有汇总和本机合成结果。没有读取真实逐窗数据。以下算术界不改变已签项目或判据。〔[C01][C02][C03][C04][N01]〕
Action: none

**结论。** 用丁和 F−V 分别报告重学权重和冻结权重的替代代价。可以给列明的几种替代方案能追回多少做同批上下界。不能拿合成世界的漏学率扣真实差额，也不能把未追回的部分当成任何先验算法都拿不到的收益。〔[C01][C02][C09][C10][C21][C22][N02]〕

## 一　正式合成原表改变了什么判断〔[C04][C06][C22]〕

28C 每例四千个场景，三次训练同场景等权，含不出手窗。学生用 1,200 个纯余弦特征，只在训练内部选参。唯一有阈值的是二值门固定步长，甲为正且戊至少为甲的九成。另两例只描述。下表均为合成读数，距离单位为毫米。〔[C04] 14–36，[C05][C06][C18][C20][C22]〕

| 例子 | 恢复比 | 丁 | F−V | 重配追回 F−U |
|---|---:|---:|---:|---:|
| 二值门固定步长〔[C06][C22]〕 | 99.7305% | 0.006739 | 0.006752 | 0.000014 |
| 连续特征控制开关〔[C06][C22]〕 | 79.4452% | 0.513871 | 0.515347 | 0.001476 |
| 二值门同向变步长〔[C06][C22]〕 | 99.4075% | 0.014643 | 0.014642 | −0.000001 |

设 V 为直接修正加本窗的平均误差，F 保留全部权重、只把 S 的实际位移换成学生的预测且不再过门，U 是直接修正加学生后另学权重的误差。使用同一批可替换窗，同一套聚合权重。丁 = U−V = 甲−戊，F−V = (F−U) + 丁。这里学生训练时见过示范，部署时免查本窗候选。〔[C01] 37–79，[C02][C03][C22]〕

连续门的学生相对猜零，模仿均方误差下降 95.02%，但重配只挽回原损失的 0.2864%。丁的场景配对区间为 [0.50296, 0.52471]，F−V 为 [0.50436, 0.52627]，端点向外取五位。这里开关全由先验决定。两项都显著为正也容许完全由学生漏学解释。变步长例几乎全恢复，重配量甚至略负。两种难例不可合并成一个校正率。〔[C04][C06][C20][C21][C22][N02]〕

## 二　漏学有两种问题，答案不同〔[C02][C09][C10][N02]〕

**问题一，最好的先验规则能补回多少。** 固定训练结果，把部署前可见的特征、折、尺度等记作 X，候选菜单记作 M。以平均逐帧欧氏距离为损失，Rₓ 与 Rₓₘ 分别是允许任意只看 X 和允许查看 X、M 时的最优总体风险。把 U、V 也取总体期望，有〔[C01][C02][N02]〕

> 丁 = (U−Rₓ) + (Rₓ−Rₓₘ) − (V−Rₓₘ)。把 U 换成 F 同样成立。〔[N02]〕

三项依次是学生组合未能取得的先验收益、额外观测菜单的最优决策价值、本窗组合离最优查询还差多少。后两项可以相互抵消。拿另一个能部署的先验规则 P 来比，只能得到 U−Rₓ ≥ U−P。要反向给漏学上界，得有 Rₓ 的下界。一个有限修正族的最小风险通常高于全体先验规则的最小风险，直接代入会把方向用反。此处的全体规则是总体决策问题，另见第三节的同批有限选项。〔[N02]〕

**问题二，把学生推到条件平均动作能补回多少。** 记同权重位移差为 e = α(S−学生)，f 为 F 的预测，m = E[e∣X]。由反三角不等式，把 f 换成 f+m 的平均风险下降最多为 E‖m‖，再由条件期望收缩，它不超过 E‖e‖，仍不超过 R = √E‖e‖²。最后两个量也天然盖住 F−V，拿它们全额扣款不会留下正的证据。条件平均动作针对平方模仿损失，逐帧距离的最佳输出通常是条件几何中位数，不可混作同一上界。〔[C02][N02]〕

若给定 X 后候选动作与未来独立，令 z 为 f 指向真值的单位方向，命中时取零。由 D≤g 及条件独立，F−V ≤ E〈z,e〉 = E〈E[z∣X],m〉。令 a = E‖m‖²/R²，b = E‖E[z∣X]‖²，柯西不等式给出正差额下 ρ = (F−V)/R ≤ √(ab)。这里的期望按颗、窗、帧加权，分母为零不作比。ρ 只问先验解释需要多强，含固定偏向。ρ 不是信息占比，不能把同一份残差先扣一次再用它判一次。〔[C02][C03][N02]〕

## 三　现有读数能给的双边界〔[C01][C02][C03][C10][C22][N02]〕

固定相同的一批可替换窗及聚合权重。第三步对手按原设计重配直接修正、补出手、借菜单与 S 的先验，五折共用按规定分组的权重。令其最佳误差为 B₃，求解证明确立 L ≤ B₃ ≤ H。L 来自可行下界，H 来自实际可行权重。这里只用点值求解的界，不用重抽分位数代替。窗口分母不同或缺证时不能硬合。〔[C02][C03][N02]〕

只允许在 U、F 和 B₃ 三个整体方案中选择。记 C = min(U,F,B₃)，c = min(U,F,L)，h = min(U,F,H)。取小保持次序，故 c ≤ C ≤ h。对 T 取 U 或 F，有〔[C09][C10][C21][C22][N02]〕

> T−V = (T−C) + (C−V)。列出的方案可追回 T−h 到 T−c，本窗相对其中最佳者的差为 c−V 到 h−V。两段端点相反，不能把两个上端相加。〔[N02]〕

**这条界什么时候够用。** 若已证下端 c−V 为正，即可断言本批对指定选项有严格领先。即丁、F−V、L−V 都得为正。若 h≤V，已有一项可行方案做到了不差。其余情形凭这对界未定。只有 L 时仍可给可追回量的上界。求解界的宽度至多 H−L。换成更宽的先验类若能额外追回 ε 毫米，至少还有 c−V−ε 毫米。本式只能反推抹平至少需要多少，不能自行认定 ε 有多小。〔[C22][N02]〕

手例 V=7，U=8，F=10，L=7.6，H=7.8。重配学生还能追回 0.2 至 0.4，原权重学生可追回 2.2 至 2.4，本窗对这三个整体选项至少领先 0.6，至多 0.8。不能把学生再加进任意混配。目标为 1，两个方案输出 0 和 2，各差 1，混合却可零误差。也不能逐窗挑最好。算术界不覆盖新样本，不是额外登记的判赢条件。〔[C09][C10][C21][C22][N02]〕

## 四　为什么任何固定扣率都会错〔[C10][C22][N02]〕

两个先验符号 x₁、x₂ 等概率且独立。原预测为零，目标与查询都为 (10,z)，学生为 (10,0)，借菜单给独立公平符号。每个向量重复三十帧。情形甲取 z=x₁x₂，情形乙取 z 为只从候选看到的独立公平符号。各枚举十六个等概率状态。两边都恢复 1−1/√101，约 90.05%。丁、F−V、借菜单替换损失均为 1 毫米，ρ 均为 1。这里是指定函数手例，并非正式学生训练。〔[C09][C10][C21][C22][N02]〕

若直接修正只调横向且只能按固定系数混入独立借来的方向，两个情形下该族最佳误差也都是 1。因为 |1−t| 与 |−1−t| 的均值至少为 1，取 t=0 可达。甲中最强先验规则误差为零，乙中为 1。扣 1 会抹掉乙的全部菜单价值，扣得更少则会在甲里错认额外信息。相同的是这些汇总量，不是两份完整联合分布。〔[C09][C10][C21][C22][N02]〕

## 五　五个模型的论文落点〔[C01][C02][C07][C08][N02]〕

- **Wayformer。** 现有十条固定修正的同时比较最有利于 S。丁检验这个学生重配后是否仍落后。乙检验在学生已在场时再加查询能否获益。两者不互推。〔[C01][C07][C14][N02]〕
- **AutoBot。** 对 CG 的全窗点差中低三层贡献 2.302 毫米，其余层为 0.007。对 N6 则为 −0.288 与 1.497。先看速度分组修正后的甲，再解释丁。低速并不等同于交互复杂。〔[C07][C10][C14][N02]〕
- **NDPNet。** S 在全部窗胜 N6，可替换窗相对 CG 为 +0.525，普通区间 [−0.117, 1.165]。应分清补出手和学生替换。丁含零不表明等效。〔[C07][C10][C14][N02]〕
- **MTR。** 全窗 S 相对借菜单 +0.5903，普通配对区间 [0.2196, 0.9712]。相对 CG +0.1221，区间 [−0.2085, 0.4516]。两者允许 CG 已提供有用修正、而这份供窗不合适的解释。差出的 0.4682 只是点值，不是配对区间。不能把全窗单臂差混入可替换窗的丁。第五格另案。〔[C08][C16][C22][N01][N02]〕
- **DenseTNT。** 单用 S 低于 N6，保留原正控例外。组合仍可令 S 权重归零，也可能在特定窗采用它。若甲没有正证据，不把替换代价解释成既得收益的流失。〔[C01][C07][C10][C12][N02]〕

建议论文按格写“用这个学生替下查询并重新配权，折外误差变化多少。仅替换动作而冻结权重时，变化多少”。甲、乙、丁回答三个问题。带固定已训练策略，覆盖场景抽样的变化，各模型共享场景。未直接比较模型间配对差，不写架构分化。以上真实机制数本轮均未读。〔[C01][C02][C04][N01][N02]〕

## 六　复算范围与前提〔[C09][C10][C17][C18][C21][C22][C24][N01]〕

第零步核对正式合成交接和旁证、原始合成汇总身份，前期签署件、原总表和面谈简报的证据另存。未见本题前提矛盾。只复核现有合成输出与纸面定义，未重跑正式训练，不碰站上材料。没有新派单或真实数据验收。原执行岗首次自检的编码修正见其交接第四节。〔[C04][C05][C12][C14][C16][C18][C20][N01]〕

在任务本机运行 Python 3.9.13 标准库，逐件 python -B -u 加下列同目录脚本。有限枚举不抽随机数。首脚本验算 9,072 项有符号分解，复算脚本另验 4,375 组双端界并回算三个正式合成例。原抽样由执行岗完成，本文未估计真实效果。扫描底单覆盖本会话行 28178 至 28863，共 91 条工具输入，标记命中零。其后为已列件回读、本机索引和文稿生成核验。演示文稿另在本人空间编辑，未外发。〔[C09][C10][C21][C22][C23][C24][C25][C26][N01]〕

## 前提、背景与工具逐件索引

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 前提·一、五，学生与合用对照〔[C01]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 前提·一至五，指定对手及门槛〔[C02]〕

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md 前提·三，按签字页确定支持和列〔[C03]〕

SUPERSEDED-OK HANDOFF_STUDENT_28C.md 前提·一、六，正式合成执行范围〔[C04]〕

SUPERSEDED-OK CLAIMS_HANDOFF_STUDENT_28C.txt 前提·六，原交接旁证〔[C05]〕

SUPERSEDED-OK result28c.json 前提·一，原合成结果〔[C06]〕

SUPERSEDED-OK MAINLINE_BOARD_6_20261226_r6.md 前提·五，五模型背景，原第六版截至当时，后续 MTR 另据下项〔[C07]〕

SUPERSEDED-OK READING_MTR_S_CG_20261227.md 前提·五，本人内部 MTR 汇总〔[C08]〕

SUPERSEDED-OK mechanism.py 工具·三、四、五，独立枚举〔[C09]〕

SUPERSEDED-OK mechanism.txt 前提·三至五，首次原始验算〔[C10]〕

SUPERSEDED-OK inspect_source.py 工具·六，旧简报版式与签署来源〔[C11]〕

SUPERSEDED-OK inspect_source.txt 背景·五、六，旧简报及结果定位〔[C12]〕

SUPERSEDED-OK board.py 工具·五，总表摘录〔[C13]〕

SUPERSEDED-OK board.txt 前提·五，按行核对结果〔[C14]〕

SUPERSEDED-OK read_results.py 工具·五，核原读法〔[C15]〕

SUPERSEDED-OK read_results.txt 前提·五，原读法结果〔[C16]〕

SUPERSEDED-OK check28.py 工具·六，查合成交接与旁证〔[C17]〕

SUPERSEDED-OK check28.txt 前提·一、六，正式交接原文和摘要〔[C18]〕

SUPERSEDED-OK read28.py 工具·六，仅读正式合成汇总〔[C19]〕

SUPERSEDED-OK read28.txt 前提·一，原精度合成结果〔[C20]〕

SUPERSEDED-OK independent28.py 工具·一、三、四，双边界和反例〔[C21]〕

SUPERSEDED-OK independent28.txt 前提·一、三、四、五，独立验算输出〔[C22]〕

SUPERSEDED-OK scan_group.py 工具·六，本会话扫描〔[C23]〕

SUPERSEDED-OK scan_group.txt 前提·六，原始底单与技能身份〔[C24]〕

SUPERSEDED-OK source_index.py 工具·六，脚本和输出身份〔[C25]〕

SUPERSEDED-OK source_index.txt 前提·六，原件索引〔[C26]〕

```claims
C01 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C02 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C03 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C04 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\HANDOFF_STUDENT_28C.md | f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975
C05 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\CLAIMS_HANDOFF_STUDENT_28C.txt | 8aa1993f31c7694e78311f8883d9d9df994e6977994701e2bb19d064097b9c69
C06 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\result28c.json | 322cf54240a3fb12a97276fb3d66be2ad9f1799d1b63c48d660deac77601f2a3
C07 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258
C08 | sha | T5\cl_mainline_private_20261226\cl_mtr_womd_1227\READING_MTR_S_CG_20261227.md | e7c43bfa1c1b1fa3a91ab65de7b2415675a7af52b907b5ea679ffd95a98fec17
C09 | sha | T5\cl_mainline_private_20261226\student_limit_group_1228_01\mechanism.py | f01350099350ce267460973eccf09dcfb0f807395cae860d55bd53785860c7e9
C10 | sha | T5\cl_mainline_private_20261226\student_limit_group_1228_01\records\mechanism.txt | a979a84bcc884df3ed6fbdf288d766c8548ef24b606ebf2b69d91139fcb4c443
C11 | sha | T5\cl_mainline_private_20261226\student_limit_group_1228_01\inspect_source.py | 014e024235ac064ff11fc882dfc774316965eb18ffb782ccd7aa7bbae20c1853
C12 | sha | T5\cl_mainline_private_20261226\student_limit_group_1228_01\records\inspect_source.txt | 19e3d390bce1871c5cb53b4db1297c6d439c7d2fc3da600c716b09c626063c61
C13 | sha | T5\cl_mainline_private_20261226\student_limit_group_1228_01\board.py | 8e7a09dd7021a3fb4108a09d27c183bb3fac8039abb4c298217cad43e98dd2cb
C14 | sha | T5\cl_mainline_private_20261226\student_limit_group_1228_01\records\board.txt | 5bfe7b3a1d27338cbb7c7ecd80b0a8db8ad11990843ac3f15b2d01c4ef1f9836
C15 | sha | T5\cl_mainline_private_20261226\student_limit_group_1228_01\read_results.py | cacf6ea13f148755040eb918637441d7b8e35cf2eaccc377dd3fe2a3fe70bd19
C16 | sha | T5\cl_mainline_private_20261226\student_limit_group_1228_01\records\read_results.txt | 57851fc41ba2c3bcf099289b6c494136d949086c46ce451e7b12f842571777e8
C17 | sha | T5\cl_mainline_private_20261226\student_limit_group_1228_01\check28.py | f08baa43441e123b54194e380e751cd892dc212b4ac56170fd145c159fd26112
C18 | sha | T5\cl_mainline_private_20261226\student_limit_group_1228_01\records\check28.txt | 3ac4f445b6ea2b8295e98248cee281211daf1a1822ec2456a59fc40da59a7f19
C19 | sha | T5\cl_mainline_private_20261226\student_limit_group_1228_01\read28.py | 8ea24ca6c768ae7872ec2733017474260c242fb3ecb91472f4b616fe91a1b4bb
C20 | sha | T5\cl_mainline_private_20261226\student_limit_group_1228_01\records\read28.txt | d09d4f3f15c985577f6d83e9e97c1772bf0009c869360bfb64f337a92b7a9481
C21 | sha | T5\cl_mainline_private_20261226\student_limit_group_1228_01\independent28.py | ee890049247fee147fb91e03db855e0f312403e124a1ad526506fa0ab0aa8cef
C22 | sha | T5\cl_mainline_private_20261226\student_limit_group_1228_01\records\independent28.txt | b7fbb669404f31623ecca31fa3b4a7a7c89220fad9d735fa15f04f06d1cb7d64
C23 | sha | T5\cl_mainline_private_20261226\student_limit_group_1228_01\scan_group.py | 7c54604191b2ccc25b865dde5c13de270873b62efbec1de7b960ecfe900860a9
C24 | sha | T5\cl_mainline_private_20261226\student_limit_group_1228_01\records\scan_group.txt | fa920cdf2e391e4c68f22bf7cf36d6fdb4bd7a3c7e8115d28c085b178f83f6d8
C25 | sha | T5\cl_mainline_private_20261226\student_limit_group_1228_01\source_index.py | 7fc92c68e35b032d5a2d2ac2354d0621d5a13b3a8442c38333f3acb7241fcf76
C26 | sha | T5\cl_mainline_private_20261226\student_limit_group_1228_01\records\source_index.txt | 008bcfd993512edf32f8e26364d29fa0076a864229d0dce2794a60ddc6221db3
N01 | nocode | 本轮内部审阅、原话授权范围及个人记录。无放行效力。
N02 | nocode | 推导、手算、解释与科学建议。
```