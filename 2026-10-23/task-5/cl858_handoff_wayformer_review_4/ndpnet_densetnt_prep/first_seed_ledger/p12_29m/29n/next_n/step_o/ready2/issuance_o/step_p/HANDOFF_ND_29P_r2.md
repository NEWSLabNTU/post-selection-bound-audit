# P12 NDPNet 原保管岗 29P 当次工程单 [C1600][C1601]
Tier 1 - 本机备审，未填实权 [C1600]。
Action: none
2026-12-29 21:35 台北。观察方接口已备，五件独核和两项开支接入原程序。以下各项都不签发、不占号、不启动 [C1604][C1606][C1608]。

## 0 第零步 [C1602][C1603]
核本单与相邻回执、填时绑定、四组前件与第七版两技能和纪律。原观察端由科研（十一）接，原保管人负责两份源件和五件装配，统筹独核本代控制及分配，未见相反原证。已有安装只覆盖普通件，不延用其号。无需补历史签收，实际退出记录留待原退出时取得 [C7012][C7013][C7014][C7015][C7001][C7026][C7004][C7029][C7019][C7037][C7021][C7039][C6655][C6754][C1600]。

## 1 给科研（十一）的普通接口 [C1604]
接 OBSERVER_PORT_P.txt。已有 Projection.push 接独立验身和同步原子发布。初始空映射须先于 Issued 初始化时的首次快照，随后按真实打开和关闭更新稀疏映射。每次开启前及关闭后即对账，嵌套时不能假定先闭后开。保持至交存尾核及独立退出核验，工作者会复用尚有效的序列，发布端每次须递增 [C1321][C1227][C6363][C6283]。
只给九角色名及原岗受保护映射。独立端覆盖全体子进程、失败、漏记和越权，核未列件、标签调用、预留及用量变化。原成功投影没有失败字段，独立方必须留失败原证、使本次验收失效，不能靠停止更新旧快照代替。发布文件须归工作者 UID 且无组和其他权限，并由独立端保证工作者不能替换或改写。真实来源、同步性与隔离证据尚待独立岗提供，本岗未代造 [C1600][C1604][C1248][C1249][C1321][C1227]。

## 2 原保护边界内的未填调用 [C1606][C1575]
原程序定位如下。P 是 owner_p，K 是 kit_o，J 是 join2，C 是 control，A 是 assemble，L 是 reserve_o。保管人先锁定普通版本和输入来源，统筹给同代原用途、机位、有效期、预算、分配和独立控制绑定，原观察方另给独立证据。原岗按 first_use 当次核身，内容比对仍在一次原读内完成 [C710][C1211][C1214][C1228][C1247][C1575][C6714][C6756][C4620][C1606]。
- 受托独核端在原保护内从 C710 两个原始锁与原版长度、已定控制三元组和原装配依据重建独立预期。reviewer 不接待验五件。先给独立 issuer_pin，再由装配端 K.compose。对方按独立预期比较原两件及三件派生的摘要和确切长度，逐项不超过事前上限。审批权仍在受托方，程序输出不是签名。只允许日后另令在原域重建 [C7001][C710][C1247][C1228][C1606]。
- 新令须明确安装用途、新索引、受托端、实参全绑定、原输入和控制覆盖、观察责任、同代额度及期限。以下参数均未赋实值，原有密封参数逐项沿 C7001。由统筹在同一分配锁中独核所有参数及净增，再由原保管人独立核一次用途与撤回情况。未授权不得调用安装 [C1600][C7001][C6340][C6429]。
```python
expected = P.reviewer(K,C,A,loader=loader,bill=bill,source_sizes=source_sizes,  # 独核端按原锁及可信构造生成预期 [C1606][C710][C1228][C1247]
                      approved_trust=approved_trust)
approved_fields = P.approve_fields(K.slots(bill),expected,proposed,caps)  # 核五项版本、长度和上限 [C1606][C1575]
rows = P.bounds(K,bill,unit=unit,caps=caps,grant_cap=grant_cap,
                control_extra=control_extra,private_extra=private_extra,
                control_reflected=control_reflected,private_reflected=private_reflected)
offer = L.offer(desk,admin,base,unit=unit,directory_and_metadata_bytes=dir_meta,
                max_decimal_digits=width,**rows)
candidate,gross = P.preissue(K,J,sealed=sealed,verified_rows=rows,
    approved_names=K.slots(bill),approved_fields=approved_fields,
    approved_trust=approved_trust,approved_epoch=epoch,approved_index=index,
    approved_parent=parent_map)
entry_pair = K.install_once(C,J,committed_growth=gross,**sealed)
```
- 预算可以按事前上限先算，实占和控制必须同代。原保管端待独立核准、锁住域并核销后才可执行末行。原程序核既装普通树、按五个预留位排他新增并逐件读回。真实原控制位置及其保护和交付通道须另经原岗确认。本轮未调。后续业务另令，保持 parent_inproc.enter 单层调用，既有终态不作安装前提 [C1600][C1228][C1575][C6676][C6626][C6614]。

