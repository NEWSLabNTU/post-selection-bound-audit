# 把关 CL1036：CL1027 读取器交付（PC 合成演练）接受；补充 01——丁段：三次读取的准入骨架与四条性质，仍只在 PC 上用合成真值

Tier 1 - 判错的代价：四条线的主账本做完之后读取器才暴露缺陷，或一次读取被与真值无关的故障耗掉；恢复途径：本件只放行 PC 上的程序编写与合成演练，改了可以重演，不碰评估真值、已签的 AutoBot 读取器字节和任何服务器 [N01]。
Action: run seed_main.py [C02]

写于 2026-12-12 21:04，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
同目录无后缀的一稿与 r2 稿都没有过审查门，都没有发出：R-11 一行里分号前的半句缺验收计划的标记。本稿只补标记，正文的性质与要求一字未改 [N01]。
收件：交付 `T5\cl436_womd_reader_implementation\k31_cl1027\REPORT_CL1027_PC.md` 的会话（「AutoBot WOMD读真值审查」及它的执行会话）[C01]。

- **转发即可执行。** 本件不含读真值、占卡、连服务器的任何授权 [N01]。
- **支撑的论文句：** 选择策略与定步长修正的登记读数（W4、W2）在五个模型上都有实现；本件是四个 31 槽模型在 WOMD 上读真值要用的程序 [N01]。
- **允许用子代理和工作流：** 代理的结论要由保存下来的脚本重新推出，才能写进交付；交付附代理工具调用的范围记录 [N01]。
- **检查纪律 v4** 照旧 [C03]。派发 CL1027 的第 5 节（科学约束）、第 7 节（授权）与访问块继续有效，本件只加不减 [C04]。

## 0 结论

- 交付的五份文件摘要与各自回执相符，回执都是 PASS [C01][C05][C06][C07][C08][C09][C10][C11]。摘要清单 196 行，我用脚本重算，全部相同 [C12][C13][C14]。
- **丙段接受。** 接受的范围是：共用主读取路径在 PC 合成输入上满足 R-1 至 R-7 [C15]。它不是任何一个模型的正式证据，报告自己也这样写 [C16]。
- **乙段（设计）的方向接受，条文暂不过门。** 读取器规格 v0.3 的正文我还没读；读完之前不让你写修订文字（见第 5 节）[N01]。
- **丁段现在可以接着做**，见第 3 节：四条新性质，其中三条是我读候选代码时看到的缺口，一条来自负责人 12-12 19:44 的话 [C17]。

## 1 逐条审过的结果（R-1 至 R-7）

对每条我问的是：性质不成立时检查能不能判不过；成立时能不能过；它实际证明了什么 [N01]。

- R-1：兼容路由直接委托冻结入口 [C18]，所以它证明的是路由没有改动 AutoBot 的产物，AutoBot 根本不走新代码。这比“泛化后逐字节相同”更保守，接受 [N01]。
- R-2：逐格核了 31 × L 的替换收益，含 L 为 32 的非方阵；转置与错槽都判了不过 [C15]。候选第 177 行按槽外循环、候选内循环排成 31 × L [C19]。成立。
- R-3：主读取入口只吃回调，注入的噪声路径打开被拒 [C15]。成立。
- R-4：产物白名单加逐层扫描 [C15]。成立；它没有做信息重构攻击，报告已写明 [C16]。
- R-5：访问记录先于第一次取真值，重复准入不增加回调 [C15][C20]。成立，但见第 3 节 R-9。
- R-6：收益矩阵、对位、种子、符号的植入值都复现 [C15]。W4、W2 经折外拟合那一段没有第二套独立求解器，报告已写明 [C16]。我对了候选调用评分核的写法与 dev35 的写法：残差都是预测减真值，折的保留规则相同 [C21][C22]。独立重算留到最终代码冻结那一关 [N01]。
- R-7：两份完成记录时联合被拒；带端点用独立索引重算一致 [C15]。Δ_W 的取法与增订 04 一致：过门各颗 S0 的 Top-1 ADE 场景等权均值的平均乘 0.01 [C23][C24]。成立。

