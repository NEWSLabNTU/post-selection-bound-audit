# Wayformer 留出审查更新　2026 年 12 月 22 日 11:02 台北

Tier 3 - 合成通过时仍须区分正式授权、真实来源与可报告结果。保留所有原件和旧结论的更正记录。
Action: none

**旧送签版继续撤回。** 这份更新只替换[十三项复核](WF_AUDIT_1049_r3.md)中第 7、10 项尚缺的部分合成证据。没有生成执行许可，没有进入真实留出。签前查登记和代码，签后按实际许可核受保护原件。第一次读留出输入前须有最终分析和拟合版本的真实时间凭据。旧拟合时间不能移作新代码时间。〔[C01] [C03] 314、341–345 [C04] 329–349 [C05] 66、173、185 [C06] 14 [C07] [C37] [C38]〕

| 问题 | 这次独立验证的结果 | 限制 |
|---|---|---|
| 五个首轮参照 P7 | 三颗各 101 个合成窗、每颗 10,952 个动作，原回调同时接入五臂和窗内随机替换的精确均值。主分析与未接入时相同。 | 核到接口、出表和主结果保持，未宣称所有派生列均有第二份独立计算。我的首个测试在收尾时混用了自身变量名，修正测试后重跑通过。〔[C04] 81–99 [C10]–[C15] [C24]–[C27]〕 |
| 车日等权与 A13 | 用自造 243 日，其中 101 日有合格窗，另 142 日按缺席处理。三个种子的四个 θ 共 12 点与主表相同。另核全图 150、92、1，故意破坏分组后只撤连通块表。 | 真实分组需用完整登记名单，跨城开发或训练日期与同城历史标志分开，未用合成名单证明旧资格同一。〔[C05] 35–37 [C07] [C16]–[C18] [C26] [C27] [C31]–[C33] [C42]–[C45]〕 |
| 投影分析 S3 | 新 r3 固定 1、2、3 三个序号。沿[供体复核](WF_S3_CHECK_1056_r2.md)重跑，原有部分输出一致，三颗各九组伴随表分别比对 684 个值，合并伴随均值另比 684 个值。 | 保留只对本机合成数组成立、实物局部坐标与源件未接入的限制。〔[C02] [C19] [C20] [C24]–[C27] [C30] [C35] [C36]〕 |
| 论文总表 ⑤ 的四项预测 | 我在同一合成入口调用实际判定函数。录制内两项可计算。样例 L 仅 0 到 4，两个 H/J 事件都按缺证处理。另跑专用分层演练，五档乘三档乘三颗共 45 格、15 个边际均与手算一致。专门把一个 H 改为非有限，两个事件都回到未定。〔[C21]–[C23] [C26] [C27] [C40] [C41]〕 | 后一演练是自造分层数，不能写成 101 个窗覆盖高 L 档，更不能记作真实预测命中。〔[C03] 290 [C12] 81–88 [C14] [C17] [C21]–[C23] [C26]–[C29] [C40] [C41]〕 |

**待处理的具体风险。** host13.py 第 47–55 行在主分析计算后、P7 和其他附表生成前调用可选的预测检查。一旦该函数报错，后续步骤无法返回。建议正式执行沿默认空参数完成原结果，在已获准的同次受限内存中独立核预测。附加检查失败只标未定，不补读。此处是代码路径判断，未推断已发生真实事故。〔[C17] 44–55 [C18] [C21] [C26] [C27]〕

**找到须点名的旧来源。** 原 CL999E 可交开发日期。跨城训练日期需在获准来源端从原训练池清单仅取日期集合并鉴真，或沿同源已验投影。旧同城标志仍按原用途使用，不能由重叠日期总数推填逐日结果。此次只核来源说明。〔[C04] 124–130 [C07] [C16] [C32] [C46] 15–25〕

