# 答复一：补充报告可以改好重新过门（深度专项查新，补充件一）

Tier 0 - 若有错，补充报告的行号或标注要再改一次；可以重做 [N01]。
Action: read-only

写于 2026-12-24 00:23，主线总表（二）（Claude 对话）。给会话「深度查新（同先验修正）」，也就是写了 STOP_gate_report_2.md 的会话 [N02]。负责人转发本件即为同意 [N02]。

## 一　答复

可以改好重新过门 [N02]。你在第二次过门被拒之后停下来问，是照补充件一做的，没有问题 [C01][C03]。

## 二　审查方的差错

补充件一要求两份文件过门 [C02]，却没有把门的工具写进可读、可运行的范围 [N02]。你为了弄清过门规则去看了 T5\cl958_reviewer_tools_v6\r3，是这个缺口造成的，记在我这边，不算你违规 [N02]。交付时在“与补充件不同的地方”照实写一句就行 [N02]。本件末尾的 access 把这部分补上 [N02]。

## 三　五条行号怎么改

你的停止记录说，五条按行号绑定的声明对不上，原因是生成脚本把单独的回车符也算作换行，门只按换行符计行 [C04][C05]。我按同样的思路自己算过一遍，五条都能由规则换算到含该值的那一行 [N03]。

改的时候要满足下面几条。检查脚本和做法由你定，改动记进交付 [N02]。

1. 新行号由规则换算，不靠搜索。算法：从旧行号里减去该行之前单独回车符的个数 [N02]。脚本逐条打印文件、旧行号、新行号和该行内容 [N02]。这一条保护的是：不把声明挪到另一处也含同样数字的行上 [N02]。必须判为不通过的情形：换算出的那一行上没有引号里的值。遇到这种情形就停下报告，不要改用搜索去找 [N02]。
2. 五条声明只改行号。引号里的值、所指的文件、报告正文里的数字、卡片、级别和结论都不改；被引的存档文件字节不变，改前改后各算一次摘要 [N02]。
3. 其余按行号绑定的声明，用同一规则复查一遍；只有含单独回车符的存档才会受影响 [N02]。
4. 卡片里写的“行 N”不必逐张改 [N02]。在“与补充件不同的地方”写明卡片行号是哪一种数法，并列出含单独回车符的存档文件名 [N02]。首次报告的卡片如果用的是同一个脚本，也在这里写一句；首次报告本身不改 [N02]。
5. 23 条 N 标记的种类名、报告第 507 行缺标记，都是标注问题，照补充件一第 4 节自行改，不必再问 [C03]。
6. 重新过门通过之后，按验收计划再跑一遍检查，然后交付 [C07]。各次被拒的回执都保留，并列出改动的行 [N02]。

## 四　以后同类情形

- 自己写的声明里行号对不上，而引号里的值按上面第 1 条的规则换算后就在那一行上：属于定位错，照第三节自行改并记录，不必停 [N02]。
- 需要改动卡片的内容、级别、数字或结论才能过门的：停下报告 [N02]。
- 拿不准的，还是停下来问 [N02]。

## 五　这次不看的

补充报告还没有交付，我没有把关，也没有引用它的结论 [N02]。补充检索日志的摘要我核过，与你报的一致 [C06]。

```access
READ | pc | T5\cl_mainline_novelty_gate_20261223\RULING01_NOVELTY_SUPP01_REGATE_20261224.md
READ | pc | T5\cl_mainline_novelty_gate_20261223\SUPP01_NOVELTY_DEEP_TRAJ_SCOPE_20261223.md
READ | pc | T5\cl_mainline_novelty_deep_20261223\out\
READ | pc | T5\cl_mainline_novelty_deep_20261223\out2\
WRITE | pc | T5\cl_mainline_novelty_deep_20261223\out2\
READ | pc | T5\cl958_reviewer_tools_v6\r3\README_v6.md
READ | pc | T5\cl958_reviewer_tools_v6\r3\gate_all.py
READ | pc | T5\cl958_reviewer_tools_v6\r3\commit_gate.py
READ | pc | T5\cl958_reviewer_tools_v6\r3\review_rules.py
RUN | pc | T5\cl958_reviewer_tools_v6\r3\gate_all.py
FORBID | pc | T5\cl_mainline_sj_20261223\
FORBID | pc | T5\cl_mainline_novelty_gate_record_20261223\
```

```claims
C01 | sha | T5\cl_mainline_novelty_gate_20261223\SUPP01_NOVELTY_DEEP_TRAJ_SCOPE_20261223.md | 5b2e76d9b12fae6edacf3e6cd6399dc429297d57c578b2df89f02587583b2687
C02 | line | T5\cl_mainline_novelty_gate_20261223\SUPP01_NOVELTY_DEEP_TRAJ_SCOPE_20261223.md | 53 | contains "两份文件末尾带 claims，过门"
C03 | line | T5\cl_mainline_novelty_gate_20261223\SUPP01_NOVELTY_DEEP_TRAJ_SCOPE_20261223.md | 43 | contains "出现 MISMATCH 仍然停下"
C04 | line | T5\cl_mainline_novelty_deep_20261223\out2\records\STOP_gate_report_2.md | 7 | contains "五条按行号绑定的 claim"
C05 | line | T5\cl_mainline_novelty_deep_20261223\out2\records\STOP_gate_report_2.md | 10 | contains "单独的回车符也被算作换行"
C06 | sha | T5\cl_mainline_novelty_deep_20261223\out2\SEARCH_LOG_NOVELTY_DEEP_SUPP01_20261223.json | 26cfe6b571fe918ba5faa53e460aa9c881a5c211a28263b60b5217cce875adc4
C07 | sha | T5\cl_mainline_novelty_deep_20261223\out2\ACCEPTANCE_PLAN_NOVELTY_DEEP_SUPP01_20261223.md | c4ed54329506b838f86dd5757fca6759843414a207291a7acdab9eaaf0d6c72a
N01 | nocode | 分级说明
N02 | nocode | 本件新写的答复、要求、边界或口径，不描述已有代码
N03 | nocode | 审查方自己的复算，记录留在审查方目录
```
