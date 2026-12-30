# NDPNet 初读绑定与当次成员身份 [C1550][C1551]
Tier 1 - 第三项本机工程，未核发业务 [C1550][C1557]。
Action: none
2026-12-29 14:58 台北。九角色无需另补历史签收。先以独立原锁、签定名单和无标签范围核全，再取同次身份，原读入仍在同一计量内逐件比对。独立计数来源及原域部署尚未证实 [C4038][C5800][C1550][C1555][C1321][C6429]。

## 0 第零步与替代范围 [C1552][C1553]
相邻回执、填时后正文、第七版两技能、纪律 v4、本岗十六项及沿用十项均符。负责人原答和新令明确允许当次核身份。旧交接第一节的独立身份不要求历史文件号，原 WIRE 先有独立依据的要求在当次元数据核对后、开内容前兑现。未见与本次工程相反的原证 [C13][C27][C1800][C4038][C5800][C6429][C6640][C6696][C1537][C1550][C1553]。

## 1 最短接法 [C1555][C6714]
- 原岗在同一次授权、身份保护和不可变目录锁下，核原程序、名单和独立来源。原两份行政缓冲经 pair_n2.pair 得 paired。reference 用原首读绑定，landing_pin 和 locks 取独立核准的原锁。禁止从待核文件生成期待值。listed 为已鉴别的当次名单投影，含 epoch、request_sha、reference、reference_sha、landing、landing_sha、observer、files 和 proofs。每件 files 只需 path 和 sha256。证明按原接口提供，不能因摘要相同自行填无标签。任何混存或未证在进入前停 [C709][C711][C1247][C1248][C1249][C1550][C1555]。
- 受托端将 J 绑定为 C6714。按下列函数在内存衔接。parents 逐角色给已核目录绝对名和在持目录描述符。先核整组，之后对每件仅作不跟随末级链接的元数据查询。返回的 w 只在原域流转，当次原岗将四元身份并入待核控制，独立复核其余字段、时限、预算和同代分配，不得把 w 同时充当授权来源。原接口、独立签发和准入检查不省略 [C1227][C1555][C6714][C6196]。
```python
w = first_use.project(J, paired=paired, reference=reference,
    landing_pin=landing_pin, locks=locks, listed=listed, epoch=epoch,
    metadata=lambda role, path: first_use.held_stat(parents, role, path))
first_use.compare(J, control, w, terms, epoch, last_check_ns)
```
- native、cache、features 对首读三个锁。三份清单对原交接和首读绑定，含来源表、内嵌回执及读回。三条流对首读和落地同颗摘要。每次打开原程序对同一只读柄核当前四元身份，关前再核。表与清单核同一缓冲，流在同一柄核全摘要后回卷读取。不得预开内容。目录和名字保护须保持至子端读完，无法保持则停 [C6250][C1227][C1246][C1248][C6283][C1555]。

## 2 仍缺的实际条件 [C1321][C1323][C1550]
原域控制能在同次提供已锁目录映射、元数据及实际部署回读。普通件已安装，五件位置沿原清单，由原保管方以独立五锁及实际字节核 overlay，再由原控制提供部署核回。本轮没有五件写入权，未证实其已安装。观察位置须另由受托控制在同次给出并保护，未从普通程序推定位置 [C1228][C6340][C6696][C6714][C1550]。
独立观察已有 observer.Projection.push 接鉴别和原子发布。缺同代独立事件产生端、完整子树计数覆盖及同步部署证据。原控制只有接入真实的独立来源后才能在同次提供有效投影。预填、工作者自计、元数据次数及资源采样均不能替代开闭及四类外部计数。未证不准入 [C1227][C1246][C1321][C1323][C6429]。
唯一父仍用 parent_inproc.enter，三件不落盘，工作者不改。实际控制、当班代号和现场用途仍须另核 [C6676][C6677][C6688][C1550]。

## 3 验收、前提和扫描 [C1554][C1556][C1557]
无历史身份的人工九件通过原 members。五种范围或锁错误均在元数据回调前拒绝，四种身份或长度错误也按计划拒绝。仅验新增衔接，人工回调未执行现场系统调用，未重测旧程序或建号 [C1554][C1555][C1556][C1557][C6715][C6717]。
本会话自扫本轮十条命令及脚本，分组前提、背景和工具见登记，原样输出见扫描件。本单无远端记录 [C1558][C1559][C1560][C1561][C1562]。

