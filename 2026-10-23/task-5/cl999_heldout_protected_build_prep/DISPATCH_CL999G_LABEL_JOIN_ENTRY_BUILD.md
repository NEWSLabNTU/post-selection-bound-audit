# CL999G 派发：写留出唯一一次接标签的入口程序，只用合成标签演练，不读任何留出标签 [C05][C18]

Tier 1 - 判错的代价是接标签入口漏算、算错登记输出，或把补充分析排在登记封存之前；恢复途径：本阶段不读任何标签（留出与开发集都不读），只写代码、用合成标签演练，错了可改可重跑。真正的读取另有 WALK、EVIDENCE 与负责人放行。
Action: run postlabel_analysis.py [C01]
写于 2026-12-08 17:44，会话「留出线7b」。收件方：「留出套用连接」，最近交付 `exec_glue\cl999f\REPORT_CL999F_SUPP01.md` [C02]。[N01]

## 0 为什么现在派这件事

- 写接标签 WALK 之前我查了现有代码。已有的只是接标签之后的一部分算术：`postlabel_analysis.analyze` 只算十二项对比和 θ1–θ4 [C03][C04]，而且它接收的是“已经接好的动作误差”，由下游另一个接标签步骤提供 [C05]。位移份额补充的 M4 函数在 `postlabel.py` 里 [C06]。[N01]
- 缺两样：读留出标签、算出每个动作误差的入口；登记第 1.6 节表里其余各行输出的计算 [C07]。WALK 要按实际会跑的代码逐步写，代码不存在就写不了。所以先写入口，演练通过后我再写 WALK 和 EVIDENCE。[N01]
- 负责人的安排：不改冻结的登记 [C08]；登记输出先写出、算摘要、封存，之后在同一进程里跑补充分析，不另开第二次接标签 [C09]。第二次接标签不在 7b 批准之内 [C10]。[N01]

## 1 入口要满足的性质

我只写性质；每一条用什么检查、期望值从哪来、哪个单字段违例必须被拒，由你写进验收计划，计划摘要在第一次运行之前记下。[N01]

1. **只接一次，读之前先核封存。** 入口先核 a1 封存包：封存清单摘要等于记录里的值 [C11]，13 个文件逐个等于清单。核不上就停，一个标签都不读。[N01]
2. **读什么、读多少。** 每个评分合格窗只读一次未来轨迹及其掩码，取登记的 30 帧（协议第 21–50 帧）[C12]。读取前后记录读取的窗数，并与封存的覆盖数比较（公开文件里是 4817 行）[C13]。读取器只有一个生命周期。[N01]
3. **掩码对账。** 每个窗的 30 帧掩码必须全为有效，并与封存的评分资格逐键逐位相符 [C12]。不符时按登记第 4.2 节最后一段处置：接标签之后才发现的，保持总体与分母，只停受影响的计算并列明原因，不重接，不另选日 [C14]。[N01]
4. **覆盖登记全部输出。** 登记第 1.6 节表的每一行 [C07]，第 4.2 节的 θ 调用与十二项批调用 [C15]，以及 v1.1 位移份额补充第 4 节要报的全部量 [C16]，各由一个函数算出。验收计划逐行列出：表行或节号 → 函数 → 合成测试。已有的 `postlabel_analysis.py` [C01]、`day_bands.py` [C17]、`postlabel.py` [C06] 按摘要原样载入，不改。缺的部分写新模块。只能在接标签之后才定的量（实际 J 的切点、种子对平均 J 的切点），在接标签之后才算 [C18]。[N01]
5. **次序：登记输出先封存。** 全部登记输出写进私有根，算摘要，写出第二份封存清单。之后才在同一进程里跑补充分析计划 [C19] 的各项，次序照计划。补充分析任何一项出错，只跳过该项并记原因，不改已封存的文件 [C09]。[N01]
6. **什么都不外露。** 进程不打印任何结果值、窗口键、路径或报错正文。能读的只有退出码，以及一份公开文件：读取窗数、两份封存清单的摘要、跳过的补充分析项数。结果文件由负责人放行后再展示。[N01]
7. **身份与日志。** 入口按摘要载入它用到的全部模块；启动时把这些摘要和封存包的摘要写进私有根。读取标签之前，先按 7b 批准与登记的要求写访问记录。写在哪里、按哪个格式，在第 0 步里查清并报给我，我在 WALK 里绑定。[N01]

## 2 演练（只用合成标签）

- **A 合成全链。** 以 r2 演练的开发集替身封存包为输入，配一套独立生成的合成标签（直接给出 30 帧轨迹和掩码，不由被测代码生成）。从核封存一直跑到补充分析结束。用小样本手算核对几个关键量：至少一个三级等权均值、一项双带对比、一项 θ、一项 O13 格内量、一项 O18 侧间差，以及一项补充分析。[N01]
- **B 单字段违例。** 每一条都要被拒，或者按登记的分支处置：[N01]
  - 封存清单错一位；[N01]
  - 一个窗的掩码少一帧；[N01]
  - 读取窗数少一；[N01]
  - 一项补充分析抛异常：只跳过这一项，登记封存的文件不变；[N01]
  - 在登记封存之前调用补充分析：必须被拒。[N01]
