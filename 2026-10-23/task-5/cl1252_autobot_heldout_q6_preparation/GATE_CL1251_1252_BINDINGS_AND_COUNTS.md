# CL1252 | Wayformer 开发盲拟合与 AutoBot 留出多对象的离线证据 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 12:11 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**裁定。收下两个离线准备件。两者均未达到正式启动条件，也没有可发给 133 或 139 的正式 GPU 作业。** 两份回执通过，审核范围见下。未签发、部署或运行原程序 [C01][C02][C03][C04][C05][C06][C12][C13][C29][C30][N01]。

## CL1251　Wayformer nuPlan

已核。按原清单顺序复核 43 个名称和拟用摘要，第 5 项 supervisor.py 是唯一变更。独立复算三颗原配置中偏移 718 的 64 字节替换，按原始序列化结果核对拟用摘要，并检查改动后的结构只变指定项。三份均相符。对照清单不等于逐一核过 241 的生产文件。包装文件摘要不能当成实际入口的输入 [C05][C06][C07][C08][C09][C10][C11][C12][C14][C15][C16][C17][C18][C19][C20][C21][C22]。

已核。历史清单共 415 项，167 项相符、166 项缺独立摘要、49 项待部署、33 项尚未核。历史结果不能替代现场核对。执行方提交的上线检查和证据表是修订输入。本次核到调用边界，未核内部真实读取行为。仍需 241 部署与核对授权、正式签发和日志协调证据、独立终审与逐颗签署。此处没有留出前向许可 [C01][C05][C06][C12][C23][C24][C25][C26][C27][C28][N01]。

## CL1252　AutoBot 多对象

已核。清单 30 项中另复算 27 项文本，未在此复算其余一份源文件和两个临时数据库相关文件。五个独立合成例每例一笔模拟评估，附属计数依次为 0、1、2、2、2，重新打开模拟计数器后末序号为 0、1、3、5、7。中断例未续做，关闭结果未知的例保留两笔并停报。成功例写入完成、文件同步和关闭分列，回读为否。写入摘要不证明落盘回读一致，也没有目录同步证据 [C03][C05][C06][C29][C30][C31][C32][C33][C34][C35][C36]。

已核边界。模拟签发与本地临时计数不能替代真实签发、服务持久性、系统隔离、时钟、容量、保管与目标机绑定。计次 A 保留。分组披露仍待定，独立意见未写入执行逻辑。接下来按各自走查和证据表补齐，正式操作、终审和负责人签字另办 [C03][C29][C31][C32][C33][C34][C35][C36][C37][C38][N01]。


