# MTR WOMD 借菜单补页 02 的核收及合并后交接 [C01][C03][C19]

Tier 1 - 核收的是补页和字段证据。把两个不同窗集或两条区间端点相减会改变结论；保留原记录和配对定义，发现差异先停报 [C01][C10][C51][N01]。
Action: none
台北 2026-12-26 22:06。负责人同意增加这项配对差，原页、补页 01 与本页合读。06 开标签为 20:32:27，补页 02 写于 21:51，在该次打开之后。作者说明当时未见读数。单列本补页的真实时序，不把低速原页的事前时点套用到此行。首读、登记终点、后两颗及合并顺序均不改 [C01][C03][C05][C09][C10][C14][C19][C52][C53]。

## 工程排期与范围 [C01][C09][C52][N01]

交 241 原保管岗。先履行续单和连续值守，三颗流程完成、核过合并退出与行政验收、正式可用名单和各颗交接后，再同低速汇总一批办理。先以 06 前造数走通，脚本、人工算例和核对件交统筹审，不让此项占用首读。此件不发实取令，不打开封存记录，不重读标签、重训、改原脚本或启动新臂 [C01][C09][C10][C52][C53][C116][N01]。

1. 全部窗和全部可替换窗各一行。只用正式可用颗，至少两颗给合并值，一颗注明单颗，无可用颗则缺。按同一原窗序及身份核对 F_statistics 的 S|F0 与 Sdonor|F0 总改善、单位及 F_acted 的 replaceable。核可用颗的窗序、掩码逐键相同。可用颗缺项、错序、错掩码或不一致均停报，不丢窗或另挑颗。第二行不按是否出手、是否有供体再筛。未替换时两臂各沿原总量，不能把其中一臂的总量直接置零 [C01][C10][C42][C51][C118][C119][N01]。
2. 正号为本窗菜单更好，单位毫米。各窗先配对相减并在可用颗间取等权均值，再在各自窗集等权平均。两行共用原登记的 20000 行场景抽号。每抽按窗在本抽出现次数计，第二行按当抽可替换窗次数作分母。空分母不填零，按原缺失规矩处理，未有规矩报缺。取原 2.5% 和 97.5% 分位，禁用端点之差 [C01][C09][C10][C23][N01]。
3. 核对来源须写清。原八列含 S_S0，没有 Sdonor，也没有可替换窗的两条单臂行。不能声称原八列已有两行。配对差之外，在本次汇总底表分别从两臂原值按同一名单、窗集与权重独立归约，逐行核未舍入的两臂均值之差。全窗 S 再对同口径原主表。两臂的核账可用原浮点值的精确有理数和，禁止用展示值倒推或事后放宽误差。若补页指定的两行另有原表，以同口径原表复核。缺原表的检查明记未证，不以同源计算代称独立交叉验证；不符停报，不增取别表 [C01][C20][C21][C42][C51][C116][C119][N01]。
4. 两臂同选参规则，各自选参，不能写成逐窗选项或门位固定。按全部窗的配对带判方向。全正支持本窗菜单优于借菜单，含零未分清，全负如实列反例。可替换窗单列，不能用它改写全窗结论。此差不辨认原因，不等于事后上界的供体比 [C01][C40][C41][C42][C51][N01]。

SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md 原页及其两补页分工按正文 [C01][C09][C10]。
SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md 原读法仍有效 [C01][C10]。

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP02_DONOR_ROW.md | eecf4388106061f0e83c170106333822b23ad78bafbb2a77c74d810932cf4847
C03 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP02_DONOR_ROW.txt | f98d1259dc7732ea243c846f2b942cc6ac0c01e636a3b8704aef1ae9ade3b0aa
C05 | sha | T5\cl_mainline_owner_20261226\OWNER_CLAIM_DENSETNT_ROW_AND_MTR_ROW_2142_20261226.txt | b487d69bb9f3bfb0375aff466fbc36ac4c3b4a1e9b37c94ae39bb5f28a6fd7b6
C09 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md | ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62
C10 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md | 1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82
C116 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92
C118 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C119 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C14 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_mtr06_completion26.txt | e36a42232c80044d55598069767e24572a64065fe527ba05284cf59047dbba66
C19 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_DONOR_TRANSFERRAL_20261226.txt | c1ddaf679c00cd1e21f35595dba804ab0eb03c24c323c9d2b4fd59673a3b0bac
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\dual.py | 0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\mtr_parent29.py | d3b6f1c37ef4b74a9b8a5236f5b22a8d4c991f140a220a1c1ed90861738bd2e4
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\common41.py | afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl253_core.py | b257d36d25b39739ec431b0573a8361c1cda4973c1afdbfe819011e1c58d44ed
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C42 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C51 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\supp02rows.txt | 54a1eab63a86e2426da5e86fd02b7a36b049f27be108d822055964d65418c803
C52 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_WOMD_AFTER06_20261226.md | 106d0ae25416dd3a3ce7a769106cc55a855f3882c206e983d05ace30594112ff
C53 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_WOMD_AFTER06_20261226.txt | 687bd470af65b1a5e9dd049fde1ac444151ca2f6daa6e341c87fb4828fa517a9
N01 | nocode | 统筹的分工、时序与核算要求，交件不含实际数值或执行许可。
```
