# MTR WOMD 本机接收位置交接及连接停报 [C1001][C1019]

Tier 1 - 原接收位置保存首次失败证据，后续候选只交审。本次独立连接核查超时，停止并交还时段 [C1001][C1018][C1019]。
Action: none
台北 2026-12-27 02:29。仅交本机证据。未发取件请求，未取得主表或保留项名单，不含速度或其他研究作业 [C1001][C1019][C1023]。

## 0 第零步 [C1001][C1002]

相邻凭据、末行通过、填时后摘要与派发均相符。核对派发三十项绑定和第 12742 号既存超时证据，未见与结单及保留旧位置理由矛盾的事实。旧单已关闭，未重发 [C1003][C1004][C1005][C1006][C1023]。

## 1 本机验收计划和差异 [C1012][C1013]

沿用原手例和原交接，不重跑。新候选 receive_after_timeout.py 的 SHA-256 为 e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89，仅第 149、156、208 行的 once 定址改为 handoff02，原程序与原请求不变。另版只供复核，未获实取令 [C960][C961][C966][C969][C1007][C1008][C1009][C1010][C1001]。

先核定计划和检查脚本再跑本机差异一项。模拟新位置独占成功，只改为旧位置按预期返回 target，只改为已占按预期返回 occupied，旧标记保留。十一件前后逐一复核相符，真实 handoff02 未预建。只演练定址，未演练实际传输或真实目录权限 [C1011][C1012][C1013][C1014][C1015][C1017][C1019]。

## 2 独立连接核查停报 [C1001][C1016]

原口严格主机检查配置已核。唯一调用第 12743 号，台北 02:25:55 至 02:26:10。原命令仅询问设备工具帮助并丢弃输出。包装器退出 0，SSH 退出 255，标准输出为空，标准错误 64 字节。连接 22 端口超时，无站端读数，无据判定根因。未达零退出和双流空条件，停报并还槽，不重试 [C1016][C1017][C1018][C1019][C1022][C1023]。

元信息 SHA-256 为 70366d5636a8260dcd529319cf5953a8a3e72a5bf1e81c864c3ba47cb3e29d51，标准输出为 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855，标准错误为 bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8。原请求第 1 行，元信息第 1 至 10 行，标准错误第 1 行，标准输出无行 [C1019][C1022]。

## 3 前提文件和破坏性命令扫描 [C1020][C1021][C1022][C1023]

原样附本会话扫描、逐项前提和命令底单。前提第 0 至 3 项对应本文各节。接前次扫描第 30623 至 30777 行，本单标记第 30637 行，十九次工具输入。六处匹配中，第 30653、30702 行各两处为错误与请求字面量，第 30719 行为唯一授权命令的丢弃输出，第 30770 行为扫描说明。未见删除、覆盖原证或另发命令 [C1020][C1021][C1022][C1023]。

扫描仅核本会话命令输入及所附辅助函数，未展开绑定程序内部依赖。截点后手补本机读回底单、原差异、计划凭据、生成记录，以及本文与相邻凭据的生成和核对。原文证工具依设计读入所列绑定，不再接站 [C965][C1006][C1008][C1015][C1021][C1022][C1023]。

```claims
C1001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_MAIN_HELD_LINK_CHECK_20261227.md | 7f30e752bdd202250d540bbb9ac0e94e369cd2a5644eeb298685fd88adb50d6f
C1019 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\port_link241_after.txt | 6443b31b7fd6e95194d082a14b9770058361bc398df36e4f4552cabe015f9cfc
C1018 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\link241_outer.json | 36b8d12d1cb8784238171bfa3bc68ab6971303b68a85f1deff745bf62f26b2b6
C1023 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\calls_link241.tsv | 8f6758d92069ce83454279727bd93fb4e22804dbbb8f1196f145906dbfba10cb
C1002 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_MAIN_HELD_LINK_CHECK_20261227.txt | ccbdb1aceb14d7d6e34d63c1213ca98f5365004c3a8258e2f4f76684a5585795
C1003 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\step0_link241.py | bd1522892e014412a95512fac3e6890b3e649c668f1ecc4aac49ea533e6fce7b
C1004 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\step0_link241.txt | f4ce7410d100d29e8055fe4f090c635a23ab1125a2d5b24f89627246c03dd5ec
C1005 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\make_handoff02.py | 284405f3f46c314c7363885651141e9f0aa842bb5c5b08bbe0206b3c66b0db06
C1006 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\make_handoff02.txt | 70f27bc7a7b608f4a7d3ba5a0368ece2a5fcc94548407e5932a6d7178e9b0846
C1012 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\PLAN_HANDOFF02.md | 020a41eda4604b04f9d8b05dea1abe87248c5acb1e683f901596de50c523c3b1
C1013 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\CLAIMS_PLAN_HANDOFF02.txt | 1469336e6c65c513130a645fca84cae0a5d211f39142e8a882f023b088bfabbe
C960 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\request_held.sh | 72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3
C961 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\receive_held.py | e4e1a98da89344d11b856a47155c4bf70b3dca33bede2f06d379f0f0c3df91b6
C966 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\PLAN_HELD_PC.md | b09b9f009c67126dd97523fa942a9cd5c4859c24fa5d5db7ad8f2ee86b3dd9fd
C969 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\check_held.txt | 959e8f8673d0299e4a7b828ab7d0cbf835f28b8ee0f175f0c37e5182095c027a
C1007 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\receive_after_timeout.py | e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89
C1008 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\handoff02.diff | 81507f57404d4a2b43d980f508afec5235c9415adf33eff09458c231c938c99d
C1009 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\HANDOFF_HELD_PC_r2.md | 8f4ff8aa67a3e618c5e5c4705903edc862b2c15da09bacc9c2dd7806a48e78fb
C1010 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\CLAIMS_HANDOFF_HELD_PC_r2.txt | 609452de04fae88d7b9e632f54be3947c9492a8bc7d2e232516ac6e4f0016744
C1011 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\check_handoff02.py | 138ae30e071a86a9636003dd801ce99e88e4d15f3bdc4ec91dcb372218da154e
C1014 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\check_handoff02.txt | 8ed2ec2e3adbc681d71fea34676bea089dc30dd2009c151a5366268fe45436e1
C1015 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\doc_held_PLAN_HANDOFF02.txt | acd591939742e69b31ba7ab2773d593eab8cb6872c2ba0bb584b9383a9f5417d
C1017 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\port_link241_before.txt | 9d01c76ae2689ccb12efbf02170f8d4ac776ff55486b85b7997595269fa0fcc8
C1016 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\port_link241.py | 85e1bdeba4598d19796db6c3c4ee2d86da389098cf6d0bc739588fd7f7d33af0
C1022 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\premises_link241.tsv | 0d57b445ef49f988665607bb806756af2dbf8b127ce4e49ab57429ae570ac924
C1020 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\scan_link241.py | 5d94658f054fa0f146c58cd9ff5cd7222e2a0d04b93f76652f9d8b123b49c4f4
C1021 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\scan_link241.txt | 3cb9a23f0b57db89156214b543847f382d81341a2588551640144bc45bc6965b
C965 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\doc_held.py | 47da9d9a30a19679395318cd636ca4eb900db9e787664ce94542b84c6fe19d9c
```
