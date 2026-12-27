# Wayformer nuPlan | 第 9 项换机条件及 241 接收收尾 [C09][C10][C13]
Tier 3 - A mistaken identity could invalidate a protected read. Retain the original lock.
Action: none

本机已交行政证据与公开代码核对，无现场、留出列读、真值、开封、开发重复、签发或调用。本次第 12 项本人声明见 DELTA241_r3。云端与服务器操作均未执行。CL635 v6。[C11][C12][N01]

**构建仍在原机。** CL447 补充 14 第 10、14–17 行记录 Wayformer 开发 H5 在 241 建成，含 2915 个 ego；CL788 开发缓存登记第 16、18 行同指 241。11.21 第 339 行的条件是原开发构建机不可用而改用新机。241 换至 /home 作为新输出盘不触发这条。WF 计划第 331、343、416 行保留同机身份及变更处置。若实机身份不符，停下另审，不沿用本结论。[C01][C02][C09][C10][C11]

**开发正式前向使用相同 MIG 标识。** CL788 补充 08 第 9–11 行将正式与证书限定在 142 的 GPU 0 MIG。实际核对 06 回读 27–28 行、07 原状态 2、5 行和 08 摘要 27、41–42、187、219 行，均对应 MIG-1f985427-c4d5-5325-8248-9d6294931ce8。与现候选 forward142 第 7–9 行一致。可证明三颗开发正式前向与本次指定 UUID 相同，无法据此推断期间没有重建、当前空闲或余量足够。现候选第 11–26 行与 split.device142 核父卡、分区、运行时、可见性和分区余量，未增加无人占用条件。[C03][C04][C05][C06][C07][C08][C17][C18][C19]

**差异。** 241 使用 site241/close_r2/SOURCES.tsv 替代首版源码表。原 50 件中单改 phase.py，在 attach241.exchange 返回 ACK 后、阶段完成之前交 channel.finish 核两端闭合。约定失败抛异常。源码表逐件回读，修改文件已编译。保管岗负责双端加密服务与独立号，PC 只转密文。未实测通道与实站。保留两端行政前置、真实环境与来源材料、批准前合成验收和负责人确切批准，构建后新写入全位回执及正式前向许可仍待办理。[C11][C13][C14][C15][C16][N01]

```claims
C01 | sha | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_14.md | 63de16690c021c1145abae74b5813a9a5f52334dab81a8ca5943bf1961347a92
C02 | sha | T5\cl788_wayformer_ledger_stage_b\BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2.md | bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63
C03 | sha | T5\cl788_wayformer_ledger_stage_b\SUPPLEMENT_08_CL788_GPU1_RELEASED_TO_MTR.md | 6599480d0cf9cb57d3336569cde1068130e496dfca9cac655035773ff089d685
C04 | sha | T5\cl788_wayformer_ledger_stage_b\records\FULL02_FORMAL06_READBACK_RAW.txt | e0e62dc3c8ca1242a85ea16a4cd8ecef993a1ef836f469348185125a6931bfa5
C05 | sha | T5\cl788_wayformer_ledger_stage_b\records\S07_STATUS_ETA_20261205_02_RAW.txt | 1d24b357460ff69627c886ab8361b4b076381a12be00ba3acd0e645ac036c583
C06 | sha | T5\cl788_wayformer_ledger_stage_b\records\S08_STATUS_20261205_03_SUMMARY.json | d574f5ae6177e874d49192c9f2332e53e7d5265332a0654e0039fcd16fb42102
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\joint_lf\forward142.py | e37f483ba6d8101e3b8584fdcba9449e9e1ed4787fce623b6f3f55cf3311ca88
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\split.py | 7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3
C09 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\DELTA241_r3.md | ce1e9e44268141786265e3fb5265e823241d697d948017a7021fa2d8a4319676
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\CLAIMS_DELTA241_r3.txt | 18132f01fb073b6fea1165d65e68a005e5965b9e7f98a4a1466c764017b2c6f9
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\close_r2\phase.py | 619529578c5ea9806d6ff6d6c1a80c2fe43e777c0b3c1d77508989f20ac62fe7
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\close_r2\finish.diff | f8e17408116b36dda2c75ffebfe0d3cbc96a5e8480a4dcedef908ea5bd740f91
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\close_r2\SOURCES.tsv | a7603159aa9b2188246a8c604c8932f35e9b9dfae6f905d2da1c946e2e956062
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\attach241.py | f111a1cb17a03967637c5481a561c12854a5258bf2d80a3720dea26a43cfa527
C17 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_S08_FORMAL_COMPLETE_AND_NEXT_QUEUE_20261205.md | af0abab1d0ee5008b10ba2e061f3b234667a1b3126db3424590c73804a3f8103
C18 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_S07_FORMAL_COMPLETE_CERTIFICATE_STARTED_20261205.md | 65c3c5140120f26778a259890ed375974f30e5111cb95b80f95cf408b5d80d44
C19 | sha | T5\cl788_wayformer_ledger_stage_b\REPORT_CL788_S20261006_FORMAL_20261130.md | 9024b0c3388253388e8a10b5ae074bc83251380c04a5bd3c57380fb9f0ad3834
N01 | nocode | 本轮职责与授权边界
```
