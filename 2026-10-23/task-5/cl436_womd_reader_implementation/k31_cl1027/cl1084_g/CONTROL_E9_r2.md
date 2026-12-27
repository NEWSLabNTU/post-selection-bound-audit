# E-9｜两模型首次主读前的全规模正对照方案
Tier 1 - 供审设计。若分不开信号与接线故障，该模型留在合成阶段。每模型单独批准参数和判据，本文不批准运行。[C01][C02][N01]
Action: none

问题是最终程序能否把方向信号交给 N6、把离散替换机会交给 S，并在共享重抽和联合报告中保持正确符号。合成恢复不能证明真实菜单有同样信号。[C01][C03][N01]

|环节|预先约定的做法|
|---|---|
| PLANT | 每模型三颗全 5858 窗、真实无标签 K31 菜单、原折与主视图。按训练前固定的可见量 z（例如原生末端相对 CV 的横向差）预定变换和幅度。P0 仅速度层偏移加独立微扰。P1a/b 在 SDC 横向加两幅与 z 同号的位移。P2 用固定 z 规则给出纵向目标偏移，按物理序找最接近的真实替换并把合成未来放在其路径附近，空菜单沿用 P0。每模型事前锁定函数、幅度、微扰种子、资格掩码、可达到增益与 CV 门预期。真实菜单不强求正交，P1 不强定 W2 为负。各次只替换未来来源。[C01][C02][C03][N01]|
| ORACLE | 独立实现由键重算坐标、每折 P10/P3 校正、内外折拟合与阈值、逐候选第一最大值和门后收益。S 对校正残差兑现，再加回校正臂，不能用原生菜单收益作上限。独立核每窗、每颗 W4、W2、CV 门、E9 两侧支持和联合带。事前锁定判定容差、可辨别最小增益、P0 空效应范围及恢复分母。P1 看 W4 恢复和幅度次序，P2 看 W2 恢复，逐模型列失败与恢复率，分母无分辨力则不宣称通过。[C01][C03][C04][N01]|
| BREAK | 在预定速度层与折内按独立固定排列打断 z 与植入残差的对应，保持 S0、菜单、名单和幅度边际。所有拟合、调参、评分角色共用同一被置换的场景结果，重新跑全链。若打断后仍满足原恢复判据，先查泄漏或构造混杂。另用合成 CV 正反例核过门和未过门时的联合分支。[C01][N01]|
| FAULT | 错槽、转置、移窗、种子交换、原生符号反转有丙段证据。视图对调、零校正表、缺第三颗有丁段证据。外折泄漏、方向反号、臂对调、弃权及校正交互有正交轮局部证据，臂对调仅在对比算式处。原生并列、截断、14 槽回退、零表冒充与分母混用见戊段合成检查范围。以上都须映射到最终版本，不能跨模型抵扣。[C03][C04][C05][C06][C07][C08][N01]|
| MISSING | 两个模型均缺正式入口的原菜单全规模证据。逐项单改注入物理键错配、角色漏折、视图互换、反号、门后臂互换、错用原生目标、共用重抽错一行、联合分母池化、失败种子误入、最终报告行互换。每项先证明正例通过、反例拒绝。未触发的决策分支单列，禁止从全弃权样本推出选中动作正确。[C01][C03][C04][N01]|
| CHAIN | 先绑定模型、三库回执、适配和配置摘要，独立核构造可分辨性并签定方案。隔离根从拟正式放行入口进入，经真实预检、合成来源、嵌套拟合、逐颗写出、联合、最终表和独立复算，再做打断与故障件。记录各阶段内存、时间、退出码及逐模型证据。未经批准不读真值。结果不清先报告哪条假设失效，不根据观察结果改阈值。[C01][C02][N01]|

**答 CL1061 §4。** 正交生成器第 15–27 行按折内序号交替符号。五次外折剔除后低速正组各多一或两窗，高速正负等数。analysis_core.py 第 50–61 行按拟合侧速度层调用 cl244_core.py 第 22–25 行的逐时逐坐标中位数，低速中位数落在正组一侧，高速在两组之间，所以该轮约 57% 的恢复率不能作真实门槛。[C03][C04][C09][C10][C11][C12]

SUPERSEDED-OK check_pc.py 它是 r2 包装器按摘要实际调用的检查主体，二者共同绑定。[C08][C13]

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C03 | sha | T5\cl1061_gate_cl1056_reader_positive_control_pc\GATE_CL1061_CL1056_READER_POSITIVE_CONTROL_PC.md | 7869eacb123dc4954c9da97afaaef418b5448e1be9365cc9ef2a9ee47f64c65f
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\REPORT_CL1056_ORTHOGONAL_POSITIVE_CONTROL_R3.md | 0f9c183f801f95a01237eeb8903316576b84fb0182655456b6544156f60c4e9a
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\REPORT_CL1027_PC.md | 70967ac04ef2750de9d97f860df5988f6e2d482985778e799f4b806d35a170fc
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\REPORT_CL1036_D.md | cfde9557184d0c2d7a833e546e975a7aea6d4b208ec4f609ac9cf427fd8617e7
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\PC_R2_RAW.txt | c5486c28d9d5ebba957a379a1520405ef04dd73354a0e5c03e1586bb5c559260
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\check_pc.py | 6f5c90da03a726eaa3d5a952e486b9ad653c60cb2967ddcb8ca4506fb280dcb1
C09 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\analysis_core.py | 7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267
C10 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\generate.py | 2ebcc5fa849cf4c877085a53bea650c6b410db36d05a7b16338a47b3e6652c9d
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\records\BASIS_RAW.txt | 85f2ce4b6506fb4ceb78855a5014801a86c49e2208c06b6519e45f30853387ac
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\check_pc_r2.py | e71ea93069708cebea6fc35102eeba6dec8bac35666250d248caa8fc4e83c1bb
N01 | nocode | 本轮边界、处置建议与未执行事项
```
