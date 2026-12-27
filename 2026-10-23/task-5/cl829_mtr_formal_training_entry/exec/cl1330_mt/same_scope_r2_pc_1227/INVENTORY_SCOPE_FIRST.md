# MTR WOMD 同口径表第二版　原保管岗首份清点 [C1400][C1402]

Tier 1 - 点、逐对带与同一分母上的同时带分别核对。误用别的对照或证书会改变主结论 [C1226][C1264]。
Action: none
台北 2026-12-27 13:45。本机清点依据为原程序、行政交付凭据与本次批准。未接站、未取实物，表中不含研究值 [C1400][C1402][C1228][C1409]。

| 交付项 [C1400] | 已收汇总能证明的范围 [C1225] | 计算路径与缺口 [C1402] | 最小实核范围 [C1404] |
|---|---|---|---|
| **全部窗 S(F0) 减 CG(F0)，点值、直接配对 95% 下端和上端，单位 mm** [C1264][C1226] | 三者均未证实已交。原八列无此对照。分母为共同原序的全部窗，不限有替换或出手 [C335][C21][C1225][C1226] | post27.py 第 271–299 行有 full_D 的点值路径。下端与上端均无同口径成套输出，组带、组间差和回退带不代用。普通带单列，CG 在实际固定臂族内的同时带另列 [C505][C13004] | 先核原联合统计汇总的字段、支持、差与抽号身份。若未覆盖，才按另核程序从获准末版同窗配对，先逐位对回 W2。清点阶段不取逐窗件 [C116][C1270][C1271][C1402] |

## 第零步与依据 [C1400][C1402][C1404]

1. 三组原单及相邻凭据存在，末行、填时后摘要和来件摘要吻合。前两单连同引用共核四十一项编号，补充另核五件具名程序与名称表。负责人同意代转第二版并指定优先全窗，速度单的停报及调度解除相符。未发现与理由相反的原证。旧版补表足以供十臂的判断已经第二版撤回 [C1406][C1407][C1408][C1409][C1410][C1411][C1401][C1403][C1405][C1226][C1228][C1264]。

## 已收与程序定义分别清点 [C1402]

2. 已收行政凭据仅证原口第 12746 号在台北 09:10:30 真退零，主表、保留名单及相应双流和凭据有散列，见原记录第 7、15、20、22、28–32 行。本次未复开五件，不从名单推算其他表的内容或解禁情况 [C1210][C1211][C1225][C1409]。
- MTR_F_MAIN_PRIVATE.tsv 按过门颗及联合列原全窗八项 B、W3、W4、N6_S0、W2、W1、S_S0、B_minus_W3，单位 mm，每项点和普通带。联合 W2 是 S 减 N6，保留为校验参照。无 S 减 CG、可换窗专表或十臂同时带。原始未舍入文本由 mtr_parent29 第 28–63 行输出 [C335][C21][C1252][C17]。
- MTR_F_SUPPLEMENT_PRIVATE.tsv 从过门颗与联合的 W2 点及 gain24 作出手损益分解。原交付未取此件，不能从分解重建本行带。MTR_C_STATUS.json 只记证书接收状态。证书与 F 的逐颗及联合配对限 W4、W2、W1、W3 四端点及其差和带，见 staged_r11 第 569–606 行。证书 C、不带门 C(F0) 与带门 CG(F0) 三者分列 [C21][C1250][C18][C1270][C1271][C1211]。
- MTR_F_STATISTICS_PRIVATE.json 的 gates 是逐颗原统计表，beside_the_tables 可列过门颗、阈值、项目 12a、native_top1 和证书配对。名称表第 1–79 行含 H、Hcomb、Hdel、swap_best 和 resampling，未列目标配对项。十九个共享项只在大于四窗时要求六个量，不能据此给 H 认定支持、单位或带。缺项检查不排除表中额外字段，实际键及可复用性待核 [C1270][C1271][C1272][C1273][C342]。
- MTR_F_PROJECTION_PRIVATE.json 与 MTR_F_PROFILE_PRIVATE.json 分别为投影及符号、项目 12b 汇总。MTR_F_ENDPOINT_PRIVATE.json 用末帧 FDE 和原抽号前两千行，不能替代全轨迹 ADE 的直接差和带。三件均无已证可复用的目标行，不列入最小请求 [C18][C1270][C1274][C342]。

