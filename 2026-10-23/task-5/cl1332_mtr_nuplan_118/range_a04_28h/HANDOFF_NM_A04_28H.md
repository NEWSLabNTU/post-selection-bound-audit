# 28H　MTR nuPlan 开发集 A04 内存适配交接 [C1101][C1102]

Tier 1 - 若错接全窗、对象或资格，覆盖分母会错。保留原件，凭独立原序和单错手例定位。本件仅交本机路由 [C1101][C780][C1712]。
Action: none
台北 2026-12-28 17:33。118 原岗在 range_a04_28h 新增适配、计划、手例和核对记录。只用虚构字段，无实际数据、现场动作或计算费用。后续用途限统筹和共用岗核接口 [C1101][C1090][C1110][C1111][C1116][C1118]。

**交接结论**　五项结构性质与 35 个单错拒绝均按预定结果通过。可交共用程序核对输入结构。实际开发集范围和原域凭据仍未验证。噪声 N08–10 在已持普通行政目次中无新增独立签收出处可补，按第 16 行维持缺证与旧停点，未为此开件或检索 [C1101][C1114][C1116][C1141][C1142][C1118]。

## 0　第零步 [C1101][C1102][C1105][C1106]

按第 07 版 research-core、research-analysis 和核对纪律 v4。第零步原输出第 1–56 行核 16 份点名材料，含 7 对正文与相邻回执的原摘要、末行及填时绑定，另核两技能摘要。仅用本行与共用部分。已持原答未增站点、用卡、研究读取或实验权限 [C1090][C1800][C1105][C1106]。

对照原交接第 15–29 行、28D 核收第 30、45 行及 28E 核收第 15、20 行，已有方法和共用验收均未证明 MTR 的实际全窗或合法菜单。当前派发只补内存适配，未发现与本行理由相反的原证。共用三件沿下列已交版本，未复做静核、旧验收或其他岗任务 [C1712][C1713][C716][C1103][C780][C1104][C1714][C1715][C1758][C1759][C1804][C1805]。

## 1　接口及实际缺证 [C1101][C1712][C1110]

- 入口为本目录 nm28h.py 第 189 行的 adapt_nm(origin, days, histories, replacements)。同一进程使用原 history_d1 类型。返回 c、history、menus 三件，同批同序，仅供原域内存衔接。下游仍由共用岗按原接口接 summary_d1.report 和同批原返回字典对应的 counts_e.increment。本次未调用这两个归约入口，未产生统计表 [C1107][C1108][C1109][C1110][C1130][C1138][C1139][C1140][C1804]。
- origin 是独立构建的全选签收投影。按原序逐位核批、索引、窗符号、录制、锚时和中心，拒绝用子集、字典序或动作调度序顶替。days 由独立缓存索引按同键提供非空车日和绑定凭据，不从记录名推断。缺主视图、原序、完整对象池或分离历史证明时整批不接 [C1712][C780][C1110][C1131][C1132][C1135]。
- histories 对齐输入和分片两个符号凭据。按 21 格、100 毫秒的名义历史轴，原槽与槽外分别核身份和布尔掩码。只投影自车平面位置、航向正余弦和其他对象平面位置，有空隙保留空隙，候选提前消失仍保留有效历史。锚速只传独立原列。输出对象按独立未截断名单排列，去自车和填充 [C1712][C1758][C1107][C1110][C1133][C1134][C1135]。
- replacements 沿本模型同批同键的已核替换对和紧排后身份见证。核换出槽、换入下标、次序和去重。完整非空、完整空集、未知分别保留。缺凭据以两处 None 占原窗位置。只有一边为空表、另一边未知时拒绝。对象数不判资格 [C1712][C780][C1110][C1136][C1137][C1144]。

