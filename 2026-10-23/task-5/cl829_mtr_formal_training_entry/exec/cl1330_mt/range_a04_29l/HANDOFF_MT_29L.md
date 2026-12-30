# MTR WOMD · A04 29L 本机汇总联接交班 [C01][C23][C32]
Tier 1 - 错把槽内子集当原池或错误复用会改变分母。以原口径、独立手表和首次核对定位 [C01][C03][C25][C32]。
Action: none

**本机新组合首次验收通过。真实接入仍缺同批独立签收和覆盖槽外的纯历史坐标证明。** 本件只交本格内存联接、人工例与文证，供统筹核收。未取数、未接站、未触实物、未动运行中作业，未查 A16，A17 与 A18 仍同批。无新增费用或实办授权 [C01][C14][C16][C23][C24][C32][C33][C35]。

## 0　第零步与既有边界 [C01][C02][C26]

先核相邻回执存在、末行通过、填时摘要与正文逐字节摘要一致，并核实受派两件与指定值。第 07 版 research-core、research-analysis 两份实际技能及 v4 和文证工具均经本机对照，记录在 records/intake_l.txt [C01][C02][C03][C04][C05][C15][C26]。
负责人要求并行见原答第 8 行，分工见历史表第 24 行。前单本格第 28 至 32 行只接到适配，共用端第 27 至 32 行只核字段复用，原计数有独立验收。与第 3 项所述尚需联接相符。仅接 MTR WOMD 这一格，原实办手续、停点和成批要求保持，未见本岗证据与本次理由相反。无权据本次补看原物或改动其他任务 [C01][C06][C07][C11][C12][C13][C14]。

## 1　可接部分与最小无标签调用边界 [C01][C13][C14][C16][C23]

字段能力沿本格 28D 普通源码说明第 15 至 18、24 至 27、35 至 47 行及本格 28H 程序。下面是格式与证据要求。本次没有对实物存在、许可、真实身份、数值或实际覆盖作判断 [C01][C14][C16][C17]。

| 接点 [C14][C16] | 原格式能给什么 [C16][C17] | 原域仍需独立核什么 [C08][C12][C13] |
|---|---|---|
| 同批主视图与全窗 | 原索引有来源位置、场景、字典序位、槽位和候选。按评测顺序逐位对齐，来源位置递增，字典位只校验。 | 原岗签收用途、发布批次、主视图、独立原评测序、全窗、原池和历史专用性。等长或键集合一致不足以合并 [C08][C14][C16][C17][C21]。 |
| 自车及槽内历史 | 槽内轨迹结构为 32 槽、21 帧、39 列。自车首槽，锚为从零起第 20 帧，步长 100 毫秒。掩码随槽随帧，平面位置列 0 与 1，航向正余弦列 33 与 34，锚速向量列 35 与 36。 | 只接已隔离的历史字段。缺速另计，不用位置差填补。动力学走原共用函数，所属量分母各自计算 [C08][C16][C17][C18][C19]。 |
| 非自车池与替换 | 原池由连续非空非自车槽加全部槽外候选构成，按原排名回接。规范动作有原状、删除及类型二替换。 | 逐窗比较独立合法物理对与实际动作。至少一个合法替换才可换，已证空才不可换，缺菜单或缺动作记未知。预算、收益、是否选中均不替代资格 [C08][C16][C17][C18]。 |
| 距离 | 原格式能核槽外掩码，既有投影只明确给出槽内历史；当前距离、末有效点或旧特征值不足以算同帧两列。 | 还要每个候选在同一坐标系内的同步历史位置及有效位。末距只在锚时，历史最近含锚且只取双方同时有效的帧。轨迹整体欠缺时原适配不给残批，单项无有效对时保留该窗并计该项缺失 [C09][C16][C17][C18][C19][C32]。 |