**接下来的核对。** 科研（10）汇总历史名单与日期来源、开发三档案和首轮参照的受托范围、两机实际依赖、六模式和同次分析的存储预算、正式封存顺序及新版本摘要。登记明确留到构建后才可能有的逐键逐位凭据，在实际构建后、前向前核。签前不打开受保护目录。仍以[五个模型八项安排](OPERATIONS_1010.md)各自推进。〔[C01] [C03] 307–320 [C04] 331–349 [C05] 286–302 [C07]–[C09] [C34] [C37]–[C39]〕

```claims
C01 | sha | T5\cl_mainline_operations_20261222\WF_AUDIT_1049_r3.md | a064bbdefa35a339b32b70576132553a87bac42f69ab7631c4344ab9857f8ac8
C02 | sha | T5\cl_mainline_operations_20261222\WF_S3_CHECK_1056_r2.md | 82ba008a98cc0d5ee5874ceafbe391ba26d8d3b49a1f0721bc2c305c10009cfc
C03 | sha | T5\cl_mainline_board_20261222\MAINLINE_BOARD_20261222.md | 281ae9341ae52be08c63a6c7be6043d0c03ecdf70a7a8b3ec708d94b6f8a3189
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C05 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C06 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40
C07 | sha | T5\cl1330_keyan10\wf\approval22\addenda\TIME22.md | 994122c1efb46bdc9fdde5e8640eb56dd53f4f3b18ab8bd472e0b9c27c3c8f07
C08 | sha | T5\cl1330_keyan10\wf\approval22\addenda\ROLES22.md | fcb079d3a78e231f887e4a99d1b2d3a1dc3eb4b0c9802b340f1542937be56db0
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r2\COLD.tsv | f0b3c3104d35562a306a6e0efb1c874ee8cdafef2bfe2cf677f1c86d1f80b13d
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\integration.py | 9cbc8c0b3317ff2ac05420e600ed7383618afd2a6b498b582482c7d176c05311
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\join22.py | 3e40f3ea5bba16c36e2b84372a09f62f7bd69947ccd4d07fe67fed5028379c78
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\fullpass.py | 35461ddadad1ff9584cd2fac3a78b431abc15e6341e8965402d8a0577ea80b9b
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\points.py | 717faf833f0236fa79d8daaa7b294341527983c97488f1c8d15a00e7375da563
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\strata.py | 216ba9c7125934649834e6eb8888aff4e305931c83cb55dd7bd8f8eba9271f56
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\p7_pc\p7.py | 5fd547dccac625fa5c3438f5344d56f69feed6237f68becced18f604930d6499
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\a13_r2.py | a404e831c864c3e16a11dc0c73ac124dbbde6d1f995926f3d2c1687bebb3dc38
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\host13.py | a82f64752f660d659525c6e183928bc806c8d47fa9e3d33f86238609770c2d38
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\chain.py | 1293da6c0de0fe58c0d2ca83460c7365ab99a0b23d39341dd027d7d44c82889f
C19 | sha | T5\cl1328_wf_origin\nuplan_s3_pc22\r3\same_pass.py | 0ad630ae77707e0c5f335529980bc46bd7364c89400c7f46062609b863aecb7c
C20 | sha | T5\cl1328_wf_origin\nuplan_s3_pc22\r3\delta_r2.py | 8fc77d02b95b39c201c7f94d095737638d0e6f598d53156fb9542d03966afab6
C21 | sha | T5\cl1330_keyan10\wf\approval22\addenda\predictions22.py | cc9e3df254954e8965db1dffaa185e50ed16758c6ae0dd29e16066ea84be4e00
C22 | sha | T5\cl1330_keyan10\wf\approval22\addenda\test_predictions22.py | d8ed19fd73c1603d15b90e8620512018f64d0dd0ab61d2dd3ec816b08d5a734d
C23 | sha | T5\cl1330_keyan10\wf\approval22\addenda\test_predictions22_01.txt | f1812c1bd67734c620e8d395ad1e1a4fe4c886ffa9978394723a56c087ae3c64
C24 | sha | T5\cl_mainline_operations_20261222\s3_p7_joint_pc_r2.py | 60b019f4d80946c8141ce64fa27bf8ccd928c66e3fe49cded3afd57ed70851f6
C25 | sha | T5\cl_mainline_operations_20261222\S3_P7_JOINT_PC_R2.txt | 87e1d4d0864bff3952f93f56027a45108f8af8f3425b573443dab085f5d7088a
C26 | sha | T5\cl_mainline_operations_20261222\wf_synthetic_combo.py | 5b511c5dd600a37b69d5e7c69ae42cacd29be90ccc49a26ccff2d4e9ede8672d
C27 | sha | T5\cl_mainline_operations_20261222\WF_SYNTHETIC_COMBO.txt | aacd6e4c523b58ee95ad2b3113e9db111e659d8e06d4caae737ab93856ca8650
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\BINDINGS.tsv | 7a46237f55d9a969d131169a591144d35e0598312ead7d03bf2229b006f6f408
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\boundary02.txt | bae1d5dc1729b5cc8dd10c5a742aada59cc9e3333a19e5b14c13a373a6381ec1
C30 | sha | T5\cl1330_keyan10\wf\approval22\addenda\s3_isolation22.py | 6ab6288562b078ed1c7fecfa9259d3c095db7c0c1333878dbd7a6389ee8ace7f
C31 | sha | T5\cl1330_keyan10\wf\approval22\addenda\exposure_r2.py | 585f2397b415137682ef28c75fd2198ab0a430b273a5cd76ccfed3bbd64e7302
C32 | sha | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
C33 | sha | T5\cl1330_keyan10\wf\approval22\addenda\check_r2_02.txt | 6cd007bb6f38b64a9200adf07ae902111e52ef836d89c19ac63308b9f2403975
C34 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\bridge.py | 40df866436a1682f5b36f7a13b8c41da5ed4e1e5a641a460c94289bc2af2538d
C35 | sha | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C36 | sha | T5\cl488_projection_sign_core\IMPLEMENTATION_SPEC_v1.md | fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c
C37 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10437_10.4.42.241\stdout.txt | 3140d89af389239a5acb4a94184583edc050c36c01f52762bf9cf08d953d53d2
C38 | sha | T5\cl1330_keyan10\wf\approval22\addenda\CHECKPOINT22.md | 3297f61717f0ac2718ffa86b6447135c3f5b374415e1d8f1ed8382d24797bc42
C39 | sha | T5\cl_mainline_operations_20261222\OPERATIONS_1010.md | 0c8f954a36e7dfe67c117180b5d1bc165325010ad77b36c4e1a864f0eccf5d2d
C40 | sha | T5\cl1330_keyan10\wf\approval22\addenda\positive_cells22.py | 83a649256436434adff75a44a26702a68a81e906c20d61714dea2016afc32ae5
C41 | sha | T5\cl1330_keyan10\wf\approval22\addenda\positive_cells22_01.txt | 08527865311b0d0737a7ce1065b1ecbf05f8e4dae8b4e455a039078c053f6b42
C42 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\edges.py | 71859eced9928db016fd6776f0eccabe300a160697a641831ccedc987a0a3108
C43 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\edges01.txt | 9884fe94b3ae8fec266e9583d17f32dbaa7f811959182daca794f40535da70f5
C44 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\BINDINGS.tsv | b29ea0e5fe870209186a200fa38273d1e3e63d3ad4dd43fd8c41478e50b66edb
C45 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\run01.txt | 6b43e679b8b56d08d4bb34eefe107b37e38e1e516adbc3db78a35413fdb1d308
C46 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\a13_pc\A13_SOURCE_r2.md | c559739d499d4acbbc1e8ef41c43c17f29c94b73359053ff1453523e5b5e48d2
```
