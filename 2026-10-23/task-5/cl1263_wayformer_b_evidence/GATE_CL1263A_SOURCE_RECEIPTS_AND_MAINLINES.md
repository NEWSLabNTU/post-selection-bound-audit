# CL1263 | CL1263A 主线回执和来源补核 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 13:17 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**本轮决定［已核］**　接收 Wayformer 的来源整理和 AutoBot 的静态衔接，均限各自提交的范围。两条线没有取得新的研究运行许可。NDPNet 与 DenseTNT 的 K6 见 CL1262，243 的零幅计算按 CL1265 单独记录。主读准备与噪声核对分开推进 [C08][C09][C12][C13][C19][C25][C26][N01]。

## Wayformer nuPlan 开发盲拟合 B

执行方 CL1263 的 33 行中，7 行有既往索引或头部来源，3 行有检查点身份。另有 11 行缺生产来源、3 行缺账本成员证明、9 行待签发。241 的 49 项放置及 333 项环境记录仍按各自观察时刻计 [C07][C08][C09][C10][C11]。

我按原行号对照历史回执，逐行确认下表两列身份摘要相同，且各与来源全长 SHA256 相等。这里列前缀，全文见引用文件。没有打开目标对象 [C01][C02][C03][C04][C05][C06][C07][N01]。

| C07 行号 | 对象与摘要前缀 | 原始证据 |
|---|---|---|
| 1 | 特征清单 47ec83ae4e6a | 构建记录第 8–9 行与 241 第 6785 号回执第 19 行，目标路径一致 [C01][C02][C07] |
| 2 | 日折表 7eba2e8a4e21 | 同一记录第 12–13 行和回执第 18 行，目标路径一致 [C01][C02][C07] |
| 7 | 列定义 576ee53028d1 | 同一记录第 10 行和回执第 20 行，目标路径一致 [C01][C02][C07] |
| 13 | 开发文件 b31ee1e9dee5 | CL447 补 14 第 15 行与产物清单第 1 行均为 0.h5 的摘要，CL812 第 22、57 行关联生产目录及清单。只确认发布身份 [C03][C04][C06][C07] |
| 14 | 组映射 9fad0f6727af | CL812 第 24–26、56 行和 241 第 4923 号回执第 35 行。目标路径、预期与实测相符 [C04][C05][C07] |

**余项［判断］**　这 5 行补的是历史来源。原 11 行中余第 6 行及第 8–12 行，要证实评估窗顺序及特征文件各自的发布身份。清单本身摘要相符还不能证明每个成员。连同第 18、25、32 行账本成员和 9 项签发，仍有 18 项待解。当前分组为历史依据 15、缺来源 6、缺成员证明 3、待签发 9。签发前还需独立终审、保管人协调和逐颗授权。补证没有触发开发拟合或留出前向 [C07][C08][C10][C11][C19][N01]。

## 其余主线

