# Amendment v6.4 (draft V2, 2026-11-19): 18 h per-run cap for U-length rows

中文摘要：
- **V2 说明：** V1 经 Codex 方法复审 PASS（CODEX_REVIEW_ATTEMPT61）。V2 只按非阻断意见第 1–3 条改写措辞，规则没有任何改变：8 行写明是选定的保守规划上限，并给出可行的拆分；中文摘要的原因限定与英文一致；适用范围从"每一条批次 E 的行"写起。
- **问题：** 修订 v6.3 把批次 E 里 U = 38,400 步的行单条上限定为 36,000 秒（10 小时）。b3（Q1c）的 q1c_r_f_1e4_1003 在共享 GPU 拥挤期间观察到约 1.28 秒/步（拥挤是最可能的原因，未经控制实验确认），在第 26,880 / 38,400 步按时间预算停止（OTHER_STOP_REPORT，TIME_LIMIT）。按这个速度，跑满需要约 13.7 小时训练时间，加上启动和收尾约 14 小时。正式网格里缺任何一个必需作业都会挡住 limited_support，所以超时在正式网格的代价最大。
- **用户决定（原话）：** "起草修订上限，提到18小时吧"（2026-11-19T05:53:22Z，回应"在 Q2a 前如何处理超时风险"）。
- **本修订只做一件事：** 从本修订确认后新生成的批次起，U = 38,400 步的行单条上限统一为 64,800 秒（18 小时），所有头和 q 一视同仁。E-det（960 步）和其他一切不变。已结束的 Q1、Q1c 不受影响；q1c_r_f_1e4_1003 已按用户的 proceed 记录处理，不因本修订重跑。
- **批次规模：** 批准有效期最多 7 天。8 行是选定的保守规划上限（理想时序下 9 行在算术上可能装得下，但几乎不留余量）。Q2a 的 15 行要分两批，保持登记的顺序、头的配对、参照依赖和锁。
- **不变：** 门槛、指标、学习率选择与锁定规则、登记的重试与两层 OOM、时限失败的处理（18 小时下仍撞线，照旧停下报告，由用户另作决定）。
- **需要披露：** 这是看过 Q1 与 Q1c 结果之后做的资源决定。上限只依据计时与覆盖，不依据任何 V0、m、g、G 值。Q2a 和正式网格都还没有运行。
- **实现要改代码：** 冻结的链 s2ei 和 prepare v2c 把 36,000 秒写成精确规则，需要派生新链和新 prepare，单独设计、单独复审。

## 1. Facts this amendment rests on
- **Current rule.** Amendment v6.3 (V2 text 092461d7…, confirmed): T_E = 36,000 s for every batch-E row at U = 38,400 outside E-det. It is enforced as an exact rule in two frozen places, both of which require the v6.3 pin:
  - common v26i v63_cap_rule (chain s2ei: V63_SECONDS = 36000, lines 126-128 and 358-390);
  - prepare_step2_v2c cap_rule (lines 82-85 and 172-189).
  
  E-det and non-U-length batches keep at most 21,600 s.
- **Observed run times at U = 38,400 under the 36,000 s cap** (wall time between admission and end, from batch_result.json; serial, shared RTX 5090):

  | batch | run | head | wall h | outcome |
  |---|---|---|---|---|
  | b2 (Q1, lr 1e-3) | q1_o_f_1e3_1001 / q1_r_f_1e3_1001 | output_only / raw | 8.0 / 8.0 | COMPLETE / COMPLETE |
  | b2 | q1_o_f_1e3_1002 / q1_r_f_1e3_1002 | output_only / raw | 4.7 / 2.9 | COMPLETE / COMPLETE |
  | b2 | q1_o_f_1e3_1003 / q1_r_f_1e3_1003 | output_only / raw | 5.2 / 4.0 | COMPLETE / COMPLETE |
  | b3 (Q1c, lr 1e-4) | q1c_o_f_1e4_1001 / q1c_r_f_1e4_1001 | output_only / raw | 7.8 / 2.4 | COMPLETE / COMPLETE |
  | b3 | q1c_o_f_1e4_1002 / q1c_r_f_1e4_1002 | output_only / raw | 7.4 / 4.1 | COMPLETE / COMPLETE |
  | b3 | q1c_o_f_1e4_1003 / q1c_r_f_1e4_1003 | output_only / raw | 4.7 / 9.8 | COMPLETE / TIME_LIMIT at 26,880 updates |

