# 28H NW　Wayformer nuPlan 开发集 A04 适配交接 [C101][C124]

Tier 1 - 键错位会改变分母，误填锚速会改变分档。保留全窗及各项缺证状态，由独立原序和原速列核对 [C101][C106][C114]。
Action: none
台北 2026-12-28 17:32。本机虚构字段验收通过。共用岗可从 nw28h.adapt 返回的 Batch.inputs() 接全窗三元组。原域签收和读取权限仍待核，未出实际范围表 [C101][C124][C127][N01]。

## 0　第零步 [C101][C102]

按第 07 版 research-core、research-analysis 与纪律 v4 核点名的 16 件。七份旁证的正文填时后摘要与末行 PASS 均符。本人答复只涉及协调接续。核对 28D 本岗第 2–3 节、共用交接、距离续件和 28E 开发格，未见与本次理由矛盾的文证。全窗与可换窗分列，原锚速独立，开发格保留实际对象数及固定原点定义 [C101][C102][C103][C104][C105][C106][C107][C108][C109][C110][C111][C112][C113][C114][C115][C116][C120][C136][C137][C138]。

## 1　接点及有效范围 [C114][C117][C124]

- [nw28h.py](nw28h.py) 的 adapt 接独立 Contract、eval_windows 的 Eval 元组、windows_index 原键元组、同序 Window 和 Menu 元组。限定 nuPlan_dev、Wayformer。original_order、same_batch、full_pool 为独立前提位。用 history_d1 的同一套类型，先查两份全窗序列和可换索引的唯一性及 UTF-8 严格顺序，再逐位对齐。未排序修补、未把重复键转成字典。录制与车日逐窗核，录制只能对应一个车日 [C106][C114][C117][C124]。
- 历史和掩码已经隔离，无效位用 None。核自车首槽、21 帧、锚点原点及完整对象池。speed_source 限 ego_speed_t0_mps，按窗与 Window.anchor_mps 比对。两个位置同时缺失则保留缺失。手例中首窗位置不动而原速非零，历史弦速不能补原速 [C110][C112][C114][C124][C127]。
- 已核合法对按物理身份核槽内外归属、唯一性及完整性。空菜单和缺证分开。缺证传 Menu.legal 为 None，列入 unknown_keys。只在资格已知处核原可换索引与 eligible_keys 的逐位对应。该索引不能为未知窗自证资格，未知项未核销时不能宣称可换全集已证 [C106][C114][C117][C124][C127]。
- inputs() 原样交回 c、history、menus，保留全部窗。下游 summary_d1.report 和 counts_e.increment 仍须使用同批原对象及原返回字典。本轮只核其接口，未调用汇总、计数、距离、旧验收或真实加载器。凭据位只演示接线，不能证明来源。原保管端仍需证实历史专用来源及读取版本和权限、全窗原序、独立锚速、录制与车日及三颗各自同池和完整合法菜单 [C104][C106][C112][C114][C117][C118][C119][C124][C125][N01]。

## 2　验收计划及原输出 [C125][C126][C127]

[事前计划](plan_nw28h.tsv)逐行列明手例预期、来源、单错和脚本摘要。第 21 条先取计划和程序摘要，第 22 条以 python -IBS -X utf8 运行 check_nw28h.py 一次，退出 0。[原输出](records/accept_nw28h.txt)第 2–5、43–44 行为程序身份和路径，第 6–14 行为九项正向比对，第 15–42 行为二十八项单错拒绝。第一例全窗依次为 w1、w10、w2、窗，可换为 w1、w2、窗。单撤 w2 的菜单证据后只有 w2 列未知，已证可换为 w1、窗。计划、核对脚本、适配和共用类型件摘要前后一致 [C117][C124][C125][C126][C127][C135][C136]。

## 3　前提文件与扫描 [C134][C135][C136]

[本轮命令和底单](records/inputs_nw28h.json)按编号列前提及支持小节、背景与工具。[扫描输出](records/scan_nw28h.txt)覆盖截点前 23 条本机命令、八次草稿写入、三件新增 Python 源码和一个本机工具脚本。所列破坏性及远端命令头未命中。未覆盖解释器和既有程序内部。截点后只补底单、扫描与输出、摘要核对、本交接与相邻回执及 records/gate_nw28h.txt。无服务器命令和现场读数。第 1 节的实件前提不在本次读取范围，未列目录找件 [C101][C116][C134][C135][C136]。

**自用工具定位首错。** 第 13 条附加自查把 handover_digest.py 误设在 v6 入口同目录，文件不存在。此时未执行文证门或手例。仅按纪律 E 处理自用定位。保留[原错转录](records/location_first.txt)、[原值诊断](records/location_raw.txt)、[原因和差异](records/location_change.diff)及[更正输出](records/location_e1.txt)。依环境第 25 行与 gate_all.py 原定义，另名脚本对同一工具按原入口指定的位置取摘要一次。未改工具、批准件或验收预期 [C116][C121][C122][C123][C128][C129][C130][C131][C132][C133]。

