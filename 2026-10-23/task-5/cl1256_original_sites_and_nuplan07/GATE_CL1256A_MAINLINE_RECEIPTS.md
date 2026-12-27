# CL1256 | 五块主线交付验收与原机补证 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 12:42 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**决定。** 五块主线先用已训练模型与原有预测。两块新模型都已从等待转入读前判据审查。133、139 的原机工作已收尾，查到先前缺的生产记录，无需补算。142 上的辅助训练保持 07 单跑、08 暂缓。没有新增 GPU 排程，没有签发正式访问 [C01][C02][C05][C06][C09][C10][N01]。

## 已核收件与剩余动作

- **AutoBot 留出多对象。** 收 CL1260 r2 的静态入口。它把独立运行编号、一次评估登记、Q6 事件及外部回执串在同一父程序内。旧启动脚本只给命令行参数，不能传入独立运行编号和实际服务，仍引用旧版证据。三个系统、24 项核对、原主带与判据不变。下一步由签发方明确正式身份来源及外置记账，执行方据此接入同一次评估并更新走查和证据。没有实际创建、访问或试跑。分组是探索，展示未定，主表不随它变动 [C07][C08][C24][C25][C33][N01]。
- **Wayformer nuPlan。** 241 已核 49 项放置。另核环境表，解释器一项、RECORD 166 项、METADATA 166 项均匹配。最后一组用已绑定的 RECORD 中同级精确路径的摘要作基准。结论限上述 333 项，不能扩大为所有安装字节或实际数据核验通过。B 第 3 节还要确认来源、签发、保管与逐颗授权，完成独立终审。留出前向另受 7b 第 13 项约束 [C03][C04][C23][C34][C35][N01]。
- **MTR WOMD。** CL1259 的本机缺项由 CL1259A 的原机回执补齐。06 在 241，07 在 139，08 在 133，顺序对照 O 与单行顺序对照 O_CERT 共六件，均有生产、核验和开跑前检查。每件 5,858 窗、148,468 个顺序键。06 首次检查曾因参数被拒，后来通过的记录已核。08 的 133 和 139 两处均报 32 窗逐位一致。按 139 追加检查的原文重计 A 为 20 窗 7,136 动作，B 为 12 窗 4,467 动作，均通过。133 跨机核了 A，139 跨机核了 B。依 CL1150 保留主证书 B，仍分 A、B 报告。未抽中部分的跨机一致性未知。CL1254A 关于不同批摆放的坐标不一致仍未解除。08 噪声两段 1,358 窗仍不并入，主比较暂不入论文或台账结论 [C05][C06][C15][C16][C17][C18][C19][C20][C21][C22][C36][N01]。
- **DenseTNT WOMD。** 收下首读输入侧证据。沿用 A-1 至 A-5，接好 S0、F0 两视图。三颗合计 36.896 CPU 秒。六权重敏感性在 S0 内对原生对数分数做稳定 softmax [C09][C10][C11][C12][C26][C27][C28][C30]。
- **NDPNet WOMD。** 读取侧已对三颗各 3,299,254 行完成 A-1 至 A-5，并接好 S0、F0。三颗合计 86.108 CPU 秒。六权重敏感性用原生 sigmoid 分数除以六项和。首个最大值按原物理顺序取。沿用 243 原账本 [C01][C09][C10][C13][C14][C26][C27][C29][C30]。

后两线在 241 的六次退出码及总退出码均为 0，台北 12:35:40 完成。每颗 5,858 窗，其中 3,247 窗有替换，均为最终有效性筛选前。两模型各 7,500 行合成接线核对通过。只确认输入与接口。K6 要求两模型分别预定正对照并由最终入口完成，读前合成诊断与合同 E9 安慰剂分列。全规模诊断耗时未测，不用输入阶段耗时推算。两份判据案送方法审查，未签发、未拟合或评分。首次主读不等噪声 [C09][C10][C11][C12][C13][C14][C28][C29][C30][C31][C32][N01]。