**最小调用。** 以此目录为本机模块目录。由调用方先在原进程给出可信的目标范围、独立证明位和已签收字段描述。只带逻辑符号，不带既有汇总值。下列为内存函数签名，接点见 [版本绑定](wiring_l.py)、[联接](connect_l.py)、[人工例](example_l.py)。本次实际调用见检查程序及原输出第 33 至 45 行 [C13][C17][C21][C23][C24][C27][C28][C32]。

```python
from wiring_l import link
api = link()
result = api.connect(target, proof, offers)
if 'history-batch' in result.gaps and history_authorized:
    batch = api.Batch(source_scope, original_receipt, history_fields)
    result = api.connect(target, proof, offers, batch)
```

第一次选择不需逐窗输入。history_authorized 表示原岗另获批准，不由这里签发。只在提示 history-batch 且另获准时才有后两行。已有全部有效签收则无需输入。target 与 source_scope 均为原共用 Scope，独立绑定数据集、模型、批、主视图、原序与原池。proof 和 offers 用原共用 Proof 与 Offer，original_receipt 为本岗 Receipt，history_fields 为同序的 Fields 元组。本机虚构符号不能认证签发人或独立来源。只由 MTR WOMD 原岗按原用途提确切请求及当次环境，获统筹另令后才可使用合规历史投影。不能打开混存记录后切历史，亦不用旧预检、预测账或响应入口 [C01][C12][C13][C14][C16][C17][C21][C23]。

**去重与缺口。** reused 为已签逻辑名，pending 为待核项和原因，gaps 列来源及覆盖缺项。仅 delta 为新增汇总字节，无新增时为空。调用方用 confirm 对照本次内存结果核拟交字节。原位重复同签只认一次，冲突拒绝；原序、定义、单位、全窗、主视图、原池和对应速度或资格凭据逐项核。无其他格借列，不从边际反推。粗档全体及可换速度只拆出三档计数和缺速，原有效数、分位、占比另保留。粗档不可换与未知及大于三十一的三子档用原增量 [C10][C12][C13][C19][C20][C21][C23][C32]。

工程选择为同一新样本先生成一份原结构完整基表，再将该对象直接给计数。共用函数在内存生成整组，按逻辑字段去重后才交增量。若只欠计数而基表只有已签描述，本入口报告 intact-base；此时应沿原域同批已核的完整基表与同份内存输入接原 increment，不接残表或伪造基表。本次只验到此阻断，未声称具备该实物或独立可用的旧基表入口 [C10][C13][C19][C20][C21][C23][C32]。

## 2　验收计划与第一次原输出 [C28][C29][C30][C31][C32]

[事前计划](PLAN_MT_29L.md) SHA-256 为 52c8cdd0dcb39392dbb445e9026122717a47f2e74a05832044596dabcc1b1aaf，逐项附 [手算预期](manual_l.py)、脚本摘要和单改用例。首跑前 [计划回执](CLAIMS_PLAN_MT_29L.txt) 与 [计划门原输出](records/gate_plan_l.txt) 对上。核对脚本 [check_l.py](check_l.py) SHA-256 为 b46b90a3bc3c7665b9e4756a551ce13091b384f190d5e2e12da4e1fc619820d2，运行前后相同。命令顺序及实退见记录事件 25 至 28。输入完全手造，无随机采样 [C24][C25][C28][C29][C30][C31][C32][C33]。

[首次完整输出](records/check_l.txt) 第 1 行记本机时刻及解释器。**共 127 项编号比较，均符合预期，进程退出 0。** 编号内含导入与计划绑定，文件摘要和回执末行另查。以下数字全部是人工夹具或工程覆盖数 [C25][C28][C32][C33]。