- **AutoBot 留出多对象［已核］**　CL1264 r3 的离线入口在加载前主动以 3 退出，旧命令行不能提供独立的运行编号、子进程身份和计次服务。下一步由实际签发与保管端确定同一次评估的身份来源和计次记录，执行方据此接入。没有执行、改变分组或增加次数。不能从这次静态检查推断现场结果 [C12][C13][C19][C23][C24][N01]。
- **Wayformer WOMD［已核与推断］**　241 GPU1 的 08 后续零幅段在 12:59:28 的回执仍在运行。12:58:58 累计 4,997,276 行，未见总量，不计算完成比例。照 07 含间隔的 10:49:05 推算，若速度与排队相仿，整链约在 12 月 15 日 22:29 结束 [C14][C15][C16][N01]。
- **MTR WOMD［已核］**　CL1259A 补齐了原顺序对照生产回执，08 两处各自抽核 32 窗相同。CL1254A 的不同摆放问题仍在。CL1245 只是一份草案。主比较仍不写入论文或台账结论，08 的 1,358 窗继续隔离，不补跑 [C19][C20][C21][C22][N01]。
- **DenseTNT 与 NDPNet［已核］**　两模型主读输入准备的回执已收。118 在 11:50:55 的旧记录仍缺 BASELINE，不据此推断当前进度。正对照数值未签，既有批准范围不扩大 [C18][C19][C25][C26][N01]。

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\WAYFORMER_NUPLAN_POLICY31_PREFIT_BINDINGS_20261211.md | 57463e084999cf00524178e6701c3d34ed729f3b91f4b51392a17546f442631b
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6785_10.4.42.241\stdout.txt | 1069a40df0535c4d42e550ce69d6e4986d3959f957115214c27b94bf2d594494
C03 | sha | T5\cl447_wayformer_train_h5_build\REPORT_CL447_SUPPLEMENT_14.md | 63de16690c021c1145abae74b5813a9a5f52334dab81a8ca5943bf1961347a92
C04 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\DELIVERY_CL812_S08_PRODUCTION_PREPARATION.md | dab447e1a71ab1e12f693bfdd1830fa3a7739486b4a3f5f9375910f91cd05e33
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\4923_10.4.42.241\stdout.txt | 82d47605ef8a1f025b3adc424851e4d17cf92e63c5e281cbfe823c3c70bc015d
C06 | sha | T5\cl447_wayformer_train_h5_build\evidence\s14\real\real\run\product.sha256 | 4cb73f1daf16130ac7398500d2d3f280b07a9a24538d7c693c0add175f2fc708
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\deferred_33.tsv | 1ec7a0eadf53ff40b81a2e815204ab77bf88066071e83b2b105f08583fb196e6
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1263_review\REPORT_CL1263_B.md | dbce9ffec99ea582be28e6fb6022bb365288a2615b70692c046e86604de77db3
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1263_review\CLAIMS_REPORT_CL1263_B.txt | 1c35bbe000eda2a11e86c4e14d0601dcde19309818d8cf9ed9d3d1acc1909c3c
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1263_review\WALK_CL1263.tsv | 01eaac0642d0a37927a8a21829f9165f5f7ad39375545188a71935a4d86c4c1f
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1263_review\EVIDENCE_CL1263.tsv | a42030644633ad33abba92e45d7aa07febacb6a915648cb20ecffdb6ebc0a7b5
C12 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1264_offline\REPORT_CL1264_r3.md | 0b755147c0034282de16c2a37391578b3b810a30e320931f62154b2592376fa1
C13 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1264_offline\CLAIMS_REPORT_CL1264_r3.txt | 6f9b471278502802ca7a9a485ef7f9ff4f4edc3f76f9e71e1465f953def69d71
C14 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\later_live01.txt | 03a41231f2615bc78538463b560335538510ec4788354288432d3d292399d416
C15 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\transition_eta.txt | 4006ee5d265b20a96080a7ac17f19b5eb5a4c56f9238bc9fddb70d3d6b3a6c8b
C16 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\later_live.sh | 7a500c424b1bfb5cd017103ec37b7fbe7424d9284e044bafd89f8f28caa1019c
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9357_10.4.42.243\stdout.txt | 5a858880da7410c0af3f047dacbe0cb38e986cf269da002ac24d0d4502316264
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1248a_118_status | ad20e1969a7ce7e5c1b19747052842f0dde47424235f810be2af90afdb2ce90a
C19 | sha | T5\cl1256_original_sites_and_nuplan07\GATE_CL1256A_MAINLINE_RECEIPTS.md | 6e55f385fa9c5006365a2afe22b304c578cbeaa8e7e820f28b8dbff98a59e096
C20 | sha | T5\cl1245_mtr_womd_primary_path_draft\DRAFT_CL1245_MTR_WOMD_ANNEX_W.md | 980b1d09e3782e26d61441f4df525b024a1a299831aa7ebcc43c9dadfded1f0e
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\REPORT_CL1254A.md | e05d8a493eddaadec129ffd3bbe8f147c9e2f2fd6f59d54637059b89acac6edc
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\RECEIPTS_CL1259A_r2.md | 41ae7c4a0e901d363dafbd0092e7ec552bf04af006c8565baa97374c74cb8b1b
C23 | sha | T5\cl1264_autobot_entry_alignment\DISPATCH_CL1264_AUTOBOT_ENTRY.md | 37a61756f69c845fdc5aba1bfa4fe5460d4d89f88d487e2c76fc728facfe08aa
C24 | sha | T5\cl1264_autobot_entry_alignment\CLAIMS_DISPATCH_CL1264_AUTOBOT_ENTRY.txt | 0fbd9ea18fca8943a10d56b10c5acdf093abd2f0f1ed7cab9f0a1516c2b1d0ad
C25 | sha | T5\cl1262_k6_threshold_provenance\REVIEW_CL1262_K6_THRESHOLDS.md | 84e69517ee229cd7df3e5a1efdb79792c2cc0b64569105c04992492ee5b58825
C26 | sha | T5\cl1262_k6_threshold_provenance\CLAIMS_REVIEW_CL1262_K6_THRESHOLDS.txt | e3739e30b80aa65624589dbcbc9b21c280df44b22c8271bf64eec51a0d229c48
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
