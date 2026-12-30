# 28K 续单　单次投影与分支复用验收计划 [C2500][C2501]

Tier 1 - 原轴和分组依据决定同一批输入能否共用 [C2500][C2502]。
Action: none

## 1　第零步 [C2500][C2501][C2502][C2503][C2504][C2505]

新单和上交两对旁证均核存在、末行、填后绑定和摘要。旧入口第 151、156、172、180 行分别引入 assemble，与续单第 6 行理由一致。旧验收只核原输出，不重做。只在本机用虚构列接一次装配和既有归约，旧件、原式、冲突停点和现场权限不变 [C2441][C2447][C2500][C2502][C2505]。

## 2　首次验收范围 [C2500][C2506][C2507]

同一脚本 cl1329_keyan11/aux_nd_28k_pass/verify_pass.py 及完整 SHA-256 见每行 C2507，接点 one_pass_k.py 见 C2506。测试只用脚本内手例，按既有归约手算。四窗 A 至 D，过关两颗平均 S 为 0、4、8、0，N6 为 0、0、2、6，CG 为 0、3、1、2。中颗未过，逐窗校准非零，nR 为 0、1、3、8。原掩码手例取 C、D 共同，B 其余。同集例须预选，实际同集由原岗核。两抽依次取 D B C B 和 B B A A，均保留重数。故 A25 总差点为 1、两抽各 2，A26 的 S 减 CG 组差为 3/2，A27 的 W2 大减小为负 10，后二者各有一抽空组。比较均精确，原阈值不动 [C1641][C1714][C1937][C1939][C2441][C2502][C2506][C2507]。

每个正例对照所需字段并只取一次外流、每颗行流一次和四行。单改反例用全新独立的虚构源，预取前拒绝应为零次，取流后拒绝不得二取。未授权用途、错批、错键、轴错和持列矛盾均须拒绝。派发仅准此类合成，不能代签勘验 [C1903][C2500][C2506][C2507]。

|性质与脚本 [C2507]|正例及来源 [C2507]|只改一个字段的反例与拒因 [C2507]|
|---|---|---|
|AutoBot 三支同取 verify_pass.py [C2507]|预选同集，三项点与抽按上式，S 真位、N6 代理 [C1714][C1937][C1939][C2441]|来源抽样位置改一处，axis-draws [C2506][C2507]|
|原组独立于层 verify_pass.py [C2507]|无 nR，原掩码让 A25 与 A26 共取，A27 留缺 [C1937][C2441][C2502]|原组批号改异，batch [C2506][C2507]|
|无 S 行 verify_pass.py [C2507]|A25 留缺，原组和层差保留，S 率缺 [C1641][C1937][C2502]|一行键改为未知，bijection [C2441][C2507]|
|单取分解 verify_pass.py [C2507]|只取共同列和 S 行，保留两抽与来源 [C1714][C2441]|允许用途去 A25，purpose [C2506][C2507]|
|单取原组 verify_pass.py [C2507]|只加 CG 与资格，无动作和计数 [C1937][C2441]|来源抽号改一处，axis-draw_ids [C2506][C2507]|
|无原组依据 verify_pass.py [C2507]|即使有计数也只给 A27，A26 留缺 [C1939][C2502]|许可范围去 nR，field-scope [C2506][C2507]|
|NDPNet 双支 verify_pass.py [C2507]|本格直接和分层共流，双原位，同上点和抽 [C1937][C2441]|来源窗序改异，axis-keys [C2506][C2507]|
|Wayformer 双支 verify_pass.py [C2507]|本格直接和分层共流，双代理，同上点和抽 [C1937][C2441]|来源过关向量改一位，axis-passed [C2506][C2507]|

## 3　前提与留存 [C1902][C1903][C2505][C2507][C2508]

计划文证经 gate_k.py 核后，单次运行 verify_pass.py，原始输出 records/verify_pass.txt。前后核六模块和脚本，前提分类、命令扫描及取页后手补随交接。不接站、不读研究件、不执行原批入口、不查其他会话 [C2500][C2502][C2506][C2507][C2508]。

```claims
C1641 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C1714 | sha | T5\cl1329_keyan11\aux_28i_key\aux_i_key.py | 125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd
C1902 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1903 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1937 | sha | T5\cl1329_keyan11\aux_nd_28j\cells_j.py | 8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825
C1939 | sha | T5\cl1329_keyan11\aux_nd_28j\reuse_j.py | 1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0
C2441 | sha | T5\cl1329_keyan11\aux_nd_28k\cell_k.py | 3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea
C2447 | sha | T5\cl1329_keyan11\aux_nd_28k\records\verify_k.txt | 5a704536c42ece793108e07ce9192c9bd05c581c0f819def34decb620a5dad02
C2500 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.md | 48bf9338a01895eaa76919d51a688041c62e47113d912d174bc5ee71090e13ed
C2501 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.txt | ea3e3c3fe5ab5655b29f939c20b1d88bd60d96900e46bd08a0167f55235f800c
C2502 | sha | T5\cl1329_keyan11\aux_nd_28k\HANDOFF_AUX_K.md | bdee24b47dde9b3a257b2e7ed512529ae139b55e8fdceaacc21a0db0fb3744ec
C2503 | sha | T5\cl1329_keyan11\aux_nd_28k\CLAIMS_HANDOFF_AUX_K.txt | 62580952442ee52e3f7b46452de4bfe8f87e125db12955c8d96b16c54bbbc623
C2504 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\zero_pass.py | 00771a5e93a2fdc1502b92d43cd1b24019ae6c35bead9553b6fcd24322f31810
C2505 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\records\zero_pass.txt | 097043216796b7fe9e9f8d09ba3415689d49284c36358c14b296b7cbf768ee31
C2506 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\one_pass_k.py | fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c
C2507 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\verify_pass.py | 5517802468d49b60e9a99adfafb94585bda547e19cad1c545b0e7aa877c45a75
C2508 | sha | T5\cl1329_keyan11\aux_nd_28k_pass\gate_k.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
```
