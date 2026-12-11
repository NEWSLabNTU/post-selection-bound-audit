# Acceptance plan addendum: DenseTNT 20261007 ledger launched alone on 133 (serial branch)

Adds to `ACCEPTANCE_PLAN_DENSE07.md` (5a8dc4b7cce61c9ca16ffb74ca20043cdab8701d5aaa730e3f2834a95c2733e4), which is unchanged. Written 2026-12-07 19:2x (PC clock). Digests below are filled by `tools/fill_plan.py`. Fixed before the first run of any check named here; a later change is a new file.

## Why

- The 133 reading of 19:04 (`records/server_06_solo.txt`) shows the 06 ledger ended at 11:24:17 with exit code 0, all 5,858 windows committed. No 06 writer runs, so the one-hour comparison cannot be made.
- The coordinator「科研（6）」wrote on 12-07 (pasted by the owner): solo launch once the receipt passes; 06 exit 0 is the serial branch the owner released at 00:28; no new ruling is needed; a new check file, the old ones unchanged.

## Run order

1. `tools/watch118_receipt.py` (background) runs `transfer07.py check` every 600 s until the 118 receipt is listed. Cap 23:30, with its basis in the file.
2. `transfer07.py run` (property 1 of the plan, unchanged).
3. `preflight133.sh`; `read133.sh solo 1200`; `gate_solo07.py` with `--ref-solo records/server_05_solo_after_readback.txt`. Launch only if every check passes.
4. `launch07.sh` (unchanged, 2b5232f5…), then at once `read133.sh both 1200` (catches the 07 first commit).
5. `readback133.sh 20261007` and `check_readback.py` (property 5, unchanged). On FAIL: `stop07.sh`, report.
6. Readings after about one hour and later for the rate and the end estimate (read-only, point queries).

Steps 1, 6 and 7 of the original order (S, R06, R07, decision, waiter) are not run: there is no live 06.

## Property

| # | Property | Check (path, sha256) | Expected and its source | Must pass | Must fail (one field changed) |
|---|---|---|---|---|---|
| 3s | Preconditions, solo | `tools/gate_solo07.py` 0edc44dccc92517faf04ae3989a224779aaafbfdfba44551a846443fa03437f2, cases in `tools/test_gate_solo07.py` b2152d8fc122f2ee2ddf89d6e6a387294dc0cc94219827777891367c55336491 | entry and windows digests = `prep133/manifest.txt`; 07 weight and receipt on 133 = transfer record; 07 paths absent; 06 launch identity = `full_launch.txt`, exit code "0", finished, supervisor not live, no writer, rows = 3,299,254; solo reading ≤ 1,800 s old; card free MiB ≥ 2 × the 06 writer's MiB in the reference reading; available bytes ≥ full 07 ledger (3,299,254 × largest bytes/row of 06) + M | real preflight `server_01_preflight.txt` with synthetic 07 fields, real `server_06_solo.txt`, reference `server_05_solo_after_readback.txt` | A: available bytes one byte below → only the disk check fails; B: 06 exit code "1" → only the exit check fails |

Receipt watch: `tools/watch118_receipt.py` fb311bca0bc329fa1381a84890ef31a10d8684fc978e32f8cc955dc14a597838. Record summary: `tools/show_reading.py` ac633d7953bd463309af25e18ceb1418893e25c2b7bb494633d71f9b5cb52959.
