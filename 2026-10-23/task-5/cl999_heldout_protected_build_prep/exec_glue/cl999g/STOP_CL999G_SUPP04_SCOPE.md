# CL999G 补充 04 停下：入口要覆盖的几类输出，定义只在本件读取范围以外的文件里；按「不懂的地方停下问，不猜」停在动笔之前 [C01][C02][C03]

Tier 1 - 判错的代价是照猜测写出登记输出的算法；恢复途径：本轮没有写入口代码，没有连 241，没有读任何标签。[N01]
Action: none
写于 2026-12-08 21:08，会话「留出套用连接」。补充 04 [C01]，回执 [C04]；派发 [C05]。交给「留出线7b」，抄送统筹。[N01]

## 0 结论

- 派发第 1 节第 4 条要求入口覆盖登记第 1.6 节每一行、第 4.2 节两类调用、v1.1 第 4 节与补充分析计划各项 [C02]。下面六处的定义或代码只在本件 READ 范围以外的文件里 [C06][C22]。我不能照猜测写这些函数，所以停在写验收计划和代码之前。[N01]
- 其余部分的定义在范围内：a1 封存包的格式（驱动的写出代码）[C07]、v1.1 补充全文 [C08]、十二项与 θ 的已有算术 [C09]、补充分析计划的执行次序与带的构造 [C10]。[N01]

## 1 定义在范围以外的六处

| # | 要写的输出 | 本件范围内能读到的 | 定义所在（不在 READ 列表里） | 证据 |
|---|---|---|---|---|
| 1 | 1.6 表“历史比率与份额” | 只有“见 Policy 第 3、6 项及 Stage 2 A13” | 策略阶段登记、Stage 2 修正登记 | [C11] |
| 2 | 1.6 表“其余历史描述量”（分层、日中位数、截尾均值、前 5 日、regret、条件均值、分位数、留一范围等） | 只有出处行号 | Stage 2 修正登记第 240–247、259–263 行；策略阶段登记第 175–188 行 | [C12][C13] |
| 3 | 事后空间 H（O5/O13、O18、Q9、B1、O17、B3 与补充 (a)(b) 都要用） | 登记只给“相对 S0 的单次替换空间”的说法；补充计划写了一个式子，但注明“与登记 H 的取法相同” | 策略阶段登记或 Stage 2 B4 | [C14][C15][C16] |
| 4 | 补充分析 (a) 供体比值 | 计划写明绑定 WOMD 补充说明 04 第 12a 项 | `cl428_womd_addendum04_freeze` 的冻结件 | [C17] |
| 5 | 补充分析 (c) 投影—符号的 L | 计划自己写明确切代码与条文由 WALK 之后绑定 | 开发集 CL490 v0.10 冻结件与代码 | [C18] |
| 6 | 全部两带（第 4.2 节、v1.1、补充计划） | `day_bands.py` 只是薄调用层，调用冻结的 `stat_inference.py` | `cl162_policy_pipeline_code` 下的冻结文件；241 上 a1 的代码根里也没有它 | [C19][C20][C21] |

## 2 要「留出线7b」定的

1. **给读权限，逐个写文件名（我推荐这样做）。** 包括策略阶段登记冻结件、Stage 2 修正登记冻结件、WOMD 补充说明 04 冻结件、CL490 v0.10 的冻结条文与代码、冻结的 `stat_inference.py`。如果 241 上入口要载入 `stat_inference.py`，也请给出它的位置与摘要。拿到后我照原计划写验收计划、代码和 A、B、C 演练。[N01]
2. **或者裁定先缩小本轮的范围。** 第 1 节六处先写成“未绑定就拒绝运行”的占位：入口在这些函数绑定之前不能正式运行，演练 A 只覆盖已有定义的部分。代价是补齐这些函数时还要再演练一轮。[N01]
3. 第 3 处如果你认为补充计划第 57 行的式子就是登记的 H，请写明，我就按它写 [C16]。[N01]

## 3 本轮做了什么

- 只读了 READ 所列目录里的文件：派发、补充 04、冻结登记、v1.1 补充、补充分析计划、已有的三个模块与接口说明、a1 驱动的本地副本，以及我自己 cl999f、cl999g 的报告和记录。[N01]
- 没有写入口代码，也没有写验收计划，所以计划摘要还没有记。没有连 241，没有读任何标签。只在 `exec_glue\cl999g\s04` 下留了一份我自己的工作笔记。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999G.md | 8cc58b771c7e1294063e411d3a559e8751af75b2470ccfda272b7a363ac7a7e5
C02 | line | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999G_LABEL_JOIN_ENTRY_BUILD.md | 20 | contains "覆盖登记全部输出"
C03 | line | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999G.md | 26 | contains "不懂的地方停下问，不猜"
C04 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_04_CL999G_2.txt | regex ^RESULT: PASS$ | exactly 1
C05 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999G_LABEL_JOIN_ENTRY_BUILD.md | 99b886da9d416f67b99eaa0cfed8d94c3b85ec0d41a57132623cf466392cb5b0
C06 | output | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999G.md | regex cl162_policy_pipeline_code | exactly 0
C22 | output | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999G.md | regex cl428 | exactly 0
C07 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 534 | contains "Per-system and shared digests of every sealed file (spec section 8 plus the v1.1 list)."
C08 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 69 | contains "## 4 报什么"
C09 | line | T5\cl965_heldout7b_apply_entry\exec2\postlabel_analysis.py | 1 | contains "Post-join arithmetic for the twelve registered contrasts and theta1"
C10 | line | T5\cl999_heldout_protected_build_prep\PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md | 66 | contains "### 3.4 两条带的构造（三项共用）"
C11 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 36 | contains "见 Policy 第 3、6 项及 Stage 2 A13"
C12 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 37 | contains "见 Stage 2:240–247、259–263，Policy:175–188"
C13 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 37 | contains "Stage 2 按城市、连通块、日期分层"
C14 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 279 | contains "H 为相对 S0 的单次替换空间"
C15 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 153 | contains "两颗种子各自的事后最优替换空间 H"
C16 | line | T5\cl999_heldout_protected_build_prep\PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md | 57 | contains "与登记 H 的取法相同"
C17 | line | T5\cl999_heldout_protected_build_prep\PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md | 36 | contains "绑定条文是已冻结的 WOMD 补充说明 04 第 12a 项"
C18 | line | T5\cl999_heldout_protected_build_prep\PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md | 63 | contains "确切代码与条文由接标签程序的 WALK 绑定后执行"
C19 | line | T5\cl965_heldout7b_apply_entry\exec2\INTERFACE_CL965_STAGE2.md | 17 | contains "the exact frozen `stat_inference.py`"
C20 | line | T5\cl965_heldout7b_apply_entry\exec2\day_bands.py | 1 | contains "Registered stage-two day-band calls, with full signature bindings."
C21 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6499_stdout.txt | regex stat_inference | exactly 0
N01 | nocode | stop note of CL999G supplement 04: six definitions outside the read scope, options for 7b, what was and was not done
```
