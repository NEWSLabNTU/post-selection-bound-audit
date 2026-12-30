# 29L　Wayformer WOMD 的 A04 历史字段接入 [C1][C2]
Tier 1 - 同时保留槽外对象和真实历史时序才能核距离，独立锚速与缺失决定速度分组 [C3][C8][C10][C25]。
Action: none

## 1　第零步、可接范围和调用 [C1][C2][C12][C14][C15][C16][C17]

按第 07 版两技能和 v4。收到增量后核 29L 原派发、三格计划和交接，三份相邻回执、末行及填时摘要相合，未见与本机差集矛盾的原证。只按统筹点名核普通软件字段约定。29K 入口限定原演练，部署表、程序来源与权限均不转用。本件不依赖 P12 的名单、读端、预测、账本和拟合 [C1][C2][C12][C14][C15][C16][C17][C20][C21][C22][C23][C24][C25]。

**可接同版历史成员的内存投影。** wire29h.py 第 19–21、183–214、286–308 行分别说明原字段、索引和两路历史形状。第 308 行只返回 S0，槽外数据已不在返回值中。原岗若已获本用途授权，须在独立核准的同一历史成员仍含 S0 与 cand 两路时提取下列字段，不用旧函数返回值拼接。wf29h.py 第 11–15、31–50、62–63 行给出坐标、航向和锚速分量 [C18][C19][C25]。

调用方沿三格交接的同一导入环境增加本目录和 NumPy，先取 `batch = wf_history.project(scope, proof, paper_batch, ordered, members)`，再取 `result = womd29.run(scope, proof, batch, offers)`。前件只交域内 WayBatch。后件按原逻辑取复用、待核、缺失及汇总增量，只有获准汇总可出域 [C3][C4][C5][C6][C7][C8][C9][C16][C25][C26]。

- ordered 为独立获准的 A04 Reference 元组，每项给原四键、槽位、槽外原序、原截断前非自车名单、各帧相对秒和本窗锚速有无。时轴须原岗按源核定，不能凭 21 帧或总数补造。先核原场景 UTF-8 序和对象全集，再把标识映成批内顺序符号供旧接口用。批次符号不能验签 [C3][C8][C10][C11][C19][C25]。
- members 顺次给两个字典组成的元组。元数据只有 key、window_id、vehicle_day、slot_ids、candidate_ids。投影只有 s0_obj_trajs、s0_obj_trajs_mask、cand_obj_trajs、cand_obj_trajs_mask、track_index_to_predict。槽内 32 行和全部槽外对象均保留 21 帧，坐标取前两列。自车航向由 33、34 两列按正余弦恢复，锚速有证时由第 20 帧 35、36 两列在双精度下取模，缺失保留 [C3][C8][C18][C19][C25]。
- 原岗需在上游确认本用途、版本、整件纯历史和逐窗源绑定，核名单、全池、掩码、时轴、锚点和坐标单位。若同长数组脱离原件后在不改元数据下被替换，这个接口单凭形状和键不能检出。仅凭本次软件查核也不能证明源文件仍在或可读。缺池或纯历史前提，取成员前即停。legal_basis 必须为 False，资格保持未知，既有速度停点维持 [C6][C8][C9][C10][C19][C25][C26][C30]。

## 2　验收与首证 [C25][C26][C27][C28][C29][C30]

事前计划第 2 节逐项列原依据、手算与单字段反例。脚本摘要在 C26，计划先过文证 26 项。新增两窗首次运行退出 0，73 处核对包含首尾摘要、导入来源和 21 个预期拒绝。没有复跑旧验收 [C25][C26][C27][C28][C29][C30][C31]。

纯人工两窗各消费一次，去自车对象数 33 与 1。首窗槽外含提前消失对象和锚点最近对象。末距有效一窗且为 8 米，历史同帧最近距中位数 2.5 米。第一窗速度 5 米每秒，第二窗虽有数值占位仍记缺，两窗均未据对象数宣称可换或不可换。错序、漏窗、错键、对象不符、时轴漂移、掩码错误、额外字段和资格误报等均按预期拒绝。缺全池或纯历史前提时成员生成器消费零项 [C3][C4][C5][C6][C8][C9][C25][C26][C27][C30]。

## 3　前提与命令扫描 [C12][C31][C32][C33]

从本次 Codex 会话首查至首验取 13 条命令、原退码和三条新增补丁目标。扫描逐行标出前提、背景、工具及支撑节号，列出新建和重定向，所列命令模式无命中。无本机应到未到项、服务器命令或现场观测。本次未读取实物，没有发令或更动在途工作 [C12][C25][C26][C31][C32][C33]。

