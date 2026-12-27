# MTR WOMD 同口径第二版　仅本机自造验收计划 [C1400][C1402]

Tier 1 - 错列、抽号不一致、漏扣校准或少算一行会改变主对照。三项分别验收 [C1226][C1402]。
Action: none
台北 2026-12-27 13:54。第零步及首份清点沿已交原文和相邻凭据，派发顺序与负责人原答相符，未见反证。仅新目录，禁站点、原件与真实计量。先交全窗首行，再验余表 [C1417][C1418][C1407][C1409][C1411][C1264]。

## 三条性质与一项清点保护 [C1402]

1. records/check_first27.py　435968923cf86643dd67b5c186429e95eba001c7190964cf4445f68a288cc7a4。以三颗自造原序、非恒定 W2、原抽号和原写表函数生成参照。预期各颗及联合 W2 点、下端、上端逐位相等，全窗 S 减 CG 普通带与直接按抽号展开的同窗差相等。各反例独立只换一个字段，互换 S 与 N6 列映射并派生模拟摘要应报 W2-columns，换最后一个抽号应报 matrix-order，联合上端偏一位应报 W2-bits [C1425][C1424][C1423][C17][C19][C21][C335][C1252][C505][C13004][C13043][C1226]。
2. records/check_table27.py　2dd257df02b07c5facb2e0a24677b11653e540ace32311734d0105ae1f46ad3d。非零校准的同窗手例，预期 S 及十臂相对原生和校准的均值分别还原，出手计数跟原位，上界和均值之比分起点。只以 CG 总量替换增量应报 increment [C1426][C1424][C17][C18][C1248][C1226]。
3. records/check_table27.py　2dd257df02b07c5facb2e0a24677b11653e540ace32311734d0105ae1f46ad3d。全窗和本格可换两套支持，预期完整表十行，少一个来源明列缺项并覆盖其余九行，逐行同窗差、普通带、同时带和各族临界值等于独立按次数展开的结果，单列 CG。十行表只把临界值换成九行值应报 family-critical [C1426][C1424][C19][C13004][C13043][C1226]。
- 清点保护防止汇总错批。records/check_first27.py　435968923cf86643dd67b5c186429e95eba001c7190964cf4445f68a288cc7a4。四份仿真汇总及行政结构各取一次，收件只见预定结构。只换关联主表摘要应报 main，读取止于第二件。仿真仅内存，不走包装器，不发票 [C1425][C1420][C1421][C1422][C116][C1270][C1271][C1273][C1210][C1211]。

## 前提、范围与扫描 [C1417]

脚本均相对本计划目录。计划填时后固定摘要。第一项及清点用同一验收脚本，第二、三项共用另一脚本并在其首跑前另固化余表候选摘要。计划仅覆盖本机正反例，无真实对表结论。原前提单和命令扫描见附件，新增本计划、上列候选与两验收脚本属本机工具，随后按本会话实录补足扫描 [C1413][C1414][C1415][C1416][C1420][C1421][C1422][C1423][C1424][C1425][C1426]。

```claims
C1400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\START_INVENTORY_S_CG_20261227.md | 966a0dd8a86142ae499977a00f750bc46ffbd931dc789149ebc2f8d36929d5fa
C1402 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_SAME_SCOPE_R2_20261227.md | cc6ae07b35154a18c275a56a91fa9931796a4736d0fbc0c6e1fa07947f7dc41c
C1226 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2.md | cda05daec3f06fc9a05c12d8736c72285211e865aba463a227414f7f5cf5e9cf
C1417 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\INVENTORY_SCOPE_FIRST.md | 07e428256232530d2aacbf5aee0c3bf8de930e59959f0faa671df0a8bd10e251
C1418 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\CLAIMS_INVENTORY_SCOPE_FIRST.txt | 0229245004277e03db533de55eacc45deaa4506eac295eb170a367e5c12f8dfb
C1407 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\zero_scope.txt | 901ad4ca664e0d8dca08a244924ac804f1ca0d99f8f4df777dd6d4fad5518182
C1409 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\scope_sources.txt | 8f56e953200a69623129862da455aca42ec679f2b2f7814814661b9ac9fd3000
C1411 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\desk_zero.txt | 9443562c8a88f462daa04e5504ac588d3a0b5a5d6eefa2f9e4c92b529c83fdc3
C1264 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_S_CG_PRIORITY_20261227.json | 396d5f8bdcb0f6e7e1f47c715950efb5a885a8e147c152dd25875f31ff6932fa
C1425 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\check_first27.py | 435968923cf86643dd67b5c186429e95eba001c7190964cf4445f68a288cc7a4
C1424 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\fixture27.py | 1ff77d096cf6cbf8844a19021aaf36b74965e55b4cb38d189dd6cdc585f4e484
C1423 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\first27.py | 120435523ed9eee2d7087b3ffc4fc154968afc3a5e0573e4ad14f164a3ed0996
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\common41.py | afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\mtr_parent29.py | d3b6f1c37ef4b74a9b8a5236f5b22a8d4c991f140a220a1c1ed90861738bd2e4
C335 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\dual.py | 0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e
C1252 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\joint.py | 88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14
C505 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af
C13004 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C13043 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C1426 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\check_table27.py | 2dd257df02b07c5facb2e0a24677b11653e540ace32311734d0105ae1f46ad3d
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C1248 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\kept43.py | f1ac120dd84a2f44752141db7d7b0a8a3c21d1467cd61e85d30512eccec0668f
C1420 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\inventory27.py | eacd605c7e4dfee3805a9ffcc3c2c13bc85957ae3d67c99e901ebad2cbacaaa3
C1421 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\inventory27.request | 1414b4b7abf965135f898662f93c107cb64c22371485dd6d60a3727b2af20da7
C1422 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\receive27.py | fbbadd11f7cd22340f45d01b0cacb187df8bfceb5f7af2fa93ad24ff942d0dd3
C116 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92
C1270 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\mtr_sink40.py | 711fcaa7b14664335e8112d39c1885d853643e866ea68ac3fb6309ac5089874b
C1271 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fields31.py | 9afe86357372a422dd013dca13798efc6e5d9b4ae5d1f3ebab5d214d6af74649
C1273 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\TABLE_NAMES31.txt | b522eeaf1a17f8fd7099d1b33296f46ead9ba06c8af8e47efcb126f0ba948b66
C1210 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12746_10.4.42.241\meta.json | 42f9e408f21f82ec2a34db6d4177a4a0c4c4e157b88f2f5598d233f645eeba99
C1211 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_MAIN_AFTER_RESTORE_20261227.md | 05d3dbb169471eb3abbff85e245c2414996c687bf017aafd8eed63d5ec70f35a
C1413 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\scan_inventory.py | 4649249922b2565a35eea89d980e575ebb71d75a93454eec3ae4640fa50b1bec
C1414 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\scan_inventory.txt | 67d1ec2f1ca2f7b228a17b3d280b86ad3c0862d364f1acec865a6a0a22f6396b
C1415 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\premises_inventory.tsv | 4c459acc767a7bec8351a81f20198286d5233a6b02498d4270fb28db9c2f6f3e
C1416 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\same_scope_r2_pc_1227\records\calls_inventory.tsv | 3bb74ab634c9c0136449c0bc7e505cf440edda22fc800605d97a011249531e18
```
