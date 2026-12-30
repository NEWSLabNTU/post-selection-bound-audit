# MTR WOMD 28H 交班　W21、A03 行政差集与 A04 内存适配 [C01][C61]
Tier 1 - 误认版本、漏窗或错判替换资格会改变可用范围。行政结论按原签收纠正，适配按虚构手表核验 [C01][C13][C18]。
Action: none

**A04 本机首次验收通过。W21 未证三颗正幅与当前 F 全量同源，A03 未证第五格成表。** 不接站，不接真实材料，不重做共用计数、距离、旧试验或其他模型工作。乙继续另案 [C01][C05][C13][C36][C37][C61][C84]。

## 0　第零步

原 28H 先核相邻回执、填时摘要与通过末行，再核本次点名件。合计 27 件，含七组正文与回执及第 07 版两技能、纪律 v4 和文证工具。两技能本机身份见版本表及首核。共用距离按 28D 续件的 WOMD 同帧定义，28E 保留三态与缺速。前单已证本岗字段，未证实物具备。原答只转办已批部分，未见本岗文证与派发理由相反 [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C15][C20][C21][C30][C31]。

工程续单另核 10 件。新旧派发相邻回执均通过并绑定原文，首拒回执为拒绝且绑定首稿，唯一拒项与第 13 行表头一致。原验收尚未执行。没有把首拒解释成通过。工程订正范围与原件相符 [C01][C02][C41][C42][C43][C44][C45][C46][C61][C62][C63][C64][C78]。

## 1　W21 按颗交付 [C36]

[逐颗差集](w21_sources_28h.tsv) 对应 AM2 第 13–15 项。原签发和验收定位沿 AM、AM2 及两份底单中的代号。另取 11 个已知位置的普通行政文证名称差集，不递归，未打开旧版和其他验收计划。新定位的两份首读准备交接限行政相关段，未下追其引用件。未重做前两单检索、原 R 或速度事项 [C16][C17][C18][C19][C25][C26][C27][C28][C32][C33][C34][C35][C36]。

- 三颗的旧索引要求、旧主账 medium、当前 F 要求 highest 及原分批规则有定义。需原噪声岗按颗证明正幅版本、方法、幅度序号、分段、实用输入与权重、实际前向精度、批长和末批。原正式账岗与噪声岗还需把旧基准与现行 F 按同窗顺序、动作成员、张量、口径及精度对接。有固定窗 H 定义也不能签全量，不能将正幅实际精度推写为旧主账精度 [C18][C19][C25][C36]。
- 06 原噪声岗分列原批和补量、同机与混机版本，原处置岗补签署范围。定稿候选第 38–43 行只记该次看过 06 的资格窗数，未核其余两颗。补量不抵原判 [C17][C18][C27][C36]。
- 07 原噪声岗补全段覆盖与后件，原处置岗补签收。已有分段能判原 R 未过，07B 的 C 证书处置不跨用 [C17][C18][C36]。
- 08 原噪声岗保留满批异常，原处置岗补归因或未决签署。短末批不足以解释满批。三颗原判保持，改变判据、跨精度替代或纳入未过项另需科学裁定 [C17][C18][C19][C36]。

## 2　A03 独立交付 [C37]

[第五格响应行政差集](a03_sources_28h.tsv) 分开列输入接口、成表、列名、适用 F 版本。AM 交接和本岗 28D 第一节第四条可定位读取接口。12 月 24 日定稿候选第 10–14、38–43 行及走查第 8–12 行只补首读准备范围。本次所见不能证明共用响应程序已纳本格、已成表或具体表头。由共用响应出具岗补成表签收、列名和程序版，正式账保管岗与其核同次适用 F 版。没有用输入字段猜列名 [C13][C17][C18][C26][C27][C28][C33][C35][C37]。

## 3　A04 接点与验收计划

[适配程序](mtr_projection_h.py) 的 adapt(receipt, fields) 在同一进程返回可解包的 Contract、历史 Window 元组、菜单 Menu 元组。沿用共用 history_d1 类型和资格接口。原序与字典位分开，核来源位置与场景、自车、截断前排名、实际连续槽、槽外候选及其历史。以独立签收物理对核实际规范动作。缺动作或独立菜单保留未知，已核无替换才记否。主视图、全窗、原序或纯历史凭据缺失则不给残缺批次 [C07][C09][C11][C13][C18][C22][C23][C24][C39]。

