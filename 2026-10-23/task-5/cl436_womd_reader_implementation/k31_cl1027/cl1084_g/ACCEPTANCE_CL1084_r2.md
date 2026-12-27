# CL1084 戊段验收计划，按 CL1087 更正来源
Tier 1 - 只在 PC 做可重验的适配检查，算例完全合成，拒绝把适配证据当真实结果。[C07][C08][N01]
Action: none

计划先于首次执行。每行脚本编号对应下列路径和 SHA-256。C01、C02 是被测库和合成入口。源文件引用见末尾。[C01][C02][N01]

- candidate/ledger.py 5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4 [C01]
- candidate/reader.py 24a3f1bd4ebced83a4d3077d8831d0058b7eed8a0e1fb9bd28adf3667943e9f8 [C02]
- candidate/check_pc.py 6f5c90da03a726eaa3d5a952e486b9ad653c60cb2967ddcb8ca4506fb280dcb1 [C03]
- candidate/check_s0.py d0a63544a194bbb6ed3180a50b8d59103163435fd94cc2ed7b4266dbb01f75be [C04]
- candidate/input_basis.py beb53010c2eba79581f63e9c6bf5c945793fc71fd6799386322584ab3ffb6731 [C05]
- candidate/check_docs.py 18d27e95e9dc4b18b4a726ca500e461400548bb1768777d221b0bfd39985ec90 [C06]

|性质|检查与依据|通过用例|单处变化须被拒|
|---|---|---|---|
|E-1|C03，生产建表、动作生成器，P1–P2，按复合键和物理 ID 还原，完整六路六十帧，原分数首个最大值|两线合成库，名册反序、cache 留间隙，原生分数不归一|改字符串排序、坐标少一字节、最后帧非有限、并列取第二个或回执检查点错一项，分别判不过 [C03][C09][C11][C12]|
|E-2|C04，CL1087 指定 133 抽取件，按取回记录核包和流，三颗各 5858 个 S0 均格式正确、有限且下标一致|逐颗走同一解码器，仅输出校验信息|不动原件，短块和并列错下标反例由 E-1 共用解码器覆盖 [C01][C03][C04][C08][C09]|
|E-3|C03，R1-3、E6、E9、item12。21 窗含一窗无候选且无供体，20 窗各有 250 mm 的最佳替换，原生最佳改善均为 500 mm。反号与同向供体可得相同改善，旋转后无改善|独立重建 20000 抽及首 2000 抽，逐项比较分子分母与计数，绝对容差 1e-8，点比值绝对差小于 1e-10，核双视图、门、折、次序和键|添逐帧误差列必须检出 [C02][C03][C09][C10][C13]|
|E-4|C03、C05，K2 与生产菜单，合成 1055＋19×94＋7 行，真实名单总数 3299254|两线合成按 31 槽读，DenseTNT 评分复点|读前或读内分别改回 14 拒绝 [C03][C05][C09][C12]|
|E-5|C03，D6、E2–E4、E9。无训练表时 W3 空且 pending，W4、W2 按臂差，安慰剂仍有定义|缺表和伪零表分别走全合成种子，主量一致|伪零表若算成 W3 数值则判不过 [C02][C03][C09]|
|E-6|C03，丁段后续项。拟合依赖先于模拟占位|正常一次占位后 21 次合成回调|注入 cl298_core 导入失败，零占位、零回调 [C02][C03][C07]|
|E-7|C05、C06，派发输入项及 P1、T1，核计数、估算与 13 个来源行|每项写生产方、位置、摘要、缺口，有依据才给路径|抽去一行必须检出 [C05][C06][C07][C09]|
|E-8|C06，按冻结 R1 七条逐条起草，人工核 T1–T4 和 E8|七行齐、仅候选|漏任一条拒绝 [C06][C09][C10]|
|E-9|C05、C06，K6、CL1061，方案六项齐。按生成器逐外折数两点分布，低速正向多，高速均分|列植入、独立判定、打断、故障、入口和缺证|删打断项拒绝，文档覆盖检查不代替实测 [C05][C06][C09][C16][C17][C18][N01]|

E-2 独立进程，禁止真实读数。E-3 至 E-6 仅用本机合成库和内存回调，未授权的访问记录及服务器动作均不执行。工程修复另存，保留首轮证据。[C07][C08][N01]

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\ledger.py | 5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader.py | 24a3f1bd4ebced83a4d3077d8831d0058b7eed8a0e1fb9bd28adf3667943e9f8
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\check_pc.py | 6f5c90da03a726eaa3d5a952e486b9ad653c60cb2967ddcb8ca4506fb280dcb1
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\check_s0.py | d0a63544a194bbb6ed3180a50b8d59103163435fd94cc2ed7b4266dbb01f75be
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\input_basis.py | beb53010c2eba79581f63e9c6bf5c945793fc71fd6799386322584ab3ffb6731
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\check_docs.py | 18d27e95e9dc4b18b4a726ca500e461400548bb1768777d221b0bfd39985ec90
C07 | sha | T5\cl1084_dispatch_reader_stage_e_dense_real_inputs\DISPATCH_CL1084_READER_STAGE_E_DENSE_REAL_INPUTS.md | 56ab986a1227e624f52c5e782cad490e7a636d2a96b13bf16a1998c6913da30d
C08 | sha | T5\cl1087_supp_cl1084_s0_rows_source_correction\SUPP_CL1087_CL1084_S0_ROWS_SOURCE_CORRECTION.md | 73c53b9902aca8e20a361f31d10570d68d9e13e0762262b57e56ac0576d803cd
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py | 0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\shared_actions.py | 36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a
C13 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\item12.py | 3bc504c937f01e504087f7264e47d811d81a412044a2088bb41e9a0a0dfe74ed
C14 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C15 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\analysis_core.py | 7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267
C16 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\orthogonal\generate.py | 2ebcc5fa849cf4c877085a53bea650c6b410db36d05a7b16338a47b3e6652c9d
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\REPORT_CL1056_ORTHOGONAL_POSITIVE_CONTROL_R3.md | 0f9c183f801f95a01237eeb8903316576b84fb0182655456b6544156f60c4e9a
N01 | nocode | 本轮边界、处置建议与未执行事项
```
