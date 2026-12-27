# C breaks off -> stop and wait with `stage` / `accept`: map, change, tests

**Read this first**
- `first_read_final/code/seed41.py` (a290d51d) already holds an earlier draft of my change; `records/edits/e03_edit_c.py` and `e16_state25.py` there carry it.
- That draft has one defect, which I found afterwards. The process dies while it waits, after a second stage that has C but lacks a record of F. `close` then takes the second stage: F_profile is missing and the acceptance gives 1, although the first stage holds F complete.
- The fix is `delta.diff` (65 lines, in `proposed_code`). What is left to do there: the delta, plus the new case `not_whole`.

Paths:
- Q = `D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/code` (delivered: seed41 9649eb5c, staged_r10 3df69cc5)
- N = `.../cl1330_mt/first_read_final/code`
- M = `C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/final_read/cstop`

## 1. Where C fails today, and what the live process does
- `Q/staged_r10.py:438-470`: one `try` around the C stream, the order stream and `jc.close`. Line 465 `except Exception as e:`, line 466 `out.failure=type(e).__name__`, line 468 `private.failed(seed,'C',out.failure)`. Line 471 `if out.C is not None:` is skipped and the function returns normally.
- Only the class name survives; the category of a `Refused` is lost.
- In a live stage `out.failure` is set nowhere else. Lines 368 and 371 are in `restore()`, the joint step.
- If the gate did not pass, or there is no certificate, line 435 returns earlier with `failure` None. C is then not due and nobody may be asked.
- `Q/staged_r10.py:228`: `unfinished()` names C_product and C_profile only `if 'C' in out.receipts`. A C that broke off therefore leaves nothing open.
- `Q/seed41.py:194` prints `C='absent'`. Lines 197-211 finish F only. The acceptance returns 3 (`check_records40.py:634-635`, `643-644`, `687`). Line 218 `if rc in (0, 3): break` hands the seed over: acceptance 3, `open` [], `judged` 'none', no HOLD.
- `close` does the same after a death. Line 354 leaves C out of `open` when the log says C failed by itself (`'C' not in failed`), so line 380 asks nobody.
- A BaseException that is not an Exception is not caught at 465. It goes to `stage_failed` (`Q/seed41.py:185-193`), as before.
- C_product or C_profile that cannot be written, with C sealed, is a different place: `records_open`, unchanged.

## 2. The change (seed41.py only; staged and parent41 untouched)
Line numbers are those of the proposed file `M/seed41_proposed_final.py`.

| What | Where |
|---|---|
| New method `no_C()`: HOLD state `C_failed`, words `stage`, `accept` | 193 |
| Called after F is completed and named in a STATE, before the acceptance | 245 |
| `state()`: C is named in `open` while `out.failure`; new key `differs` | 156 |
| Finish folders of a later stage are named `finish_NN_of_MM`; those of stage_01 keep their name | 134 `folder()` |
| Compare functions `sealed`, `said`, `unlike`, `gives_back`; `first_line` also returns the digest without the arm name | 306-350 |
| `last_state()`: finish folders go to their own stage; which stage counts; `differs`; C in `open` | 377, 408, 411, 444 |
| `close()`: also asks a person for `differs` | 470 |

**`stage`**
- Calls `self.stage()` again: a new folder stage_02 and new records. stage_01 is never written again.
- The truth comes from `Truth.take()`, where `if self.y is None:` (`Q/seed41.py:76`) is false. Asking the source again would meet three barriers: `label_source_consumed` (`Q/seed41.py:51`), the exclusively created ACCESS file (`attempt_consumed`), and the source's own `once()` (`labels41`).

**Comparison**, before the new stage is adopted and before any STATE names it:
- Every F record that both stages sealed is compared byte for byte: header line plus all bytes, with only the `arm` text in the header set aside.
- That text is needed. The header holds the name it was written under, so a record written as `F_product_2` the first time and `F_product` the second would differ by its name alone. The headers hold no time, folder or process number (`Q/staged_r10.py:100-105, 140, 173-214`).
- The random generators in the fit are created locally from fixed seeds.
- An analysis stored as failed is not compared.

**Outcomes of `stage`**

| Second stage | Result |
|---|---|
| C there, all F of the first there and the same | stage_02 (plus its own finish folders) is handed over. If C_product or C_profile is still open there, the normal finish loop runs, tries from 0 |
| C breaks off again, or the stage raises | first stage counts, `C_failed` again with the new fault |
| C there, a needed F record missing | first stage counts, `C_failed`, category `F_not_whole` |
| Any F record differs | first stage counts, new hold `F_differs`, words `accept` (first F, without C) and `end`; no more `stage` |