## 2 四项缺口，谁答、何时

1. **MTR 的复现登记与 WOMD 附录没有定位** [C25]。归我：我在给 MTR WOMD 线的下一份回件里问路径与生效版本，12-13 12:00 前把路径转给你 [N01]。
2. **MTR 账本头里 scientific_ledger 为 false，用途身份待证** [C26]。同上，一并问 [N01]。
3. **Wayformer 主账本没有顺序对照 O，而模块草稿的第 6 项要它** [C27][C28]。归我：写进 12-13 12:00 前给「Wayformer WOMD」会话的指令，请它报有没有 O 的生产入口；模块 v0.5 写明第 6 项的处置。你这边在答复之前不为 O 写任何代码，不补零 [N01]。
4. **NDPNet、DenseTNT 的合同还没定稿** [C29]。第二稿我今天审过，要第三稿；其中噪声读取拆成两次（见 R-8）。定稿后我把确切字节的路径给你 [N01]。

## 3 丁段：四条性质（PC，合成真值）

下面是性质，不是期望输出。期望值由你的验收计划从管辖文本或基线的原始输出读出 [N02]。

| 编号 | 性质 | 它保护什么 | 检查要能判为不过的情形 |
|---|---|---|---|
| R-8 | 每颗种子有三种用途的读取：主读数、噪声读数（0.1 m 读法子集）、曲线。访问记录、完成记录与产物按（模型、种子、用途）分开存放，互不覆盖；同一用途第二次准入被拒；某颗的噪声准入要求它的主读取已完成，曲线准入要求它的噪声读取已完成；主读取的联合只读主读取的产物 [C40] | 负责人 12-12 19:44 的话 [C17]；每次读取一条访问记录 [C30] | 噪声准入覆盖或复用主读取的访问记录；曲线在噪声之前被准入；同一用途准入两次 [C40] |
| R-9 | 凡是不需要真值就能做的输入检查，都在写访问记录之前做完；这类检查不过时，不留下访问记录 [C40] | 一次读取不被与真值无关的故障耗掉 [C30] | 名册里有重复的窗口号：候选现在先写访问记录（第 236 行），后查名册（第 239 行）[C31][C32] |
| R-10 | 第一颗写访问记录之前，三颗各自的无标签输入都已过 R-9 的检查 [C40] | 候选要求前面的种子先完成（第 233 行）[C33]；后一颗的输入有缺，不能等前两颗读完才发现 | 第三颗的预测缺一个窗口，而第一颗照常被准入 [C40] |
| R-11 | 合成输入要能分辨两个特征视图：两个视图的 W 读数不同，视图对调能被检出 [C40]；训练侧校正表取非零值时，W3 复现植入值 [C40] | 现在的合成联合输出里两个视图的四个读数逐位相同，W3 的带是零到零 [C34]；视图接错或 W3 接错都测不出来 [C40] | 把两个视图的设计矩阵对调；把训练侧校正表换成零 [C40] |

- R-8 的噪声入口与曲线入口本段只做准入、记录和产物隔离的骨架，评分内容等合同定稿，不实现 [C29]。设计页里“独立记 noise 访问再读该颗，做第 9、10 项”那一处要拆成两次 [C35]。
- R-9、R-10 改的是候选自己的次序，不改 dev35。R-1 至 R-7 的检查在改后的候选上全部重跑 [N01]。
- **验收计划：** 每条性质一行，写检查脚本的路径与摘要、期望值及其出处、一个通过情形、一个只改一处的不过情形；计划的摘要在第一次运行之前记下 [C40]。
- **我否掉的做法：** 等合同、模块都定稿再动读取器。那样四条线的主账本做完后读取器才开始改；而这四条性质都不依赖未定的读法 [N01]。