- **C 外露检查。** 在成功、受控失败、部分写入三种情形下，比较 stdout、stderr、日志和公开文件的全部字节，只允许已登记的计数和摘要不同。[N01]
- 不读留出标签，也不读开发集标签。如果你认为必须用开发集真标签做正对照，先停下问我，不要自己读。[N01]

## 3 第 0 步要报给我的

- 留出 H5 里未来轨迹与掩码的字段名、读取器所在模块及其摘要。只看代码和结构，不读数据。[N01]
- 访问记录写在哪里、按什么格式。[N01]
- 规格第 8 条要求接标签之前封存的各项 [C20]，在 a1 封存包里各对应哪个文件。缺的列出来，交回后停下，不要补算。[N01]
- 登记第 1.6 节每一行能否由封存包加标签算出。不能算的列出来。[N01]

## 4 交回与停下

- 交回：代码与摘要清单、验收计划（摘要在第一次运行之前记下）、A、B、C 三组演练的原始记录、第 0 步四项。交给「留出线7b」，抄送统筹。之后停下。下一步归我：写接标签 WALK、EVIDENCE，交跨家族终审，再交负责人放行。[N01]
- 停下的情形：要读任何标签才能往下做；要改冻结的登记定义、已绑模块或封存包；第 0 步发现有缺项。不懂的地方停下问，不猜。[N01]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl965_heldout7b_apply_entry\exec2
READ   | pc  | T5\cl949_heldout_v1_1_scripts\exec_r2
READ   | pc  | T5\cl413_rulings_1635_freeze_heldout
READ   | pc  | T5\cl943_keyan2_heldout_v1_1_freeze
READ   | pc  | T5\cl439_heldout_blind_final_fit\out
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_glue
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl999_glue_rehearsal
READ   | 241 | /home/thsxw/cl999_ho7b_decision/code_r3
WRITE  | 241 | /home/thsxw/cl999_glue_rehearsal/join_build
```

```claims
C01 | exec | T5\cl965_heldout7b_apply_entry\exec2\postlabel_analysis.py | 37b506e8b0ab35cc05bc891c8ccc9e63c1c6c31acbfc84f9a22a64d3a830e28e
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\REPORT_CL999F_SUPP01.md | 3a420bd2620bc06eb751dbb16e3e07593b98b048e3030f22f84358e1e82149a7
C03 | line | T5\cl965_heldout7b_apply_entry\exec2\postlabel_analysis.py | 1 | contains "Post-join arithmetic for the twelve registered contrasts and theta1"
C04 | line | T5\cl965_heldout7b_apply_entry\exec2\postlabel_analysis.py | 11 | contains "CONTRASTS = {"
C05 | line | T5\cl965_heldout7b_apply_entry\exec2\INTERFACE_CL965_STAGE2.md | 15 | contains "It takes already joined action losses in mm from a downstream authorized label-connection step"
C06 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\postlabel.py | 1fadad15f1484a50f25398e8a6526c50421d8c8a0f6b29f04455ed8b0ff2eb66
C07 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 29 | contains "各输出的有限掩码、分母与失败处置"
C08 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 3 | contains "我决定不改冻结的登记，但在同一次接标签里补做几项分析"
C09 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-07_1303.txt | 5 | contains "之后在同一进程里跑补充分析，不另开第二次接标签"
C10 | line | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 42 | contains "第二次连接标签"
C11 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | 15 | contains "5267164302ee196511b09c69ce518ea09d17cf0547f135a8940fc6854b737daf bytes 910"
C12 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 19 | contains "评分还要求 +0.1 至 +3.0 秒的 30 帧（协议第 21–50 帧）全部有效，并逐键逐位与 H5 掩码相符"
C13 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\records\ssh_6495_stdout.txt | regex .expected_rows.:4817 | exactly 1
C14 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 109 | contains "唯一连接后才发现时保持总体与分母"
C15 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 101 | contains "4.2　带的范围与算法"
C16 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 69 | contains "## 4 报什么"
C17 | sha | T5\cl965_heldout7b_apply_entry\exec2\day_bands.py | 6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4
C18 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 102 | contains "Actual J and paired-J cuts belong only to the later label join"
C19 | sha | T5\cl999_heldout_protected_build_prep\PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md | 02e6fcfd8e03dd8ecbe0285b2148709e692a2650806547966150adf0db39886d
C20 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 104 | contains "Before **one** label join, seal the ordered keys"
N01 | nocode | why the join entry is dispatched now, its required properties, synthetic-label rehearsals, step-0 items and stop conditions
```
