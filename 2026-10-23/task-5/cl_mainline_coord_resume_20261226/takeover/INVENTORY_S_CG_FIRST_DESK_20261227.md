# MTR WOMD 全窗 S 减 CG 优先清点 · 统筹本机核对 [C1264][C1265]

Tier 1 - 将不同对照或分母的带错报为主对照会改变结论。这里只核产生与接收程序，核不到的留缺 [C1226][C1254]。
Action: none
台北 2026-12-27 13:42。研究规范第 07 版。首项交付须同时列全部窗 S(F0) 减 CG(F0) 的点值、配对 95% 下端与上端。当前未核到这三项同口径的成套交付，不能以两个单臂区间相减代填。本清点不含研究数值，未重新打开受限件或接站 [C13][C27][C1254][C1264][C1275]。

| 查什么 [C1226] | 本机证据 [C1254] | 交付判断 [C1264] |
|---|---|---|
| 全窗 S 减 CG [C1264] | post27.py 第 271–299 行逐颗同窗作差再平均。full_D 只写全窗点，组带、组间差带及回退带各有自己的对象 [C505] | 有点的计算路径，未见全窗直接配对带的交付路径。此处没有读取点值 [C505][C1254] |
| 已交 F 主表与原补表 [C1225] | 主表八列取 decomposition，W2 是 S 减 N6。补表取 W2 和出手分解。证书 C 对 F 只用原四端点 [C21][C335][C17][C1250][C18] | 留原 W2 点及上下端作逐位校验，不能改名充当 S 减 CG。证书 C 和修正 CG 分列 [C1252][C335][C1226] |
| 其他同批汇总 [C116][C1270] | 联合统计的每颗表由 fields31.record 写出。check_statistics31 的应有字段表含 H、Hcomb、Hdel，不列 CG 配对项。端点另有末帧误差和自己的抽样数 [C1271][C1272][C1273][C1274] | 应有字段表不是实物全清单。先查原域实际臂、支持、带和抽号。若 H 口径相符可复用，不能只凭名称认定。端点不代全轨迹 [C1226][C1272][C1274] |
| 缺项来源 [C1254] | 通过门的正式 F_statistics 可存 S、CG、N6 和校准总改善，F_acted 可存出手与可换位，F_product 可存 W2。核同颗、同序、同一批次后才可用 [C17][C18][C505] | 若实核缺带，保留全部窗和原过门颗顺序，同一抽号配对。先对回原表 W2 三值。无需速度或新标签，不以减两条边际带替代 [C19][C1252][C335][C1254] |

原 241 保管岗已独立接办，目标台北 13:50 前交首份清点。未获实际清点或补算出口前，不能把目标时点当作数值交付时间。十臂和可换窗表按原第二版另列，不挡全窗首行 [C1226][C1265][C1266][C1275]。

前单于 11:16 停报，合成目录重复斜线，先触发 stage 而未到 missing-position。原调度把对照表排在其后，统筹未及时拆开。现速度仍停，独立排期已发。核收的仅为停报及原岗本次接办确认，未改原检查、未发实读令 [C1256][C1260][C1261][C1262][C1263][C1265][C1275]。

```claims
C116 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92
C1225 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\main_held_pc_1227\records\receipt_restore241.txt | 0940bfa6c43a00576d6f33de71f32591e3a603ecc77ad0b141a8812ed8c9b3fe
C1226 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2.md | cda05daec3f06fc9a05c12d8736c72285211e865aba463a227414f7f5cf5e9cf
C1250 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\paper29.py | 743418030a7118b3b44f916201a531bca2f808f39456aea5ae4ef37e7c400bba
C1252 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\joint.py | 88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14
C1254 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_SAME_SCOPE_R2_20261227.md | cc6ae07b35154a18c275a56a91fa9931796a4736d0fbc0c6e1fa07947f7dc41c
C1256 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scope_r2_queue27.json | 8cc5b7d18f7bff44c5cc0fcb5a4ab1fe6d75bcff2bffc9df91eae4211a448ffc
C1260 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\STOP_CUSTODY_FIRST.md | 50e29a430c02f0b46dd61364aca64fbd4f5b3e7655964db7d69391005845de3d
C1261 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\CLAIMS_STOP_CUSTODY_FIRST.txt | 370dd922d62fa07f0262530d3183ba8eaef87687843aa9fd1a7886a5ed7a8a8a
C1262 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\records\check_custody.txt | 67afdd6a7320ba1bb8a47c982a1a08956c76915ffcda0b105ff9909866f1fc64
C1263 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\speed_custody_pc_1227\records\first_raw.txt | 726f01ee84c75e903d767421ba3c22e80f46124ff30a4040508f221894b48672
C1264 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_S_CG_PRIORITY_20261227.json | 396d5f8bdcb0f6e7e1f47c715950efb5a885a8e147c152dd25875f31ff6932fa
C1265 | sha | T5\cl_mainline_coord_resume_20261226\takeover\START_INVENTORY_S_CG_20261227.md | 966a0dd8a86142ae499977a00f750bc46ffbd931dc789149ebc2f8d36929d5fa
C1266 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_START_INVENTORY_S_CG_20261227.txt | af75a58615e570aa19115638099d882aca359603be22b2fc6e6f75638b90d14a
C1270 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\mtr_sink40.py | 711fcaa7b14664335e8112d39c1885d853643e866ea68ac3fb6309ac5089874b
C1271 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fields31.py | 9afe86357372a422dd013dca13798efc6e5d9b4ae5d1f3ebab5d214d6af74649
C1272 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_statistics31.py | b8e171e34b6cf5364dd5328801a6bd03437653ebcdd9bc5c36acdbd20db57646
C1273 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\TABLE_NAMES31.txt | b522eeaf1a17f8fd7099d1b33296f46ead9ba06c8af8e47efcb126f0ba948b66
C1274 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\endpoint40.py | 9d1a7dc59b501e2f78f28a10b7267332e30d3ef4f1d96e9e0f001b5ddd617e73
C1275 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\ack_s_cg_now27.json | b3830d50cf83681060c9f29b60c253b62201d38f759c73594dc501676d24a616
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\common41.py | afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\mtr_parent29.py | d3b6f1c37ef4b74a9b8a5236f5b22a8d4c991f140a220a1c1ed90861738bd2e4
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C335 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\dual.py | 0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e
C505 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
```