## 原记录的可计算项及留缺 [C1402][C1226]

3. 仅核到格式要求。check_records42 第 77–90、458–461、505–545 行和 staged_r11 第 190–218 行规定过门 F_statistics 可载 baseline、S、Sdonor、N1 至 N6、C、CG 的 F0 列及 N6-1se、M1、M2。总改善起点是 S0。每臂每窗先扣同颗 baseline 才是相对校准增量。各颗实际末版、过门、顺序、可用臂与少臂原因均须另核，不据格式填实有数 [C17][C18][C505]。
- 固定十臂依 b2_item4_03 第 71 行的 N1 至 N6、N6-1se、C、CG、M1。按全部窗与本格可换窗各列 S 减实有修正的点、配对普通带及同时带，覆盖数分别按各自实有且可定义的比较数登记，上限十，现未核实。S 及各臂总改善和增量分列。可换位及 S、N6、CG 每颗出手数从 F_acted 取得，不由零改善推断。至多四窗保留计数。借菜单差按原两支持最多交一次，未证同批则留原单，补位不代替 [C13004][C13043][C17][C1226][C1402][C315]。
- F_gain 属可缺成员，只定义相对 C-eval 的替换量，须独立核其可用性。原生菜单上界现推不出。H 要另证原生定义、支持、单位及实有情况，不能用 H_FDE、安慰剂恢复占位零或校准上界代替。仅在同一分母上、相应上界已证且非零时才列 S、N6、CG 的均值之比，不能平均逐窗比值 [C1248][C17][C18][C1273][C1274][C1226]。

## 最小实核与后续验收计划 [C1400][C1402]

4. 备审仅限原根 admin/EXIT_joint_01.json、admin/JOINT_step_01.json、joint/a01/MTR_F_EXIT.json、joint/a01/MTR_F_STATISTICS_PRIVATE.json 各最多一次。前三件核批次、真退、控制字段、验收和成员绑定，已收主表用原摘要。最后一件只回预定字段类别和支持可证性，不回原文或读数。父退出 out 是子进程流摘要。禁止重跑 check_extra42 的整链重建。须独享收件、核真实退出，当前无执行权限 [C1211][C1225][C116][C1270][C1271][C342]。
原三项合成尚未开始。先按 common41 第 108–114 行、joint 第 7–10、30–52 行和 dual 第 52–78 行核 W2 三值逐位一致，再核非零校准扣除，按原 draw_means、strict_band、ding 核逐分母族大小和两类带。脚本、摘要和单字段反例将于首次运行前另列成三行 [C19][C1252][C335][C13043][C1402]。

## 前提与破坏性命令扫描 [C1413][C1414]

本会话第 31480–31627 行共十九条命令输入，词法命中零。原样附扫描、命令输入和按上文编号标记的前提底单。只扫描命令文字和辅助调用，未展开解释器或文证工具内部读取。截点后补读原源码的统计字段、末帧与全窗点定义，新增本文并由原文证工具按设计读入凭据，均属本机。无本单服务器命令或应有而缺失的本机文件，原域未实核的部分不作缺件断言 [C1412][C1413][C1414][C1415][C1416][C1271][C1274][C505]。

