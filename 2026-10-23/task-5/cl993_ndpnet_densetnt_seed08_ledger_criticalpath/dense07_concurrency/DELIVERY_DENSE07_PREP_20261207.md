# Delivery: DenseTNT 20261007 same-card trial on 133, preparation (nothing launched)

Executor: Claude Code, taking over from the Codex session at the owner's request. Written 2026-12-07 01:18 (PC clock). Dispatch `DISPATCH_133_DENSE07_CONCURRENCY_TRIAL.md` 9ca7af84…; acceptance plan `ACCEPTANCE_PLAN_DENSE07.md` (digest recorded 01:07:18 in `records/ACCEPTANCE_PLAN_DIGEST.txt`). Every file and record is listed with its SHA-256 in `records/DIGESTS_PREP_20261207.txt`.

## State

- Ready: launcher, reader, preflight, first-window readback, transfer, precondition gate, decision script, serial stop, waiter deploy. The run order is in the plan.
- Not run: no 07 transfer, launch, signal or write on 133 or 118. On 118 the 07 receipt does not exist yet (01:17:45, `records/server118_01_check.txt`); `formal_20261007/last.pt` exists and is still being rewritten by training.

## Tests

- Local rehearsal in WSL, on a stand-in tree at the real path:
  - main round: 24 of 24 checks as expected (`records/check_rehearsal_r1_main_01.txt`);
  - waiter must-fail round: 3 of 3 (`records/check_rehearsal_r2_waiterfail_01.txt`).
- Receipt check: 5 of 5 cases as expected (`records/test_receipt_check_01.txt`).
- Decision script: 5 of 5 cases as expected (`records/test_decide_01.txt`).
- Read-only on 133, against the live 06 ledger:
  - Preflight (`records/server_01_preflight.txt`): all eight entry digests equal the manifest; 07 paths absent.
  - Readings (`server_02_solo.txt`, `server_05_solo_after_readback.txt`): 06 writer found (pid 631116, same command line); 1.00 core.
  - Window 1 readback: 962 of 962 actions, every check PASS, numpy 1.26.4 (`records/check_readback06_01.txt`).
  - 06 was still live afterwards: 739,012 rows at 01:16:09.
- Precondition gate on the real 133 records (`records/test_gate_pre_01.txt`): 25 of 26 checks pass. The disk check fails on the real disk (next section). The must-fail case behaves as planned.

## Findings that need the owner

1. **Disk on 133.** Available bytes on the project volume (`records/status_estimate_01.txt`, `records/server_03_disk_rate.txt`):

   | Time | Available |
   |---|---|
   | 00:17 | 169.82 GB |
   | 01:10:52 | 87.34 GB |
   | 01:13:59 | 85.41 GB |

   That is 84.4 GB in 0.94 h, our own 06 growth included. Over the two minutes measured, others took about 0.8 GB.
   - The 06 ledger still needs about 22.5 GB and cannot resume (estimate: 8,802.8 bytes per row × 2,560,242 rows).
   - Under the frozen rule (available ≥ remaining growth of both + M, with M = 84.4 GB, the largest swing on file) the 07 launch needs about 136 GB now. The trial does not launch unless space comes back.
   - I did not change the rule after seeing this reading (discipline A.5).
2. **Reading method (Step 0 of the plan).** The 00:17 full-table count held the 06 database 5.726 s, and the 06 writer commits with a 5 s busy timeout. A longer read during a commit ends 06. Readings in this trial use indexed point queries instead. They reproduce the three on-file counts exactly, and the writer's long exclusive holds only make them wait (lock waits of 21 s and 122 s were seen, harmlessly). Property 4 names the old query, so the owner's ruling is asked. Do not run `progress_20261207.sh` again while a ledger is live.
3. **Readback timing (open, minor).** On 06 the readback's 8.56 s includes lock waiting and reading, which it does not separate. On the live 07 ledger a long hold could make a 07 commit fail. A revision that times the wait and the read separately would be a new file (`readback133_r2.sh`).

## My errors

- Three files edited through Python `write_text` on Windows got CRLF line ends (`records/diag_cr_bytes_01.txt`). The rehearsal driver failed twice before it ran:
  - first because Git Bash converted the WSL path;
  - then because of the CR bytes.
  The fix is a new file, `run_rehearsal_r2.sh` (CR removed only; `records/run_rehearsal_r2_reason.txt`). `readings.py` and the stand-in entry still carry CRLF, which Python accepts; their digests are the ones in the plan.
- Two derivation checks (`check_prefix_counts.py`, `syntax_and_timing.py`) ran before the plan was recorded. Their outputs are inputs of the plan.
- Twice I used inline `python -c` (a syntax check and printing two timestamps) before replacing them with the saved `syntax_and_timing.py`.