## 4　行政接点 [C101][N01]

对本岗 N04–06、N12 的询问，仅沿已持行政目次。噪声和开发 B4 均无可补报的新增独立签收位置。既有生产、放行或缺项说明均不能代替目标签收。本轮未新查该支，原停点保留 [C101][C135][N01]。

```claims
C101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_RANGE_AND_SOURCES_28H.md | b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b
C102 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt | 35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f
C103 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_resume_28h.json | 29bbd2c5bc4f756ef07d583bb4ff298573c86344da72a3f985937d6f39560acb
C104 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md | 3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218
C105 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_A04_COUNTS_AND_VIEWS_28E.txt | c9e2e209be32797443d20ea5cad65e22cd48bbffaad62172649c9a7aa2638b36
C106 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md | 4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e
C107 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.txt | d53ac3262984381817ddd73ace4228d80d9ca24a3a255b3d4e31a7c1178ebca4
C108 | sha | T5\cl1329_keyan11\range_a04_28d\HANDOFF_A04_28D.md | 66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec
C109 | sha | T5\cl1329_keyan11\range_a04_28d\CLAIMS_HANDOFF_A04_28D.txt | 42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693
C110 | sha | T5\cl1329_keyan11\range_a04_28d_distance\HANDOFF_A04_DISTANCE_28D_01.md | ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c
C111 | sha | T5\cl1329_keyan11\range_a04_28d_distance\CLAIMS_HANDOFF_A04_DISTANCE_28D_01.txt | 3c7f10cfc0660d4399e8d5de0b8ee61ed4a80916eb0254d210dc2f8fd303479e
C112 | sha | T5\cl1329_keyan11\range_a04_28e\HANDOFF_COUNTS_28E.md | 2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae
C113 | sha | T5\cl1329_keyan11\range_a04_28e\CLAIMS_HANDOFF_COUNTS_28E.txt | ca9fc9cea41acc034aeddee7307cd93a87448dc43648e291702fa7bdad534114
C114 | sha | T5\cl1331_wf_nuplan_142\range_a04_28d\NW_A04_DEV_28D.md | a6786d8d2c7f6bb06157af9fc6a8eb93b0fe04bc03b08682cfc81bebc0cc371c
C115 | sha | T5\cl1331_wf_nuplan_142\range_a04_28d\CLAIMS_NW_A04_DEV_28D.txt | 6868165e5d8d8eff8844b3df9b08bcd6f8f463ae10c07d3ba7da58c0b2708789
C116 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C117 | sha | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281
C118 | sha | T5\cl1329_keyan11\range_a04_28d_distance\summary_d1.py | 98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36
C119 | sha | T5\cl1329_keyan11\range_a04_28e\counts_e.py | b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb
C120 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C121 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C122 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C123 | sha | T5\cl834_reviewer_dispatch_conflict_check\handover_digest.py | 9fe66067028f862ef74b251e08f81895d5232be570889c91fec8f784235f6100
C124 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\nw28h.py | e8aa04a768156abd9a469680e262db57670abe0f7e74d5f87a269b2338afd5cc
C125 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\check_nw28h.py | a8072dee7bc7ad660ee17169d3d786f2b699191204c7f7b5c162dead86de7210
C126 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\plan_nw28h.tsv | 471b7832f91a672437d896e90307b0303a5c76d6a355f89813d9bb1e91984125
C127 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\records\accept_nw28h.txt | f8b7d82da6c84fa0efd915fba4523cd708b821f0dfad12734b080f38bacd4509
C128 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\records\location_first.txt | 89f12dddb2a83a8d5a3a8bf13dd5d70fa90f347bff951373bdd3358e87019444
C129 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\location_raw.py | 8dd748452115691e423f9ddc25af6d79f413ebc462213fde609c528a5d48ca8b
C130 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\records\location_raw.txt | 855297d6dfc4e487c3394dbbef8253d7bd7d851625685e41676865518767351a
C131 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\records\location_change.diff | 0b4b2dd7d419839aa17e1713890c56c026bf59af90ec3281e71f156b559b74d7
C132 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\location_e1.ps1 | c9c8db5dd0098749a3f83d6c4d25852d1b07854b3e16ef6b99ceb73f2d255412
C133 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\records\location_e1.txt | 5d4d2f16020f142f95339b7c3087d4eb95ea81342a0b1c6eeb4672fc32a58abe
C134 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\scan_nw28h.py | 32e219ce94e0d865ab9af7ff6d6123d174a2a886ddd00d876dbdb1df769a1835
C135 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\records\inputs_nw28h.json | 6980050a8aa28fde04c68d4e5c616f24bddfd8de4a463169499458f5006e78ff
C136 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\records\scan_nw28h.txt | c2cedb9e4eb905a51eb59861eecdb60268517eff3c523e5686b825622d77efd2
C137 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C138 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本次仅限本岗开发格的本机虚构适配及已持行政结论，未新增噪声或 B4 查阅。原域手续与实际签收仍需另核。
```
