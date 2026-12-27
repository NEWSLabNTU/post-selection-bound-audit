# MTR WOMD 同源速度本机验收计划 [C563]

Tier 1 - 错源或错序会改变分层，先隔离试验输入 [C563]。
Action: none
台北 2026-12-27 01:15。本轮只验自造输入及在内存中的交接，不开真实输入和原造数，不执行原读端 [C560][C563]。

## 第零步 [C562][C563][C564]
已核本单与相邻旁证，以及同源速度问答和二十一件范围内的本机来源，未见推翻本单的原件矛盾 [C602][C603][C604][C605]。
历史末两帧的速度和拟合速度在代码里同时存在，分层用后者 [C402][C403][C408][C453]。
前次停报和可复用件以原证为限，本次不重做旧合成 [C563][C520][C522][C527]。

## 首次运行前固定的三项 [C563][C607]
本目录 speed27.py 是候选，以下三行都用 records/check_speed.py，SHA-256 3b7fc7169f2c43937956f0815574abb0d8370edd95d8853fa42cf61dcd80e88f，输出独占写到 records/check_speed.txt [C606][C607]。
各例均用自造五折，每折十一窗，前十窗可换，速度分布相同，原键交错，四种组合覆盖行列布局与压缩方式 [C607]。

|性质和出处 [C563]|通过例和预期 [C607]|只改一项的反例及拒绝位置 [C607]|
|---|---|---|
|来源和顺序 [C401][C18][C560]|清单与独立键序相符，所有同名成员按原位交，先核整件再解码 [C606][C607]|只换第一窗缓冲为同形其他窗，停在 member-sha。另换序列或清单各拒一次 [C607]|
|速度和边界 [C401][C402][C403][C404][C405][C406][C336][C505]|三与负四得到五，另验浮点提升。第三切点为三十二分之一，等值进第三号层。最低三层十窗，固定口径二十窗。改用位置差时两组都没有窗。用独立排序和插值核切点，绝对误差限为十的负十四次方，仅限小例 [C607]|只把当前有效位置假，停在 current-invalid。另测外折隔离、非有限和类型错 [C607]|
|造数先后与正式隔离 [C331][C332][C74][C329]|植入和空白分别只有单颗，独立核回后才准三颗的替身入口，同源清单一份，每窗一件，支持位逐颗同序 [C606][C607]|只撤第二份通过回执，停在 unconfirmed，正式入口调用数为零次。再验错批、退出不符、缺空白及冒充多颗 [C607]|

## 范围 [C563]
这是拟用接口的验收，不验证真实授权、真实载荷、原造数或者实际结果 [C560][C563]。
新增中高层按补单独立办理，本计划不改三项 [C618]。

SUPERSEDED-OK features.py 与 features_v1 同为首读依赖，末帧位置差和当前速度的用途不同 [C402][C403][C408][C453]。

```claims
C563 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_SPEED_SOURCE_PC_20261227_r2.md | e46131064c6865cab8abafde652634cd9a5b2ac7a7e55efa5368c9309d8ce9ba
C560 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_SPEED_20261227.json | 4b593b62aa08e891fbcc9f23256d1ff482549d2fa9c1c3860dc1056a8a2fd080
C562 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\REJECT_SPEED_SOURCE_PC_20261227.txt | 9debb3937779604a225bba13bd191ca9c86adf7c7be2c378f3ce464ddae23af7
C564 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PREP_SPEED_SOURCE_PC_20261227_r2.txt | 0532c2b7ff9fb60121147d3c04500969853834791470a86eca05df15b33d2361
C602 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\step0_speed.py | 967d75969773b53050c0f43a230a5856a35e050c5ae94c2fbf72e6a0268dd446
C603 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\step0_speed.txt | f02a500f61406e4a11c233c6b1db76f799295f1b778e0bf14fb18320359bcd95
C604 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\speed_sources.py | 84c0c105b264f7f9e44a69aad1c28e9aa308c2694a7ec048bc05111163a6e331
C605 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\speed_sources.txt | 302c6c6f68503dfd5ae1420321604e61ffaed17f74f9a23b2a482465ef5228cf
C402 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\features.py | 3115ff914ab032334c8caa6374520de919efcea9e71f024ccddbad06a88fe82a
C403 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cache_build.py | 35bc4026e9151c855b86a97bd49a84f49e3b451970db47a9d303ece1b99c3f77
C408 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\features_v1.py | ab19a4a2452f44ae01894b53b8e0ca7aaf5820a5913651553ab1115395ee86e3
C453 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_postjoint_source27.txt | 6c8239187415d8727d0763a379c5d2d01c1fcb9463826aa2df69370eb1507de8
C520 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\PLAN_PC27_r2.md | c114ecba2a38a8cb2af856e291ba2fe51132f3b461dda58d41b79afc1b33c347
C522 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\records\check27.txt | 81230991044c6e585e6f44ba280ded055d4ca3e3b509bc358d5c4db2692941dd
C527 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\records\lookup_stop27.txt | e018ecf84397ac9132b49f51b198ee481681124f2e02a4b47cda94c54c8deb62
C607 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\records\check_speed.py | 3b7fc7169f2c43937956f0815574abb0d8370edd95d8853fa42cf61dcd80e88f
C606 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_pc_1227\speed27.py | 40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0
C401 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\ledger41.py | 94bdfa52393123cb3730429c1db79975fe2de49d24c7aecf758e79dd6db6eb24
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C404 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C405 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\analysis_core.py | 5028de3591189d8d30650ae8c21b05dcdca765c7ecb433ebab6e15df200b8f35
C406 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl243_core.py | ffe00148341ee8612e986268d5478116f0e4bbe630a3517702bbe8092921a8f6
C336 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C505 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C331 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\read54.py | 7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb
C332 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md | 104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952
C329 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_PRESPEC_AGREED_AND_STATIONARY_ADDS_20261226.md | e1f830ebff702ae8708097b10e9b4b8b418e616107bd2215b3920bb439d4fc12
C618 | sha | T5\cl_mainline_coord_resume_20261226\takeover\SUPP_SPEED_SEGMENTS_PC_20261227.md | 32a4361c6470d766d3793fc7a824867101ce9e1be954a436bdd3bdfe79c57a0f
```