## 3 实额边界与验收 [C7004][C4627]
按同卷核实粒度逐文件向上取整。控制项含授权原件上限与三个各至多 65536 字节的观察版本，限单写单读、串行原子替换且无额外积压。私域项含逐件受限的五件。两项各加独立的额外峰值字节与节点，覆盖目录、元数据、失败留存、临时重叠、日志及控制部署等未另计开支。每项均报物理峰值、已体现字节、节点峰值、已体现节点。同一成本只算一次。sealed 中 extra 取两项额外峰值之和，不含原行政标记。gross 仅用于逐件核对，不能再加到 Offer [C6714][C1575][C1606][C4627]。
逐维取行政底额 67108864 字节和 64 节点与行政标记加其他控制净增的较大值，再加其他私域净增。既装普通件和已记承诺不重复扣。缺同代分配粒度、独立逐件上限、实际额外开支或可信已体现量时无法确定现场实额，不用算例代填。当前未测现场 [C4599][C4620][C4627][C1608][C1600]。
仅验新增比较与开支转换。五种身份或长度错误、三种开支错误均按预期拒绝。实际两件、派生重建、实权、写入、独立事件及现场执行均未验。原验收未重跑 [C1577][C1605][C1606][C1607][C1608]。
## 4 前提及扫描 [C1609][C1613]
本会话自扫主线十三条命令及脚本。原样输出、逐组前提与工具见登记。无本轮远端命令 [C1609][C1610][C1611][C1612][C1613]。

