# CL739 r2 补充 10 r2（取代另一审查会话写的补充 10 [C06]，那份不发）：补充 09 交付已接受；冻结记录定稿稿只改时长依据

级别 1 - 写错的代价是冻结记录写着错的时限依据；恢复途径是冻结前还有把关与 GPT 一侧差异确认，本补充不运行任何代码，也不碰 241。
Action: run [r5 包 C02，本补充不在 241 上运行它]
写于 2026-11-30 00:52，写补充 09 r3 的审查会话。skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C04]，照附。收件：交付了 `DELIVERY_SUPP09_CL739.md` [C03] 的 Claude Code 会话（CL739 执行方）。把关记录 [C05]。

## 审查方的错（补充 09 r3）

- r3 开头写补充 09 r2“未发出”，并在 `cl778_cl739_supp09_and_handoff\VOID_NOTE_r2.md` 里写了同样的话。这不对：负责人在 r3 之前已把 r2 发给你，你的交付写明了这一点 [C10]。我当时只依据交接文件的“补充 09 等负责人发出”，没有去看你的任务目录（`v1_3_r5\` 在 r3 写出之前已经建立）。r3 的内容不受影响，你对被取代一轮的处理（交付“被取代的一轮”一节）照收。

## 0 判定

- 补充 09 交付接受，四条性质都有 241 原始输出支撑，核对见把关记录 [C05] 第 2 节。
- 另一审查会话的补充 10 [C06] 不发。它的第 1 项（时长依据）在下面保留；第 2 项（P28R.hang 墙钟的 241 诊断）不做，理由见把关记录 [C05] 第 3 节。你不需要为它做任何事。

## 1 要满足的性质（写法由你定）

1. **冻结记录定稿稿第 6 条的每个第 3 节时长，都是同一次运行 `section 3 start` 与 `section 3 complete` 两行之差，由脚本从原始标准错误读出。** 包括补充 08 的 `s08_r4_G` [C07]、补充 09 两次运行的 G 恒等组 [C08][C09]，以及两项策略各自的 P 组。补充 07 的 198 s 若原始输出还在，也照此核；若不在，写明它的出处。比值照新数写。
   - 必须失败的情形：把 `section 3 complete` 那一行后面的累计时间直接当第 3 节时长写进去。
2. **加一行勘误**：`run_planted.py` 的时限注释 [C11] 里的 538 s 与“约 6.7 倍”是进程累计时间算出的；代码本轮不改，在最终部署包里改正（另有派发）。
3. **其余各节不改。** 定稿稿与 r5 稿的 diff 只落在第 6 条与这行勘误。

## 2 停下报告的情形

- 需要改 r5 的任何代码、检查或包。
- 任何一步会打开真实收益或标签表。

## 3 交付

冻结记录定稿稿（新文件名，不签字）、它与 r5 稿的 diff、重算脚本及其原始输出。然后停下。

```claims
C01 | sha | T5\cl779_cl739_supp09_r3\PROMPT_CL739_r2_SUPPLEMENT_09_R5_TIMEOUT_r3.md | 0c60691ce6cd89374b00641c95b2a240e3dbcb5652edf269c1f4c173941813c2
C02 | exec | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_candidate_r5.tar | d22ab0ccca23eacb7732578759e9528aeaa0728b9e474838be6db5a4c5e85ef5
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP09_CL739.md | e43fe618971124cf9a621f32ea6e346701a54cd62a2b97a330dc11e52906722f
C04 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C05 | sha | T5\cl781_cl739_supp09_gate_review\GATE_CL781_SUPP09_DELIVERY_r2.md | a711e253f848882ed9d584ab4d5c1f2f0181f2caea0ea9765cb2a416b3470a4e
C06 | sha | T5\cl780_cl739_supp09_gate\PROMPT_CL739_r2_SUPPLEMENT_10.md | 0e26e38e5f7210934b080e74e94abb6b7496c92591ab9f5ca3358834d9462d7a
C07 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_r4\files\logs\s08_r4_G.stderr | 794a763510d34a6afb79474a890f62254beea1fb2312f7a3a6bd488181c117e4
C08 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_r5\files\logs\s09_r5_G.stderr | b88329dbaafc5c8a2bb78e691ea1ca1e049a8d55e2a2d07920b73a54cfed61b1
C09 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_r5b\files\logs\s09_r5b_G.stderr | 73cc976a77c8a955d1bf45d18f04b43c4795683f3d2d610204f5b5d4862becb5
C10 | line | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP09_CL739.md | 8 | contains "r2 已由负责人发给我"
C11 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r5\code\cl162\run_planted.py | 48 | contains "538 s (supp 08"
```