**真正前件**　118 原岗仍需获准的全选原序、历史专用来源与成员掩码、完整原池及本模型独立实证菜单。原构建与历史缓存保管岗需核逐窗双摘要、录制与车日同键签收。统筹另接实际读取与验收手续。本件只验证所给投影之间的一致性，不能鉴定签发者、证明未遗漏的真实成员或从一致自报的空表推断真实不可换 [C1712][C780][C1101][C1110]。

## 2　事前计划与一次验收 [C1111][C1112][C1113][C1114][C1115]

事前计划先经文证并填时，入口核原计划和旁证后执行。扫描第 26、29、70 行留有顺序、实际退出 0 及调用参数。records/accept_nm28h.txt 第 1–13、68–75 行留有 7 件前后摘要及结论。全程未接实际加载器 [C1113][C1114][C1115][C1116][C1118][C1142][C1143]。

| 性质 | 虚构手例观察 | 原输出行 |
|---|---|---|
| P1 | Z、A、M 保序，错序、重键、缺窗等拒绝 | 14–17、30–36 [C1116] |
| P2 | 按录制与车日投影，错录制、缺车日或凭证、异批拒绝 | 18、37–40 [C1116] |
| P3 | 两组缺口、锚点和独立速度缺失保留，混存或掩码错误等拒绝 | 19–23、41–50 [C1116] |
| P4 | 去自车和填充，原池顺序保留，同数异身份及缺全池凭据等拒绝 | 24–27、51–56 [C1116] |
| P5 | 同规模窗可分别为可换和未知，完整空菜单另列。换入错位、错误紧排、未知改空等拒绝 | 28–29、57–64 [C1116][C1144] |

验收使用手写预期和指定错误类别，逐例名称与次序相合，手例未变。35 处单错均按预期受拒，未重跑共用距离或计数验收 [C1111][C1112][C1116][C1141][C1145]。

## 3　前提底单与破坏性命令扫描 [C1117][C1118][C1800]

本轮 Codex 自 28H 点名至扫描入口共 27 条可见工具调用。原样输出见 records/scan_nm28h.txt。第 31、33 行的 16 处命中均为创建扫描器时的匹配词，未执行其中任何命令。第 35–68 行逐件标明前提、背景、工具，第 69–73 行补参数与界限。手工补列本扫描器、扫描结果、本交接及相邻回执、文证门和摘要回读。未扫描库内部、其他会话或后续执行。没有站点调用或现场读数，手例无应有而缺的输入，真实前件见第一节 [C1117][C1118][C1800]。

