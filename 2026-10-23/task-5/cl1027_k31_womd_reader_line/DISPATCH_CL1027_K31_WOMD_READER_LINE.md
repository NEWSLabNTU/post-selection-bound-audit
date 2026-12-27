# 派发 CL1027：31 槽 WOMD 读取器，四条线共用（Wayformer、MTR、NDPNet、DenseTNT）——先摸查与设计，随后实现主读取入口并在合成真值上演练；不连服务器，不读真值

Tier 1 - 判错的代价：四条线的主账本做完以后才发现没有能用的读取器，主读数整体后延；恢复途径：本件只放行 PC 上的程序编写与合成真值演练，改了可以重演，不碰评估真值、已签的 AutoBot 读取器字节和任何服务器 [N01]。
Action: run seed_main.py [C02]

写于 2026-12-12 19:41，会话「科研（8）」（统筹，接替科研（7）），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\REPORT_CL436_FORMAL_TERMINAL_241.md` 的会话（「AutoBot WOMD读真值审查」）[C01]。实现可以交给你的执行会话去做，交付回到你把关后交统筹 [N01]。

- **转发即可执行。** 本件不含读真值、占卡、连服务器的任何授权 [N01]。
- **支撑的论文句：** 选择策略与定步长修正的登记读数（W4、W2）在五个模型上都有实现；本件是四个 31 槽模型在 WOMD 上那一次主读取要用的程序 [N01]。
- **允许用子代理和工作流：** 代理的结论要由保存下来的脚本重新推出，才能写进交付；交付附代理工具调用的范围记录 [N01]。
- **检查纪律 v4：** `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md`，从 `---` 一行读到末尾 [C03]。

## 0 第 0 步

- 本件旁边要有 CLAIMS 文件，末行是 RESULT: PASS，记录的摘要等于你收到的字节；否则停下 [N01]。
- 用脚本核本件 claims 块里各文件的摘要；不符就停 [N01]。
- 本件哪一条理由与文件或原始输出矛盾，指出文件与行，那一条先不做，其余照做 [N01]。

## 1 为什么现在派，范围是什么

- **现状：** 三条线的清单与交付都把读取器写成没有核、无记录或不在自己手里 [C04][C05][C06]。
- **槽位：** AutoBot 的读取器 dev35 把候选槽位写死成 14，见 `items18.py` 第 80 行 [C07]。Wayformer 模块的拟签句写的是 31L [C08]；NDPNet、DenseTNT 合同 r3 草稿写的是 31 × L [C09]。MTR WOMD 的槽位数我没有从它的登记原文核，归你第 1 步 [N01]。
- **读取次序：** 负责人 12-11 两次裁定，主读取不等噪声，噪声以后另读，四条线都照这一条 [C10][C11][C12][C13]。所以读取器有两个入口：主读取、噪声读取 [N01]。
- **我的决定：** 一套代码四条线共用，模型之间的差别只放在一张声明表里 [N01]。
- **我否掉的做法：** 每条线各改一份。那是四份同样的 14 改 31、四次终审，读法还可能改得不一致 [N01]。
- **先后：** 主读取入口先做，本件要实现。噪声读取入口和构造／伪真值核对排在后面，本件只要设计 [N01]。

## 2 甲段：摸查（只读 PC）

对四条线各报下面五项，来源写文件与行；依据是生产程序写出数据的那一处，不凭报告里的描述 [N01]。

1. **管辖读法的文本**，它的冻结状态、路径、摘要。起点：
   - Wayformer：模块 v0.4 草稿 [C14]。
   - NDPNet、DenseTNT：合同 r2 [C15]、r3 草稿 [C16]、我对 r3 草稿的审查记录（要改七处，改稿还没到我手里）[C17]。
   - MTR：复现登记及其 WOMD 附录。路径我没有核，在 `T5\cl788_push64_wayformer_mtr`、`T5\cl783_mtr_design_r10`、`T5\cl829_mtr_formal_training_entry\exec` 三处按文件名找；找不到就列成问题 [N01]。
2. **主账本的格式**：头、索引、逐动作记录的字段与精度、槽位数、窗口数、动作数，顺序对照是否在账本里 [N01]。
3. **与 dev35 所读的 AutoBot 账本的差异**，逐字段 [N01]。
4. **评估集是否同一份**：窗口名单、全集序号、场景转换文件；dev35 的源身份核对能不能原样复用 [N01]。
5. **读法的行差**：该线要而 dev35 没有的行，dev35 有而该线不要的行 [N01]。

另外两项：

6. **dev35 里写死 AutoBot 的地方**：槽位数、模型名、种子表、路径、站点表、规格摘要。用脚本按语法树列，每处写文件与行 [N01]。
7. **Wayformer 正幅集合的存储格式**：从生产程序的写出处读，报读取器将来读它要用的键齐不齐。这一项替放行件 CL1020-32 许下的那件事先看格式 [C18]。

PC 上找不到的事实列成问题，写明哪个文件能回答。不连服务器；要问别的会话，经我转 [N01]。

## 3 乙段：设计页

设计页要写清下面几件 [N01]：

- **代码放在哪：** 新候选放在本件的写入目录。dev35 的字节不动，它的代码清单是正式读取签发的那一份 [C19]。
- **声明表：** 每个模型一行，列出槽位数、账本适配、种子表、站点、要算的读法行。
- **两个入口：**
  - 主读取入口，每颗一次。NDPNet、DenseTNT 的起点文字是合同 r3 草稿第 272 行 [C20]。
  - 噪声读取入口，另开一次，单独记访问。起点文字是同一草稿第 273 行 [C21]。
  - Wayformer 模块第 143 行现在写的还是每颗只读一次 [C22]。要让它与负责人 12-11 的裁定一致，需要改哪些条文，你列出来，不代写 [N01]。
- **主读取入口写出什么：** 以 A04 第 8 节第 4 条为界，见第 557 行 [C23]。
- **读取器规格 v0.3 要新增或改动的行**，只列清单 [C24]。修订文字等设计过了我的门再写 [N01]。
- **噪声读取入口与构造／伪真值核对：** 只要设计。伪真值核对的定义在噪声补充说明 01 第 21 行 [C25]。写明它将在哪个入口、用哪份数据做 [N01]。
- **每条线到可以读还差什么**，各项的工时估计与依据；哪一条线最先能演练 [N01]。

甲、乙两段写好就先交，不用等丙段 [N01]。

## 4 丙段：实现主读取入口，在合成真值上演练（PC）

甲、乙交出后直接接着做，不用等我回话；碰到第 5 节的约束或停止类才停 [N01]。

下面是性质，不是期望输出。期望值由你的验收计划从管辖文本或基线的原始输出读出 [N02]。

| 编号 | 性质 | 它保护什么 | 检查要能判为不过的情形 |
|---|---|---|---|
| R-1 | 声明表取 AutoBot、14 槽时，新代码在 dev35 的替身输入上写出的全部产物与 dev35 逐字节相同 [C30] | 已签的 AutoBot 读法不被泛化改动 [C19] | 把槽位数写死成 31 [C30] |
| R-2 | 31 槽时，替换收益按登记的物理身份排成 31 × L，每个槽位、每个候选的收益落在自己的位置 [C30] | 合同 r3 草稿 R1-1 [C09] | 行列互换；沿用 14 [C30] |
| R-3 | 主读取入口不依赖任何噪声产物：噪声产物不存在时，主读数照算 [C30] | 负责人 12-11 的裁定 [C12] | 入口打开任一噪声产物路径 [C30] |
| R-4 | 真值只留在单颗进程的内存里，落盘内容不超出 A04 第 8 节第 4 条 [C30] | A04 第 557 行 [C23] | 产物里出现合成真值的坐标标记或逐帧误差向量 [C30] |
| R-5 | 每次读取一条访问记录，写明是主读取，记录先于打开真值；记录写入之后失败，不重跑 [C30] | A04 第 559 行 [C26] | 记录在打开之后才写；同一颗第二次准入被接受 [C30] |
| R-6 | 合成真值里植入已知的收益符号与对位，读数复现植入值 [C30] | 主读数的方向与配对 [N01] | 符号取反；场景对位错开一位；两颗种子对调；槽位身份错位 [C30] |
| R-7 | 联合步骤在完成的种子状态记录不足三份时拒绝，见 dev35 `joint_main.py` 第 54 行起的循环 [C27] | 三颗的登记读法 [C28] | 只给两份完成记录而联合照算 [C30] |

- **基线：** R-1 的基线由冻结的 dev35 入口在替身输入上跑出 [C02]。dev35 目录下有 `standin` 与 `scorer` 两个子目录，我只看了目录名 [N01]。替身能否在 PC 上跑，你第 1 步报；不能就用现成的构造程序做一份小替身，并写明它与真实输入的差别 [N01]。
- **验收计划：** 每条性质一行，写检查脚本的路径与摘要、期望值及其出处、一个通过情形、一个只改一处的不过情形；计划的摘要在第一次运行之前记下。可以另加至多三行“没列出的性质”，各写它防的是什么损失 [C30]。
- **替身与真实的差别：** 报告里列出替身输入与真实输入在形状、空值、规模、顺序、进程安排上的不同，以及演练没有覆盖到的地方 [N01]。
- **先做哪个模型：** 由你按甲段查到的账本格式信息定，报告里写理由 [N01]。
- **两颗后备、噪声读取、S5 与 S6 的句式**都还在合同里没有定稿，本段不实现 [C17]。

## 5 科学约束（不可改）

- 不读任何 WOMD 评估真值，不打开评估访问日志 [N01]。
- 不连任何服务器：241、142、243、118、133、139 [N01]。
- 不改 dev35、冻结的规格与登记、任何已签或已推送文件的字节 [N01]。
- 读法的定义、门槛、随机流照各线的管辖文本。文本没有冻结或互相矛盾的地方列出来，在代码里做成声明表的一项，不自行选定 [N01]。
- 访问块里禁止的两个目录不打开；读取范围里文件名带 SEALED 的件不打开 [N01]。

## 6 交付

写在 `T5\cl436_womd_reader_implementation\k31_cl1027\` [N01]：

- 甲段的摸查报告，乙段的设计页。
- 丙段：代码候选与摘要清单；验收计划及其首次运行前的摘要；各检查的原始输出；一份中文报告，含第 4 节要的差别清单 [N01]。
- 前提表：每条结论所依据的文件，标明是前提、背景还是工具 [N01]。
- 交付末尾附 claims 块并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 丙段交付后停下 [N01]。

## 7 授权

- 工程问题在第 5 节的约束之内自己解决，事后列在报告里 [N01]。
- 你自己的检查脚本、替身、构造程序出错：改成新文件名，写明原因，重跑，各版本都留着 [N01]。
- 碰到检查纪律的停止类就停；拿不准是否碰到，停下来问 [N01]。

## 8 我没有读的

- 读取器规格 v0.3：只核了摘要，正文没读 [C24]。
- dev35 的 29 个程序文件：只读了 `items18.py` 第 76–83 行 [C07]、`joint_main.py` 第 50–56 行 [C27]、`common.py` 第 9–16 行 [C28]。
- Wayformer 模块 v0.4 草稿：只读了第 100–201 行 [C22]。
- MTR 的复现登记与 WOMD 附录；四条线的账本生产程序 [N01]。
- 噪声补充说明 01：只读了第 11–24 行 [C25]。
- 所以本件只写性质，不写期望值。审你的设计之前，我把规格 v0.3 和 dev35 主读取的调用路径读全 [N01]。

```access
READ   | pc  | T5\cl1027_k31_womd_reader_line
READ   | pc  | T5\cl436_womd_reader_implementation
WRITE  | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\*
READ   | pc  | T5\cl430_womd_reader_spec\out
READ   | pc  | T5\cl428_womd_addendum04_freeze
READ   | pc  | T5\cl275_noise_controls_v0_2
READ   | pc  | T5\cl337_noise_addendum03
READ   | pc  | T5\cl308_womd_noise_controls_presealing
READ   | pc  | T5\cl418_execution_amendments_cl306_cl308\out
READ   | pc  | T5\cl443_wayformer_plan_v0_3\out
READ   | pc  | T5\cl992_wayformer_womd_training_package
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
READ   | pc  | T5\cl788_push64_wayformer_mtr
READ   | pc  | T5\cl783_mtr_design_r10
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl991_ndpnet_densetnt_prescoring_proposal
READ   | pc  | T5\cl1026_contract_r3_review
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl635_skills_release_active
FORBID | pc  | T5\cl250_womd_eval_ledger_forward
FORBID | pc  | T5\cl149_seed2_usability_gate
FORBID | 241 | *
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\REPORT_CL436_FORMAL_TERMINAL_241.md | 7c1ff9448c66de5898f047ae386c90504ecad3e912967f6f192b777c8ecd831a
C02 | exec | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | line | T5\cl829_mtr_formal_training_entry\exec\server_todo_womd_20261211\SERVER_TODO_BEFORE_1229_MTR_WOMD_20261211.md | 62 | contains "MTR WOMD 读法登记与读取器的冻结状态本会话没有核"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\SERVER_WORK_TO_1229_20261211.md | 39 | contains "本会话 12-06 之后无记录，状态不确定"
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_31_RESULTS_AND_BATCH2B_20261212.md | 67 | contains "they run through the scorer, which is not in my bundle and belongs to the reader"
C07 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\items18.py | 80 | contains "reshape(14, L)"
C08 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 157 | contains "the best of 31L"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.md | 270 | contains "排成 31 × L"
C10 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1855_NOISE_SCOPE.md | 3 | contains "每颗那一次真值读取只读主账本上的读数"
C11 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1855_NOISE_SCOPE.md | 5 | contains "都同意，尽快安排"
C12 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "噪声不拖主线读数"
C13 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 3 | contains "Wayformer WOMD 和 MTR WOMD 都照同一条原则改吗"
C14 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 4852c32d18662afedad2ed239222c8554d4812848608aef69893b6063cfdde1e
C15 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 59d7f84b5e2bad46887f02740c880b3f79adbd5a4320994973c2d012e686ad10
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.md | 08b8c54d4f7cbafdfc60c028f08b541d316c5f863f6506faf11dd9e6e78fc0f4
C17 | sha | T5\cl1026_contract_r3_review\REVIEW_CL1026_CONTRACT_R3_DRAFT_r2.md | d90c18844ef04a37afef9fb417e837d4dde754f5801aba77747499f9e543a618
C18 | line | T5\cl1020_mtr_resume_release\RELEASE_CL1020_32_WFWOMD_INPUT_GATES_AND_CHAIN.md | 54 | contains "这件事由我另行派给读取线"
C19 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\issued_20261206\CODE_MANIFEST.json | c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.md | 272 | contains "R1-3 主读取入口（每颗一次）"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.md | 273 | contains "R1-4 噪声读取入口"
C22 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 143 | contains "每颗只读一次，真值留该进程内存"
C23 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "不写真值坐标、逐帧误差向量与小格子的分位数"
C24 | sha | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C25 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 21 | contains "任何动作的收益须 ≤ 0"
C26 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 559 | contains "真值运行只做一次；中途失败即停，不改代码重跑"
C27 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\joint_main.py | 54 | contains "for s in SEEDS:"
C28 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\common.py | 13 | contains "SEEDS = (20261006, 20261007, 20261008)"
C30 | plan | CL1027.R-1:R-7
N01 | nocode | 统筹的决定、要求、范围与阅读说明
N02 | nonacceptance | 此句说明性质与期望值的分工，不是验收条目
```
