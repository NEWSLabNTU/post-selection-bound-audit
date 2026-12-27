# Wayformer nuPlan A13 | 冻结图与跨城历史日期 [C01][C09][C10][C11]
Tier 3 - [C09][C10] 错用同城标志会改变原分层。
Action: none

SUPERSEDED-OK A13_SOURCE.md 旧版未逐项说明历史来源的用途，现补，保留首次拒绝。[N01]
SUPERSEDED-OK CHECK.json 保留十项拒绝与首版接口实证，CHECK9.json 为修订后的错图接口。[C05][C08]
SUPERSEDED-OK a13.py 仅对应第一组合成，实用接口按 a13_r2.py。[C31][C32]
SUPERSEDED-OK PLAN.txt 对应首次夹具的失败，实测按 PLAN_r2.txt 和独立 PLAN9.txt。[C03][C07][C35]
SUPERSEDED-OK fixture13.py 只留首次失败，产物来自 fixture13_r2.py。[C02][C03][C36]

**最小缺项为训练日期的真实独立投影及受托认证。** 其余来自同次已有输入。仅限本机公开代码、登记、管理回执和虚构日期。未列读留出、未开真实输入、标签或私件，未接站、未签发，未改 first22_r2 或 INDEX22。当前不具备真实调用权限。CL635 v6。[C01][C24][C25][N01]

## 定义和前序 [C09][C10][C11][C15]

1. Stage 2 第 228、234–245 行、R 第 36–37、322 行、W 第 124–130 行保留四参数各自的城市、连通块、日期三张描述表，点值按实际有效日。无合格窗日记 NA。先保留原整图，再限制有效支持。其余 A13 描述量仍由 9 岗原表计算。[C09][C10][C11][C12][C32]
2. 原讨论材料第 25、14 行的车日共享车辆 token 或日期即相连，等价于原补充 05 第 10 行车辆 ID 与日历日期二部图，每个车日一条边。使用全部 243 条边。按边数降序编号 1、2、3，分别 150、92、1。车辆 token 不作真实物理身份断言。原 join_stats 第 190–213 行可复算。规模不符仅该层 NA 并留原因，不能另按城市或有效子集重分。[C13][C14][C15][C16][C32]
3. 原补充 05 第 11 行和 join_registered 第 132、163 行为旧 AutoBot 的同城窄口径。W 第 126 行明确独立，原 O18 标志继续给原表。A13 两布尔量按日期作三值 OR，任一真为见过，二者均假为未见过，其余未知。来源缺失不能用总体计数填行。[C09][C10][C15][C17][C32]

## 来源与受托接口 [C01][C30][C33]

- 241 原 CL999D 第 13、27、118 行及脚本第 13、15、948、957–961 行指向 /home/thsxw/cl999_ho7b_decision/transfer/list_ho7b.csv。沿同一 build.roster 的原摘要，从 243 行 recording_id、vehicle_day、city、vehicle、date 建图。原 vehicle_day 拆分保留车辆编号字符串，27 个编号、86 个日期，未认证城市另保留。只用原映射，不二次读清单。[C18][C19][C20][C21][C37]
- date_seen_dev 来自原 CL999E 的 241 私域 inputs/exposure_ho7b.json，同 projection22 所用原字节。第 7 项先核原清单、窗口及标志身份。原代码第 84–90、109、163–171 行有开发日标志和训练池摘要，无跨城市训练日期。原 243 端开发登记为 /mnt/disk1/thsxw/unitraj_av2_v1/cl999_ho7b_exposure/dev_ctl/inputs/development_v2_full_recordings.csv，无需另取。实证 92 车日真、151 假，29 个不同日期重叠。两套日期原解析失败 0。[C14][C22][C23][C24][C25][C30]
- date_seen_training 需在获准来源端从原 /mnt/disk1/thsxw/cl417_exposure/p1/work/train_pool_v2_recordings.csv 只取 vehicle_day 日期。P1_P2_RESULT.json 与原表历史核符见 e1 第 61–65 行和回执第 28–29 行，原固定摘要见 p1_index 第 31 行及 make_deletion_sets 第 5–7 行。后者也给出 PC 同源路径，不表示当前可访问。未核实时留存。原 564 录制对齐，44 个跨城日期重叠用于校验。[C09][C14][C22][C25][C26][C27][C28][C29]
- 授权后由原受托来源端 project_training(raw) 核整件原摘要，只产生排序去重日期、来源摘要、录制数的私域字节。只在获准通道转交，原端独立认证其摘要。241 同次传 bind(roster,exposure_bytes,training_bytes,roster_sha256=...,training_projection_sha256=...)，给 9 岗逐 vehicle_day 的 city、vehicle、date、block、date_seen_dev、date_seen_training。此处 exposure_bytes 指 CL999E 原件，host13 的同名参数为后续 wf-exposure-22。两者不能互换。[C01][C22][C30][C33]
- 启封前冻结代码、来源和分层定义。接标签前原端同次固封 build.roster、原 CL999E、训练日期投影的独立凭据、完整日映射及 graph_status(days,join_stats.connected_blocks) 的尺寸、状态、原因和映射摘要，关联已核共同键。来源或鉴真缺项保持未交，错图单独 NA。日层不能泄出私域。旧日期原件已证明无解析异常，签定批次的字段冲突须停核，不强填未知。[C01][C09][C11][C15][C16][C25][C30][C32][N01]

## 合成边界 [C02][C05][C08]

