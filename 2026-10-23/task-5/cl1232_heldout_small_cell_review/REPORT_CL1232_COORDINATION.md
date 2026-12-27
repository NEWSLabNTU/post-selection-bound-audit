# CL1232 | 科研（9） · 四项任务核验与签署边界 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 00:37 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 12 月 15 日交班 · 台北时间

**待负责人先阅。** Q6 计次单请看 C40 r4。原 r3 和回执保留于 C47、C48。A 只是倾向。r4 第 14–16 行把创建处理写成同一次追加访问内两笔独立记账，不多占额度。未办理项不计，未知即停报，保留待核且不补做、不重试。首次记录“写入字节摘要（未经回读）”，此后每次打开另签另计，核摘要无豁免。两份版本都没有签实际票。本次新增正式访问为零 [C40][C41][C47][C48][C49][C50][C51][N01]。

**分组单独审阅。** CL1232 的 C42 是中性问题，C43 是原答，C44 为正常结束的接收凭据。C45 列 A、B、C 的取舍，未改方案。独立意见倾向把样本不足的无机会子格同有机会子格分开处理。我的 B 比外部意见多收起机会率及相关构成，防止由补数恢复小格。现有程序只对 A 有合成证据，B 未实现。两件事可分开决定 [C27][C31][C35][C42][C43][C44][C45][C46][N01]。

## 241 资源及 MTR

12 月 14 日 GPU1 本机两段共 1358 窗完成，23:28:04 队列以 NONE_LEFT 和退出 0 结束。两段有结束件和分段完成回执，清单摘要相符，未核为全种子通过。730 个有 N1 的窗中 119 个 R 不过，Top-1 改变为 0。第二段有一窗的满批差达 0.0012526512145996094 m，按 CL1189 留作原因不明。没有中断需要恢复，不补算、不替换原检查 [C01][C02][C03][C04]。

| 00:28:31 实测 | 我方进程及可用显存 | 结束 | 下一项与自动接续 |
|---|---|---|---|
| GPU0 | 未见我方计算进程，26109 MiB 空余 | 无我方运行项 | AutoBot 多对象留出优先。仍须最终准入和签发。未预挂。无符合已批、免新增评估且能干净让回的在案候选 [C01][C03][C04][C36][C38][N01] |
| GPU1 | 未见我方计算进程，30765 MiB 空余 | 末次如上 | 原表无段。候选为 Wayformer WOMD 08 的 P7。P6 验收后生成包，实包另批。未预挂 P7，开始与结束时刻均未定 [C01][C03][C04][N01] |

## Wayformer nuPlan B

已核。旧主管会清掉失败标志。修订经本机复核，随后在独立的 241 CPU 合成根完成补验。逐机记录 C18 的 57 个新增文件在落地及执行前均与预期一致，167 项运行依赖前后相符。三份模拟非成功记录退出均为 3，按顺序得到标志 1、空、空。两次成功发布在 00:31:17 和 00:31:25，均退出 0，70 个数组、236889 字节直接相等，交接摘要 6a08f2d1410b98c3…，完整值见 C23、C24。首轮与本轮的清单和绑定不同，不能断言跨版数组逐位相同 [C07][C08][C09][C10][C11][C12][C13][C14][C15][C16][C17][C18][C19][C20][C21][C22][C23][C24][C25][C26][C52]。

独立终审补页收下合成补验。原失败标志缺陷在此范围结案。实际签发仍缺最终主管和三份绑定的全链更新、正式文件落点及回核、受限依赖的合法验证方式、签发身份与当时写入互斥。上次正式盘点 49 个缺件、33 个未核引用，不能用模拟目录填齐。正本独占快照和 CL286 旧握手结案可沿用，当前没有占锁或预约。按完整正式版本复核走查和证据后才可逐颗送签。不授权 7b 第 13 项或 142 让卡 [C07][C08][C13][C18][C25][C26][C52][C53][N01]。

## AutoBot 两项分开验收

WOMD 已有分数。C05 复用开发分档、均值和分位，按原 W2 场景共抽。5858 个场景，三档 E 为 −2.979819、+2.483275、−3.114709 mm，权重合计回到 −1.208618 mm。高减低为 −0.134890 mm，补充 98.75% 带为 [−5.531848, 5.203910] mm。单、双精度分档均同，开发临界 2 个对象次、WOMD 12 个。事后探索，不作趋势、反转或因果判读 [C05][C06]。

