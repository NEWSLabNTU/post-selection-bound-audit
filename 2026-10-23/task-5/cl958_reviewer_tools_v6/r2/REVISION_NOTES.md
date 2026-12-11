# CL958 v6 r2 修订说明

补充 03 指定的三处修订在本目录交付。下表列出每个生产文件的前后身份；完整文本差异在 records/production.diff。

|文件|原版 SHA-256|修订版 SHA-256|原因|
|---|---|---|---|
|new_folder.py|8c0f28c0deb328b00233344817506da888e43714a27e26b5c7d3763e4b76f434|129280f7c362f782da2c552c80e1a79fb989bb672a222da05f994f7b98184f38|F1 replaces the removable lock with exclusive target mkdir and number readback; default T5 is adjusted for r2.|
|review_rules.py|cb3cca411d474d7b95c304e70c3aa627601fa6679ab064f71aaccd711e6b4dcd|222d7f57a146fb09cfa0da20535d1ea9891d68687cba052726ffd413e14ba030|F2 limits P3 on headings and the specified owner phrases. F3 parses nonacceptance, prints its reason, and applies it only to the first P11 requirement.|
|commit_gate.py|aa980c6b32780f2d0a95f80d6cfb52b7d04775cd70eb56b0c624c9fd462d9dfd|784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb|F3 excludes nonacceptance from the legacy code-assertion exemption.|
|gate_all.py|e2c5f1eafecc4b81cfea34694c2a1e41f99f6e6b8b7743fce1ef29275ad3f7e6|9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6|Locate the existing checkers in T5 from one additional nesting level.|
|mutation_probe.py|4a6166128ff9f4d9b1a055bb5c62beabade9a8818ab2fba32c7a5595c29ce10c|4a6166128ff9f4d9b1a055bb5c62beabade9a8818ab2fba32c7a5595c29ce10c|Unchanged mutation template.|
|probe_example.py|89fd5252b8187bf4ace4d91fc8d2698dd9c922481416d20e15d471f58cbe3dc1|89fd5252b8187bf4ace4d91fc8d2698dd9c922481416d20e15d471f58cbe3dc1|Unchanged synthetic example.|
|README_v6.md|ae44b35625e4f8f3cb587ccfff6f3157808c1c279631cf9b5dbedbaec214a55d|8b3ce0ca7e6fdaaf64cfb5f82508661f044efdd30097b59773fd0b5023e5ab90|Documents F1–F3, revised paths, B2 measurements and readback limitations.|

A1–A7 保留首版判据；common.py、legacy.py 适配目录层级，corpus.py 的 A4 输入取首版已交付的十份全文副本。其余原测试入口、properties.py、补充 02 的包装器沿用。B1–B4 在 check_b.py；另见验收计划。