```claims
C1400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\START_INVENTORY_S_CG_20261227.md | 966a0dd8a86142ae499977a00f750bc46ffbd931dc789149ebc2f8d36929d5fa
C1402 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_SAME_SCOPE_R2_20261227.md | cc6ae07b35154a18c275a56a91fa9931796a4736d0fbc0c6e1fa07947f7dc41c
C1226 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2.md | cda05daec3f06fc9a05c12d8736c72285211e865aba463a227414f7f5cf5e9cf
C1264 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_S_CG_PRIORITY_20261227.json | 396d5f8bdcb0f6e7e1f47c715950efb5a885a8e147c152dd25875f31ff6932fa
C1228 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_SAME_SCOPE_R2_20261227.json | 3b252be85ec5586deb168b917a0b594f9636814b3745eccb8209a0cf7030459d
C1409 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\scope_sources.txt | 8f56e953200a69623129862da455aca42ec679f2b2f7814814661b9ac9fd3000
C1225 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\receipt_restore241.txt | 0940bfa6c43a00576d6f33de71f32591e3a603ecc77ad0b141a8812ed8c9b3fe
C1404 | sha | T5\cl_mainline_coord_resume_20261226\takeover\INVENTORY_S_CG_FIRST_DESK_20261227.md | 020e9e1a0ce3ab63333e15721e7268a18ed40e232324f068859c38e7bbf3b7ee
C335 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\dual.py | 0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\mtr_parent29.py | d3b6f1c37ef4b74a9b8a5236f5b22a8d4c991f140a220a1c1ed90861738bd2e4
C505 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C13004 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C116 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92
C1270 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\mtr_sink40.py | 711fcaa7b14664335e8112d39c1885d853643e866ea68ac3fb6309ac5089874b
C1271 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fields31.py | 9afe86357372a422dd013dca13798efc6e5d9b4ae5d1f3ebab5d214d6af74649
C1406 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\zero_scope.py | 8a3706a825551231289dc6bf2fed8912e85291e5e807fd5314f92d3338a4d2e3
C1407 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\zero_scope.txt | 901ad4ca664e0d8dca08a244924ac804f1ca0d99f8f4df777dd6d4fad5518182
C1408 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\scope_sources.py | 2e65e8dfd357ee8fa6ca8a312f48ba4a4e4192f5229cc1bc54f05c5dcb7e47b4
C1410 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\desk_zero.py | 13d45b556677c193b0026e2c039c17ee171dba7720f09345bded14cbe5e06bbc
C1411 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\desk_zero.txt | 9443562c8a88f462daa04e5504ac588d3a0b5a5d6eefa2f9e4c92b529c83fdc3
C1401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_START_INVENTORY_S_CG_20261227.txt | af75a58615e570aa19115638099d882aca359603be22b2fc6e6f75638b90d14a
C1403 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_SAME_SCOPE_R2_20261227.txt | 643ce283d920a4a7f728b639ebb92bdb2015d216ec86a5f7a5d675f192ac630b
C1405 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_INVENTORY_S_CG_FIRST_DESK_20261227.txt | b437687f50e82565c23986ce218387e82cd925b811fd544e39238bcd4230152b
C1210 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12746_10.4.42.241\meta.json | 42f9e408f21f82ec2a34db6d4177a4a0c4c4e157b88f2f5598d233f645eeba99
C1211 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_MAIN_AFTER_RESTORE_20261227.md | 05d3dbb169471eb3abbff85e245c2414996c687bf017aafd8eed63d5ec70f35a
C1252 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\joint.py | 88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C1250 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\paper29.py | 743418030a7118b3b44f916201a531bca2f808f39456aea5ae4ef37e7c400bba
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C1272 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_statistics31.py | b8e171e34b6cf5364dd5328801a6bd03437653ebcdd9bc5c36acdbd20db57646
C1273 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\TABLE_NAMES31.txt | b522eeaf1a17f8fd7099d1b33296f46ead9ba06c8af8e47efcb126f0ba948b66
C342 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_extra42.py | 9bbc897a9018207391198bcdcc905bc16d48f96cb6edf85bc091515c2427dbe0
C1274 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\endpoint40.py | 9d1a7dc59b501e2f78f28a10b7267332e30d3ef4f1d96e9e0f001b5ddd617e73
C13043 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C315 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226.md | b396f77a1e747ff8ef125e117463330f8709a9e5e8d9cd7edb02fafa835a6a6d
C1248 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\kept43.py | f1ac120dd84a2f44752141db7d7b0a8a3c21d1467cd61e85d30512eccec0668f
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\common41.py | afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38
C1413 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\scan_inventory.py | 4649249922b2565a35eea89d980e575ebb71d75a93454eec3ae4640fa50b1bec
C1414 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\scan_inventory.txt | 67d1ec2f1ca2f7b228a17b3d280b86ad3c0862d364f1acec865a6a0a22f6396b
C1412 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\paper.py | bec0d1375454ece2406906e94daefde91153fdca16e906d7939e785b40551d07
C1415 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\premises_inventory.tsv | 4c459acc767a7bec8351a81f20198286d5233a6b02498d4270fb28db9c2f6f3e
C1416 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\calls_inventory.tsv | 3bb74ab634c9c0136449c0bc7e505cf440edda22fc800605d97a011249531e18
```
