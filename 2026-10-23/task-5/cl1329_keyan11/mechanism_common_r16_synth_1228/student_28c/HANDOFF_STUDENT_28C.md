# 科研（11）R16 学生专项合成交接 28C [C01][C02]

Tier 1 - 误把合成恢复当作真实等效会扩大结论。保留定稿、首次运行和逐项回读依据，限本机人工世界判读 [C01][C271][C30][C41]。
Action: none

## 0　授权和第零步 [C01][C02][C16][C17]

本单接原单第 4 条。两份派发与相邻回执均已核对字节、正文登记摘要及末行 PASS，核过两技能第 07 版、纪律 v4、亲答及原单指定的签署文件，未见实际矛盾。签字附页优先。此前开发试造、旧 24 列小例和 28B 的回读修正只作背景，本轮没有复跑它们 [C01][C02][C16][C17][C34][C35][C181][C183][C189][C190][C260][C271][C1800]。

## 1　固定件和实际执行 [C10][C30][C31][C38][C39]

接收与开工证据见 records/start28c.txt 和 records/scope28c.txt。原岭网格溯源见 records/grid28c.txt。先独立造样、核计划文证、把九件完整摘要和 UTC 固定时刻写入 records/before28c.txt，再运行一次 run28c.py。每项正反例及预期在 PLAN_STUDENT_28C.md 第 2 节，各核对脚本 SHA 见该计划及文末。固定标识 K11W4-28C-P4000-Z3-20261228，输入摘要、抽种、各例字节身份见 records/sample28c.txt 和 records/pins28c.json [C10][C11][C12][C13][C14][C15][C16][C17][C18][C30][C31][C32][C33][C36][C37][C38][C39]。

五折十层每折每层四十对、每颗 4000 场景，保留开关等权，三颗先在同景内平均。仅用 1200 纯余弦列，验证折取允许折中最小编号，内拟合与全训练各取本部分矩和距离。逐颗每例记录 25 个有向位置的训练折、验证折、三种带宽与五种岭强度的验证损失、赢家和输出身份。同例同颗同一训练集合的对称位置才共用计算，实际 15 个不同集合。低三层和其余七层各一份权重，误差为前三十帧平面距离均值。底不动 [C11][C12][C13][C18][C30][C41][C187][C271]。

## 2　正式正控及两项描述性难例 [C41][C42][C271]

正控通过。甲=2.5 毫米，戊=2.493261440025769 毫米。甲正且未舍入的 10×戊≥9×甲。相对猜 0 的模仿均方误差降幅为 0.999991062562883，猜 0 的均方误差为 6.25 平方毫米，学生为 5.585898198177106e-05 平方毫米。这项降幅只作辅助报告 [C30][C41][C42][C271]。

|本机合成角色 [C10][C42]|恢复比 戊/甲 [C42]|丁 毫米 [C42]|F−V 毫米 [C42]|
|---|---:|---:|---:|
|唯一正控，二值门固定步长 [C42][C271]|0.9973045760103076|0.006738559974230291|0.0067522092663943965|
|描述一，连续门固定步长 [C42][C271]|0.7944515382272266|0.5138711544319338|0.515347352824754|
|描述二，二值门正倍率步长 [C42][C271]|0.9940749435579358|0.014643111744095534|0.01464211704470675|

两项难例不设门槛，不据此调参或改判正控。丁为底加学生误差减底加本窗误差，F 与 V 沿用同一份本窗权重，F 直接放回学生，不再过门。配对带与重配权项见 records/result28c.json。三颗均先在景内取平均，全体分母含关窗 [C13][C30][C41][C42][C181][C187][C271]。

主程序实退 0。records/run28c.txt 第 187 行为唯一正控，188、265、342 行为三例结束，355 行为程序结束时刻，尾部另列入口摘要与退出码。九件固定件未变。45 个外折记录、9 份选参记录和 12 个合成存档逐一留在 records，文件名及字节摘要随原运行输出保留。原输出与逐件身份核对均已留存 [C38][C39][C41][C42][C52]。

## 3　工程覆盖与保留 [C12][C13][C41]

一般二维。新小账本用不同方向的 60 坐标响应，独立对偶解核截距、岭解、十五项损失和赢家。两组正交残差手例核出权重 2、5 和误差 1，微小改善按原起点继承。另核外折与 f 排除、修改外折输入和 f 教师的隔离。正式三例每颗在外折 0 单独改评价真值复核权重，擦除评价 S 时按同训练集合缓存核学生预测，全折回读 B、V、J、F、误差分解与三角界。没有验证一般多臂联合优化 [C11][C12][C13][C30][C41][C181][C187]。

同轴。新手例单独覆盖平台 [2,7] 取左端 2、非负约束和静止臂。三种正式造例均沿固定模板，虽用二维帧向量，仍不代表任意二维动作分布。每例以同一批 2000 次场景配对抽号核对丁、F−V 与重配权项，另按场景出现次数直接重取，抽带不决定正控 [C10][C12][C13][C30][C41][C185]。

本次只交四格共用程序在合成学生专项的证据。速度层给定，F0 为人工构造，无真实切点或真实训练分布。真实端输入、逐格原域验收与真实行判读均不在本单。旧审查结论不改，MTR 另案。不能据此认定真实等效、额外信息或机制结论 [C01][C10][C189][C260][C271]。

## 4　自用工具首错及 v4 E 处置 [C43][C44][C1800]