首版夹具在读程序常量时误取元组目标属性，保留失败说明。修订后用虚构的 2100 年日期和原 roster22 映射，隔离调用原连通块及 9 岗校验函数。243 日全图通过，改变同城字段不改变日期结果，三值逻辑及 10 个拒绝通过。增量仅接 9 岗 a13_r2，移动一条边得 242、1，图表 NA，城市和日期保留。SYNTHETIC_DAYS.json 仅供合成。未实测真实输入摘要正例、完整服务或正式表。原版 a13 对错图的限制由 r2 处理。[C01][C02][C03][C04][C05][C06][C07][C08][C16][C18][C31][C32][C34][C35][C36]

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\a13_pc\source13.py | c437660405b6e48e7c9d39ed9ec143f095dde54250e4521ba83dadaa0035b0ad
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\a13_pc\fixture13_r2.py | 57503f32f10e39892a485f2c10b062c5ae41e5708f5d6136dc9666122e1c00ca
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\a13_pc\PLAN_r2.txt | 8c87f78457c329ddab0e3abc44df3512cfb23e9309e9a62d82ad5e5ebced752d
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\a13_pc\SYNTHETIC_DAYS.json | 87bd24c008bf4b721c254bebec69c6b96fb60942fb2f8ab1e144bba6b77b7a37
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\a13_pc\CHECK.json | 848add45255fe910a5e27924b361149770440838d30f9fa1319c9e614e498a97
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\a13_pc\check9.py | a93d9bab845fd7707b79cedabc39a3c00613ab1185f5e129a1d218bf5a316d19
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\a13_pc\PLAN9.txt | 1960235c5904b2ca002868d4bac32273d54a224caf6f2c7d9552dba6af0729d6
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\a13_pc\CHECK9.json | 4516c7b845be2a42950dbc16368be69002df6d7da8bfb15447fd35959b3b7389
C09 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C11 | sha | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
C12 | sha | T5\cl134_registration_amendment\RULINGS_2026-11-13_0932_estimand.md | d730f2af851a5e702a0be0f079a51ef64d5357f87ac3f607527438e24d3b54a2
C13 | sha | T5\cl136_external_views_inference\PACKET_INFERENCE_v1.md | 3b38ecbd7965a1d2394265e90f08b8372bc6f399367207cf5ea40eefd712690a
C14 | sha | T5\cl138_external_views_estimand\PACKET_ESTIMAND_v1.md | 9f2a1fb0b68e9fc82b93016787d298334d0e2d6ad97636005755bb42a066a44a
C15 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_05_CL999G.md | 13a2a6b1a3a66fea4682d88d30250c9a5a4ac90ccb958decfbd761a8c86f1e35
C16 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_stats.py | fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1
C17 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_registered.py | 7072f8834f0eb65525be55c8f80fa5e8a4585c7685172765cf9113f854cb2fa7
C18 | sha | T5\cl1330_keyan10\wf\approval22\roster22.py | 8be0c79fdf8e66d35a147eb287b92dbbf124620e9b465f7fa725b191908e5cb8
C19 | sha | T5\cl1330_keyan10\wf\approval22\mapping22.json | 96334abe06a097a9464e33a9a1586ff5f1f43d43dc7a53bdb51728804c9038bb
C20 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\REPORT_CL999D.md | 11dadc3233be66fc26ff305467cc4d56f5a089e03ba2d0cf88adcdee822e4815
C21 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\s2_241_decrypt_prep.sh | 2df9ea1f8b2e7196bc62c692a5b36cae398af1d1354af430f0b9514b1230efa3
C22 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\code\assemble_exposure.py | e68a3968291d5767af42e81cb1131e8c9837b0b55deb74902d425d1d4e080a99
C23 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\scripts\e4_243_job.sh | 1de19f4f173943ae4a1a2dac2f2ede5acbe5d17fd708225072da5ee5a01f4f57
C24 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\REPORT_CL999E.md | dc177f9d7a66749b40a4099a32f3d4fb904a3a4f78696693e7bdaf757c0c1e33
C25 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\st_e_02.txt | 0c63f236817e111a7675b67b553ea63ad164561a6f34ef4e44cf70447152b2a2
C26 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\scripts\e1_243_walk.sh | 1ee7d1d28ef1b6cc37ccd31872da697d895409bd780acd17dda8d6a95cd05255
C27 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999e\records\e1_243_walk_console.txt | a5babfff4580a64f853257e9c983c6c860ea0a413e237cc9a4e79f4daeb50f63
C28 | sha | T5\cl417_exposure_retraining\remote\p1_index.py | d3f9ac257b9f0a1bb86141d146ff3c5a185bb2955e4f2838a356c53df6210418
C29 | sha | T5\cl417_exposure_retraining\lists\make_deletion_sets.py | 6da3cdc72a85405988d665a0256119bd6306cc95efa88379bc102803d54c37b5
C30 | sha | T5\cl1328_wf_origin\nuplan_item7_pc22\projection22.py | a37b5fc9696b3f49d89d165807c6b0c00818f91b99694352ca7076f7d78f54cb
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\a13.py | a71829ed80b02acf0cece7b5808162bfbfc85cdfe2e9f0b0f8b86b26d583e676
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\a13_r2.py | a404e831c864c3e16a11dc0c73ac124dbbde6d1f995926f3d2c1687bebb3dc38
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\host13.py | a82f64752f660d659525c6e183928bc806c8d47fa9e3d33f86238609770c2d38
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\r2\day_bands.py | 6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4
C35 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\a13_pc\PLAN.txt | 8eeb36ca514f20ccb50d6b24c15cd8947248db3748934fa76a70ae6fa4aeda7e
C36 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\a13_pc\fixture13.py | 8ff69251fe485a7818d12ffe5086686d0b1238d6a06474bf5fbb1eac0eb9bd93
C37 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\attach241.py | f111a1cb17a03967637c5481a561c12854a5258bf2d80a3720dea26a43cfa527
N01 | nocode | 本轮工作范围、权限边界、职责和待办的受托交接
```
