# MTR WOMD 接收位置变更的本机验收计划 [C1001]

Tier 1 - 重用旧位置会损坏原证。只在本地模拟目录验证定址和排他性 [C1001]。
Action: none
台北 2026-12-27 02:25。前一次已结束，不重发。仅按新单准备接收器，实际取件仍需另单 [C1001][C1002]。

## 第零步 [C1001][C1002]

本机先核相邻凭据存在、摘要、末行通过、填时后绑定和派发摘要，随后核三十项引用。第 12742 号真实退出为 255，原错误只匹配连接超时，原请求和空标准输出均核回。旧位置须保留，未见相反证据 [C1003][C1004][C1005][C1006]。
沿用原验收和交班，不重跑原手例。新件 receive_after_timeout.py 位于原目录。原件不动。新件仅改变三处位置，原请求和命令开关不变 [C960][C961][C966][C969][C1007][C1008][C1009][C1010]。

## 本机仅一项差异 [C1001]

检查脚本 records/check_handoff02.py 的 SHA-256 为 138ae30e071a86a9636003dd801ce99e88e4d15f3bdc4ec91dcb372218da154e。首次运行前固定计划填时后摘要。只用本机 records 下新建的 synthetic_handoff02，执行候选的 prepared 定址函数，检查另外两处源代码，不调用取件、传输或正式入口。保留输出 records/check_handoff02.txt [C1001][C1007][C1008][C1011]。

|性质及来源 [C1001]|通过例与预期 [C1011]|单改反例及预期 [C1011]|
|---|---|---|
|改且只改新接收位置。排他创建、旧证保留，真实位置不动 [C1001][C961][C1007]|仅第 149、156、208 行变为同一父目录下 handoff02，逐字反替换等于原版。新模拟地址独占成功，旧标记原样。前后核原证、原件、新件、请求、检查脚本及真实路径未占 [C1008][C1011]|只换成旧目录名，预期 target。只将模拟位置改为已占，预期 occupied。两项均不向旧目录加写 [C1011]|

原短口另按工程单第 16 行办理，不能以本机准备授予取件权限 [C1001]。

```claims
C1001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_MAIN_HELD_LINK_CHECK_20261227.md | 7f30e752bdd202250d540bbb9ac0e94e369cd2a5644eeb298685fd88adb50d6f
C1002 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_MAIN_HELD_LINK_CHECK_20261227.txt | ccbdb1aceb14d7d6e34d63c1213ca98f5365004c3a8258e2f4f76684a5585795
C1003 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\step0_link241.py | bd1522892e014412a95512fac3e6890b3e649c668f1ecc4aac49ea533e6fce7b
C1004 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\step0_link241.txt | f4ce7410d100d29e8055fe4f090c635a23ab1125a2d5b24f89627246c03dd5ec
C1005 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\make_handoff02.py | 284405f3f46c314c7363885651141e9f0aa842bb5c5b08bbe0206b3c66b0db06
C1006 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\make_handoff02.txt | 70f27bc7a7b608f4a7d3ba5a0368ece2a5fcc94548407e5932a6d7178e9b0846
C960 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\request_held.sh | 72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3
C961 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\receive_held.py | e4e1a98da89344d11b856a47155c4bf70b3dca33bede2f06d379f0f0c3df91b6
C966 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\PLAN_HELD_PC.md | b09b9f009c67126dd97523fa942a9cd5c4859c24fa5d5db7ad8f2ee86b3dd9fd
C969 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\check_held.txt | 959e8f8673d0299e4a7b828ab7d0cbf835f28b8ee0f175f0c37e5182095c027a
C1007 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\receive_after_timeout.py | e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89
C1008 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\handoff02.diff | 81507f57404d4a2b43d980f508afec5235c9415adf33eff09458c231c938c99d
C1009 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\HANDOFF_HELD_PC_r2.md | 8f4ff8aa67a3e618c5e5c4705903edc862b2c15da09bacc9c2dd7806a48e78fb
C1010 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\CLAIMS_HANDOFF_HELD_PC_r2.txt | 609452de04fae88d7b9e632f54be3947c9492a8bc7d2e232516ac6e4f0016744
C1011 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\check_handoff02.py | 138ae30e071a86a9636003dd801ce99e88e4d15f3bdc4ec91dcb372218da154e
```
