# 28K　Wayformer WOMD 两批原格式交接 [C1][C2][C3][C4]

Tier 1 - 错用种子、场景或动作会改变两条入向。仅交本机普通代码与虚构手例，实际取用停点保留 [C1][C6][C11][C13]。
Action: none

## 0　受理和实跑判断 [C1][C2][C5][C6][C7][C8][C63]

**可做首批只读前核中的行政头核对。还不能判定首批可实跑。** 第 12、17 行未给 W05–07 实读或用卡权。首缺是原权端明确每颗能在该批取得何种原侧依据，能否与同窗全动作逐项对应。四件正幅齐全本身仍不足。姓名册、原账和正幅的实际到位情况本轮均未观察。没有本岗可报排重的未用现场令 [C1][C3][C8][C10][C11][C13][C14][C52][C55]。

核派单第 5、8、12、17 行、本人本轮要求、第 07 版两技能、核对纪律 v4、前件 28J、两批方法和原许可。派单相邻回执末行为 PASS，填后摘要和二十三条对应一致。原理由与手头证据相符。其余岗位只核派发回执行，不沿引文取件。旧手例不重跑 [C1][C2][C3][C4][C5][C6][C7][C8][C11][C12][C13][C14][C62][C63]。

## 1　交接新线索及界限 [C1][C3][C8][C9][C10]

- **A04**　新交接 source_links 的 innj 段及 28J 核收第 14 行把 CL250 共用全窗与名单顺序接到 NDPNet 和 DenseTNT。未见把它接到 Wayformer 本批的原交付。按原构建方 P5X 的完整构建回执找原窗、缓存索引、投影和导入版本对应。再由原持有人确认同批同序截断前全池历史、有效位与锚速的来源和适用范围。只需先交现有行政对应，实际历史投影需另有许可。现有对象计数不足以补出这些字段，不能据此断言未生成 [C3][C8][C9][C10][C28][C32][C33]。
- **A21**　按原派发链先向科研（10）对应的原派发及受理方核对当次装入证明，接回原 241 执行及独立接收。已有 #9767、#9771、#9772 分别定位准备、派发和启动。#12757 只证三颗五步与成员关系，接收器摘要仅已记录，该次行政额度已耗。此次点名的交接没有新增实际装入版本到同次三颗提交成员及独立签收的对应。最小增补是原发出方和独立收件方各自已有的行政对件，逐颗对准备、装载、提交和签收，不能用派发包字节一致替代。无获准新查号，未触混存件和原日志 [C1][C3][C8][C10][C26][C27]。

## 2　可直接交原端的程序接口 [C11][C15][C16][C23][C24][C29][C30][C52][C55]