| 原输出行 [C32] | 覆盖与判定 [C25][C28][C32] |
|---|---|
| 2 至 45、157 至 189 | 正例适配、原汇总和原计数各一次。全部用例合计汇总与计数仍各一次，未重复旧验收 [C28][C32][C33]。 |
| 46 至 64 | 144 个逻辑字段组中复用 2、待核 1、新增 141，核精确名称集、输出形状、定义、原速度拆分、对象池与资格交叉、动态覆盖和格点 [C21][C25][C28][C32]。 |
| 65 至 95 | 人工全体十、实际可换四，近静止三且其中可换二。末距与历史最近有效数分别为六和八，核各自分母、格点、全体九个分位及四种支持的中位。空覆盖占比保持未定义 [C09][C19][C25][C32]。 |
| 96 至 128 | 24 个计数向量中新增 22 个逐向量对独立手表，另 2 个确认未重交。仅在验收内以手表补这两项，分别对四态核子档合父档与粗档合总量 [C10][C20][C25][C28][C32]。 |
| 129 至 156 | 改资格、边界、缺速、父档、末距、重交及额外列均被原结果字节比较拦住。另核冲突、定义错配、错池、错批、错序、漏成员、漏动作、短批、缺槽外、无纯历史证明、缺输入、全签免算、仅有描述和缺个别来源 [C17][C21][C23][C28][C32]。 |

未逐个独立手算全部嵌套分位，输出单改检验的是字节一致性，原口径另由手表核上列范围。未重验其他模型、原单件或旧运行。无真实读数，不能从本件判断样本分布或真实入口可用 [C01][C24][C25][C28][C32][C33]。

## 3　前提文件与破坏性命令扫描 [C03][C33][C34][C35][C36]

[逐行底单](records/premises_l.tsv) 有 46 行记录，前提按所支撑的第零至第三节标明，工具和背景另列。含直接读写、导入、摘要、两技能和已绑定文证工具按自身设计读取的项目。未声明任何应有文件不存在。上述缺口均指尚无本次可用证明；无须列实物目录。无服务器命令、现场观察、SSH 文件或相应行段 [C03][C05][C26][C33][C34][C35][C36]。

自写 Codex [扫描程序](audit_l.py) 用本轮工具调用时保存的 [命令与编辑记录](records/operations_l.json) 事件 0 至 32，包含展开后的 26 条 PowerShell 命令和 7 次文件补丁。命令退出均为零，另扫 12 件 Python 程序的调用点，未命中所列破坏性动作。[原样输出](records/audit_l.txt) 第 44 至 48、97 至 104 行明示范围。本机本会话落盘尾段未匹配本轮起点，故未用它证明全量覆盖。直接记录是主依据，补丁记录存目标及草稿差异，未作系统调用级跟踪 [C03][C33][C34][C35][C36]。

截点后手补依次为本目录写入命令记录、写扫描工具及其未运行草稿调整、取摘要、执行一次扫描、写入并读回底单和原输出、编写本交班、取摘要和用相同本机门生成相邻回执及 records/gate_delivery_l.txt。工具与交班自身在底单末段预列，文证状态以相邻回执为据。未覆盖的内存排版和标准库内部读取不作为研究前提 [C03][C05][C22][C33][C34][C35][C36]。