```claims
C1101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_RANGE_AND_SOURCES_28H.md | b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b
C1102 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt | 35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f
C1090 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_resume_28h.json | 29bbd2c5bc4f756ef07d583bb4ff298573c86344da72a3f985937d6f39560acb
C716 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md | 3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218
C780 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md | 4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e
C1712 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\HANDOFF_NM_A04_28D.md | ccc84ef1a9a05135eec8bc3f0b27d7c0c3c50124b83084bda1e4ea4052a14577
C1714 | sha | T5\cl1329_keyan11\range_a04_28d\HANDOFF_A04_28D.md | 66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec
C1758 | sha | T5\cl1329_keyan11\range_a04_28d_distance\HANDOFF_A04_DISTANCE_28D_01.md | ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c
C1804 | sha | T5\cl1329_keyan11\range_a04_28e\HANDOFF_COUNTS_28E.md | 2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1713 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\CLAIMS_HANDOFF_NM_A04_28D.txt | a3b9052fd12fb93e278e7d049b87108ac01b8ddba951bd6b8b8164b7a0a1e078
C1715 | sha | T5\cl1329_keyan11\range_a04_28d\CLAIMS_HANDOFF_A04_28D.txt | 42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693
C1759 | sha | T5\cl1329_keyan11\range_a04_28d_distance\CLAIMS_HANDOFF_A04_DISTANCE_28D_01.txt | 3c7f10cfc0660d4399e8d5de0b8ee61ed4a80916eb0254d210dc2f8fd303479e
C1805 | sha | T5\cl1329_keyan11\range_a04_28e\CLAIMS_HANDOFF_COUNTS_28E.txt | ca9fc9cea41acc034aeddee7307cd93a87448dc43648e291702fa7bdad534114
C1103 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_A04_COUNTS_AND_VIEWS_28E.txt | c9e2e209be32797443d20ea5cad65e22cd48bbffaad62172649c9a7aa2638b36
C1104 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.txt | d53ac3262984381817ddd73ace4228d80d9ca24a3a255b3d4e31a7c1178ebca4
C1105 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\step0_nm28h.py | fb65800804659e94265737ebddaf47fdb5b0934a7f4d5632e8097d08e6970997
C1106 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\records\step0_nm28h.txt | 49d19575310267c8810be3c938c4b57739ef4e39a35bcee77eebed77a2c2f203
C1107 | sha | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281
C1108 | sha | T5\cl1329_keyan11\range_a04_28d_distance\summary_d1.py | 98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36
C1109 | sha | T5\cl1329_keyan11\range_a04_28e\counts_e.py | b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb
C1110 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 77cc4168d05914e628e412172f48a3144bd5860008f6aa9b5b075e0eb96c708a
C1111 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\cases_nm28h.py | 6b7754cff3b95115b34f4b56dd8fc81f3a5d651995fbb20c493ab79c246224ad
C1112 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\verify_nm28h.py | 8132a2a5659f67a348c9fbeef6c000cd0814b6a101c9a444e225821fccb56f08
C1113 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\run_nm28h.py | 4408d52911745aec2e2912893a8c817ff59e45e14e44c213d3a11e426d1e5e3a
C1114 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\PLAN_NM_A04_28H.md | 24bd5f3713e6078d242af94c99c7f2565aa24cd1e62a4ce760a01478a609399d
C1115 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\CLAIMS_PLAN_NM_A04_28H.txt | e91fc9154116a59622b32036d5bd4c1e3279702490bd147dcb553299b638c06d
C1116 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\records\accept_nm28h.txt | a1fb35f3c52dfd5b6a9a4df428163a5da60815d937666c809d0dbabb950f254e
C1117 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\scan_nm28h.py | 6b4b123ffbe4dd0d685bd536cff1a843991fece46b0469726468501389e5fb5b
C1118 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\records\scan_nm28h.txt | 6faf71ffd418bfc74b82d5936080fc28aaf3eb36c8f48f740f96f03910a5760a
C1130 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 189 | contains "def adapt_nm(origin, days, histories, replacements):"
C1131 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 207 | contains "zip(ordered, days, histories, replacements)"
C1132 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 221 | contains "d.bound is True and H.text(d.vehicle_day)"
C1133 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 157 | contains "_project(w.cand, b.cand_ids, 'cand')"
C1134 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 160 | contains "speed = w.ego_speed_t0_mps"
C1135 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 115 | contains "set(b.roster) == set(participants)"
C1136 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 183 | contains "edit.post_ids == after"
C1137 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 169 | contains "if m.bound_pairs is None:"
C1138 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 227 | contains "return H.Contract(*_CELL"
C1139 | line | T5\cl1329_keyan11\range_a04_28d_distance\summary_d1.py | 57 | contains "def report(c,history,menus):"
C1140 | line | T5\cl1329_keyan11\range_a04_28e\counts_e.py | 26 | contains "def increment(c,history,menus,base,*,candidate=None):"
C1141 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\records\accept_nm28h.txt | 67 | contains "Single-field denials: 35"
C1142 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\records\accept_nm28h.txt | 75 | contains "RESULT: PASS"
C1143 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\records\scan_nm28h.txt | 29 | contains "observed 0 expected 0"
C1144 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\records\accept_nm28h.txt | 29 | contains "observed (0, 1, 2) expected (0, 1, 2)"
C1145 | line | T5\cl1332_mtr_nuplan_118\range_a04_28h\records\accept_nm28h.txt | 65 | contains "case names complete and unique observed True expected True"
```