```claims
C01 | sha | T5\cl1256_original_sites_and_nuplan07\GATE_CL1256_FIVE_MAIN_TASKS.md | 63581dcd39cf0c10681886acedd6f1a7c7a39819b28fdf9f0fb06e84cff6f8a4
C02 | sha | T5\cl1256_original_sites_and_nuplan07\CLAIMS_GATE_CL1256_FIVE_MAIN_TASKS.txt | 2ad28ca962f13f41d5e94a3d7811cbb27fb1de1e4bcb253854660c99d2b20b89
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_runtime\REPORT_CL1258A_RUNTIME.md | eaa6919d9f2a7bdd885c684177dae0c519742d852f298ebd2c8ab08d3d6e2346
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_runtime\CLAIMS_REPORT_CL1258A_RUNTIME.txt | 15623475e5f9852dfc9cee3b9e9e23138b5d8d4e2beb5c103d7eeafc1ee4bf64
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\RECEIPTS_CL1259A_r2.md | 41ae7c4a0e901d363dafbd0092e7ec552bf04af006c8565baa97374c74cb8b1b
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\CLAIMS_RECEIPTS_CL1259A_r2.txt | 997f8792f1def76dbf72e7619fa6ccfc26bb51e148fa789fc5b4b30a18641360
C07 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1260_main\REPORT_CL1260_r2.md | 263b40eaf6c38153f7cef6640b6cb6b0bcec2d4fac595f07651293ecd9d6eec3
C08 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1260_main\CLAIMS_REPORT_CL1260_r2.txt | 4fea31765be7b81512f7adad86d320e28ccbee97e5f8b981287e608b34bcc190
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\CLAIMS_REPORT_CL1257_r3.txt | e0228612fd5950ae98fbb554e66ed69fb6143dcb979545783a4f8ac1394b394f
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_DenseTNT_r2.md | 1372cc595ae9027ac39c2e460503b256a793a85c300adb3c103845c7bd40bb69
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\CLAIMS_DECISION_DenseTNT_r2.txt | afd3110b0edada15c9b17de3fd802f33b23dbe4e16693b6bfaa7b0d7d655a911
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_NDPNet.md | 5f607f5bd441d3f48d5ef5e8cb2a177acc27b2715009a9a470c98d4ddcfca24e
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\CLAIMS_DECISION_NDPNet.txt | 1e2f721fc186d9494b5c16846b76ffc9ab71f558a589c73554fdd4bcbd84b249
C15 | sha | T5\cl1150_supp01_cl1149_owner_criterion_s08_cert_part_b\SUPP01_CL1149_S08_CERT_PART_B_CRITERION.md | 09294cbbbf4b5644bbb351feacf512b8476a12f78dbc611b3b38cdb3b1cb11d9
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\claim_139.txt | a757c8980d5d060e1c3e7c7c17c196f93e1eb57157e283768124750972b068cd
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\original_241.txt | c6239a6a0a3324b4ea239573b843fa70a40a0c73af0caa8c8aff75c35c2865ae
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\original_139.txt | c89984898fae88238dfc1618506ae954d6f8de0776a3114d0b98a548ed105882
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\original_133.txt | 590ab24bcd152bb7f9205528249fafc3e0d07282ec98c29aee126c29ccdc7599
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\binding_241.txt | f489f83f6c3dbce6d8448e351cc61232a6fc20a47e3b4c06ad57fc3bbcd3db88
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\binding_139.txt | 3e1c62c3c390e0c5e1c3716cc8e5c370cf8f1914f174cc0bf5d9a7da80757fd2
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\binding_133.txt | 1c86f89394ee6b716314a9ca50a1b59367c5d8b33a9a9c7a57263dda110cac3b
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_runtime\SECTION3_RUNTIME.tsv | c0577a15d66e4d017a1c0a554c721c1190e5de0c4e2e971c3aaafbb950a6ad4b
C24 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1260_main\ENTRY.diff | f19a16f61b0acf4b050e5a9ee5b67567ae58c41ee72f5447b09b2094ec3f9991
C25 | sha | T5\cl1260_autobot_multi_primary_entry\DISPATCH_CL1260_AUTOBOT_MAIN_ENTRY.md | 74bf8932027250f82b429883412fc1fa0278d439a05d1cb22f5315d0e0d8adb0
C26 | sha | T5\cl1257_womd_first_read_inputs\DISPATCH_CL1257_DENSE_NDPNET_FIRST_READ_PREP_r2.md | bdf1120f0a1ae37e36361fc1df1c5c77eeb59080d11b597201e9bbedf2a0050e
C27 | sha | T5\cl1257_womd_first_read_inputs\SUPPLEMENT_CL1257A_TWO_INDICES_r2.md | 33d60b69cb0a7d9dea076d1156d35b37b87752ed8bcfcc4976bd7931db2bdfea
C28 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\records\dense_hours.txt | d864767c0ec27845a0ee1e30cf680e60d3999c561032062862a58d4acbd34ba8
C29 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\records\nd_hours.txt | 9ae8d846905812d0ca569df5eab4f04bf8de6e5401736b8cf422b869f18f7491
C30 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\records\pc_r2.txt | fa043f8cf2495e1a6baccf4f0aea7fa62b547b3323c64db22fd30d63037d7d0e
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C32 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CONTROL_E9_r2.md | 0869806a0110d307b8070cb5f804c6c9e93e21ee5e247055bb6490f12261c3cf
C33 | sha | T5\cl1253_autobot_disclosure_second_opinion\REVIEW_CL1253_DISCLOSURE.md | fc30c4056d9fdfd3a900b2e052885d7a968928dfc25367f1481baee9ca1836ec
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\REPORT_CL1258_PLACE49.md | 5b844e10d0b91756e2711fdb4c5cd32e00264b8028f51f8c676aad4d2a8a83b3
C35 | sha | T5\cl1226_wf_unknown_exit_and_B\SIGN_CL1226_B_241_FIRST.md | 56c6692315eb04ae45bcf5e2d9b66b5df2b3d02b8b8c31b2c997c226d105e237
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\REPORT_CL1254A.md | e05d8a493eddaadec129ffd3bbe8f147c9e2f2fd6f59d54637059b89acac6edc
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