```claims
C01 | sha | T5\cl1251_wf_b_binding_reconciliation\DISPATCH_CL1251_WF_B_OFFLINE_BINDINGS_r2.md | a0ef328a6aef1813d22abc8450bd3080fd739779df7cc4d8461f61dfe9fd355d
C02 | sha | T5\cl1251_wf_b_binding_reconciliation\CLAIMS_DISPATCH_CL1251_WF_B_OFFLINE_BINDINGS_r2.txt | 061cbc78590e304778d7b7af0be88df8f3cf33f23649aae3ce0275fa0ed4b99c
C03 | sha | T5\cl1252_autobot_heldout_q6_preparation\DISPATCH_CL1252_HO_MULTI_Q6_OFFLINE.md | b084cd7311833029a311f781d1c4ab39252fa0826296baeaee1d1757e2725449
C04 | sha | T5\cl1252_autobot_heldout_q6_preparation\CLAIMS_DISPATCH_CL1252_HO_MULTI_Q6_OFFLINE.txt | abd789b291d2f8a0f1e75f49fb36d7571d8f4f0767ff681b97554316b046e5eb
C05 | sha | T5\cl1252_autobot_heldout_q6_preparation\review_51_52.py | 60debe38a6059ebc586e486fba9d2a028441699ac95eed2a9469fc21464fe635
C06 | sha | T5\cl1252_autobot_heldout_q6_preparation\REVIEW_51_52.txt | c67251aa2ac67c8075b31b00d200ccc6cfbf435c06fe40236356cc902e21fe34
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261006.json | 1b6c94b946bd3d4dca8c6778cc99cea77307d8d0d6e9c1e84874176d0b2c5885
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261007.json | 564eb44ef6a63c6dd992a5153e1111f436d0ca3c37000b0afc1407b530e42e96
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261008.json | ab8a2aae36134db0ca52f9457b4a469e4202cf62f8620b7abdd8b9faa86e9338
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\supervisor.py | 9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\production.manifest.sha256 | 1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\REPORT_CL1251_BINDINGS_r2.md | ba69fdbc3b4e09e60dc95e07531f26c4b5424b11e2366e995ba8d7599f4e2bb4
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\CLAIMS_REPORT_CL1251_BINDINGS_r2.txt | 55b895b057b38960e394574227b4036cf6d2da6d9d5d93bee31bb59fde5f30a9
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\derive_review.py | 21698a97b881b6347c615c520c23dcea558167266688dfd7a21e24d11748dca9
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\manifest_43.tsv | 078a4af6609ffb8b1563b156db08f9ee1aca7e2d5f3b2c8092fe1b1616e724c5
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\manifest.diff | 2d816a25b1f2344a56a9386e00f9e18d9148aea244f60e42d7675df90945aa18
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\20261006.review.json | 2bee0e1714a8f74e7e77d5bc4bacb7558ef7eab0b7c2dfd7dcaf8b8cb6bf9cfe
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\20261007.review.json | f8e28831375d4889ffd4f6418dab217a1fa36ce647e4565e048542c4a9ff8404
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\20261008.review.json | 49d60d2ca2f92b9acee222d0e9da592322d6cee02d8a65ee5a0d4480d09beedb
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\sign.review.json | 88f36c6ac60184be8757f8e25429b31ad16a41d2a39eb9a70fbd12d8a4831099
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\binding_chain.json | 9e3106bf1037065db0b474226045d24c67a0d918d5ed11142108006696c192dd
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\launcher.review.json | 15b4da521f8079da5612165862706ed2cc2adc07d1c3bb9abe8d6c534b8fc7a7
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\host_415.tsv | 19681453cb618f0390d7e3c7fa8065235febf02f69021f7db76e755fe7c63343
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\placement_49.tsv | c6bb2505dd406066e6e1266a5e18ae25b251e39467e887f3bafd10a2e7c79d09
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\deferred_33.tsv | 1ec7a0eadf53ff40b81a2e815204ab77bf88066071e83b2b105f08583fb196e6
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\inventory_summary.json | d4ed9e4c666a311c954df10d160b6b5ba5df72043bde3d76870c214c8ea78c13
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\WALK_INPUTS_r2.tsv | b1e1679e69bf03e3cae6019d0a1e1819f9cb3c4704a4fb7e1bfc457218a666d6
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\EVIDENCE_INPUTS_r2.tsv | 736c55b82962a24524db5e77ef10ab948e9664454b6043a9200637e6df055fc5
C29 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\REPORT_CL1252_r2.md | 680066668fda488c9ed41a45a1665ea49db54afffc91a7d436cbee2f3b84bbdf
C30 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\CLAIMS_REPORT_CL1252_r2.txt | c0349272cde4ee0754323a50592ada78aba46e7ddfe72ecc11a6a4413f44f350
C31 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\CL1252.diff | dce3273a0450c54b06d845447c245bc39bb77d490b73c9128bdab4182c4ae0c5
C32 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\SHA256_CL1252.txt | a24e4331d958028d02a858e522bb8c29ed11bf0e0e9f5dc6b290f0291b6098ae
C33 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\TRACE_01.txt | cecd2a8630118e31a04dedb5595cce8c4d853ba80cc6c0a8573d28c79a0bfa99
C34 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\q6.py | c69e75623cf80f07a51e1acd3ce1264765e597d8b9924df75fa2db80b083c3a9
C35 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\counter.py | 5479500a601673cc995a423126d031b123b2197cafcecf8e0911c7e7c431c063
C36 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1252_q6_offline\fixture.py | 2d70a72bed233ab952fe33b1ef11423f0e43373b25bfd2ab3d0f1c1896fa97d6
C37 | sha | T5\cl1253_autobot_disclosure_second_opinion\REVIEW_CL1253_DISCLOSURE.md | fc30c4056d9fdfd3a900b2e052885d7a968928dfc25367f1481baee9ca1836ec
C38 | sha | T5\cl1253_autobot_disclosure_second_opinion\CLAIMS_REVIEW_CL1253_DISCLOSURE.txt | c77a12103f6179d57a8e76b5812f2cfa8202d7f6217cbc1937146ea406ee0c70
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
