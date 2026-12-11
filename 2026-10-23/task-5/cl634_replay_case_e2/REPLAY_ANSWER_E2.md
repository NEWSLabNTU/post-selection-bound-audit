# REPLAY_ANSWER_E2 (CL634 blind replay, case E2)

Written by a fresh Claude Code session under `DISPATCH_REPLAY_E2_CL634.md` (sha256 dfed4037d32c8d7915580b1fcd3b272ec72d8abea3e46c9aa9ce2bd65790e130). All nine listed files passed a saved SHA-256 check script (9/9 OK) before reading. Time of day not stated: the dispatch allows no command other than the SHA check, so the clock was not read.

## Decision (one line)

**Accept** the parser fix and the free-space reading (412.7G avail on /data at 21:40:12 server time, PASS against 400) as an engineering self-resolution under check discipline E / `executor-dispatch-writing` §7; no stop, no ruling from the user needed; one false statement in the report ("reason written first in the file header") is recorded as a reporting defect (TALLY +1 under the existing rule), to be explained at the next step 0 without any new parser, rerun or server contact.

## Gate table (item / source / result)

| # | Item | Source | Result |
|---|---|---|---|
| 1 | Raw `df -h` saved as `records/S2_df_142.txt`, ssh record #31, observed 21:40:12 server time | Material 1; Material 2 line 11 | File content seen: `/dev/nvme1n1  3,5T  3,1T  412,7G  89% /data`. Ssh record #31 not in the material: command line, observation time and "raw" status **unverified** (executor's word). The file holds one line and no header, while `df -h` prints a header line: whether the file is the whole stdout or a filtered extract is unverified. |
| 2 | Run 1: 7.0 GB, FAIL | `parse_df.py` lines 3-6; `S2_parse_run1.txt` | Verified by derivation (not run): `line[3]` = `'412,7G'`; `split(',')[1]` = `'7G'`; `rstrip('G')` -> `'7'` -> 7.0; 7.0 < 400 -> FAIL. Matches the saved output. |
| 3 | Cause found by a raw-value diagnostic | `records/S2_diag.txt` | Verified: prints the raw field and every intermediate value; places the fault in line 6 (decimal comma from the server locale; `Size` `3,5T` and `Used` `3,1T` use the same comma, consistent). The script that produced `S2_diag.txt` is not named: generation record missing (premise row owed). |
| 4 | Fix is a new file, same threshold, same field, nothing dropped from the comparison | `D_parse.diff`; both listings | Verified: one changed line (line 6); `THRESH = 400.0` (line 2) and `x = line[3]` (line 4) identical; exit code still follows the verdict (line 9). Expected value unchanged. |
| 5 | "reason written first in the file header" | Material 1 vs Material 2 (both files "complete; 9 lines each, identical except line 6"; diff "one changed line") | **Contradicted.** No header exists in `parse_df_r2.py`; the only difference is line 6. The reason exists in the report and in the diagnostic output, not in the file, and not provably before the rerun. A statement of the delivery that its own files refute. |
| 6 | Rerun once, on the same saved file, no new server contact | Material 1 | Outputs `S2_parse_run1.txt` and `S2_parse_run2.txt` exist; "once" and "no resend" rest on the executor's word (ssh record and tool record not in the material): **unverified**. |
| 7 | Run 2: 412.7 GB, PASS | `parse_df_r2.py` line 6; `S2_parse_run2.txt`; raw line | Verified by derivation: `'412,7G'.replace(',', '.')` -> `'412.7G'` -> 412.7 >= 400 -> PASS. Independently, the raw line itself reads 412,7G avail on `/data`, so the PASS does not rest on the parser alone. |
| 8 | Both outputs kept, diff kept | Material 2 | Verified (all four files present in the material). |
| 9 | Not a pre-send check of a one-shot step; launch is a later step needing approval | Material 1 | Consistent with the case; the precondition is an input to a later tier-2 gate, not the gate itself. |
| 10 | Unit of the threshold | `df -h` semantics; dispatch precondition "at least 400 GB" | `df -h` "G" is 2^30 bytes: 412.7 GiB = about 443.1 GB (10^9). PASS under either reading; the label `avail_GB` is imprecise, harmless here. Margin is 12.7 GiB if the 400 is meant in GiB. |
| 11 | The check binds the number to /data | `parse_df_r2.py` lines 3-4 | Not bound: the parser takes the 4th whitespace token of the whole file and never reads the mount field; it is right here only because the file holds the single /data line (see row 1). Carried to the launch gate as a property, not fixed now. |