留出多对象。独立审查指出小格反推、普通文件逐命中取证与运行身份绑定不足。按 C29 退回。已核补件清单 45 个不同文件，与原件摘要一致。C58 第 109–123、143–162 行在内存核算后处理稀疏输出。两侧均为数字的紧凑日期命中方可判巧合，单侧即停，保留每次位置及字符类别。入口、提供方和计次会话核同一个独立传入的运行身份。三项按合成范围收下。更新后走查和证据为 C36–39，原版仅作过程证据 [C27][C28][C29][C30][C31][C32][C33][C34][C35][C36][C37][C38][C39][C54][C55][C56][C57][C58][C59][C60][C61][C62][N01]。

正式入口仍拒绝真实模式。尚需负责人定口径、可信签发和不可重放计次、目录隔离、最终入口接线、逐机依赖和资源、前次闭合、最终用途及实包复核。尚无可承诺的启动时间。以上两份选择单都不能替代正式启动令 [C31][C36][C38][C40][C45][C52][N01]。

```claims
C01 | sha | T5\cl1228_gpu241_mtr08\REPORT_CL1228_GPU241_r3.md | a21b8a1dababcd8ba94e6239ef37d2b4c9bbd2edefebf9d7ada62b7f325225c6
C02 | sha | T5\cl1228_gpu241_mtr08\CLAIMS_REPORT_CL1228_GPU241_r3.txt | e7bdf092d1e7e810351151179ca9639d03fff5654f171c238429326ba10c8ba9
C03 | sha | T5\cl1228_gpu241_mtr08\gpu241_now.sh | b59837c7e89b12557927bf3bc025d4a58ba7b68eb3c65f265ac875c6cc453e9e
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9061_10.4.42.241\stdout.txt | 85459c84fe5851cf100f0639be9c145ca9b1aaf99a441f45fbf704cd2eaacd60
C05 | sha | T5\cl1231_womd_groups\REPORT_CL1231_WOMD.md | cbac9b336f7d343ab89250e050cb12a992fa0dca2e73d5cc13cea07b518dda47
C06 | sha | T5\cl1231_womd_groups\CLAIMS_REPORT_CL1231_WOMD.txt | f0fa114cfbb1d51d731b3eb5bb18bfdec6a5c9164ad38716514cbfc4824d4458
C07 | sha | T5\cl1229_wf_b_rehearsal\GATE_CL1229_B_r2.md | d8c7d40aad19e43540db429bf1205a289a48caf52a94e326315daf2dd1acf294
C08 | sha | T5\cl1229_wf_b_rehearsal\CLAIMS_GATE_CL1229_B_r2.txt | 918cd106c00fa1a832cfc69230b2d93836abdcf334035f59c8139be5155a19c3
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\REPORT_CL1229B_OFFLINE.md | ca43b20374ae7d37614a694f0c9e8b78537c5c1d71f327f36f56758494d0b7fd
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\CLAIMS_REPORT_CL1229B_OFFLINE.txt | e7d2b89565016dc174ee712582e5160fe8a36edbc74dbce331c58b90c9a02b17
C11 | sha | T5\cl1229_wf_b_rehearsal\DISPATCH_CL1229C_SYNTH_r2.md | 0de86eeffe685c3caa0f58027b88783336935daff191dcae85633be916ff8af2
C12 | sha | T5\cl1229_wf_b_rehearsal\CLAIMS_DISPATCH_CL1229C_SYNTH_r2.txt | d6d16d12696ef3481e0b8a4043db96a4a306ce3bd4f8988be8fdb3af5823a0c1
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\REPORT_CL1229C.md | 50782edf68608219b09dc12b67d9aec700ec327cea46e210ebfd0747da9518ed
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\CLAIMS_REPORT_CL1229C.txt | 6ebb14a4375f40665080a7122c457dfc15cec238d88a460ced9f1586a60cc8c5
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\PLAN_CL1229C_r2.md | d6052c06679ff6cacaeb8608ef958a13781228152abf10e5932007bead990a73
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\CLAIMS_PLAN_CL1229C_r2.txt | 70f057d1bdcc6b078bff9fa8c400a89317e5c903a6c038eb42d752ea987b9aff
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\C34.diff | 44983fc47ab218bfbbe31227d188c35da0aa331ef94f8b51fb0adf986f426d56
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\deployment.json | 47254665c0c6730f399258e9bedf4833f53c3a18eba6e80d209ca474b050b540
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\summary.json | 308731ee3b3c2a3ae795cebc20a5065e47c636427fd4a9354d92ae92d32893d1
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\nf_receipt.json | 5a411a6634f7e8192a89f768a99f13c66bd4b44fec344029a794afed7f264fae
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\unknown_receipt.json | 42f75bc7be3223451529ce034b0570050fc187a94532be66ec1efe03eb1637bb
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\bad_receipt.json | 70b5fd706cb03adc03714665c36ca487e9446051258e8a52a52d37bafd7b4837
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\trial_A_receipt.json | 2e62bbc760b49a82fa30eab70599cfd2c097d8d51cc2f434c32ec2a25540bfdc
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\trial_B_receipt.json | 45585bf30ffd8501524fc449a52b294054c54e8d9b57a546ebc5b0265c0396fb
C25 | sha | T5\cl1229_wf_b_rehearsal\independent\REVIEW_CL1229C.md | a34b942f205ae76ce0394e6f2e45a8c19fa5ff93f306074281e2f3fa9b134b81
C26 | sha | T5\cl1229_wf_b_rehearsal\independent\CLAIMS_REVIEW_CL1229C.txt | 494dab10e9d0591ff27b90cb1b1c652278195488b1c8ba6f4ca8d2e3d16b6ff4
C27 | sha | T5\cl1230_cl253_q6_interfaces\independent\REVIEW_CL1230_OFFLINE_r2.md | 62e25257dfac089f6d075a811e28aded7d5135f6d91932d983337833248ccab7
C28 | sha | T5\cl1230_cl253_q6_interfaces\independent\CLAIMS_REVIEW_CL1230_OFFLINE_r2.txt | 4afaf67f8dbe136f455569cc8031db92fbf5414f7adb8338e9637c2186ffb6a9
C29 | sha | T5\cl1230_cl253_q6_interfaces\RETURN_CL1230B_OFFLINE_r2.md | 93df858fca2a212d8c54450489b08681546e0285a8db9af62b5a9dada2955508
C30 | sha | T5\cl1230_cl253_q6_interfaces\CLAIMS_RETURN_CL1230B_OFFLINE_r2.txt | ebef19949bdba2ef15909a08193b7f87d26c4bcc43e6ddfe71e316479427eafa
C31 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\REPORT_CL1230B_r2.md | fbf8fb85456234997abee7d9a7234e346442a95be628c3d72b5101b16d237bfd
C32 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\CLAIMS_REPORT_CL1230B_r2.txt | 2b4a547ef1028de6adc6eeae78fc508da46725525097fc17836d1a7d49621921
C33 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\CHANGES_CL1230B.diff | 0e7f3cf8c9233dcad30ce6883c806da3cbcc103a98eee089391c4b7d7fe137e4
C34 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\SHA256_CL1230B.txt | 4d241fb6a96bbad5e9c169e4d918d1cd20ddbf63d5eca1e33bc44633294b006f
C35 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\AFFECTED_01.txt | ecccb15be1ac56fd53ebbd3fbe4a87ada56ec3aca5b5baad9e590d23e89cb57b
C36 | sha | T5\cl1230_cl253_q6_interfaces\WALK_CL1230B_HO_MULTI_20261215_r2.md | 96aaefdfec25ca706fc768d0a7a260071540c2cee00343f4ebfb59d88c294475
C37 | sha | T5\cl1230_cl253_q6_interfaces\CLAIMS_WALK_CL1230B_HO_MULTI_20261215_r2.txt | 3b4be7d17ee229712ae8bab12fbd6cdfe76e01f8dcbd8679c32b30859cdaf2f9
C38 | sha | T5\cl1230_cl253_q6_interfaces\EVIDENCE_CL1230B_HO_MULTI_20261215.md | 184f162637c7e8c47a2938489d337db92ad9b15cb91b3a2509d44502f35030c8
C39 | sha | T5\cl1230_cl253_q6_interfaces\CLAIMS_EVIDENCE_CL1230B_HO_MULTI_20261215.txt | 9b0a5f98d95f53a93d89e364f7b948ebfdc6443e60eeba9ab971bb1e9efaa19c
C40 | sha | T5\cl1230_cl253_q6_interfaces\SIGN_CL1230_Q6_COUNTS_r4.md | 849c61725e61a191da18fd304ae5487341f9ad1376c011be3fce4e206b3037b1
C41 | sha | T5\cl1230_cl253_q6_interfaces\CLAIMS_SIGN_CL1230_Q6_COUNTS_r4.txt | 3ca07f8d8155684c387785cf2c1a844b93f202e3ba814150a9510136311a2776
C42 | sha | T5\cl1232_heldout_small_cell_review\QUESTION_CL1232.md | 185edb2f6f106512b2168ebcbcfc941c41a103bc506ba68bbc2c55ad3badfaa7
C43 | sha | T5\cl1232_heldout_small_cell_review\RAW_CL1232.md | 0ad7ff442230347ba67aafeccf39983f653090b346ee1a542c0a6159f93f85d2
C44 | sha | T5\cl1232_heldout_small_cell_review\CL1232_FIRST_RECEIPT.txt | 353337f1166ca9aaa235f51d57f3b4f13ec716d061d4178dd9998b509e32c4bd
C45 | sha | T5\cl1232_heldout_small_cell_review\SIGN_CL1232_DISCLOSURE.md | 3e03ec9b2ae7444e056669ec4d1f6d8c00f07110bd08425ecc1b60caa5bf8b8c
C46 | sha | T5\cl1232_heldout_small_cell_review\CLAIMS_SIGN_CL1232_DISCLOSURE.txt | 2dcabebde48e700f539570d0da3e751da7b72411d3d01861b1175736b45b2595
C47 | sha | T5\cl1230_cl253_q6_interfaces\SIGN_CL1230_Q6_COUNTS_r3.md | c9579691c46539f88891ea889647aefcc36d8997cf301f501947ff7263872b75
C48 | sha | T5\cl1230_cl253_q6_interfaces\CLAIMS_SIGN_CL1230_Q6_COUNTS_r3.txt | fc7ff4eee43c53d112dc5bf35460fafe14242ff8be0d970ba534f608907de27f
C49 | sha | T5\cl1221_scientific_consultations\QUESTION_CL1221_B_r2.md | 964d7347a07694fcd42cb1b6957e01f7fe4314edb41c1acc164d9bfd19905ba5
C50 | sha | T5\cl1221_scientific_consultations\RAW_CL1221_B.md | 4700ce7927b745391059fb097e602d195505c5ef909e1f14e519f3c8844d77ad
C51 | sha | T5\cl1221_scientific_consultations\REVIEW_CL1221_FINAL.md | cd17ffaee6ffa9cb7780bea06b6bf5fb65e5e767f0c7fc2d58aeb58cbc93dbca
C52 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C53 | sha | T5\cl1226_wf_unknown_exit_and_B\SIGN_CL1226_B_241_FIRST.md | 56c6692315eb04ae45bcf5e2d9b66b5df2b3d02b8b8c31b2c997c226d105e237
C54 | sha | T5\cl1230_cl253_q6_interfaces\WALK_CL1230_HO_MULTI_20261215_r3.md | afb64ae2e4a435baf828bfed395b23da242d5dd5430370405db0f4b75d0359e0
C55 | sha | T5\cl1230_cl253_q6_interfaces\CLAIMS_WALK_CL1230_HO_MULTI_20261215_r3.txt | 8ad1b8d5bfe27f50f96c50a1a453cc56fad0e00eb3be63d7a85596447258a70c
C56 | sha | T5\cl1230_cl253_q6_interfaces\EVIDENCE_CL1230_HO_MULTI_20261215_r2.md | 3c650d05eedbbc75848ca074c37bc21725a546a3bb3864560b12dc587f756a4d
C57 | sha | T5\cl1230_cl253_q6_interfaces\CLAIMS_EVIDENCE_CL1230_HO_MULTI_20261215_r2.txt | ac79ffa04f9b0fa834409d38b5da0c14c46d9e2e38d00af1a579b90f7d3434b5
C58 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\scene.py | 3495a47689bff88bd6cf1b39eac576aa1156d7cdb4ec39f0c376beb3db7ea38a
C59 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\audit.py | 8e8a6d95ec6628b64cbe43208ca36df73db2d0fd0629aa14e3dc1536a148ef36
C60 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\provider.py | 6ef4195b91071eb1c3906f5daf0567df3833932c68d7ea72a06c6096eda2942e
C61 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\q6.py | 62eadf4a5ca2f2ae396b68653936a0e0beb94274ca16812f5830fea6eb77dd80
C62 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1230b_offline\ho_label.py | 766bb442331611c39fc315f3e087997139e4980243515542ffd94ada26b2f13a
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