```claims
C711 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n2\owner_n2.py | 6ac8c9676f912fcf08d5fc32078f57c3082d7e8d2271612f61a2edacd1ffab55
C1537 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\CLAIMS_HANDOFF_ND_READY2.txt | 18592c6b3415e7b903266a07f1e4f3a4fd10e47548f2b00b01c38c7b077b5f66
C1550 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_HANDOFF_BOUNDARIES_29O.md | 5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23
C1551 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt | 8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054
C1552 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\zero_l.ps1 | 8d6fe110eda99ea02e06ee57d09ba0fa3a72f25548f32bf943bc69051a21f310
C1553 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\records\zero_l.txt | 26bc4487e9cb5df8a144f420fbb3b1ea53c99d5929b3ca2bef2a6453e172e2a8
C1554 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\PLAN_L.txt | a0b1ec31a37cae033debf6bb802ab1c739c4d2559d085baaf0115de205e3e2f9
C1555 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\first_use.py | f48a49d26ff641c05a88c7fa40639ce6952bb8d57ac0283e82d6ecbaf848df93
C1556 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\check_l.py | 769a7da12438ac63b3f7db140d958081dc4e0df2809238ac2f60f705de18257a
C1557 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\records\check_l.txt | 22ec146943e6b3c97d23fc87df82d043aa8de3b53ba6fbeb3bf177cc1f27b6a3
C1558 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\records\prefix.json | ed55203447f4990d9148a6ead2dc2254dfa0193d7294ae335623c39b55afba09
C1559 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\records\c0.jsonl | 2048b00b88a7c81a7dc694685948741a9cf310a1335b5ebb38a23b43eb20f3db
C1560 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\records\register.txt | 468e6240ae76704cce6a5b96f8b4e9ce334ea3fc072660d3256c1244ce7714a9
C1561 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\scan_l.py | e8292aea7c3ce7c65de7fc1c98602df0b68934dec799bc1f0de3f7a1db43c95a
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C6196 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BUDGET_29N.md | 60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945
C6340 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AUDIT_29O.md | a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13
C6429 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\WIRE.txt | c91c6b46e02d1958c8a5b73a25426dddbcf7e2c4f54b34bde9c54d886aaaf380
C6640 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PRIVATE_CONTROL_READY_29O.md | 2671b80d67d47afe6bd5e5c4cb4b59d8f718ad99d54d5a11cdb08cdd67cdb283
C6676 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\parent_inproc.py | f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d
C6677 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\LOAD_AND_CHARGE.txt | 35f1bf07dd6d1cbfd602e56b137d3e55d1314d3070322946ef0ac0296e813986
C6688 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\HANDOFF_READY2.md | 6043648ac2f9b28a8b279b97b836729cf8b12a2ed64fb9e3097c9b2963da69e1
C6696 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\HANDOFF_ND_READY2.md | 0983a3ae023033d7871246f6ca70226d66064eac10b703b57389f602a29eb412
C6714 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\join2.py | 4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b
C6715 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\records\check2.txt | fa17f11e06037313c29e9fbf5e055753456fe0dbf4064cd52841749604b895d0
C6717 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_pair_ports29o.txt | cc35cee1738d2ab8f924b93c4c86c94c6e040f9d58cebea9408b7274c16681fe
C6250 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\REQUEST_NDP_BATCH_29N.json | 3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494
C1246 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\keeper_n.py | a6db6c096278135490d5f0cc44ba473e92680b0c5163aa355442c65d0d79b626
C1247 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\assemble.py | 3de7dee16c38a32422068051385da8714239ddebf6a670e097f3ade31feeb346
C1248 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\CHECKLIST.tsv | ab0b8bcf227f906cdf14cded327aaa90ebf6e801ebbe4e5345ad20388c344cc0
C1249 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ISSUER_INTERFACE.json | 00f638888cf9d24f8876aa2fb6dcd7acf8b4a4170276ba65651eeaf82e3f5121
C1227 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\issuer_candidate.py | 4b219499e111cf62e043918208f0f68441683cef0d4bf4a33d503b6a8e2f1d23
C1228 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\control.py | ba79cda570e753407b66a2b352103355eb7e8ca3a9953aa4a2bb3a39125c25f2
C6283 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\owner_bridge.py | 737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a
C1321 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\observer.py | 68a366336a44d47c74c0bed6ad95b591e508f6bee6ff93488256895945655d7b
C1323 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\install_ready\records\check_ob.txt | 584101a43c3352fd1f9f9d87f42339376441f6b659193eb84a798c823aef05f7
C709 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n2\pair_n2.py | 5ff22d480f47b4e401c5824cfb3da12a5e246adba3f615f4d7970f76bf1771c0
C1562 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\landing_o\records\scan_l.txt | 13ded469ff2bc88bb3b54ae1063bf43596d8627650b22a9b6712ddf719db02a6
```
