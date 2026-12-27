# 裁定记录 CL1104：MTR nuPlan 08 因给实验室让卡而停，按“有证据的基础设施中断”处理

Tier 1 - 判错的代价：08 的续训理由记录引用了不成立的依据，要重写理由记录。恢复途径：本件只是记录，不启动任何东西 [N01]。
Action: none

写于 2026-12-13 19:45，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：「MTR nuPlan 执行会话」，用于 CL1103 的 R4 [C01]。

## 已裁定

- 负责人原话（2026-12-13 11:44:12 UTC，即台北 19:44:12，写在主会话里，由服务器原样附在跨会话通知中）：「算」[N02]。
- 它回答的问题（主会话 11:42:53 UTC 的帖子，同一通知附带）：「08 这次因为给实验室让卡而停，能不能算登记里“有证据的基础设施中断”，作为可以重启的理由？」[N02]
- 所指的登记条目 [C02]；使用它的代码 [C03]。

## 统筹补充（不是负责人的话）

- 范围只是这一次停：2026-12-13 19:31:44 放到 142 的那份停止请求所造成的停止 [C04]。以后再有让卡，另行请示 [N01]。
- 这份裁定不等于恢复的放行；恢复仍照 CL1103 第 3 节，等准备件交回、我另出放行件 [C01][N01]。
- R4 的理由记录里，证据除 CL1103 列的三项外，加上本件的路径和摘要 [N01]。

```claims
C01 | sha | T5\cl1103_dispatch_mtr08_pause_resume_prep_142\DISPATCH_CL1103_MTR08_PAUSE_RESUME_PREP_142.md | a145af09fd7ea1556bf9e31c114f2ceec211a07acdb3cf5033f70d37e56da99c
C02 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\registration_s08.json | 3 | contains "有证据的基础设施中断"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\mtr_runtime.py | 92 | contains "reason['basis'] not in registration['approved_restart_bases'] or not reason['evidence']"
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\RECORD_STOP_REQUEST_PLACED_20261213.md | 582e4202e55d3bdd83a702281261873a4e275c0d6244070578a1da58c035a119
N01 | nocode | 统筹的补充、范围说明与安排
N02 | nocode | 负责人原话与所答问题，抄自 2026-12-13T11:44:29Z 的跨会话通知中服务器附带的引用；通知本身不在 T5 内
```
