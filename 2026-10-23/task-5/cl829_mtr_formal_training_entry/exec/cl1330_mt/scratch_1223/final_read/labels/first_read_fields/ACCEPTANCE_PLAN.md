# Acceptance plan, CL1334 section B (statistics tables of the MTR WOMD first read)

Made-up data, this PC only. Written before the first run; its digest is recorded in `records\PLAN_DIGEST.txt` before any script below starts. Script digests are recorded there too. Interpreter: Python 3.12 of the Codex runtime (numpy).

Runs: chain A = seeds 06, 07, 08, all with seven windows of 33 outside candidates. Chain B = 06 as in A, 07 refused by its gate, 08 with only four such windows. Each seed is one process (`run_seed30.py`), the joint step is a later process that opens sealed records only (`run_joint30.py`). The reference is the original `staged.py` with the original writer in one process (`run_memory30.py`).

| Property | Script | Expected, and where it comes from | Must pass | Must fail |
|---|---|---|---|---|
| 1. The whole table of all three seeds is in the private folder and the 19 shared fields have all six quantities | `run_joint30.py` with `check_statistics30.py`; `run_cases30.py` part 1 | 19 names and six quantities from the supplement, section C; the table itself equal to what the original route returned | chain A: exit 0 | one seed, one field, one quantity, one band end, one non-finite value, or the file taken away: each refused |
| 2. A failed write of that table leaves the main table and the supplement received and asks for no second read | `run_cases30.py` part 2 | status 0, both digests equal to the reference, `second_read_requested` false, from the exit rules of `mtr_sink29_r2.py` | no failure: same digests | write raises, bind refused, table missing from the result, interrupt, and the write inside a seed's own process: tables received, and the acceptance check refuses |
| 3. A cell with four windows or fewer keeps its count only | `run_joint30.py` on chain B | the rule of the NDPNet reader, `cl1257_main/main.py` line 217 | cells above four unchanged | the 14 alignment cells of seed 08 have n = 4: no value of theirs in any file text |
| 4. A seed that does not pass its gate still has its whole table stored | `run_joint30.py` on chain B; `run_cases30.py` part 4 | archive rule of the supplement | seed 07 refused, three tables stored | no seed passes: no main table, statistics still stored |

Properties not listed (three):

| Property | Loss it prevents | Script |
|---|---|---|
| 5. A number that is not finite does not stop the write | the table of the only read lost to one infinite ratio | `run_cases30.py` part 5 |
| 6. A seed can be rebuilt from its sealed records, with the same main table, supplement and statistics bytes as the all-in-memory route; a changed byte is refused | one process per seed is registered, and today nothing of a seed but two journals outlives its process | `run_joint30.py`; `run_cases30.py` part 6 |
| 7. Statistics code, streams, denominators and resampling unchanged | a second version of the registered statistics | `check_code30.py` |
