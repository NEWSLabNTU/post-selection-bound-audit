# CL1268 | CL1256A 第 15 行来源更正 [C02][N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 13:42 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

本页替换 CL1256A 第 15 行的来源说明，原件留档，其他行的决定不变 [C01][C02][N01]。

DenseTNT 的 A-1 至 A-5 依据 CL1157 的 241 原始总回执 #7614，路径 T5\cl131_post_seed2_tools\phase_b\ssh_log\7614_10.4.42.241\stdout.txt，SHA256 25624665d5b45b81595944128273307e5c281b9af7d44e13f325087526e40cac [C03][C04][C05]。原报告 REPORT_CL1157_r2.md 第 7、19–24 行列出三颗验收、原生分数首个最大值及五项反例，三颗各 5,858 窗、3,299,254 行 [C03][C05]。

下表为由 #7614 按原字节拆出的逐颗记录，路径在 CL1157 的 records 目录 [C03][C05][C11]。

| 种子 | 文件 | SHA256 | 来源 |
|---|---|---|---|
| 06 | 20261006.txt | f55569818206337536a8349b823411c1306a59eda44f6fb14b9d33400d62d40f | [C06] |
| 07 | 20261007.txt | 61706133339a642b345b18473c11cc2ce4a44a95176da06cf7c626da85ed6270 | [C07] |
| 08 | 20261008.txt | a7cca9dd6f460844c4f8c3496bc263393600adbc7d9d4a45bef1c36bba9a5bd1 | [C08] |

CL1257 的 #9375 对 DenseTNT 复核了部署身份及 S0、F0 两视图，三颗合计 36.896 CPU 秒，沿用上述 A-1 至 A-5 [C02][C09][C10]。六权重敏感性在 S0 内对原生对数分数做稳定 softmax [C02][C09]。本页不签发评分或访问 [C01][N01]。

```claims
C01 | sha | T5\cl1266_mtr_womd_highest_139\OWNER_CL1266.txt | 7c4f3522bfa1eba777b3232ee32f17154027180339f14bda6a9b7708afdca55c
C02 | sha | T5\cl1256_original_sites_and_nuplan07\GATE_CL1256A_MAINLINE_RECEIPTS.md | 6e55f385fa9c5006365a2afe22b304c578cbeaa8e7e820f28b8dbff98a59e096
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\REPORT_CL1157_r2.md | 6695066d91b873a535f7210133ee09c7b0877014ffa626a10e61ba041337902d
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\CLAIMS_REPORT_CL1157_r2.txt | f3c1dcad998ad556f07febf395e7214f907a97f610b48ba430a37fd7cb9f7fd5
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7614_10.4.42.241\stdout.txt | 25624665d5b45b81595944128273307e5c281b9af7d44e13f325087526e40cac
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\20261006.txt | f55569818206337536a8349b823411c1306a59eda44f6fb14b9d33400d62d40f
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\20261007.txt | 61706133339a642b345b18473c11cc2ce4a44a95176da06cf7c626da85ed6270
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\records\20261008.txt | a7cca9dd6f460844c4f8c3496bc263393600adbc7d9d4a45bef1c36bba9a5bd1
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9375_10.4.42.241\stdout.txt | 38e1b1d8ffcd00e4ae464cbd43b3add11ea6322a7333721dc753eb087dae4739
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\split_log.py | b26404b14ef96a3cef4a538d394ef243a77240cf78c8a8c6c6bb1be22df210da
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