- stage_01 and stage_02 can never both be handed over: `check_records40.py:110-121` refuses two files of one name.
- F_decision (staged_r11) is compared where both have it. If only the first has it, that does not block, because nothing waits for it. The hand-over then lacks it, and it stays in stage_01.

**`accept`**: today's result: stage_01, acceptance 3, `failure` = class name. New: `open` ['C'] and `judged` = digest of the order.

**Once per place** is the watcher's rule. The program allows repeats, but every failed repeat returns to the same name `C_failed`, so the watcher sees "second stop at the same place".

## 3. If the process dies while it waits there
- `open` in STATE names C, so `close` refuses (exit 10, `acceptance_refused`) until `ORDER_<seed>_close.json` with `accept` is there. It then hands over the first F without C.
- The same holds if it died before the first STATE. Before, C that had failed by itself was closed without a person.
- Second stage died inside C: the first stage counts, with its own finish folder.
- Second stage whole, died before its STATE: stage_02 is taken if `gives_back()` holds, closed without an order.
- Died at `F_differs`: worked out again from the files. The first stage counts; `differs` and C are named; an order is needed. Also right with every STATE gone.

## 4. Properties and how the test must fail
| Property | Test | Must refuse |
|---|---|---|
| Sealed F stays as it is | digests of the whole records folder at each `C_failed`, compared at the end (`no_C`, `C_again`, `C_moved`) | any changed file |
| Recomputed F is byte for byte the same, else stop | `C_again` | `C_moved` 06: one truth coordinate in memory moved by 1e-9 m -> all F records named. 07: one value of F_statistics moved by 1e-9 -> only that one named |
| Only labels from memory | label files opened once each | `C_moved` 08: truth in memory gone -> `label_source_consumed`, first stage counts |
| C failure waits for a person | `no_C`, `C_again` | the delivered program: 3 checks fail |
| Death while waiting | `state26.py`, 8 cases | no order -> no hand-over |

## 5. What was run
Made-up 25-window sets, this PC (Windows), one process at a time.

**Copy of `first_read_final` with the delta (seed41 d3b638d1), all passed:**
- `run41`: C_again (22 checks), C_moved (20), no_C (21)
- `state26`: waits, first, in_again, whole, completed, differs, no_state, not_whole
- `state25`: all_there (with the changed expectation), c_pass, stages, noC, noF, journal, sealed, gone
- `unit25`

**`not_whole` on a290d51d as it stands:** 3 checks fail, plus the joint step: folders stage_02, `open` ['F_profile'], acceptance 1, joint 1.

**Copy of the delivered r10 program with the draft before the delta:** the three scenarios, `unit25`, 7 `state26` cases and 8 `state25` cases passed. The r10 file with the delta (403d9125) was not run itself; it has the same replaced lines.

**Wrong versions:**

| Wrong version | Refused by |
|---|---|
| delivered program | no_C, waits |
| no comparison | C_moved, differs |
| finish folder without its stage | completed (no hand-over; the test ends with an exception) |
| C not named in `open` | waits |
| comparison including the arm name | C_again (stops at a false `F_differs`; the run hit my time limit) |
| first folders not set back | C_moved |
| guard in `Truth.open` removed | C_moved. The ACCESS file still stopped it; no label file was opened twice |
| second stage adopted without C | **not** by C_again (22 of 22 passed); by no_C, which sends `stage` then `accept`. Keep both orders in no_C |

**Memory:** what the first stage keeps while the second runs is 336 KB for 25 windows. Even if all of it grew with the windows, that is about 80 MB at 5,858. If a person had accepted an open F record before, the whole fit is kept as well; not measured.

**Not run:**
- the other `run41` scenarios with the delta (plain, person, by_itself, spent, archive, review, refuse)
- the other `state25` cases and `state25_lost`
- anything on Linux or at full scale
- a case where only `differs`, without C open, makes `close` ask

## 6. Texts to change
- `INTERFACE.md:139-155`: add the holds `C_failed` and `F_differs`, `differs`, and `finish_NN_of_MM`. Line 155 ("Not run: a second stage that holds fewer records than the first but C already") can now be reached and is decided by `gives_back`.
- `DELIVERY` line 61 and section 6 item 5 (line 139) describe the old behaviour.
- `ACCEPTANCE_PLAN_r2.md:10`: see contradictions.
- The code digests in the release draft.

## 7. Scope note
I listed the names in `cl1330_mt` (not recursively) and read files in `first_read_final`; neither was named in my step, both belong to this task on this PC. I changed nothing outside M and deleted nothing. No real label, truth value or reading was opened.