首次自用扫描 audit28c.py 在源码读入阶段报第 22 行 Non-UTF-8，退出 1，保留 records/audit28c.txt。此时扫描逻辑尚未执行，主件已结束。raw28c.py 只读该脚本和首错。第 21、22 行分别长 4212、1988 字节，完整 UTF-8 行无替代字符。第 21 行偏移 4087 处的 e5 属完整多字节字符，长行分段是可能解释，未追踪解释器内部 [C41][C43][C44][C45][C46]。

先保留原件与原因，修订件 audit28c_e1.py 只显式声明 UTF-8 并将两行常量拆行。语法树等价、反向还原和完整差异读回均符合。比较项、判据、预期和存档未变。修订扫描只执行一次，实退 0。原验收与主件均未重跑。首错不作有效扫描，完整差异为 records/audit28c_e1.diff [C43][C44][C47][C48][C49][C50][C51][C52]。

## 前提底单和破坏性命令扫描 [C40][C51][C52]

records/commands28c.txt 按本会话本轮可见工具记录、实际调用模板和流式命令转录。records/audit28c_e1.txt 为 Codex 自扫原件，按节号标前提，另列工具与背景，包括逐文件输出身份、时间定位、独占写入及外调点。未读会话外记录，较早的导航按类合并。没有覆盖解释器、原文证程序内部、动态分派和操作系统调用。底单中原名 audit28c.py 与 records/audit28c.txt 标识首次工具及首错。手工补列 E 的工具 raw28c.py、layout28c.py、audit28c_e1.py，前提 4 为首错、原字节诊断、原因、两版差异、制稿输出与修订扫描。诊断仅读原字节，制稿以独占模式另建改排稿和差异，三次调用均沿同一留证模板。扫描后另增本稿、相邻回执和 records/gate_handoff28c.txt，沿同一 v6 工具核文证。本轮不含站端动作，无需补取的本机合成输入 [C32][C40][C43][C44][C45][C46][C47][C48][C49][C50][C51][C52][C1800]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 原设计与本单指定补件共同适用 [C185][C187]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 以指定签字附页为准 [C181][C183]。
SUPERSEDED-OK audit28c.py 保留首次解析拒件，修订扫描另列 [C43][C51]。
SUPERSEDED-OK audit28c.txt 仅为首错记录，采修订扫描输出 [C44][C52]。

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
C30 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\PLAN_STUDENT_28C.md | 7f532855ce892393ea33690bf8573b48138a4d97a5a01950d92eb56096d7935f
C31 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\CLAIMS_PLAN_STUDENT_28C.txt | ea91bbb1b4615aa69b03004ae313dcc169b96c6669b713be2c4a8d4bcb1eb91b
C32 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\gate28c.py | fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8
C33 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\gate_plan28c.txt | c3b697bcb3fd447747ece1b2052f958d2a4088d7e761b0710c3f94d5c2288c6c
C34 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\start28c.py | cd43b1598dc554e4af2c3fefe5ca103303a8f030993cbe891a80933617d4126e
C35 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\scope28c.py | 407c4b774a13c9ab9601951364e5fae631de5ba2278efcc95c84bcd09a38b4ba
C36 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\grid28c.py | 9397cbdb582bdfa246de68b122f9e90acaf72ceed44cff31206801e028441b12
C37 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\before28c.py | 2a612030c412abed3869316bf4aced2262db484b28e621a3096ec71192a1fbd7
C38 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\before28c.txt | 74933600cb307186c88a7e2bd2c4da404ebbb7f111aa0f648d914104f1cc56ed
C39 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\pins28c.json | c406a091567a3de680ad943222b1bbc560a3d131f02b55e920bac7dc253b20ea
C40 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\commands28c.txt | 0d8e843a00026816635691ea2dc2ab7e6633c4ed2b9044386abcf537a29ac2c0
C41 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\run28c.txt | 69761f61972aa408da1c8c846af898808087271c1db57c5dda2e50ced82ab729
C42 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\result28c.json | 322cf54240a3fb12a97276fb3d66be2ad9f1799d1b63c48d660deac77601f2a3
C43 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\audit28c.py | e831716019ae3dff25bcbed3bcfa9b50a50fb47eda038c85bd7edf851c577234
C44 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\audit28c.txt | 7ffa818bd528932446415dc98829dc276d082b7c87a9e615f0a627f1b1cfb158
C45 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\raw28c.py | 549357a4947daffd5afda0f5f41382108c48372e3fbed861454b4b773047e386
C46 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\raw28c.txt | 4c95c17126fbfc7f2b070fcd6a964ac093e7fc03bb7dde6a13d149f2d6d57e76
C47 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\reason28c.txt | c630a86aa220f26931cd99b607d5ad89375c074dff2deb5a149d65eeb7328c62
C48 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\layout28c.py | 4552f053b5f382f75a49c8282086b62ea6693cdbeba8bf03b80be40033d2c16e
C49 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\layout28c.txt | 9e42b3c16cafc3c05faa5ed6b11709f6c3d480b65dd6ad332c0b49b3fe2043a2
C50 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\audit28c_e1.diff | 5a1e46431a3758f8d647ee226edea02973b3523da9d8f2efa695a4660128e29d
C51 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\audit28c_e1.py | 233a5b4a3c01296d986f5ad81111dae225a2bb5ae6c6e7510cd2a0a70d3ee48a
C52 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\records\audit28c_e1.txt | 39d7e1da4c8d68ff7692b5e8c722ab535b6d6984b1157431e9054b4cc5cffe9a
```