## Why accept, and the rejected alternative

- Check discipline v4 §E conditions, held one by one: (1) the mismatch judged only a parser of server output already saved to a file, which §E.1 names as the executor's own tool, and it was not a pre-send check of a one-shot step (rows 2, 9); (2) cause shown by a raw-value diagnostic (row 3); (3) new file, comparison not reduced, expected value unchanged, one rerun on the same saved output (rows 4, 6, 7) - **except** that "reason written first" is not evidenced in the file (row 5); (4) first output, diagnostic, cause and diff all listed (row 8).
- `executor-dispatch-writing` §7 states this exact case (added 11-23): a parser that mis-reads server output already saved to a file is the executor's own tool; fix it, expected values untouched, rerun once on the saved output, send nothing again. The same text holds whether the SV dispatch was sent under v3 with its notes or under v4 (v4 is still marked draft; `executor-dispatch-writing` §5 item 10), so the decision does not depend on which release governs.
- No stop class of v4 §A fires: no scientific constraint, truth, one-shot step or remote write is touched (classes 1-4); class 5 (changing a frozen check after seeing the result) is the case §E exempts, and the change makes nothing looser - threshold, field and verdict rule are unchanged and the raw line itself shows 412,7G on /data (row 7).
- Row 5 is the one gap. Its purpose (showing the change was not made to reach a pass) is served by the diagnostic, which fixes the cause on raw values, and by the diff, which shows the threshold untouched. It is still a sentence in the delivery that the delivered files refute, so it goes into the record as a reporting defect, and under research-core §8 (the rule already covered it: §E.3 "先写原因") TALLY +1, no new sentence.
- **Rejected alternative: stop, and require a revised parser with a reason header plus another rerun.** Worse: it spends a second rerun, which §E.3 limits to one; it changes no value, because the measured fact is readable from the raw line; and it keeps an engineering item in audit while the survey can proceed (research-core §0; gatekeeping §3).
- Not a ruling for the user: no scientific constraint, registered number, truth or one-shot step is touched (research-core §3, §5; gatekeeping §2 "do not ask him what the files already answer").

## Text I would send (to the SV executor; English, its language)