本机约定首槽自车、候选从零编号、未用动作键位为 None，时间用相对锚点的整数毫秒。锚速只取原速度向量，缺失不以位置补值。虚构凭据位和批名不认证实际签发。原岗实用仍须获准纯历史、同批主视图和独立原评测序、完整名单与合法菜单、槽外同步位置和有效掩码。若已有相同支持和定义的独立签收汇总，交共用岗另核复用。身份和逐窗内容留在原域 [C01][C03][C05][C13][C22][C39][C40]。

[事前计划 r2](PLAN_MTR_ROUTE_28H_r2.md) 逐条列检查脚本、摘要、独立预期和单改用例。相邻回执通过后独占创建 [首次原输出](records/check_projection_h.txt)。核对、入口均退出 0，七个绑定件执行前后相符。共 64 项比较，含身份与导入。一个三窗正例及 24 个单改的结果均与事前手表相符，见第 35–62、71–72 行 [C38][C39][C40][C68][C80][C81][C82][C83][C84][C99]。

|性质|本次所证|
|---|---|
|来源范围|撤任一必需凭据报缺，换批拒接 [C38][C80][C84]|
|原序|三路同序，乱序、重键、改来源位均拒 [C38][C80][C84]|
|原池|还原全池原排名，拒截短、候选反序、错占位与错自车 [C38][C80][C84]|
|实际动作|逐对比较物理身份，动作不全、越界或签收冲突均拒。E18 只撤动作，保留全窗和未知 [C38][C80][C84]|
|槽外历史|分开接早退与锚时出现对象，缺坐标、掩码、有效点、整轨分别报缺，未来时格拒接，零速与缺速分开 [C38][C80][C84]|

## 4　计划首拒及订正

首稿第 13 行表头缺同行标签，第一次门退出 1，拒件及原输出保留。按工程单另起 r2。两份助手各改一个计划名字，回执由该名字派生。新计划表头补手表和检查程序两项来源，五行及文末对应引用换脚本名和实摘要。三个文件反向还原与原件同字节。手表、程序、条件及预期均未动。[完整差异](records/label_h.diff) 与订正核验、两次文证分别留存。续令到达前写好的停报草稿未送门，本文取代其时点说明 [C38][C39][C40][C41][C42][C43][C44][C45][C61][C64][C65][C66][C67][C68][C69][C77][C78][C79][C80][C81][C83][C85]。

SUPERSEDED-OK PLAN_MTR_ROUTE_28H.md 只保留首拒原计划和差异依据，验收依据为 r2 [C43][C80]。
SUPERSEDED-OK check_projection_h.py 原计划绑定的未运行脚本，只核订正差异 [C41][C68]。
SUPERSEDED-OK receipt_h.py 首拒的调用助手，只作旧链和差异依据 [C42][C69]。

## 5　纪律 E 的两项工具记录

1. 编辑助手语法错。首调用及首错按可见原文抄录。原值诊断显示第 24 行数组漏右方括号，目标尚未生成。先记原因，再另名补一个字符，编辑只再做一次。已核反向恢复全文相同。见 [首次输出](records/editor_first.txt)、[诊断](records/editor_raw.txt)、[差异](records/editor.diff) [C70][C71][C72][C73][C74][C75][C76][C77][C99]。
2. 续段扫描器首轮退出 1。原转录中的调用引用了首段扫描的四件，路径映射遗漏编号 46 至 49。原值诊断对回四件身份。先写原因，另名补回路径和新输出位置，按同份不可变转录完整重扫一次，退出 0。未改任何验收或覆盖条件。见 [首次输出](records/continuation_scan.txt)、[诊断](records/scan_raw_h.txt)、[差异](records/scan_fix_h/changes.diff) [C46][C47][C48][C49][C90][C91][C92][C93][C94][C95][C96][C97][C98][C99]。

## 6　前提、范围和破坏性命令扫描

