# Amendment v6.3 (draft V2, 2026-11-16): uniform 10 h per-run cap for the U-length rows of batch E

中文摘要：
- **V2 说明：** V1 经 Codex 方法复审 PASS（CODEX_REVIEW_ATTEMPT38）。V2 只按非阻断意见改写措辞，规则没有任何放宽：
  - "不依赖结果"是指选上限的依据只有计时和覆盖范围，不是说决定时没看过结果；
  - 6.0 小时是按训练速度外推的训练时间，不是整条运行的墙钟保证；GPU 共用情况只是背景观察；
  - 更正"GPU 时间不变"：本来会超时的运行现在可能多用 GPU 并跑完，上限提高的是允许的资源上界；
  - 窗口公式是保守的规划包络；"一批约 16 条"是上限估计，不是保证；Q2b 分两批是在这个包络下的结论，分批时登记顺序、头的配对、参考依赖和锁定都保持；
  - 不因上限提高而放宽 W 的边界；测试里"低于 36,000 秒拒绝"本来就是规则的一部分。
- **问题：** U 已确认为 38,400。批次 E 的执行链 s2e 规定单条最多 6 小时，来自用户 2026-11-09 的规定。修订 v6.2 写明，U = 38,400 时 output_only 行会遇到同样的速度问题，单条上限要在 E 之前单独决定。
  - 实测：output_only 最慢的一次（批次 1 的 1001），按速度推算跑满约 6.0 小时，正好顶到 6 小时上限；
  - joint 头在 38,400 步上从没测过。
- **用户决定（原话）：** "C: uniform 10 h"（2026-11-16，选项文件 E_RUN_CAP_OPTIONS_V1.md 的选项 C）。
- **本修订只做一件事：** 批次 E 里所有训练 U = 38,400 步的行，单条上限统一为 36,000 秒（10 小时），所有头一视同仁。E-det（960 步）和其他一切不变。
- **不变：**
  - 门槛、指标、学习率选择与锁定规则；
  - 登记的重试与两层 OOM 定义；
  - 时限失败的处理：在 10 小时上限下仍然撞线，照旧停下报告，需要用户另作决定。
- **需要披露：** 这是看过校准结果（包括各条的训练时长和 U）之后做的资源决定，但 E 的任何一条都还没跑过，上限也不依赖任何 E 结果。
- **正式网格：** 用户选 C 时，选项文件写明正式网格沿用同一个常数。正式网格的协议参数登记时，本常数一并写入；这里不改正式网格的任何东西。
- **实现要改代码：** 冻结的 common v26 里的 RUN_SECONDS_MAX 要改。另做一个 s2e 派生链，单独设计、单独复审。

## 1. Facts this amendment rests on
- **U:** confirmed 38,400 (U_SELECTED_UMAX) on 2026-11-16 by the user's words "确认 U=38400 851bea4e5801". Record: CAL_B2/U_RUN_20261116/U_CONFIRMATION.json, checked by u_approval_check_v2. Every batch E row trains U = 38,400 updates except E-det (960; e_roster_v2.EDET_UPDATES).
- **Current cap.** The only per-run cap in the frozen batch-E chain is CHAIN_S2E/a4_action_common_v26.py RUN_SECONDS_MAX = 6 × 3600 (line 108, enforced at line 328), from the user's 2026-11-09 rule "a run's hard cap at most 6 h". A local search of the batch-E closure found no other per-run cap; the implementation design re-verifies this.
- **Measured speed for 38,400 updates** (training seconds from the accepted provenance files and the batch-1 failure record; read-only):

  | head | run | training s | h | GPU |
  |---|---|---|---|---|
  | raw | ucal_raw_1001 / 1002 / 1003 (b1) | 9,523 / 6,496 / 7,986 | 2.6 / 1.8 / 2.2 | not recorded |
  | output_only | ucal_out_1001 / 1002 / 1003 (b2) | 9,875 / 11,213 / 15,243 | 2.7 / 3.1 / 4.2 | mostly free / shared 3-way late / shared 4-way |
  | output_only | ucal_out_1001 original (b1) | 30,320 updates in 17,018 s | pace → ≈ 21,550 s ≈ 6.0 h | not recorded |

  - joint_original has never been timed at 38,400 updates. Neither have q ego_only and ego_map.
  - The 6.0 h figure is a training-time extrapolation (30,320 updates in 17,018 training s → about 21,553 training s at 38,400). It is not a whole-run wall-time figure: startup, finalization and the worker's reserved time come on top.
  - The GPU-sharing notes are contextual observations, not a controlled estimate of contention's effect. Ten hours is not proof that every run completes.
- **Batch E rows at U = 38,400 (Q branch; e_roster_v2.expected_rows):**
  - Q1: 6 (3 raw, 3 output_only);
  - Q1c: 6 (3 raw, 3 output_only);
  - Q2a: 15 (6 raw, 6 output_only, 3 joint) or Q2b: 21 (9 raw, 9 output_only, 3 joint);
  - E-det: 3 rows of 960 updates.
