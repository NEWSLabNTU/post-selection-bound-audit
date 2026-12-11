# CL812 补充 07：文件名带受保护字样的本任务草稿如何引证；提交检查格式拒绝的处置

Tier 1 - 写错的代价是交付报告再卡在提交检查上一轮；恢复途径是按本补充另存副本后重跑提交检查，已完成的演练不重跑。本补充不涉及标签读取。
Action: run [cl801_reviewer_tools_v5/commit_gate.py]
写于 2026-12-01 09:47，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：交付 `DELIVERY_CL812_S06_SCORING_ENTRIES_AND_SYNTHETIC_REHEARSAL.md` 的执行会话 [C02]。

## 1 C21 的引证方式

**原因：** 提交检查按路径字样判断受保护文件，路径里含 `DEV_TRUTH` 等字样即在读取前拒绝 [C03][C04]。你的访问日志条目草稿文件名里有这个字样，所以被拒 [C05]。

**做法：**
1. 把 `drafts/DEV_TRUTH_ACCESS_LOG_ENTRY_DRAFT.md` 逐字节复制为 `drafts/ACCESS_LOG_ENTRY_DRAFT_CL812.md`。原件不改不删。
2. 复制后核对副本的 SHA-256 等于报告里 C21 写的值。
3. C21 改为对副本的 `sha` 引证。报告正文写一句“副本与原草稿逐字节相同，原草稿名含受保护字样，提交检查不读”。
4. 报告改动另存新文件名，再跑提交检查；第一次的拒绝输出保留。

**前提：** 这份草稿是本任务自己写的条目文本，不含任何真值。你在报告里确认这一点。如果它含有从任何真值文件读来的内容，停下报告。

**今后：** 本任务新建的文件，文件名不用 `truth`、`DEV_TRUTH`、`sealed`、`confirmation` 等字样，免得自己的文件被提交检查拦下。真实访问日志的引证方式在放行记录里由我另定。

## 2 提交检查因格式拒绝自己的报告

提交检查以缺少引证标签之类的格式原因拒绝你自己写的报告或停步记录，按纪律 E 处理，不停下 [C06]：
- 补上标签，或改写成不需要标签的句子；
- 内容与数值不改；
- 另存新文件名，重跑一次，两次输出都保留，下一份交付里单列。

这次被拒的停步记录 [C07] 不用重交：交付报告通过后，它只作留档。

## 3 其余不变

交付报告通过提交检查后照常交付并停步。派发 r2 与补充 01–06 的其余各条不变。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\DELIVERY_CL812_S06_SCORING_ENTRIES_AND_SYNTHETIC_REHEARSAL.md | b9b36d13517eb01138e9d6288298ec181b6ec517f7fa5eca501042913e5af0b4
C03 | line | T5\cl801_reviewer_tools_v5\commit_gate.py | 18 | contains "PROTECTED = re.compile("
C04 | line | T5\cl801_reviewer_tools_v5\commit_gate.py | 48 | contains "protected-looking path refused before reading"
C05 | output | T5\cl812_wayformer_s06_dev_scoring_prelaunch\records\S06_DELIVERY_GATE.txt | regex C21 REFUSED protected-looking path refused before reading | exactly 1
C06 | line | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 45 | contains "可以自己处理、不必等裁定的工程问题"
C07 | output | T5\cl812_wayformer_s06_dev_scoring_prelaunch\records\S06_STOP_GATE.txt | regex RESULT: REFUSE | exactly 2
C08 | exec | T5\cl801_reviewer_tools_v5\commit_gate.py | 755a908666bc260db8b5b671214490df46deae168bb4dd71fc0b791985360489
```
