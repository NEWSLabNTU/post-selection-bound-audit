# CL1008 side B (Wayformer WOMD 08): acceptance plan r2 for the 142 waiter

Supersedes, for row W1b and the W5 call count, `ACCEPTANCE_PLAN_CL1008_S08_WAITER.md` (2652d9cb...); every other row stands as written there, now checked against `s08_waiter_r2.py` with `rehearse_s08_waiter_r2.py` and `mutants_s08_waiter_r2.py`.
Governing text: the coordinator's message of 12-11 (saved as `records\MESSAGE_2026-12-11_SCIENCE6_CL1008_R2_RELEASE.txt`): "06 核对脚本非零退出时不立刻停链,隔 30 秒重跑;连续三次非零才停链并记三次的退出码。输出里两个标记都没有的情形照旧立刻停。别的都不动。" plus one requested case and one requested violation. Digests of the r2 waiter, driver, mutants and this plan are recorded in `records\PRE_RUN_SHA_cl1008.txt` before their first run.

| row | property | check (case) | conforming case | single-point violation (mutant -> case must FAIL) |
|---|---|---|---|---|
| W1b' | three nonzero P1 exits in a row stop W1; the stop record holds the three exit codes; reruns are p1-poll (30 s real, 0.5 s here) apart | A02 | P1 always exits 1 -> 3 calls, gaps >= 0.5 s, STOP W1 rc [1,1,1], no read check | M_W1_rc3 (requested: continues after three) -> read check called; M_W1_gap (no gap) -> gaps < 0.5 s |
| W1d | fewer than three nonzero exits in a row do not stop; WAIT then VERIFIED goes on (requested case) | A16 | exit 1, exit 1, WAIT, VERIFIED -> read check, launch, status, done | M_W1_first (stop at the first nonzero, the r1 rule) -> STOP W1 |
| W1e | "in a row": an exit 0 resets the count (executor's addition; prevents a stop on scattered torn reads over a night) | A17 | exit 1, WAIT, exit 1, WAIT, exit 1, VERIFIED -> done | M_W1_reset (count never reset) -> STOP W1 at the fifth call |
| W1c | exit 0 without either marker still stops at once (unchanged) | A03 | as r1 | M_W1_mark as r1 |
| W5' | a stopped step is not called again; for W1 the number of calls equals the exit codes in its stop record | A15 | all stopped cases | (A15 fails on an extra call) |

Arm: `arm_s08_waiter_142_r2.sh` checks `ARMED_FILES_r2.sha256` (s08_waiter_r2.py, manifest_real.json, the four bound scripts) and starts `s08_waiter_r2.py` into `run_r1`; the read-back script `read_s08_waiter_142.sh` is unchanged. Arm only if REHEARSAL PASS 17/17 and MUTANTS PASS 17/17 on 142.