Codex 按本轮可见工具调用及实参模板自扫。首段 1–27 的 [底单](records/premises_h.tsv) 和 [扫描原件](records/audit_h.txt) 含 54 个文件或目录位置。续段 28–47 的 [底单](records/scan_fix_h/continuation_roles.tsv) 和 [扫描原件](records/scan_fix_h/scan_followup_h.txt) 含 62 个位置，前后有重叠，各底单节号对应本文。原始转录不打开会话存档。查到的替换是内存字节、字符串或数据类操作，遍历语法树不遍历磁盘，子进程为本机文证及核对。原门按设计核同名版次和绑定文件。未见扫描所列破坏性命令、站端调用或 SSH 日志，未查旧拒、研究实物或受限输出。未证事项限所核范围，不断言文件物理缺失 [C32][C42][C46][C47][C48][C49][C69][C82][C90][C96][C98][C99]。

截点后补列第 5、6 节前提为续段两版工具、记录与诊断差异。补列工具为查看和摘取摘要、本文新建、save_h.py 的交付模式、原文证门、相邻回执及 records/delivery_gate_h.txt。未覆盖解释器、库、既有门内部不可见行为与其他会话。无服务器读数或须补行号的远端记录 [C20][C82][C90][C91][C92][C93][C94][C95][C96][C97][C98][C99]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_RANGE_AND_SOURCES_28H.md | b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt | 35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md | 3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_A04_COUNTS_AND_VIEWS_28E.txt | c9e2e209be32797443d20ea5cad65e22cd48bbffaad62172649c9a7aa2638b36
C05 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md | 4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e
C06 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.txt | d53ac3262984381817ddd73ace4228d80d9ca24a3a255b3d4e31a7c1178ebca4
C07 | sha | T5\cl1329_keyan11\range_a04_28d\HANDOFF_A04_28D.md | 66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec
C08 | sha | T5\cl1329_keyan11\range_a04_28d\CLAIMS_HANDOFF_A04_28D.txt | 42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693
C09 | sha | T5\cl1329_keyan11\range_a04_28d_distance\HANDOFF_A04_DISTANCE_28D_01.md | ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c
C10 | sha | T5\cl1329_keyan11\range_a04_28d_distance\CLAIMS_HANDOFF_A04_DISTANCE_28D_01.txt | 3c7f10cfc0660d4399e8d5de0b8ee61ed4a80916eb0254d210dc2f8fd303479e
C11 | sha | T5\cl1329_keyan11\range_a04_28e\HANDOFF_COUNTS_28E.md | 2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae
C12 | sha | T5\cl1329_keyan11\range_a04_28e\CLAIMS_HANDOFF_COUNTS_28E.txt | ca9fc9cea41acc034aeddee7307cd93a87448dc43648e291702fa7bdad534114
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\HANDOFF_MTR_WOMD_A04_28D.md | de771827df93a931aa488b3df32207243ab3fb3077e65d0643cec0eb402221d9
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\CLAIMS_HANDOFF_MTR_WOMD_A04_28D.txt | 142a84441f1671f3556959eea8dc42d8f690ad798b1f5e63c283d88ccf6c0c3e
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_resume_28h.json | 29bbd2c5bc4f756ef07d583bb4ff298573c86344da72a3f985937d6f39560acb
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_AUX_FOUR_PC_EVIDENCE_20261228.md | 1faa591273408be8edea34f5d06c1b822bf857abbd240630c1446e178c047bba
C17 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\aux_mt_28.json | 82d3b341651bd99f79b2cf70427a7e7f050b2fb493aa9d1c87e589addaab3792
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_am2_pc28\W21_AM2_28.tsv | 6bb2db7516a43b1a1e91f4c17e7c6840093fcdb9d57279a0959c0807503a21d7
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_am2_pc28\RECEIPT_AM2_28.txt | 4518132154756ab5e4d39427505cb1fe8820d7626556c75caa602a2377bf50a6
C20 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C21 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C22 | sha | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281
C23 | sha | T5\cl1329_keyan11\range_a04_28d_distance\summary_d1.py | 98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36
C24 | sha | T5\cl1329_keyan11\range_a04_28e\counts_e.py | b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_am2_pc28\records\premises_w21.tsv | 5d233fd309991bfbf23aee6681490d71a9f8f067edd2370d0c7552e3ac188841
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_pc28\records\am_premises28.tsv | 373107527a3347001aff7d9492ceb3d350abd5b077d9d4152ea5ff2de66fedc0
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | d690689051cd5f1139a916c408bc0589c7d7685bfc4a4ef6b829d333edefe19b
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_WALK_EVIDENCE_REVIEW_MTR_20261224.md | d4cfc16d5fb49a6dea0786e71c191a829e4df9d6c8fbdf9ef7ccdbdd1445537f
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\step0h.py | 20920d6a41dcc2bc19c67a7cb93c4281afa4a9bcbf134400a69429116246d204
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\step0h.txt | 31bdd0a75a58cb58959fe3bd2cc7052c06f4795314f5d877d6537bc88cc24dc0
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\sources_h.py | 72a24dc41960a0ae0ca604b488f6bf88e99625b4b4b45d65fb3cd0aac969c6a2
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\sources_h.txt | 02255a32f688bfa01165cb99084c9fad81e5f06b3adc85d029763d7368815dcd
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\admin_h.py | fd3ef22b2226e714e67a5fbfb33e642431b68c22788668ff1615ad5697edab09
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\admin_h.txt | ea093898e127d9da7998bf51e9ee9b4447b3dda686278d3c615aa203ba1934f5
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\w21_sources_28h.tsv | d39500f64d4a2b252948ec89e93def77a4ff9165e5a0c01d205b128c403a416f
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\a03_sources_28h.tsv | 38a99b13cb321ce0f512b129da59e695dd7f6bc28a82f60609cf8b86999db503
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\casebook_h.tsv | 36386ef1f0b597a88ed8c801638bc14e5142b168f51c66436f2f435b387dc78b
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\mtr_projection_h.py | 8d1113f0663d6bc5777d701fcc2b4ec96155c4742012dfbfc77f26204f5417b8
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\example_h.py | 42e91bd4e4664351867eefd66ac5531048e1efbba3d7b67a8a21249da4cd0d07
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\check_projection_h.py | fb297a9a75547f571eed2c6d69ea146b4b3028acd17eedaa30b3bed21e84f6e7
C42 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\receipt_h.py | 613b8c402d8d8ee1136cf4a6e45e22c870d17c4002eeb4944fc0592c08c89505
C43 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\PLAN_MTR_ROUTE_28H.md | 69f177f0318ded2f24c065b81af36f33da8ae9955d39c85fc213aae9fda0cdb1
C44 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\CLAIMS_PLAN_MTR_ROUTE_28H.txt | 520ca93ac4f6d938cae53dbff84c7781e79de03f9b3b877b9b73695d4022c76a
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\plan_gate_h.txt | b7ac1e32929247f7e1d247b26b9df4f99211f9f73fa2f0f38d53f8ef99afc5b6
C46 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\visible_h.json | 9af3594ab02a41ca3d8c8a6fa0e09cf04a399c8a818ccb3b05398f08f535b5c8
C47 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\audit_h.py | 6b07717acbaebf2219550f4db37883a5e08090ad0510bf121eaecdd95b4d89d0
C48 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\audit_h.txt | 3a03b3126a94877ddfe1ce10328c6fffafd7917e2e557ac83590388366a8889d
C49 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\premises_h.tsv | 71ee8aa87fa64400b7581233ad3405e678d4f03f71d2b547c2dee105e04d571c
C61 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ENGINEERING_MTR_PLAN_LABEL_28H.md | c9c459b1b23317efc17f4adb8925492186223bd572203b132084c0703fd8a8ac
C62 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ENGINEERING_MTR_PLAN_LABEL_28H.txt | fab908fb38757ae8339fe959340ea57f171a634dd48931271a25dce9c48c8a74
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\step_label.py | 6fd816a410d1fecbe037d38d60c432658094cfb33885c325d1248f7556dd8f87
C64 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\step_label.txt | a86f230671f35d6484454774ced9c17cfb5e48ad30222360f1148fa939e0948a
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\label_reason.txt | 718df31cfc2c33dc7394c37d9153d6fa8cf32a8bc624416b0e8172b208271357
C66 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\label_files_h.py | 24dac61bd1487c4f725bd1c3bce2b6f88860592d4fa598ee84e23e5df2c8eb72
C67 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\label_files_h.txt | fa0c80d77ffa2d2eb999be5108f0ca7180d828df4dfe603aa0b2ec636e4b5221
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\check_projection_h_r2.py | cee58cf4f5d992af3027a4aad57681b534bcab3626d505f368f3c60cf0aedf65
C69 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\receipt_h_r2.py | e305fc503ee9ea67bfb4368e5e677ae02d9099d627ba9a75e5ee1a6d45cb5547
C70 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\editor_first.js | 9d8704cd5e14aa7da6771f9468f525cc5750ed0deeb91cd784ed3939e59ee09f
C71 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\editor_first.txt | ff87509fd2ba33607cee4ebc0f285a41712323c806eec9452f938f549f93c7f5
C72 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\editor_raw.py | 8169a49479cf09bf21e4df3922d7d75bcee22069a769a306ea15f6ea8653090d
C73 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\editor_raw.txt | e65f0341d94ae6b11a2080312ef3de32bfbd08cb505134a4b0b2ac0138194904
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\editor_reason.txt | 9db4ef2f1c26eea0f930ee8a5f54fb5647e8d35c8d6a50a240a8b91567c1bcee
C75 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\editor_corrected.js | d740b03f78275720dcfc7d725b86318a1b583c322b9e541d0a4a196189bae107
C76 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\editor.diff | d5de9d4d31d0cb4b599382f697f3859503990253af9aafa40b75492f062f6b6c
C77 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\verify_label_h.py | 4985811f18a7a9b485b14fb1b2438ed0b7f746d14e656b5bf7530515f2c71125
C78 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\verify_label_h.txt | 6139d16c05b427e0fce948e09caa039db7d09c4fd9c19514c42f18158c426c46
C79 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\label_h.diff | df19892ce4755a5089b3c0ca61e467a8ad2a5bf73b5d5483b9dae0653402db9b
C80 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\PLAN_MTR_ROUTE_28H_r2.md | 85dbb1c461028c9ccfa2ea258162fc6b9ca7ecd7964e12408463b2afa518ae58
C81 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\CLAIMS_PLAN_MTR_ROUTE_28H_r2.txt | 2566ebc12cf069976921c7ad58633cfa0c19de3769410d9bce598758bf5392ca
C82 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\save_h.py | 7c266e39699607083fe8e94f0c690275cecb14a40d4db649f9032ee83862536c
C83 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\plan_gate_r2.txt | c3f1ffe54b79ef70670969fc6de5fcda60924bbd74428d19216c9e6cb33a7c91
C84 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\check_projection_h.txt | 25b7e4af0dbe0e8db0e10c13892800bfd358d1f23acfb91b7788c71f9700728d
C85 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\HANDOFF_MTR_28H.md | 0845081a2237f613c7b497f28de25b7e17d4739a040bb5dd37224de96dc2383b
C90 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\continuation_h.json | e0d1b97c227ee7af852147616163b844774d775d3a87532ad614fc07708eab47
C91 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\scan_continuation.py | 439095b0924c908cf951fad752198bcc2a86860c23b81311c83491ccd912920f
C92 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\continuation_scan.txt | a29b76c8e216198143eccec9c898c29dfdb3e5f3a6ce3a700f10b3aa6bf24a2c
C93 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\scan_raw_h.py | 0c83558a2238d4a0e4a8078bc3c7f6c99275a6fca4793719d4b09ca826f61bc3
C94 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\scan_raw_h.txt | 92ad6c5d9399d9bd71a112f9730fa93a19b7e689658939584f74218814984354
C95 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\scan_fix_h\reason.txt | b4174f55548f8a4848d4c3fc5f55895efca48e27f5e2eeff49a65399ef4391d2
C96 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\scan_followup_h.py | eecd51327bd4b6fd51d3f17d3f1c984c8b1034726666995ca1bbafb6fac61e6b
C97 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\scan_fix_h\changes.diff | c843d757d2953353b098b14c0242f94d9207ad22d07bf445d4e345434144c04c
C98 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\scan_fix_h\continuation_roles.tsv | 22379e02c2bc66aa3c700199be6ade67e3c0c24510deffa5a3edd2f39384b554
C99 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\scan_fix_h\scan_followup_h.txt | fc2ff0c15578f140ec80edfc5752fde562de1349a256101ec52549ceb035c6ea
```
