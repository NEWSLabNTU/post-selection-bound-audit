# MTR WOMD 合并后本地替身验收计划 [C90]

Tier 1 - 错接会误解释次要分析。保留首读与本机首轮记录，实取前纠正。
Action: none
台北 2026-12-27 00:59。审查范围为本机内存接口，不派发现场工作 [C90]。本版取代未通过文证的 PLAN_PC27.md，仅为表头补核对脚本的出处，其余验收内容不变 [C95]。

## 第零步 [C90][C91]
第零步对照派发、旁证、原程序及原说明。原合并验收器允许有保留项，未见推翻行政核收的代码证据，实际类别待另核。指定原造数与本轮小例分开。来源索引及原工具摘要见底单 [C96][C97][C116][C342][C329][C332]。

## 首次运行前定下的脚本与预期 [C95]
下表每一行均用本目录 records/check27.py，SHA-256 d085a9da84b23f3fbd4bbd3719a7a98a0ecd589aaf4de430a3a50d05a80383b6 [C95]。目标是 held27.py、post27.py、C216 原核 [C93][C94][C216]。只为本轮新接口造例。首读的逐窗相等检查不改，手算例按分数给出，独立算法用小例小数点后十二位比较，脚本按固定类别核拒绝 [C17][C95]。

|性质与来源|通过例和预期 [C95]|单字段反例和拒绝点|
|---|---|---|
|A 行政分类 [C116][C342][C93]|退出成功且验收二，样本含重复栏目，只还去重类别|改成验收三，或只改一个栏目为未知，停止|
|B 不看结果分组 [C329][C16][C416][C419]|五折每折十窗。第三切点平手向右，低层共十五窗，固定组二十五窗。换本折速度不动本折切点|只加一列误差，拒绝分组输入|
|C 校准与逐窗复核 [C329][C17][C419]|S 和 N6 各扣同窗校准，原总量差对原 W2，直接扣校准对 W1 和 W4|仅反转 W2 符号须拒，另验整对换臂|
|D 窗数、贡献与 I [C329][C15][C319]|两贡献合回五分之三。主分组 I 为二十一分之二十二，固定组为五分之六，带由同抽重算|只变一格分母须拒，组均当贡献另拒|
|E 回退与 R [C329][C15]|两分组 R 都是五分之二，逐窗回退与加权重构一致|只改回退臂让低组保留修正须拒|
|F 先颗后窗及同抽 [C329][C19][C418]|各窗三颗等权，按原向量抽号独立索引复比两万行，另验两颗、单颗和空名单|只改最后一个抽号须拒，重复键、拼池、伪缺颗分别拒|
|G 原造数前提 [C329][C331][C332]|仅验单颗替身接口，单颗标明，无共用三颗表。实用前另需原两例与同源速度证据|只改名单伪装成交接少一颗应拒。未运行原造数的实用条件留缺|
|H 借菜单差 [C315][C14]|全窗五分之二，可换九分之四，独立两臂精确和，保留缺参照。BBDD 的可换分母为二，空抽留缺带|只换主表原点须拒，缺借菜单列、错位、错掩码分别拒|
|J 补位与同窗 [C28][C130][C201][C216][C225]|C216 原路径与原字节，每颗各折 O 五窗 U 四窗，带符号和为颗次及其三倍，四差和同窗行另按直接索引核，开而零增量仍计|仅用非零增量代替 CG 位须拒，折计数改单项另拒|
|K 同一次缓冲 [C18][C95]|按最终交接名与原数组格式核完整字节，前缀摘要用原头|只改一件字节须拒，旧版混入或错前缀另拒|

首跑输出独占新建在 records/check27.txt。G 的实物前提、速度权源、主表原值与 HELD 实项本轮均未查验。本计划不改变旧验收或用权 [C90][C95]。

SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md 读法依补页执行，原分组与覆盖范围仍有效 [C15][C16]。
SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md 与借菜单另行核对 [C14][C15]。
SUPERSEDED-OK NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP01_SAME_WINDOWS.md 只沿用公式，读法由后续更正 [C130][C201]。

```claims
C90 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_JOINT_AND_POSTJOINT_PC_20261227.md | fe3b7816571baf38fc2182ac7e97d0f029c31c419bb4d96e44c9f07f94466f67
C91 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_JOINT_AND_POSTJOINT_PC_20261227.txt | 17c0b6781a864465edfe36cfa929b9ae9dfc764bba7737fac06d02d171279287
C96 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\records\bind27.py | 3db47e66ce6ffd3789e6cfa3cf47bb33eee8bd3a13e17b49a8a05e83ce88e5e1
C97 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\records\bind27.txt | 7923f455123b2fdd5b3ae94346afe3342103e5e36cd1ad63c327af32f180736f
C116 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92
C342 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_extra42.py | 9bbc897a9018207391198bcdcc905bc16d48f96cb6edf85bc091515c2427dbe0
C329 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_PRESPEC_AGREED_AND_STATIONARY_ADDS_20261226.md | e1f830ebff702ae8708097b10e9b4b8b418e616107bd2215b3920bb439d4fc12
C332 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md | 104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec
C95 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\records\check27.py | d085a9da84b23f3fbd4bbd3719a7a98a0ecd589aaf4de430a3a50d05a80383b6
C93 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\held27.py | c0e581eafe7404965722276309b9125f8b7bbc5b02aa4b150e4d43cc66052575
C94 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C216 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\fallback.py | 409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C16 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md | ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62
C416 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl243_core.py | ffe00148341ee8612e986268d5478116f0e4bbe630a3517702bbe8092921a8f6
C419 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C15 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md | 1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82
C319 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NOTE_COORD_STATIONARY_BEFORE_06_20261226.md | efaa0a8ba0c70e9f6579976e6a38313e9db6d0daddb8bba1923636a654dc9402
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\common41.py | afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38
C418 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\items18_k31.py | 45c0a5914deb4b07ae51ce650e2bfc9fb3de3d5cac198e694effeda62d3fe1e3
C331 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\rehearsal\read54.py | 7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb
C315 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226.md | b396f77a1e747ff8ef125e117463330f8709a9e5e8d9cd7edb02fafa835a6a6d
C14 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP02_DONOR_ROW.md | eecf4388106061f0e83c170106333822b23ad78bafbb2a77c74d810932cf4847
C28 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WOMD_FALLBACK_POSTJOINT_20261226_r2.md | afb6f0f802b2535aaad7eee2654c17f424d8e5b0c759f48ca7c4426d015e535c
C130 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP01_SAME_WINDOWS.md | e0565715d8ac5b6b234dfd9d92b73f0adccf5cfee2524b5f8ced3486ce1ef073
C201 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP02_READING_FIX.md | a19d4276d330ae8247f7c02fdafbda2453ddba6b05bc1627d86b4585e09de910
C225 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\CHECKLIST_FOLD_TOTALS_PC_20261226.md | 69d6919d02eae9a3e71691c13e056e535c6c1c0ae39f9c70ed34d911f4de753e
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
```