```claims
C6714 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\join2.py | 4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b
C6754 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\HANDOFF_FIRST_USE.md | 8a296ebc388a60bb3a8741d545592869c8a88edbd68df4a9d8d2cd77c8c1f0db
C6756 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\first_use.py | f48a49d26ff641c05a88c7fa40639ce6952bb8d57ac0283e82d6ecbaf848df93
C6283 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\owner_bridge.py | 737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a
C6626 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\PARENT_ONLY.tsv | 48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9
C4599 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\admin_charge.py | c9c6a5366b9a2d1e095a918b0a7951c7b9696e34848fd2351e9ab8214bb82047
C4620 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\reserve_o.py | d04b4fddff03aaf9127b42379cfff1c5306652e894babef2c782f9c3459fa328
C4627 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\ALLOCATION_O.txt | 8cec0c203180113e8a1c6424280cebe5e1e97e44cc9f06429ae08965a1398df3
C6614 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\desk_o.py | 89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926
C1600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_CONTACT_29P.md | dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7
C1601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_CONTACT_29P.txt | 1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a
C1602 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\zero_p.py | 8fadd7bc67d3f6a6a5596a4efd62a752efc32017532801374d2f0c3729ae0749
C1603 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\records\zero_p.txt | 9060cfec038b9f578ebc3769f6d24045b27826174f3397209f8c3f0b08928971
C1604 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\OBSERVER_PORT_P.txt | 6863a6f68fcd58e937277eee7f51d65d626a14c99d216d2f729a0e77fa573c89
C1605 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\PLAN_P.txt | 31e157d2c8c69d4dbb3920872ed2bf0656ca51fa699e60730963f05726644c28
C1606 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\owner_p.py | 09170a423a17b16e11e3c6c8c8cc8c81d3c489299069e99b96e8f6d32564c00a
C1607 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\check_p.py | 745a7521c1f932de54ce4cb0c1b244afb2fe15c421ae2981fab9a2a1040b6488
C1608 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\records\check_p.txt | 83b273feb73c80e050708f0a25e70ee7179c832213e5c699674050034c0b0e23
C1609 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\records\register.txt | 53ae86c597dda8099d9df3d7d829c7c1ca13ba8ada810e6f42c19c886cbbe6cf
C1610 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\records\cmd0.jsonl | 3231efdc3aec5e5921fd5206ccad3c2ae4739aacc822763b4af38a5a11a36e29
C1611 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\records\cmd1.jsonl | c81b07eb55f4e8080b1a00cd895eecb04e104b20b4c98f5db80cd33a3b1ab141
C1612 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\scan_p.py | 3acd8edc46bae2bdb390a12d646a74aec3dbd8d4815646f1058342098b18852c
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7001 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\HANDOFF_ND_KIT_r2.md | 239aa6203827aa6709b194d3b9e0302fd83bec8257089781b9fe3994b63f4663
C7026 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\CLAIMS_HANDOFF_ND_KIT_r2.txt | 8e36a20e53d2f6efc8aa7563c21c0c1503b9319fda2870496384e8b5edf28f45
C7004 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\HANDOFF_BOUND.md | 0f19a35ab0f14792c9e8fd3d235b429750eb93799f29f479ef8db67c72f6d440
C7029 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\CLAIMS_HANDOFF_BOUND.txt | 36e3c296db5d76eb832846a07d4cb27b32eeeb8daa6efc8f448365ac2c233663
C7019 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_ND_ORIGINAL_KIT_29O.md | f58e97f7b918c26d284e2c517f5d90d2197a2ae2678b2760c67f6f6ced2380b3
C7037 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_ND_ORIGINAL_KIT_29O.txt | 8cba639f3c6c489490ccc0d6640a0d4c99b38e4a9ab7b39a3086861944a6c483
C7021 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_LANDING_PORT_29O.md | e05909e8759366dbe0ce07905695242b4da26950921ca11a80ec93a71226db6f
C7039 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_LANDING_PORT_29O.txt | 47c183e670a46a58fadd64a25cf0156cd554f4673e1ffa50b6c4a026749384ad
C710 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n2\load_n2.py | fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7
C1211 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\SOFTWARE.tsv | 8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790
C1214 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\software.py | cf3cf1619907ab587661d555ebf78f4cf19caec0dd6967811415e30b8ae7bc82
C1227 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\issuer_candidate.py | 4b219499e111cf62e043918208f0f68441683cef0d4bf4a33d503b6a8e2f1d23
C1228 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\control.py | ba79cda570e753407b66a2b352103355eb7e8ca3a9953aa4a2bb3a39125c25f2
C1247 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\assemble.py | 3de7dee16c38a32422068051385da8714239ddebf6a670e097f3ade31feeb346
C1248 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\CHECKLIST.tsv | ab0b8bcf227f906cdf14cded327aaa90ebf6e801ebbe4e5345ad20388c344cc0
C1249 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ISSUER_INTERFACE.json | 00f638888cf9d24f8876aa2fb6dcd7acf8b4a4170276ba65651eeaf82e3f5121
C1321 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\observer.py | 68a366336a44d47c74c0bed6ad95b591e508f6bee6ff93488256895945655d7b
C1575 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\kit_o.py | d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b
C1577 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\records\check_i.txt | 148429c34cab8171c0928985344997a10eb6e723e81fb494425340b9b3122812
C6250 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\REQUEST_NDP_BATCH_29N.json | 3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494
C6340 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AUDIT_29O.md | a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13
C6363 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\keeper_n.py | a6db6c096278135490d5f0cc44ba473e92680b0c5163aa355442c65d0d79b626
C6429 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\WIRE.txt | c91c6b46e02d1958c8a5b73a25426dddbcf7e2c4f54b34bde9c54d886aaaf380
C6655 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\RECEIPT_ND_SW01.md | b83e69d7d716681d54b239f34e63b7cfcc23261a8ee7e7274bb9657df94d2c6a
C6676 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\parent_inproc.py | f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d
C6696 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\HANDOFF_ND_READY2.md | 0983a3ae023033d7871246f6ca70226d66064eac10b703b57389f602a29eb412
C1613 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\records\scan_p.txt | 826ade8e0fae49fa9506df88da5426c32d5253af8193755bedcabf4e334b3cf8
```