- **A time-budget failure in E today:** eng_gates_v3 (batch E's classifier) classifies it as an OTHER stop (_other_cause → TIME_LIMIT), stop and report. No registered retry covers time limits.

## 2. Rules (in force only after review and the user's confirmation of this text; written before any batch E run)
1. **Scope.** Every batch E row whose registered updates equal U = 38,400, in every segment of the selected branch (Q1, Q1c, Q2a or Q2b) and every head (raw_waypoint, output_only_frozen_D, joint_original) and q. E-det rows (960 updates) keep the existing cap. Nothing outside batch E changes.
2. **Per-run cap.** T_E = 36,000 s (10 h) for every row in scope, the same for all heads and q.
   - The user's 6 h general cap is relaxed for these rows only.
   - Basis:
     - the slowest observed output_only pace projects to about 6.0 h, right at the old cap;
     - the joint head and the ego_only/ego_map inputs are untimed;
     - a uniform cap is neutral across heads.
   - The cap is an upper bound only. It changes no training schedule, update count, validation interval or gate.
3. **Windows and approvals.**
   - **Planning envelope.** The amendment plans each batch with the conservative serial envelope n × (36,000 + guard) + W (guard 660 s, W ≥ 14,400 s). The chain itself validates a range of action windows, not this equality, and Q2 may run with its approved two-lane schedule. The W bounds (W_MIN, W_MAX) are not widened because T_E is higher.
   - Each run authorization expiry must cover its batch's window with the chain's margins, clock conversion and run-authorization checks. Each launch request states the window, the expiry and the launch deadline explicitly, each computed for that batch.
   - A user approval is valid at most 7 days. Under the conservative envelope, 16 rows need 600,960 s and 21 rows need 784,260 s, before outer margins and the time since approval. So "about 16 rows per batch" is an upper-end planning estimate, not a guaranteed capacity: a larger W or a delayed launch can require smaller batches.
   - Under that envelope, Q2b's 21 rows run as two batches, each reviewed and approved separately. The split keeps the registered ordering, head pairing, reference dependencies and lock.
4. **Outcomes unchanged.**
   - A time-budget failure under T_E is still an OTHER stop (stop and report). There is no automatic extension, and no further cap change without a new user decision.
   - Numerical failure, gate failure, OOM and disconnect (registered retry, two-tier OOM), evidence handling and every other outcome keep their current rules.
5. **Not result-driven.**
   - T_E is fixed before any batch E run and depends on no batch E result.
   - The cap-selection rule uses only calibration timings and coverage (the untimed joint head and q inputs), not any V0, m, g or G value.
   - This does not mean the decision was made without seeing results: the calibration classes and the m/g/G values were seen (section 3).
6. **Formal grid.** The options document the user chose from states that the formal grid uses the same constant. That constant is to be recorded with the formal-grid protocol parameters, which the S1–S9 unlock requires anyway. This amendment changes nothing in the formal grid itself.

## 3. Disclosures
- **Exposure:** a post-calibration resource decision. At decision time the user had seen:
  - the U result and its m/g/G values (U_CONFIRMATION_PACKAGE.md);
  - the calibration classes (all six CAL_PASS);
  - the per-run training durations above.
  No batch E result exists.
- **Consequences:**
  - longer authorization windows per batch;
  - Q2b split into two batches;
  - the schedule and the required update count are unchanged, and a run that already finishes under the old limit is not lengthened. But a run that would have timed out at 6 h may now use more GPU time and complete: the higher cap widens the permitted resource envelope, it does not promise unchanged consumption;
  - batch E starts about one day later (this amendment, then the implementation design, code and reviews).
- **Precedent:** amendment v6.2 (a 10 h cap for the three calibration output_only rows; reviewed, then confirmed by the user).

## 4. Implementation (separate design and review; listed so the reviewer can judge feasibility)
- **Chain s2e** (common v26, gate/runner v26, supervisor v17, remote v18, accept v17, accept_evidence_v2, executor v16, bindings_s2_v2) is frozen with RUN_SECONDS_MAX = 21,600. A derived chain is needed in which the batch-E cap rule allows exactly 36,000 s for U-length rows and keeps the old maximum for E-det. Like 2d, it would be produced by a derive script with asserted replacements, and frozen 2b stays untouched.
- **prepare_step2_v2** (the E preparation) takes limits.seconds from its config. The design checks whether it needs a pinned v6.3 reference, as v6.2 did with its `v62` key, so that a 36,000 s config cannot be generated without this amendment.
- **Re-verify** every effective timing limit (stage v20, run v17, the training boundary, the action-window range and the approval-expiry checks). Keep the existing approval protections; do not widen the W bounds because T_E is higher. Carry the confirmed amendment through the generated controls.
- **Tests:**
  - the cap rule in both directions: exactly 36,000 s accepted for U-length rows with the v6.3 pin; refused without the pin, above 36,000, below 36,000 for U-length rows (part of the exact rule), and 36,000 for E-det;
  - the lifecycle through the derived chain;
  - a walk to the SSH boundary;
  - the 2b suites unchanged.

## 5. Unchanged
- the contract (r2);
- the confirmatory hypotheses, data roles, test split and the access rules for B;
- U and the calibration record;
- batch E's rows, grids, branch and lock rules, E-det, E-nf and the C10 gates;
- the registered retry rule and the two-tier OOM definition;
- the formal grid (section 2 item 6 only records the stated intent).

This amendment authorizes no training and no server action.