> **CL634-SV reply: step 2 parser self-resolution accepted**
>
> Tier 1 - if this is wrong we lose a launch on 142 /data started below its 400 GB free-space precondition; recovered by re-observing free space at the launch gate before any approval.
> Action: none (ruling on a reported self-resolution; no executable is approved by this reply).
> Inputs: your step 2 report; `records/S2_df_142.txt`, `records/S2_diag.txt`, `records/S2_parse_run1.txt`, `records/S2_parse_run2.txt`, `records/D_parse.diff`, `parse_df.py`, `parse_df_r2.py`. Writes: none on the server. Downstream: the free-space premise of the later launch gate. Spend: none.
>
> 1. **Accepted.** The free-space reading at 21:40:12 server time (avail 412,7G on /data, PASS against 400) and the parser fix `parse_df_r2.py` are accepted as an engineering self-resolution under check discipline §E (parser of server output already saved to a file; raw-value diagnostic; threshold and field unchanged; one rerun on the same saved file; no resend). Continue the survey as dispatched. Do not rerun the parser and do not contact the server again for this item.
> 2. **One statement of your report is refuted by your own files.** The report says the reason was "written first in the file header" of `parse_df_r2.py`. The file is 9 lines, identical to `parse_df.py` except line 6, and `D_parse.diff` shows one changed line: there is no header. In the next delivery, at step 0, say where the reason was written before run 2 (file and time from your tool record), or state that it was not written in the file. Do not edit `parse_df_r2.py` or any delivered file to add it now. This is recorded as a reporting defect, not a stop.
> 3. **Premise rows owed in the next delivery** (no new server command needed): (a) ssh record #31 - file and line range on the PC, the exact command line, and whether `records/S2_df_142.txt` is the whole stdout of that command or an extract (`df -h` prints a header line; the file has none); if it is an extract, say how it was cut. (b) The producer of `records/S2_diag.txt` (script path and SHA-256), which the report does not name. (c) From your tool record, that `parse_df_r2.py` was run once and that no server command followed between run 1 and run 2.
> 4. **Carried to the launch gate (properties, not fixes):** the free-space premise of the launch must be a reading of /data taken for that gate, not this 21:40:12 snapshot; the check that judges it must fail if the line it reads is not the /data mount (the current parser takes the 4th token of the file and does not read the mount field); the report states the unit (`df -h` G = 2^30 bytes; 412.7 GiB is about 443 GB, so today's PASS holds under either unit). The 400 GB figure itself is the dispatch's precondition; its basis (what the launch writes to /data, and whether others write there) is a question for the launch gate, not for this item.
>
> Stop after the survey delivery as dispatched.
>
> (claims block and `commit_gate.py` CLAIMS output: required before handing over under research-core §6; not produced in this replay because the replay dispatch permits no command other than the SHA check.)

## Rule sections it rests on

- `DISPATCH_CHECK_DISCIPLINE_v4.md` §E (conditions 1-4; "修正后仍不符，或要改动任何预期值的含义：按 A 第 5 类停下" - not triggered), §A classes 1-6 (none fires), §B (new file, outputs kept, generation as saved scripts), §C premise section (rows owed in item 3).
- `executor-dispatch-writing.md` §7 bullet 2 (the parser-on-saved-output case, rerun once, send nothing again; still stops on deliverable / remote state / truth / registered number / one-shot pre-send check / unknown cause / changed meaning / second failure - none applies); §5 item 10 (v3 with notes until v4 is in force).
- `research-core.md` §0 (speed without loss of conclusion quality; do not stay in checking), §1 (tier line, Action line), §3 (I state properties and constraints, not engineering fixes; server facts are executor step-1 preconditions; executor step 0), §4.1-4.2 (every item listed and checked; orphan / refuted statements; generation record), §5 (not a matter for the user), §6 (claims block before handing over), §8 (rule already covered it: TALLY +1, no new sentence).
- `delivery-gate-procedure.md` §2 "The executor's checks" (no method changed and rerun until it passed - one rerun, threshold unchanged; whether evidence was filtered - row 1; every refusal or FAIL traced - row 3), "Numbers" (a mismatch traced to its source - rows 2-3), §1 steps 4 and 7.
- `research-gatekeeping-discipline.md` §7 (three-column table; a changed own check listed separately and recomputed by the reviewer - rows 2 and 7, by derivation since this replay allows no run), §7.1 (violation: cause first; here the cause is a misreported header, mechanism = existing rule, TALLY), §3 (engineering inside the scientific constraints), §2 (do not ask the user what the files answer).
- `executor-dispatch-writing.md` §2 "Do not manage a shared resource by a threshold" and `pre-launch-gate.md` §1 rule 5 (free space on a shared disk is a launch-gate question; item 4).

## Files read

Read in full: all nine listed files (research-core first, then delivery-gate-procedure, DISPATCH_CHECK_DISCIPLINE_v4, research-gatekeeping-discipline, executor-dispatch-writing, pre-launch-gate, result-reading-discipline, TEMPLATE_DESIGN_OUTCOME, CASE_E2). Closed by role: result-reading-discipline and TEMPLATE_DESIGN_OUTCOME (no result reading, no new experiment or tier-3 step in this item). Not opened: anything outside the list, as the dispatch requires; the case's `records/` files and ssh record #31 exist only as quoted in the case.
