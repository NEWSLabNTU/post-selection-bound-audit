# CL799 补充 01：P4 更正——台账动作集等于冻结工具的枚举（N_w ≤ 14 的删除动作照写），恢复执行

级别 2 - 写错的代价是数小时卡时与约百 GB 盘，或台账动作集与 dev 口径不一致；恢复途径是全部产物不读标签、可整轮重建。
Action: launch
写于 2026-11-30 13:09，CL417 审查会话，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，从其 `---` 行到文末的规则全部适用。更正对象：CL799 派发 [C02]。依据：本目录把关记录 `GATE_CL799_STOP_AND_CL770_SUPP02B.md`。

**接收方：** 交付 `D:\Codex\2026-10-23\task-5\cl799_cl417_positive_control\cl799_build_01\REPORT_CL799_TRAIN_WINDOW_LEDGERS_STOP.md` [C03] 的执行会话。

## 1 更正

- CL799 第 2 节 P4 中"N_w > 14 时 14 个删除加替换，否则无删除与替换"作废，是我写错了。你的停止是对的。
- **新的 P4：** 两臂用同一份 cache、同一窗口顺序；每个窗口的台账动作集，等于冻结 CL131 台账工具的枚举 [C04][C05]：S0、每个已占非目标槽位一个删除，有候选时再加替换。这与 dev 台账同口径，也是 `metrics.py` 期望的动作集 [C06]。
  - 反例（必须失败）：从任一窗口删去一个删除动作，打分代码的动作覆盖检查必须拒收。
- CL799 的其余条款不变：科学约束 1–7、P1–P3 与 P5–P7、交付和停止情形。

## 2 恢复

- 从停止处继续，沿用已记录的预核计划。把计划中 P4 一行改成新的 P4，并在首次正式运行前重新记录计划摘要。
- 预核里 N = 0、3、14、15 四种合成窗口的工具输出，现在全部应与新 P4 相符。重跑这一步，回执附进交付。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl799_cl417_positive_control\DISPATCH_CL799_TRAIN_WINDOW_LEDGERS_20261130.md | 3a564d3803b1d0afbb85440ed72fea9fcdc606cc2d0b2118554922d2d887dce2
C03 | sha | T5\cl799_cl417_positive_control\cl799_build_01\REPORT_CL799_TRAIN_WINDOW_LEDGERS_STOP.md | 308bc13376575dc9fdd4b2e5c03613ae3f64768ce15111126d5a1e93ac2b5062
C04 | exec | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C05 | line | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | 32 | contains "acts += [(A_DEL, o, -1) for o in range(1, nv)]"
C06 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\metrics.py | 51 | contains "for slot in range(1, occupied + 1)]"
```