1. **W05 读前**　用 wire28k 第 14–108 行 header_only(kind, pins, headers)。kind 取 W06 或 W07。每颗单批独立给原模型与权重、软件、缓存、原账、窗集、预期件数、参数与分片索引摘要，另给原账头、输入门头、零幅头及各正幅运行头与共享头的成对投影。核首批四件或曲线六件，拒重、漏与跨批。无需逐窗行、轨迹或目标。调用者须给独立可信的预期值与原封存核验，函数不能由收到的头自证资格或授权。原 28H 键、索引及 28I 消费接口保留 [C11][C15][C17][C18][C19][C20][C29][C30][C52]。
2. **需另有读取许可的内层**　bridge28k 第 80–126 行 consume(plan, formal, indices, gate_rows, roster, mode, rows) 入口内调用一次 bind_indices。接原账索引、该批各共享索引、输入门原序对应列及最终名册 ids、store。核缓存序、窗键、物理动作与选中位置。Share.finish 只保留六个索引字段，故同次还需 Share.existing 给出的每窗记录与数组。match_record 核分片对应、动作或 q 序、输入摘要、批界、占用和角数。空搜索窗无片，N2 仍有原生行。文件摘要含末尾换行，内部规范摘要不含。原源文件取用和解码前的内容核验仍由原端办理 [C11][C15][C16][C21][C22][C29][C30][C31][C32][C52][C55]。
3. **W06 两入向**　rows 逐最终窗给 Window(frame, target, original, positive)，只复用本颗本批内存中的一份目标。FIRST 接原 paired_r3 第 31 行的场景、槽、候选、五字段数字动作和 J。LEDGER 接本窗、分片摘要与原三数组。前者须有可用的评分行，后者须有本次同进程评分许可。来源事前选定，失败不换源。未扰动和扰动预测自身均不带 J。原赢家按严格正收益选替换，删除仅对账，允许原生弃权 [C3][C11][C15][C16][C23][C25][C30][C55]。
4. 三颗明确状态齐后，按 06、07、08 给各 Unit.source 或有据的 Missing。incoming(unit, index, statuses) 对每个目标分别接序号 0、1。跨颗传原赢家键或弃权，按同窗同动作在目标的两侧逐项兑现，保留负号。单源缺失保留该方向和双向依赖项的缺失状态。数据错绑拒收。现有 paired28j.point 接搜索列或上述入向列。estimate 需独立普通点、原第 7 项同方向前段比和原共同矩阵，不能用自己算的点作独立证明。three_points 只并同法同幅三颗点 [C11][C23][C24][C25][C55]。
5. **W07**　另批各六件。可用 BASE 接同颗同窗的 frame、原生 J 与 H。只接 N1 和 N1b 的三个大幅位置，用 paired28j.curve_points 并列首批已获准的点。无 N2、无首批正幅重读。各程序只返回原受托进程内部量，无任何输出放行 [C11][C12][C23][C24][C52][C55]。

## 3　验收计划与原输出 [C51][C54][C56][C57][C58][C59]

SCOPE_K 先定范围。join28k 是未执行草稿，首次运行前改用 bridge28k，直接接原输入，省去由局部值反推再核的重复步骤，原因与差异见 BEFORE_K。PLAN_K 逐项给正反例和程序摘要，check28k 只装入列明的四份本机纯程序。首次验收实际退出 0，四份首跑前后核对的文件摘要不变。无运行后修订 [C23][C24][C51][C52][C53][C54][C55][C56][C57][C59][C63]。

原输出第 1–47 行逐项符合，含四项源码绑定、二十六项预期拒收，第 48 行 PASS。第 5–29 行核两批格式、原序与空档。第 30–42 行核三颗轮流作目标、负兑现、缺一来源和普通点守卫。第 43–47 行核小幅、独立曲线和既有点接续。仅为新造两窗的内存手例，无正式抽号、模型前向、实际研究输出或外部进程受理 [C56][C57][C58][C59][C63]。

## 4　接收前仍须明确的事实 [C1][C8][C10][C11][C13]

先核原侧 J 及全键能否由已准同窗来源给出。若只存预测，须明确同次目标与原预测计分的权限。若仅存汇总、正部或本颗赢家兑现，不能恢复两源到目标的带符号兑现。三颗中的每颗每批沿原资格、权重、版本、输入门、零幅、构造、独算和正幅封存核准，核本次单独权限、持久记用与实退。跨颗联结还须原共同支持和受托交接。原抽号、前段比、U32、删除对账、辅助计数及出域限制仍归原包装。未证明真实到位，不另立科学阈值，也不把 A04、A21 全部收齐设为本机接线条件 [C1][C3][C8][C10][C11][C12][C13][C14][C24][C25][C52][C55]。

## 5　前提文件与命令扫描 [C5][C6][C60][C61][C62][C63]

本次 Codex 原调用第 1–25 笔，log 记录命令、用途、实退与公共前缀长度。独占写入正文按 body 指向的原文去末尾换行复原。files 分前提节次、背景和工具。自有扫描按命令及新增 Python 分查，清单内调用均退零，列明的破坏性及网络命令模式无命中。动态装入限第 3 节四个程序。扫描不含解释器和依赖内部、其他任务及尾部工具。手工补列底单、审计脚本和输出独占新建，本件与相邻回执新建，v6 文证检查和交接摘要工具。点名本机文件无应到未到项。未接站、占号、取实件或标签，未重开旧拒件、改原程序或另行转发 [C1][C6][C23][C24][C52][C55][C56][C60][C61][C62][C63]。

