# Amendment v6: U by a complete-schedule doubling test — review spec (2026-11-13)

中文摘要：
- **用户决定**（2026-11-13T13:51:50Z）："Adopt, U_max 38,400"。修订 v6 已写入 AMENDMENT_REQUEST.md 末尾（标"用户已决定，待复审"）。
- **规则**：复用候选 Q 六条 19,200 步完整调度的 run 为 H 端；新跑 6 条 38,400 步完整调度的校准 run（Q、full、3e-4、两臂、种子 1001–1003、同种子流）。每条取 20 次计划评估中最低的 V0 ADE；每臂三种子配对增益中位数都 <1% 则 U=19,200，否则 U=38,400（预算上限，未证明平台）。2H run 数值失败或不过门槛则停下报告。
- **请复审判断**：规则是否与研究合同、预注册的其他部分和已登记的决定一致；是否完整、可机械执行、没有可被结果左右的自由度；披露是否充分；它是不是一个正当的"看过 V0、确证前"的修订。复审不判断 U_max 的取值（用户的预算决定）。

## 1. Status and basis
- The registered rule (preregistration.json 0fa06289…, unresolved/training_updates_optimizer_scheduler_precision/decision/updates_U) gave U_UNDETERMINED through the reviewed compute_u_v3 (CODEX_REVIEW_ATTEMPT5 PASS): U_RULE_APPLICATION_V3_20261113.json (b580466d…). Under DD5 D3 (DELEGATED_DECISIONS_V5.md:63-67) only a user-decided preregistration amendment can move forward; no gate ruling substitutes.
- User decision, verbatim, 2026-11-13T13:51:50Z, answering "Adopt the doubling test with U_max = 38,400?": "Adopt, U_max 38,400".
- Inputs to the decision: CONSULT_FABLE52_U_UNDETERMINED_V1.md (Claude Fable 5.2, same-family consultation), CONSULT_CODEX_U_UNDETERMINED_V1.md (Codex GPT-6, cross-family consultation relayed by the user), U_METHOD_RECOMMENDATION_V1.md (Claude's synthesis, 70a3996b…).
- Nature: a V0-informed, pre-confirmatory amendment, specified before any 38,400-update run. Neither confirmatory split B nor the test split has been read (formal_test_unlock=false in the execution policy).

## 2. Why the registered proxy is replaced (not declared wrong)
The registered rule compares prefix windows [0.75 t_k, t_k] inside one OneCycle run with total_steps = 19,200 (default PyTorch OneCycleLR: 30 % warm-up, cosine anneal; formal_s6_train_v7.py:130 passes only max_lr and total_steps). For t_k = 3,840 / 7,680 / 11,520 / 15,360 / 19,200 these windows fall in the warm-up, the peak, the early, mid and final anneal. Formal runs use total_steps = U, i.e. a full anneal ending at U. A prefix of an H-scheduled run therefore does not describe a complete t_k-schedule, and at t_k = H the window measures the benefit of finishing the anneal, not of a longer complete schedule. The original result stays as recorded; the amendment replaces the proxy with a direct comparison of complete schedules.

## 3. The rule (as written into AMENDMENT_REQUEST.md, amendment v6)
1. U_max = 38,400 (user budget). Selectable U: 19,200 or 38,400.
2. H arm (reused): the six accepted Q diagnostic attempts — qraw1001 (original batch on 243, v5.4 certified completion), qraw1002 (a4_dr_qraw1002_k2), qraw1003, qout1001, qout1002, qout1003 (241 reruns); each a complete 19,200-update schedule. The registered A4 reuse (AMENDMENT_REQUEST.md:958-960) is extended from seed 1001 to seeds 1002 and 1003 for this rule only.
3. 2H arm (six new calibration runs): candidate Q (QK RMS in the 6 main encoder self-attention layers), q=full, codec-1, D0 train / V0 eval, OneCycleLR max_lr 3e-4, total_steps 38,400 from initialization (no resume), V0 every 1,920 updates (20 evaluations) plus the step-0 evaluation, heads raw_waypoint and output_only_frozen_D, seeds 1001/1002/1003 with the same seed streams as the H arm. Scheduler parameters and software versions are pinned in the batch spec.
   - Pairing (verified in code): initialization uses its own stream seeded from the paired seed; the D0 batch order is a continuous seeded stream of shuffled epochs (formal_s6_train_v6.py:75-91, torch.randperm on the seeded generator), independent of total_steps; observation code does not consume the training stream (diagnostic amendment §3.1 item 3). Paired H/2H runs thus share initialization and batch order and differ in the LR schedule (and GPU non-determinism).
4. Metric: m = the lowest V0 ADE over the run's 20 scheduled evaluations (the formal checkpoint-selection quantity; V0 evaluation runs in eval mode without gradients, formal_s6_train_v7.py:136-138).
5. Decision: g_hs = (m_hs(19,200) − m_hs(38,400)) / m_hs(19,200) for head h and seed s; G_h = median over the three seeds. U = 19,200 iff G_raw < 0.01 and G_out < 0.01; otherwise U = 38,400, labelled "U_max; plateau not demonstrated". Negative g enters the median unchanged. Any m(19,200) = 0: stop and report.
6. Gates for each 2H run (diagnostic §3.4 scaled to the horizon): complete 38,400 updates; loss, predictions, gradients, parameters and Adam state finite; zero clearing; zero FP32-overflow fallback; median of the last five V0 points below step 0; degradation alarm after update 7,680 (= 38,400/5): two consecutive V0 points above three times the best so far fail.
7. Failures: a numerical failure or a gate failure in any 2H run stops the procedure without a U and is reported (a stability finding about Q at 38,400; the user decides). An evidenced infrastructure failure gets the registered single retry. Missing or incomplete evidence after the registered single reread stops and reports.
8. Reported, never used in the decision: per-seed g, per-head G, the update of each minimum, and the V0 head difference at both lengths.
9. The decision may not depend on: the head difference or its sign; which head binds; any reduced-q or B result; seed subsets or alternative checkpoints; result-motivated retries; any change of threshold or U_max after 2H results are read.
10. Disclosure: the original rule, its official output and why it failed; the structural reason; everything seen at decision time (all 18 B/L/Q diagnostic V0 curves, including that at 19,200 output_only is below raw for all three Q seeds; the diagnostic candidate "B" is not the confirmatory split B); the extension of the A4 reuse to seeds 1002/1003; the cross-site H arm (qraw1001 on 243); calibration only at q=full and LR 3e-4; the U_max label if it applies.

## 4. Execution and tools (to be built and reviewed separately)
- The six 2H runs are the first batch of the step-2 chain on 241 GPU0 (a calibration segment of six rows in the batch-E roster), serial, with per-batch and per-action approvals; about 22 GPU-hours.
- New U tool (separately reviewed): reads the H arm through compute_u_v3's reviewed verification paths (live handoff regeneration; reverify; original certified acceptance) and the 2H arm from the calibration batch's accepted evidence (two-stage acceptance of the step-2 chain); computes m, g, G and U exactly as section 3; output deterministic. The U approval check gets a matching path; the E plan cites its output.
- The preregistration's updates_U text and the final U are written in the step-2 preregistration write package, confirmed once by the user.

## 5. Edge cases the rule settles
| Case | Outcome |
|---|---|
| G_raw < 1 % but G_out ≥ 1 % (or the reverse) | U = 38,400 (both heads must be below 1 %) |
| a negative g (2H worse) | counts in the median; a negative median supports U = 19,200 |
| two seeds below 1 %, one far above | median below 1 % for that head |
| a 2H run fails numerically or a gate | stop and report; no U |
| a 2H run has an evidenced OOM or disconnect | one registered retry, then stop and report if it fails again |
| a 2H run's evidence is incomplete after one reread | stop and report |
| the minimum of a 2H run is at its last evaluation | allowed; reported (no extrapolation either way) |
| m(19,200) = 0 | stop and report |
| B or the test split read before the U output | the amendment's pre-confirmatory status is void; stop and report |

## 6. Unchanged
The research contract; confirmatory hypotheses; data roles; the test split and B access rules; one U for all arms and q; all other E and formal-grid rules; the retry rule; the four pending user matters (joint identity under Q, the OOM evidence definition, parallelism, Q-b protection).
