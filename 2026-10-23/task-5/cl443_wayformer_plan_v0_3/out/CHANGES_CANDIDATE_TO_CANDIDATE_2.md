# Wayformer nuPlan v1.0 冻结候选第一稿至第二稿变更记录

行号分别对应 `WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE.md` 和 `WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md`。复审指 `cl457_plan_candidate_gate/CROSS_FAMILY_REVIEW_WAYFORMER_PLAN_CANDIDATE.md`。

| 派工或复审项 | 第一稿行 | 第二稿行 | 修改与依据 |
|---|---|---|---|
| 候选稿标识 | 1、3 | 1、3 | 标题加“第二稿”，首段明确本文件为第二份候选稿，负责人批准确切字节并将摘要推送至外部时间戳仓库后冻结。 |
| M1　固定槽数的程序 | 136、276 | 136、276 | 复审第 40、42 行。纳入七组沿用的程序及其依赖，登记 Wayformer 数值、布局、解锁和核验规则。原程序不改或仅作包装的条款按已披露的模型替换执行。CL286 生成、门与读数均指向 §1.3。保留全部复用程序，摘要断言的处置见下列例外。 |
| M2　留出表的 L 档 | 199–201、208 | 199–201、208 | 逐字采用复审第 48–51 行，盲封计数、两张难度表及 B1 分格使用 Wayformer 自身开发切点，各自的支持与显示门照旧。 |
| M3　训练记录集合 | 13、480 后 | 13、481–482 | 逐字采用复审第 59 行及第 19–20 行来源表。Wayformer 逐批对齐 AutoBot 实训的 705,832 条记录，写明相对目标集 A 的六条例外与批号。 |
| M4　批准时一并采纳的事项 | 325 | 325 | 第二栏前两句逐字采用复审第 71 行，注明已审稿的摘要与跨模型族复审路径，明确六项审查方补充或提议随确切字节批准一并采纳。 |
| S1　CL168 与 N2 的 m | 312 | 312 | 逐字加入复审第 75 行指定句。自车与 N2 共用 Wayformer 种子 2 主 m；非自车接口仍依 NE:104。 |
| S2　P_diff 中断披露 | 367、369、484、500 后 | 367、369、486、503 | 依复审第 79 行修改引句，按 R0049:30 将原英文列入签署表，状态为随本文件确切字节批准而签署。原有第 7–13 项的签署说明改用行序指明。 |
| S3　历史普查名单 | 231 | 231 | 首句逐字采用复审第 83 行。m0 基于 Wayformer 实训名单，mX、mY 取 AutoBot 暴露重训的两张保留名单。 |
| M1 未逐字采纳的一句：摘要断言 | 136 | 136 | `CROSS_FAMILY_REVIEW_WAYFORMER_PLAN_CANDIDATE.md:40` 要求将 AutoBot 的计数或摘要断言都换成标签前计数。`NONEGO_ORACLE_REGISTRATION_v1_0_FROZEN.md:103` 要求按清单核对各步实际工件的期望 SHA；`SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md:15,112` 分别要求逐分片校验 SHA 并绑定逐种子解锁。故对模型相关的计数断言使用 Wayformer 无标签计数，对摘要断言绑定并核验对应工件的 SHA-256。该段其余文字逐字采用。 |

在工作区根目录执行以下全文比对命令。

```powershell
git -c core.autocrlf=false diff --no-index --no-ext-diff --no-color --text --unified=0 -- "cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE.md" "cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md"
```

已逐段核对全部 14 处差异。除上表所列修改外，两份计划的全文无其他差异。
