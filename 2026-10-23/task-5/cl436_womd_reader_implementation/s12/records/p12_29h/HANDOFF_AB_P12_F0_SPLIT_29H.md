# P12 29H AutoBot 两个 F0 支持的消费链与接线

Tier 1 - 两种完整列集使用不同支持，保持原轴、折和消费关系。
Action: none

第零步沿已交首件。29H、共用约定及各自相邻回执已核。新增部分独立于首件，原源码、原文证及首次验收保留。[C01][C02][C03][C04]

| 层 | 原程序的支持与实际输入 |
|---|---|
| 特征生产 | CL279 在同一原轴生成全窗二十列和可换窗三十六列。早期 CL245 分别给 Rall 和 Rrep。CL436 正式适配第 127–137 行只把可换三十六列交给 F0 岭回归，从公用列单取 v0。[C05][C06][C07] |
| 校准 | 正式 correction_tables 从排除指定折的可换训练窗拟合速度分层残差中位数，按 P10 后 P3 查询全窗。训练使用 v0、折及残差。外部 C-train 也逐窗按 v0 查询。该函数没有消费二十列全矩阵。[C07][C08][C09] |
| 直接修正与菜单位移 | score_ext 用三十六列拟合并预测可换窗的折外残差，C／CG 及 S 先验承接该场。菜单根据各自的原生与行动 Top-1 算位移，按原 R 掩码选行，不在位移中读取 F0 列。无替换窗保留原生、校准及全窗分母，F0 增量为 0。[C02][C07][C09][C10] |
| 学生 | 补充 02 约定 F0、S 先验与速度层，示范是同轮模拟 S 的实做位移。S 未出手时示范为 0。原 S 先验在可换支持上定义，本次交该支持的三十六列及原窗位置供对齐。28C 合成学生函数接 X 和原折，自身不约束 F0 列数。仍需接实际 P12 学生组装入口和使用支持。[C09][C11][C12] |

新增 autobot_f0_supports.py 中的 load_autobot_views 同一次成员读取返回两个对象。第一个符合共用接口并保留空菜单窗和全物理动作。第二个含可换矩阵、列、原位置、键、折及颗序。空上下文只在可换窗触发拒绝。两个支持各自沿用原列序。[C02][C05][C07][C13]

增量首轮合成十六项通过。已核原轴、物理动作、米制轨迹、可换组三十六列与两类拒例。只运行新增验收，原验收未重跑。计划、模块及入口前后摘要相符。[C13][C14][C15][C16]

实际原账许可、第三颗 S0 写出与首读绑定仍沿首件缺项。模拟拟合另交，本轮双支持增量没有运行校准或学生。正文列前提，首份输出及命令底单在 records，无 SSH 编号。初次文稿编辑的工具文本解析未产生文件，修正编辑引号后另存本稿。[C03][C04][C16][C17]

```claims
C01 | sha | cl_mainline_coord_resume_20261226/takeover/P12_FIRST_PAIR_29H.md | fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067
C02 | sha | cl1329_keyan11/primary_29a/p12_29h/CONTRACT_P12_29H.md | 9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c
C03 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/HANDOFF_AB_P12_29H.md | 2cfd093645709ea712a01cc58f413a453304985e6adfff5649adf2cbb6d1c98b
C04 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/CLAIMS_HANDOFF_AB_P12_29H.txt | 3fd1b7a690d4869aaa653111c50e2deae0f973daa48e01d666f72fa91f2de55b
C05 | sha | cl279_womd_analysis_port/port/features.py | 3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3
C06 | sha | cl253_swap_information_final_and_cg_f1/code/cl245_run.py | 8619be90f12af7eee460009605e424b8761cacce2ed049e4eb45ffbee9be2b096
C07 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/arms.py | acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7
C08 | sha | cl279_womd_analysis_port/port/analysis_core.py | 7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267
C09 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C10 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C11 | sha | cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C12 | sha | cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py | e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca
C13 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/autobot_f0_supports.py | 975ceb0639106b93cb53f55f5571ec441d0a459812715e6c2b2c810307f9d284
C14 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/check_autobot_f0_supports.py | 2f3fb934d8dec720b7ec0320569cac44303d53a98cbdf60295d8079435ff7710
C15 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/PLAN_AB_P12_F0_SPLIT_29H.md | a0be8ce93cda3ef18b9a51eb9dc50d209c11e77c597ceb626048c8211c35ce9a
C16 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/records/f0_split_first.txt | e58c5f5565cf3d64aff170fe54d8ccce63e83e658b18dd051d2cff6f6131a8e0
C17 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/records/command_scan_f0_split_29h.txt | 78fee2f55a80fd970c671ca004a524b3da9cd45a2bc244d8fad3777a7827f989
```