- **The slowest run** is q1c_r_f_1e4_1003. Its failure record gives:
  - training_seconds 34,438 for 26,880 updates (about 1.28 s/update), job_seconds 35,081, worker_seconds 35,356;
  - zero gradient rescalings.
  
  At that pace, 38,400 updates need about 49,190 training s (13.7 h), and about 13.9 h with the observed job overhead. The same head and seed class ran at about 0.23 s/update in b3's q1c_r_f_1e4_1001.
  
  The admission log shows 13,436 MiB free at its start, against 32,587 MiB for the fast run. During its run the monitor saw other users' jobs holding about 15–20 GB at 95–100 % utilization. Contention is the most likely cause; this is an observation, not a controlled estimate.
- **Untimed at U = 38,400:**
  - the joint_original head;
  - q ego_map and ego_only. Q2a is the first segment with these, so its pace is unknown.
- **Remaining batch-E rows at U = 38,400 (Q-a branch, lock c47238c8…):** Q2a, 15 rows:
  - raw_waypoint and output_only_frozen_D at lr 1e-3 for q ego_map and ego_only, seeds 1001–1003 (12 rows);
  - joint_original at lr 3e-4, seed 1001, for q full, ego_map and ego_only (3 rows; ledger rows q2a_j_f/em/eo_3e4_1001).
  
  Edet_Qa has 3 rows of 960 updates and is outside this amendment.
- **Time-limit outcome today.** eng_gates_v3 classifies it as OTHER_STOP_REPORT with cause TIME_LIMIT (stop and report). No registered retry covers time limits.

## 2. Rules (in force only after review and the user's confirmation of this text)
1. **Scope.**
   - **In scope:** every batch-E row whose registered updates equal U = 38,400, in a batch generated after this text is confirmed. This means the remaining Q2a rows. The formal grid and the AutoBot-Ego route are addressed only by item 6.
   - **Out of scope:**
     - E-det rows (960 updates) and non-U-length batches keep at most 21,600 s;
     - batches already launched or ended (b1, b2, b3) keep their recorded limits;
     - Q1c row q1c_r_f_1e4_1003 is not rerun by this amendment; its proceed record stands. A rerun would be a separate user decision.
2. **Per-run cap.** T_E = 64,800 s (18 h), for every head and q in scope.
   - It replaces T_E = 36,000 s for new batches. Old chains and their recorded batches stay unchanged.
   - **Basis:**
     - the slowest observed pace projects to about 13.9 h, so 18 h leaves about 30 % margin;
     - the joint head and the ego_map / ego_only inputs are untimed;
     - a uniform cap is neutral across heads and q.
   - The cap is an upper bound only. It changes no training schedule, update count, validation interval, learning rate, gate or selection rule. The training worker's own time budget derives from the run's limits as today; the design re-verifies this.
3. **Windows and approvals.**
   - **Planning envelope:** n × (64,800 + guard) + W, with guard 660 s and W ≥ 14,400 s. The W bounds are not widened.
   - **Rows per batch:** an approval is valid at most 7 days (604,800 s).
     - 8 rows need 538,080 s (6.2 days);
     - 9 rows need 603,540 s (6.99 days) before outer margins and the time since approval.
     
     Eight rows is the chosen conservative planning limit. Nine can fit the seven-day arithmetic only under ideal timing: with the b3 transport settings the local hard timeout would be 604,115 s, leaving about 345–355 s for the gate, elapsed approval time and strict expiry slack. A larger W or a late launch can require smaller batches.
   - **Q2a split:** Q2a's 15 rows run as two batches, each reviewed and approved separately. A feasible nominal split is eight main rows in four head pairs, then four main rows in two pairs followed by the three joint rows. The split keeps the registered ordering, head pairing, reference dependencies and the Q-a lock. A larger W or a late launch can require more than two batches.
   - **Per launch:** each launch request states its window, expiry and launch deadline, computed for that batch, with the chain's margins and clock checks.