SUPERSEDED-OK DISPATCH_AUX_PARALLEL_29L.md 只认本轮点名的第 3 项和共用条款，按相邻回执核定 [C01][C02]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单明确指定的纪律 [C01][C03]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 沿本单点名版，技能实摘要逐件对照见首核 [C01][C04][C26]。
SUPERSEDED-OK AUX_35_ASSIGNMENTS_28K_r2.md 仅用第 24 行旧分工判明本格职责 [C01][C07]。
SUPERSEDED-OK DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md 沿甲项的原序、全窗与实际资格，距离按续单 [C08][C09]。
SUPERSEDED-OK HANDOFF_MTR_WOMD_A04_28D.md 仅用本格原格式边界，适配取本格后续版 [C16][C14]。
SUPERSEDED-OK DISPATCH_A04_DISTANCE_28D_01.md 沿 WOMD 双方同帧有效的定义 [C09][C18]。
SUPERSEDED-OK DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md 沿计数分解 [C10][C20]。
SUPERSEDED-OK RECEIPT_A04_COUNTS_AND_VIEWS_28E.md 只作计数历史验收范围依据 [C11]。
SUPERSEDED-OK DISPATCH_RANGE_AND_SOURCES_28H.md 仅沿第 9 至 11 行的去重与适配要求 [C12]。
SUPERSEDED-OK HANDOFF_ROUTE_H.md 只沿逻辑字段拆分及复用前提 [C13][C21]。
SUPERSEDED-OK DELIVERY_MTR_WOMD_28H.md 只沿本岗 A04 接口和已验边界 [C14][C17]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_PARALLEL_29L.md | 4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt | e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C05 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C06 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_29l.json | 6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_35_ASSIGNMENTS_28K_r2.md | 5fdbcc2c990d30cce114ba1006cef88a6573d3bf27b53888c217cb27a3af9b5a
C08 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_DISTANCE_28D_01.md | bd4336b4092e134a61fb5512687f79da2f7a8b7f864d71959eeaf82218e3718b
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md | bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md | 3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_RANGE_AND_SOURCES_28H.md | b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b
C13 | sha | T5\cl1329_keyan11\range_a04_28h\HANDOFF_ROUTE_H.md | d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\DELIVERY_MTR_WOMD_28H.md | debcfc3341bab79e99ec08cd47b7ba707f3366bf44f931ca4e5826b111966e11
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\intake_l.py | 19077edda0142d1c55029e33b6582c867e55732dd49fd275de4fce81ff2f135e
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\HANDOFF_MTR_WOMD_A04_28D.md | de771827df93a931aa488b3df32207243ab3fb3077e65d0643cec0eb402221d9
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\mtr_projection_h.py | 8d1113f0663d6bc5777d701fcc2b4ec96155c4742012dfbfc77f26204f5417b8
C18 | sha | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281
C19 | sha | T5\cl1329_keyan11\range_a04_28d_distance\summary_d1.py | 98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36
C20 | sha | T5\cl1329_keyan11\range_a04_28e\counts_e.py | b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb
C21 | sha | T5\cl1329_keyan11\range_a04_28h\route_h.py | 88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\paper_l.py | e04064332795a24c06013f8c68f0da30f94e83c51133fc2db4c49f54ca633582
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\connect_l.py | 314e50834aacff8767ba41727ed45f06446906271e0d9f9eaf3397b0e0a927ab
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\example_l.py | 97d18c0930ff1a6ed109bddcc4777f2ff2c58bf067d53c9c86a9ee6b9fd35f9d
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\manual_l.py | 09d3284c48177f1b2370b6a4913c6063984d8be4b53dc06db0f4b24719168127
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\records\intake_l.txt | bb6d466aa2a6512daf4d5c8be97d6106a58fbd10ac2dc653295624906da95ec4
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\wiring_l.py | f58f6c80f0af0a12a694f2ef598359c4f317c833d9294e680ce391d305755527
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\check_l.py | b46b90a3bc3c7665b9e4756a551ce13091b384f190d5e2e12da4e1fc619820d2
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\PLAN_MT_29L.md | 52c8cdd0dcb39392dbb445e9026122717a47f2e74a05832044596dabcc1b1aaf
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\CLAIMS_PLAN_MT_29L.txt | 8d3086cc60590a185519d6905388689b668d49a17deca0ae736cbc49ba84e532
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\records\gate_plan_l.txt | 4248f32b0d110c4a4bd7b06d41c6a88e52bf17252e4770c881151cec0a259d37
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\records\check_l.txt | 5dee2776d93a0d465d6e9cc68f25bb65dac5b0c7185b7d34a4504a154568fc4e
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\records\operations_l.json | 567f66b197596df567e83826ae1eaea9eef8d3429c17051b2188ee904ad99bbd
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\audit_l.py | 59c0925b5e22560a662197e55a16c7c0989630d1f739168828b57a858a751c98
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\records\audit_l.txt | e4771b2007dda434db48a30ddd0244b7a0d7e63fef18f889aa553a7e03fd7979
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_29l\records\premises_l.tsv | 36e3e006a825d8f8ba21bd4c4195ab8ddf1f295dd3a5df009d2b7a4129e25570
```
