# r2 → r3 修订说明

|生产文件|r2 SHA-256|r3 SHA-256|差异与原因|
|---|---|---|---|
|review_rules.py|222d7f57a146fb09cfa0da20535d1ea9891d68687cba052726ffd413e14ba030|1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505|F4 逐数覆盖、点名清单校验和缺项回显；数值在正文中的匹配共用字形归一，方向和舍入仍使用原算法。|
|commit_gate.py|784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb|784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb|沿用 r2 提交入口。|
|gate_all.py|9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6|9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6|沿用统一入口及冻结件身份核对。|
|new_folder.py|129280f7c362f782da2c552c80e1a79fb989bb672a222da05f994f7b98184f38|129280f7c362f782da2c552c80e1a79fb989bb672a222da05f994f7b98184f38|沿用目录创建与取号。|
|mutation_probe.py|4a6166128ff9f4d9b1a055bb5c62beabade9a8818ab2fba32c7a5595c29ce10c|4a6166128ff9f4d9b1a055bb5c62beabade9a8818ab2fba32c7a5595c29ce10c|沿用故障注入。|
|probe_example.py|89fd5252b8187bf4ace4d91fc8d2698dd9c922481416d20e15d471f58cbe3dc1|89fd5252b8187bf4ace4d91fc8d2698dd9c922481416d20e15d471f58cbe3dc1|沿用合成示例。|
|README_v6.md|8b3ce0ca7e6fdaaf64cfb5f82508661f044efdd30097b59773fd0b5023e5ab90|71b8b0878a4a115a1ce4c154fb06b509adb45f06811c5de56345ac809829d2d9|更新 P2、nonvalue 语法、示例和本轮 A3/C2 实测表。|

完整生产文件差异在 records/production.diff。验收入口沿用 r2：properties.py 只迁移 C3 的五个声明；check_b.py 中受测版本的报告标记从 r2 更新为 r3；新增 check_c.py。迁移逐例见 records/c3_migrations.tsv。