4. **Outcomes unchanged.**
   - A time-budget failure under 64,800 s is still OTHER_STOP_REPORT / TIME_LIMIT (stop and report). There is no automatic extension, and no further cap change without a new user decision.
   - Numerical failure, gate failure, OOM and disconnect (registered retry, two-tier OOM), evidence handling and every other outcome keep their rules.
5. **Not result-driven.**
   - T_E is fixed before any Q2a run.
   - The cap-selection rule uses only run timings and coverage, not any V0, m, g or G value, and not any per-row gate outcome except the existence of the time-limit stop.
   - The decision was not made without seeing results: Q1 and Q1c results were seen (section 3).
6. **Formal grid.**
   - The same constant is intended for the formal grid's U-length jobs. It is to be recorded with the formal-grid protocol parameters required for the S1–S9 unlock.
   - This amendment changes nothing in the formal grid itself.
   - The public-backbone (AutoBot-Ego) route has its own budget and stopping rule (decision 2026-11-19) and is not covered here.

## 3. Disclosures
- **Exposure:** a resource decision made after Q1 and Q1c. At decision time the user had seen:
  - the Q1 and Q1c stage-2 classes and V0 gate values (E_B2/Q1_RESULTS_SUMMARY_V1.md, E_B3/Q1C_RESULTS_SUMMARY_V1.md);
  - the registered Q-a lock;
  - the time-limit stop and its learning curve.
  
  No Q2a or formal-grid result exists.
- **Consequences:**
  - longer authorization windows;
  - Q2a in two batches;
  - a run that would have timed out at 10 h may now use up to 18 h of shared GPU time and complete;
  - Q2a starts after this amendment's review, confirmation and the chain derivation (likely 1–2 days).
- **Precedents:**
  - amendment v6.2 (10 h for three calibration rows);
  - amendment v6.3 (10 h for batch E).

## 4. Implementation (separate design and review; listed so the reviewer can judge feasibility)
- **Derived chain s2ej from frozen s2ei:**
  - a cap rule accepting exactly 64,800 s with a v64 pin for U-length non-E-det batches, and keeping ≤ 21,600 s without a pin otherwise;
  - name swaps, plus a prepare_step2_v2d (from v2c) with a `v64` config key. A 36,000 s or v63-pinned config is refused for new batches.
  
  The frozen chain s2ei stays for b3's records.
- **Re-verify every effective timing limit:**
  - stage v20 and the run boundary;
  - the training worker's own time budget, so that a request at 64,800 s actually gives the worker the longer budget;
  - the supervisor's remote_hard and term/kill schedule;
  - the action-window range and the approval-expiry checks.
  
  No other per-run cap may remain at 36,000 s.
- **Tests:**
  - the cap rule both ways: 64,800 s accepted with the v64 pin; refused without it, at 36,000 s or with a v63 pin for new batches, above 64,800, and for E-det;
  - the lifecycle through the derived chain;
  - a walk to the SSH boundary;
  - the 2i receipt and detached suites through the new chain.

## 5. Unchanged
- the contract (r2);
- the confirmatory hypotheses, data roles, test split and the access rules for B;
- U and the calibration record;
- batch E's rows, grids, branch and lock rules, E-det, E-nf and the C10 gates;
- the registered retry rule and the two-tier OOM definition;
- the Q1c proceed record;
- the formal grid (section 2 item 6 only records the stated intent).

This amendment authorizes no training and no server action.