尾部人工补列。两技能为本轮沿用的背景。本节工具为底单生成、审计与文证程序。截止后仅新增底单、扫描程序和首次输出、交接正文与相邻回执及记录，核摘要和末行。文证程序按自身设计核点名项。扫描不扩至系统内部或其他会话 [C12][C13][C31][C32][C33]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_PARALLEL_29L.md | 4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt | e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76
C3 | sha | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281
C4 | sha | T5\cl1329_keyan11\range_a04_28d_distance\summary_d1.py | 98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36
C5 | sha | T5\cl1329_keyan11\range_a04_28e\counts_e.py | b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb
C6 | sha | T5\cl1329_keyan11\range_a04_28h\route_h.py | 88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44
C7 | sha | T5\cl1329_keyan11\range_a04_28h\adapt_h.py | 1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206
C8 | sha | T5\cl1328_wf_origin\range_a04_28h\wf_a04_28h.py | 4cdf17be269ff2457666b994b8e5a7ca7834b8198acef014954156e3931b6526
C9 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\womd29.py | 658adb7e54536136c60b34085f613a45f94b1faf3b3b9ca8cd39276791f2776e
C10 | sha | T5\cl1328_wf_origin\range_a04_28h\HANDOFF_A04_WF_WOMD_28H.md | bcf4dc21e69972436c452e7f8f5ade136849515c4213d800c3f41252e9f0bd0b
C11 | sha | T5\cl1328_wf_origin\range_a04_28h\CLAIMS_HANDOFF_A04_WF_WOMD_28H.txt | b087b805256f6a842501a7e54a4f72ca1602091e99f11da47c639884e68d5f12
C12 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C13 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C14 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\PLAN_WOMD29.md | 5f2f0149ea3f9ebf402565625b4ae128b509ec5bb2a3e0197a1c7ab3a5a1f0c7
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\CLAIMS_PLAN_WOMD29.txt | 596650cb75023db905bbf27b73fe658de2d2ed5ddcc53d78a3b2661a6cc04e02
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\HANDOFF_WOMD29.md | 6212cd08fa49dac1e24b06c14cdd08e8edd84fa8fa50ed8dc6bab83cbe93f153
C17 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_womd\CLAIMS_HANDOFF_WOMD29.txt | 3ea3f37bf20b78132470550290e7822ba35730922798ecd9b5b18469ee190c19
C18 | sha | T5\cl1328_wf_origin\p12_29h\wf29h.py | 9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f
C19 | sha | T5\cl1328_wf_origin\p12_29h\wire29h.py | b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d
C20 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\origins_i.py | 1951cdbeeba26ba9347da99e8bcabc2f51073086c63523c609c4e9db2fadf392
C21 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\anchors_k.py | 59cefa177de1dfb72a67122daae852610fe166c4517da9db86f354c47c743d2a
C22 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\worker_wf_k.py | 74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577
C23 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\measured_wf_k.py | 42e76f7e2d332a869fcd42dccc12dea66d9589c89b4bcdd91c8185ddca308f78
C24 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\29k\HANDOFF_WF_29K_r2.md | 83a039cfb483a8ff2039c2308360a48daf49b79734f2e35058a7cb6dc69c2329
C25 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_wf_history\wf_history.py | 20ddf78de5533e2fa315c7f9a09e03766f64b30eeef081b47fc9703bf39dabe8
C26 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_wf_history\verify_history.py | 48d9858af8aa5891740cc083a78df7020b864c4aa6ef50d663374ba6f4276f10
C27 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_wf_history\PLAN_WF_HISTORY.md | db5d813a04e75abf0ac0826baa7d6074d8b77f8a99ee7112a09cc394c07c2d41
C28 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_wf_history\CLAIMS_PLAN_WF_HISTORY.txt | 1140ff93016c18c4051d018fd5619524cab38123d2e02864dde39b6d84cac4c4
C29 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_wf_history\records\plan_gate.txt | e21826f00be3b20aa2355727ecbe42ca9d653d8264af36ddbc7f35e28d0ee8b8
C30 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_wf_history\records\verify_first.txt | ad1e3e37925be99b6b32b98c0f8a80ade9f48851d1f5f92ae524422939b9bc46
C31 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_wf_history\records\calls_history.json | 17757dda7be0f748cff774b8e153eacd3a37416a2ab2611fc83974e417f99514
C32 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_wf_history\audit_history.py | 42b52c5aa2e6440144139e3d94a7f5625ab5f246ad6b44a3a4dc2544b3fa321c
C33 | sha | T5\cl_mainline_coord_resume_20261226\takeover\aux_29l_wf_history\records\audit_first.txt | 6c5d77632c155cfad295d03d8e6cf50b8339560cb5bd044f6bd9835041de96f7
```