## 4 第 0 步与交付

- 本件旁边要有 CLAIMS 文件，末行是 RESULT: PASS，记录的摘要等于你收到的字节；否则停下。第 1、3 节哪一条的理由与文件或原始输出矛盾，指出文件与行，那一条先不做，其余照做 [N01]。
- 写在 `T5\cl436_womd_reader_implementation\k31_cl1027\` 下的新子目录，不改已交付的文件。交：新候选与摘要清单、验收计划及其首次运行前的摘要、各检查的原始输出、一份中文报告（含替身与真实输入的差别）、前提表 [N01]。
- 交付末尾附 claims 块并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 你自己的检查脚本、替身、构造程序出错：改成新文件名，写明原因，重跑，各版本都留着 [N01]。
- 丁段交付后停下 [N01]。

## 5 我读了什么，欠什么

- 全文读过：报告、甲段 r2、乙段、验收计划 r2 的正文；候选 `reader.py`、检查脚本 `accept_r3.py`、夹具 `fixture.py`、兼容层 `legacy_pc_r2.py`；三份附表；首次运行前记录与第二轮原因说明 [C01][C06][C08][C10][C36][C37][N01]。
- 只看了概要：第三轮原始输出（96 行，按检查名归类计数，末行 PASS）[C15]；dev35 `arms.py` 里调用评分核的四处 [C22]。
- 没读：records 下的 5,536 个文件里除上面几份以外的（多数是合成输入与产物，摘要已核）；语法树明细；三份代理范围记录；被取代的第一稿各件 [C12]。
- **仍欠：** 读取器规格 v0.3 正文与 dev35 主读取的完整调用路径。派发 CL1027 第 8 节我写过“审设计之前读全”，现在还没做 [C04]。我在 12-13 18:00 前读完，再对乙段的规格改动清单过门；所以本件不让你写规格修订文字 [N01]。

```access
READ   | pc  | T5\cl1036_gate_cl1027_k31_reader_pc
READ   | pc  | T5\cl1027_k31_womd_reader_line
READ   | pc  | T5\cl436_womd_reader_implementation
WRITE  | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\*
READ   | pc  | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md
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
READ   | pc  | T5\cl1035_contract_r3_review_draft2_three_reads
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
FORBID | pc  | T5\cl250_womd_eval_ledger_forward
FORBID | pc  | T5\cl149_seed2_usability_gate
FORBID | 241 | *
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\REPORT_CL1027_PC.md | 70967ac04ef2750de9d97f860df5988f6e2d482985778e799f4b806d35a170fc
C02 | exec | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl1027_k31_womd_reader_line\DISPATCH_CL1027_K31_WOMD_READER_LINE.md | 9e5c6c7caa4700efb031760d1553008d29bc43dcee42ecbc7bf225d0410558b0
C05 | output | T5\cl436_womd_reader_implementation\k31_cl1027\CLAIMS_REPORT_CL1027_PC.txt | regex ^RESULT: PASS$ | exactly 1
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\SURVEY_CL1027_r2.md | f84fd58149d84ecd4575b1742a34ed0b0d7df4dba8040200804878b2faaa10c3
C07 | output | T5\cl436_womd_reader_implementation\k31_cl1027\CLAIMS_SURVEY_CL1027_r2.txt | regex ^RESULT: PASS$ | exactly 1
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\DESIGN_CL1027.md | 01a062ac6f57d01a5c332733940c4a3f214c2efb074364a2a3435ad506470f85
C09 | output | T5\cl436_womd_reader_implementation\k31_cl1027\CLAIMS_DESIGN_CL1027.txt | regex ^RESULT: PASS$ | exactly 1
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\ACCEPTANCE_CL1027_r2.md | 7b8c7200c12048341fff4a92c2f52b5216ee0344a8ebc8541a6135169d6c5ff9
C11 | output | T5\cl436_womd_reader_implementation\k31_cl1027\CLAIMS_ACCEPTANCE_CL1027_r2.txt | regex ^RESULT: PASS$ | exactly 1
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\PACKAGE_SHA256SUMS.txt | f9bf407937b3b1addba4a25d2630c28070d9e0fa7ceab0fc0cd909283590e5c4
C13 | output | T5\cl1036_gate_cl1027_k31_reader_pc\CHECK_PACKAGE_01.txt | regex ^ROWS 196 SAME 196$ | exactly 1
C14 | sha | T5\cl1036_gate_cl1027_k31_reader_pc\check_package.py | 7f7a149fb5d6ccf1dcd9da966059d13e3ce6c831bbbdab051592c7f2f7b5c2c1
C15 | output | T5\cl436_womd_reader_implementation\k31_cl1027\records\a3_raw.txt | regex ^RESULT: PASS$ | exactly 1
C16 | line | T5\cl436_womd_reader_implementation\k31_cl1027\REPORT_CL1027_PC.md | 5 | contains "此处只证明替身路径和所列取数性质"
C17 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
C18 | line | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\reader.py | 230 | contains "return frozen(seed, roster,"
C19 | line | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\reader.py | 177 | contains "D = (ade[0] - np.asarray(ade[n+1:])).reshape(model.slots, L)"
C20 | line | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\fixture.py | 42 | contains "receipt = json.loads((self.folder /"
C21 | line | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\reader.py | 213 | contains "cl298_core.score_ext(dev, design, y0, y0-np.stack(targets), acts, donor, core, scenario_agg"
C22 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\arms.py | 153 | contains "E = Y0 - y"
C23 | line | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\reader.py | 293 | contains "for d in passed]) / 100"
C24 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 389 | contains "Δ_W = 0.01 × 通过可用性门的各颗种子 S0 的 Top-1 ADE 在最终评估窗口集上的场景等权均值的平均"
C25 | line | T5\cl436_womd_reader_implementation\k31_cl1027\mtr\MTR.md | 8 | contains "未定位独立 MTR 复现登记及 WOMD 附录"
C26 | line | T5\cl436_womd_reader_implementation\k31_cl1027\mtr\MTR.md | 16 | contains "生产写出处也写 scientific_ledger=false"
C27 | line | T5\cl436_womd_reader_implementation\k31_cl1027\wf\WF.md | 16 | contains "所列三类未写 order_traj、order_probs、order_top1"
C28 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 31 | contains "各槽原对象取出、压紧再放末槽"
C29 | sha | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 34d0c8a8786788ff7511fe619ca69d88839780bb8fc7ae20fb6d40f0cd5acb12
C30 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 559 | contains "真值运行只做一次；中途失败即停，不改代码重跑"
C31 | line | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\reader.py | 236 | contains "receipt = publish(folder /"
C32 | line | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\reader.py | 239 | contains "== len(ordered),"
C33 | line | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\reader.py | 234 | contains "{earlier}.complete"
C34 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\records\a3\NDPNet\joint.json | 56c3c0f9ef3568c9f5477ebdb56f91ef6eb707c867795610934d352c37be9748
C35 | line | T5\cl436_womd_reader_implementation\k31_cl1027\DESIGN_CL1027.md | 28 | contains "独立记 noise 访问再读该颗，做 #9、10"
C36 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\reader.py | 62556a4b3b28f9fd964525111444e2304d688f43511eddaa1a2c8808d06ac497
C37 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\accept_r3.py | 544ea3a2f00a5cbf7b04bee8c5ca2ea96fffc606eddc97f2119cd34cdb4cabfc
C40 | plan | CL1036.R-8:R-11
N01 | nocode | 统筹的把关结论、决定、要求、范围与阅读说明
N02 | nonacceptance | 此句说明性质与期望值的分工，不是验收条目
```
