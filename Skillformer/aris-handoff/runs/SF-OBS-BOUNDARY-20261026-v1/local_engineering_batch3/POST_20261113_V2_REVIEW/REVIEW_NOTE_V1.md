# Review note: 241 profile v2 after the qraw1002 r1 readback (2026-11-13)

中文摘要：
- **qraw1002 k=1 的结局：** 已由 Codex 用复审过的工具停止（SIGKILL，CHILD_FAILED -9）。r1 readback 通过（READBACK_PASS），终止登记 COMPLETE，占用已释放。
- **分类：** (四)，原因"结束时间不在 T 附近"；N_c = 9,950，尾部上界 51。现行 v1 代码因此给出 STOP_3_4_3。
- **v5.5 前提的错误：** 第 11 轮之后加的前提把 (四) 当作"达到 H"，这是写错了。现在改为直接看证据：可证明未达到 H，而且不是通过或方法性确定失败。分类不变。这次更正是在看到分类之后作出的，请复审判断它是否正当。
- **新问题：** v2 无法复核 v1 时期的 readback，因为计划钉住了代码链。改为交给冻结的 v1 副本 RERUN_V1_241F，用逐字节一致的分类器在子进程里分类，做法与原批次的处理相同。
- **v5.6：** 用户委托代理批准（原文钉住 SHA），32 小时窗口。
- **结果：** 暂存 v2 在真实账本上给出 NEXT_ATTEMPT(qraw1002, 2)；gate 侧 5 项核对全部符合预期。

## 1. Facts after the user's handoff
- 2026-11-12T13:07:40Z: Codex, with the user's authorization, stopped qraw1002 k = 1 with the reviewed tool (stop_rerun_child_v1, SHA 782ff043…).
  - It re-ran check: all nine identity fields true, starttime 480982147.
  - One pidfd SIGKILL to 3901933; result KILLED_EXITED.
  - The stage recorded CHILD_FAILED, exit -9; the supervisor recorded COMPLETE at 13:07:42Z.
  - Evidence: POST_20261112_STOP241_V1/CODEX_TAKEOVER_20261112_01/.
- 2026-11-12T20:33Z: monitor m12 read COMPLETE / CHILD_FAILED -9.
- 2026-11-12T20:3xZ: readback1 under LIVE3 and the v1 chain, with VPN record q3r1, probe q3r1_p (CLEAR) and clock q3r1_c.
  - The executor exited 0; the readback is READBACK_PASS.
  - Terminal registration: outcome COMPLETE, occupancy RELEASED.
- Classification of r1 (v1 classifier; CLASSIFY_R1_FROZEN_V1.json):
  - class (四), reason "C: end window (monotonic) outside [T, T + 600]";
  - N_c 9,950, tail bound 51;
  - steps.jsonl holds 9,950 clean lines;
  - prefix validations 960 … 9,600, best at 6,720.
- v1 amended_state after r1: STOP_3_4_3, "both candidates out" (V1_STATE_AFTER_R1.txt). qraw1002 counts as definite_fail because (四) is "不通过".

## 2. The v5.5 premise correction (please judge it explicitly)
- **What was written before r1.** After API_REVIEW_ATTEMPT11 (non-blocking item 2: guard against voiding an attempt that reached H), I added a premise: "reached H (classed pass or definite fail) -> do not void". The code listed {"PASS", "DEFINITE_FAIL", "四"}.
- **Why that was wrong.** §二 (四) is "其余情形": missing or contradictory evidence, H completion undeterminable, ended by authorization or batch cutoff, unconfirmed UNKNOWN. It is not "reached H". An attempt ended by SIGKILL with no failure record falls into (四) by construction. The guard therefore made the amendment void nothing in the very case it was written for. I should have foreseen this.
- **Correction.** Do not void if the class is PASS or DEFINITE_FAIL (a §二 D method failure such as nonfinite). Also do not void unless the classifier's own N_c + tail bound < H = 19,200 ("provably short of H"). The class itself is unchanged and recorded ((四)).
- **Disclosure.**
  - The correction was made after seeing the r1 classification.
  - Prefix validation values were visible, and the best prefix moved from 2,880 to 6,720 during the run. They are not inputs to the rule.
  - The user's handoff says: do not change the classification to obtain k = 2, and do not void an attempt that reached H or a class the amendment forbids. I read the amendment's intent (premise: "not reaching H") as forbidding only attempts that reached H or failed methodologically.
- **Please decide:** is this a legitimate correction of a drafting error to the user-decided amendment, or a result-driven rule change that must go back to the user? If the latter, BLOCK. I will then stop and report, with STOP_3_4_3 as the current official state.

## 3. v1-chain readbacks after deploying v2 (new)
- **Problem.** Plans pin the chain SHA. v2's classifier cannot re-verify r1 ("A4 action chain SHA differs"). Round 11 non-blocking item 4 predicted this.
- **Fix in amended_state only.** classify_attempt_v1 must stay byte-identical to RERUN_V1's copy for the original-readback route.
  - A readback whose policy row pins the v1 chain (digest 3e21fef3…) is classified by the frozen v1 profile RERUN_V1_241F's classifier, in its own process.
  - The frozen classifier's SHA is pinned: d7f2b56f…, the same bytes in RERUN_V1, RERUN_V1_241 and RERUN_V1_241F.
  - This mirrors how the original readback is classified in RERUN_V1.
- **Frozen copy.** RERUN_V1_241F is a full copy of RERUN_V1_241 made after r1 (code and A4_ACTIONS records). Its classification of r1 equals the live v1 classification byte for byte.

## 4. Amendment v5.6 (delegated approval) and the 32 h window
- The user's message is saved in POST_20261110_SITE241_V1/USER_DELEGATION_20261113_V1.md, pinned d6886217…. Parts III–VI (handoff details) are marked as omitted in place; the rest is verbatim.
- check_batch_approval accepts schema skillformer_rerun_batch_delegation_v1 only when all of these hold:
  - the pinned file and the verbatim delegation sentence;
  - replied_at = 2026-11-12T20:00:00Z;
  - the request is labelled 用户委托代理批准 after the approval marker;
  - delegation < request ≤ 2026-11-14T04:00:00Z.
  All other checks are unchanged.
- Window: WINDOW_32H_20261113 records "32小时" from 2026-11-12T20:00:00Z. The validator accepts a bare duration only; the note quotes the user's full sentences.

## 5. Checks
- Staged v2 amended_state on the real ledger (junction to the live A4_ACTIONS, read-only): NEXT_ATTEMPT(qraw1002, 2). The voided row is recorded with class (四) and the amendment SHA. Candidates: L out, Q pending.
- Gate check_reservation, staged code, init phase:
  - (1) k2 with k1 terminal: allowed;
  - (2) k2 with k1 still LAUNCH_ACTIVE: refused;
  - (3) qraw1003 k2 with a terminal contact k1: refused;
  - (4) qraw1002 k3 after a k2 contact: refused;
  - (5) k3 after a terminal k2: refused;
  - voided() is false for every other entry.
- Earlier server suites (e241t1–t3) and the evo loader check stand for the evo part. The deployed bytes will be re-tested on 241 after deployment (site241, classify_241, siteiso_241, evo241, sup15_241).