```claims
C1 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_TO_EXECUTION_28K.md | 68965e22036ef95dd59f14bcb2d71d5ada4c5a29821b99f2dde7792032fee433
C2 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_TO_EXECUTION_28K.txt | ea3f11576b1ba08cc3ba825a4c79c79fdac76dad94534a85896c306bcd11f446
C3 | sha | T5\cl1328_wf_origin\aux_wf_28j\HANDOFF_WF_28J.md | 63b5d0ba41fadf8da1acf8d9a4f08e29a9fe191e55396d5a7f05f9dfcb417361
C4 | sha | T5\cl1328_wf_origin\aux_wf_28j\CLAIMS_HANDOFF_WF_28J.txt | 082ee867f0fa83200cb7f4e77eabb51d970013bd64955ba8077b6d71feef598b
C5 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C6 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_and_status_28k.json | 4a60ed2d7126775e83420448d1a28c6724e91efaf28a9a8d71249b4bec025adb
C8 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AUX_28J_r2.md | e0bf5f2cc9448abc815b43bbbd6908a2450eb80322cc575249271a4aa9bb5d5b
C9 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\source_links_28j.json | 914ec328aa5debc96996385b3ca4150f373b28901a6f9dce2e5e1cc9fe277aa5
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_40_DEPENDENCIES_28J.html | c02916c706c00a23e9dd28b5635707d21a194f2295e681cd0191215f894ada4c
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\W05_W06_W07_TWO_BATCH_METHOD_28I.md | f0e9a6d0a5635ef52cf77cd051eddc09f6a50d9e6ed330cd39f0814a0bec6ed5
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_W05_W06_W07_TWO_BATCH_METHOD_28I.txt | 5bfd9d623304d2b70d2443780cc5572ce3f412dccd0842f9570c14caf1048a4b
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\FOUR_DECISIONS_28I_r3.md | 6a09a4ffc3f0ab538f15eee76a248e2fd56d1e0f1ea447ad52e64c9e50532d77
C14 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_FOUR_DECISIONS_28I_r3.txt | 7524e1956693caf4ceefa3883a1ca668df2696e8520a11dbec24171dd44f9fb6
C15 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_wf.py | 65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01
C16 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\cl807_wayformer_noise_production\code\cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C17 | sha | T5\cl1328_wf_origin\aux_W05_28h\symbolic_w05.py | 7b8e5b4a62cda53dd27e8445420e6a1fe927aafddb2b0df95cf7a4b74d296e3e
C18 | sha | T5\cl1328_wf_origin\aux_aw2_pc28\aw2_keys.py | d91fb670546d28cfce0341df2c1b45c74b8119dd40172b2f5c3cd4e39ddecfca
C19 | sha | T5\cl1328_wf_origin\aux_w05_index28\window_index.py | e082079e714dc5f346e9460a1e7341c42a3a4ff4a84223e66fd9ec6dc9a55e9a
C20 | sha | T5\cl1328_wf_origin\aux_28i\consume28i.py | 7f794ab5ccfbacbb79ca403f575b9524d3c91be4a1658856c7c66f40676cd9e2
C21 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C22 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
C23 | sha | T5\cl1328_wf_origin\aux_wf_28j\noise28j.py | 65a34c6afe5867dd05ea26c42e683ea6e610956dce14bb09e60b8e1e77e95b12
C24 | sha | T5\cl1328_wf_origin\aux_wf_28j\paired28j.py | 6fcb9ef434617be2d3b9d790d38e50d154f74b5304de98d1bacccb3d04eee612
C25 | sha | T5\cl1328_wf_origin\aux_wf_28j\records\layout.txt | 097103bf8a72e37e72560aaf5ae506932b6d60f06076ebfaefa675ceb3fd8d30
C26 | sha | T5\cl1328_wf_origin\evidence_link_pc_1228\once28\HANDOFF_WF241_IDENTITY_AM28_r2.md | c10d19e711a6991cc620424ad839c605bf6c5f36f2f4e8b26258a418286c19f8
C27 | sha | T5\cl1328_wf_origin\pc_receipt_trace_1228\close_cpu28\DELIVERY_WF_CPU28_PC_1228.md | 85b6ab80339425dbffa9e26e01ffe760325ed37f90f035eaaee936663b56eb9b
C28 | sha | T5\cl1328_wf_origin\range_a04_28d\HANDOFF_A04_WF_WOMD_28D.md | 936bec2dae11808920258032e6c9b79752d3ead1351031a1225450bee7c1490d
C29 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\cl807_wayformer_noise_production\code\cl807_artifacts.py | c73aaa4f75ba9afbee505a574c73f73cf2da162a734e8d1dfddf7e3719f9000e
C30 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C31 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\storage.py | 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65
C32 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C33 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p5x\build_candidates_wf.py | d97014797459471ad88ed13f330d043dfe0838f5b864cc14a2f42036cbde5bf0
C51 | sha | T5\cl1328_wf_origin\aux_wf_28k\SCOPE_K.txt | 189f67270fd6ff6b984b2e1e998d1ce38835d3242c5de29836fbf393f37917fc
C52 | sha | T5\cl1328_wf_origin\aux_wf_28k\wire28k.py | 0d7ff9c135e857f83782efdd6638fc7a01006def578948ca4ed79488dc60936d
C53 | sha | T5\cl1328_wf_origin\aux_wf_28k\join28k.py | f70681eace74d77ba6b6fd304dbd0825ac267cbffec0480266e735a443e84862
C54 | sha | T5\cl1328_wf_origin\aux_wf_28k\BEFORE_K.txt | 29fc7537c4921b461f73bd27bcd123909d110e9481c3fd0fbf2845e951e6d498
C55 | sha | T5\cl1328_wf_origin\aux_wf_28k\bridge28k.py | e45e1291d6c79ac3641afe64ae3f522d40e96410a57b6e7187c511bb8e1ec484
C56 | sha | T5\cl1328_wf_origin\aux_wf_28k\check28k.py | cbe3ab89dc1f04a5364f9560222ff27d52e4f0c9db36ecf0a5f77f8a75e7042e
C57 | sha | T5\cl1328_wf_origin\aux_wf_28k\PLAN_K.txt | 3b86cbdf5acad959d09ce887df70218693f21d005428fd921e9d0a5321ff74f5
C58 | sha | T5\cl1328_wf_origin\aux_wf_28k\records\checked.txt | 6ad41f69737eb11f5860beeda5630509c46403e278feb402904a850ee72d00cc
C59 | sha | T5\cl1328_wf_origin\aux_wf_28k\records\outer.txt | 27f2039063fc48c523dc3d0e52b2c88f405dd430ce57e5cdc94c6d441bcaf5b7
C60 | sha | T5\cl1328_wf_origin\aux_wf_28k\records\log.json | 4b1494d5ddfe738abea49dc14f27df34ce9a56c18a476c37d75b4fe0282dcf29
C61 | sha | T5\cl1328_wf_origin\aux_wf_28k\records\files.json | 63480823e35c0e0737aa9ba8c60df4f21615d743223cfd2ed89c83790fb49322
C62 | sha | T5\cl1328_wf_origin\aux_wf_28k\audit.py | 4aa556512aadd6672b37f36c0e3a1b39737e1f225e4522c5612418c9903f2b75
C63 | sha | T5\cl1328_wf_origin\aux_wf_28k\records\audit.txt | 6d7e359bf14eb6ad5d27408cd67c2d8182517b3a14089793337f003528ae305f
```
