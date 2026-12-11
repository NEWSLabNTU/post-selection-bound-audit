# Edits to the five current skills (release r3, CL632)

Same as r2 except executor-dispatch-writing item 1 now names the Action line. Each old string occurs exactly once (checked by script); applied to copies and read back.

## research-gatekeeping-discipline

### 1

Old:

````
**Check discipline** (now v2. After the seven rules of v1 it adds: 8 a tool refusal means stop, with no working round it; 9 delete or overwrite only the paths the dispatch names and authorises; 10 a check must be saved as a file, not run as inline code; 11 a one-shot step runs only a script whose SHA has been audited; 12 every delivery includes a destructive-command scan. Full text: `cl494_executor_violations\DISPATCH_CHECK_DISCIPLINE_v2.md`. The seven rules of v1 follow.)
1. Stop on a reported mismatch: save the raw output of the first run, list the mismatched items, stop and report. Do not change the check script, thresholds, tolerances or inputs to fit the result, and do not rerun with another method until it passes.
2. Fix the check script before running it: give its SHA before the run, and the SHA is unchanged after the run. If a change is really needed, save it under a new file name, first state the reason and the comparison scope, and keep the outputs of both the old and the new run.
3. State the scope of the check: how many items were actually compared, which ones, which were not, and the path of the raw output.
4. Report only what was verified: "started" and "passed" must rest on a process state, an exit code or an output file that was checked.
5. When unsure, stop and ask; do not guess.
6. Delivered files are not edited in place: save under a new file name and state what it supersedes.
7. A truth read passes in one go: before the read, all comparison code is first run through on stored results; a failure during the read means stop, with no repair and no rerun, and the reviewer rules.
````

New:

````
**Check discipline:** attach the current one named in ENVIRONMENT (`DISCIPLINE_CURRENT`), by path and SHA-256 (research-core; release CL631). The earlier v1/v2 paraphrase is retired.
````

### 2

Old:

````
(now v2, `cl494_executor_violations\DISPATCH_CHECK_DISCIPLINE_v2.md`)
````

New:

````
(the current one named in ENVIRONMENT)
````

### 3

Old:

````
whether to re-read is ruled by the reviewer according to
````

New:

````
whether to re-read is recommended by the reviewer and ruled by the user according to
````

### 4

Old:

````
For any launch that cannot be redone as it was (a truth read, a multi-day training), I walk the parent and child processes
````

New:

````
For any launch that cannot be redone as it was (a truth read, a multi-day training), I (reading the code) and the executor (supplying the run trace) walk the parent and child processes
````

## executor-dispatch-writing

### 1

Old:

````
| "The data is on machine X at path P" | One read-only query now | 11-18: the spec said the training H5 was on 241, from an 11-10 payload; the directory had been emptied on 11-15. Checkpoints "on /mnt/evo" from memory; they were on /home |
````

New:

````
| "The data is on machine X at path P" | Executor step-1 precondition, verified read-only and reported together (research-core §3) | 11-18: the spec said the training H5 was on 241, from an 11-10 payload; the directory had been emptied on 11-15. Checkpoints "on /mnt/evo" from memory; they were on /home |
````

### 2

Old:

````
| Environment or dependency statements | Check on the target host | A protobuf / TF conflict written wrong in a dispatch |
````

New:

````
| Environment or dependency statements | Executor step-1 precondition, verified read-only and reported together (research-core §3) | A protobuf / TF conflict written wrong in a dispatch |
````

### 3

Old:

````
| "Do it on machine X" / "put the data on disk Y" | Disk space, measured read speed, GPU memory, data rules | 11-22: proposed a third seed on 241 with about 1 TB of data and 240 GB free. 11-20: put 8 data roots on /home without measuring its read speed; training ran at 9.6 s a step against 0.70 s |
````

New:

````
| "Do it on machine X" / "put the data on disk Y" | Executor step-1 precondition, verified read-only and reported together (research-core §3) | 11-22: proposed a third seed on 241 with about 1 TB of data and 240 GB free. 11-20: put 8 data roots on /home without measuring its read speed; training ran at 9.6 s a step against 0.70 s |
````

### 4

Old:

````
| A fix for a script of the executor's that failed | Read the whole failing script and every script that consumes what it produces, then prescribe. The failing line shows where it stopped, not what is wrong | 2026-11-23 (CL286 P14 packaging): I read lines 18-19 of a 65-line packaging script, saw `assert len(...)==18` fail on a directory of 16 files, and ordered the candidate root moved up one level. Lines 20-21 and the remote preparation script use that directory as the code package; the root was right and the count was wrong (18 was the whole candidate, 16 the package). Following my ruling would have broken everything downstream. The user refused to send it |
````

New:

````
| A fix for a script of the executor's that failed | Superseded by research-core §3: I state the property and the constraint; the executor derives the check, test or fix and its plan | 2026-11-23 (CL286 P14 packaging): I read lines 18-19 of a 65-line packaging script, saw `assert len(...)==18` fail on a directory of 16 files, and ordered the candidate root moved up one level. Lines 20-21 and the remote preparation script use that directory as the code package; the root was right and the count was wrong (18 was the whole candidate, 16 the package). Following my ruling would have broken everything downstream. The user refused to send it |
````

### 5

Old:

````
| "Add a test / a sequence that shows X" | Read the drafts and drivers already delivered and list what each one asserts. Ask only for what none of them covers | Same ruling: I demanded an extra normal small-fixture sequence. The delivered driver and compare script already asserted 15 roles, 6 transactions, log entries 47-61 and publication for every fault sequence, and one fault sequence wrote two files through the normal branch |
````

New:

````
| "Add a test / a sequence that shows X" | Superseded by research-core §3: I state the property and the constraint; the executor derives the check, test or fix and its plan | Same ruling: I demanded an extra normal small-fixture sequence. The delivered driver and compare script already asserted 15 roles, 6 transactions, log entries 47-61 and publication for every fault sequence, and one fault sequence wrote two files through the normal branch |
````

### 6

Old:

````
| A ruling that changes a name, file format, numbering, count or location that delivered code or tests already rely on | Before sending: (1) search the delivered package, tests and fixtures included, for every place that writes, reads or asserts the old form, and list them; (2) for each one, say in the ruling whether it changes and how; (3) apply the new rule to a copy of the delivered tests and code in the container and run them, to confirm that the rule and the unchanged expectations do not contradict each other. A rule that cannot pass this simulation is not sent | 2026-11-23 (CL286 N, CL579): I required stage files to be named with a new sequence number and left unchanged the r2 test's expectation of `0001.json` (`test_resume.py:114`). I had read that line and did not hold the new rule against it. The executor implemented both, the test failed, and r2b stopped; one round was lost |
````

New:

````
| A ruling that changes a name, file format, numbering, count or location that delivered code or tests already rely on | Superseded by research-core §3: I state the property and the constraint; the executor derives the check, test or fix and its plan | 2026-11-23 (CL286 N, CL579): I required stage files to be named with a new sequence number and left unchanged the r2 test's expectation of `0001.json` (`test_resume.py:114`). I had read that line and did not hold the new rule against it. The executor implemented both, the test failed, and r2b stopped; one round was lost |
````

### 7

Old:

````
| "You must see X in the output" (an acceptance condition for a send, a deploy, a launch) | Write the condition as a regex or a few lines of script and run it on a stored output of that exact script (its rehearsal record) before the file is committed. If no stored output exists, print the lines of the script that produce the output and derive the condition from them, line by line | 2026-11-23 (CL436, CL620): I wrote "three OK lines" for a deploy whose digest table lists two files; the rehearsal record with the real output (two OK lines and one digest line) was in the delivery I had just read. The executor built its gate script on my sentence; the gate would have refused a correct deploy at 6 a.m. Found only because the gate's self-test crashed for another reason |
````

New:

````
| "You must see X in the output" (an acceptance condition for a send, a deploy, a launch) | Superseded by research-core §3: I state the property and the constraint; the executor derives the check, test or fix and its plan | 2026-11-23 (CL436, CL620): I wrote "three OK lines" for a deploy whose digest table lists two files; the rehearsal record with the real output (two OK lines and one digest line) was in the delivery I had just read. The executor built its gate script on my sentence; the gate would have refused a correct deploy at 6 a.m. Found only because the gate's self-test crashed for another reason |
````

### 8

Old:

````
- A new rule is applied to what is already running, not only written into new dispatches. A ban on the idle I/O class went into new dispatches while a process I had put in that class kept starving.
````

New:

````
- A new safety or resource rule reaches work already running only through an explicit dispatch to that session; the check discipline itself applies from receipt and is not retroactive. A ban on the idle I/O class went into new dispatches while a process I had put in that class kept starving.
````

### 9

Old:

````
- **Every file a dispatch, note or ruling refers to is given by full path and SHA, including my own earlier dispatches.**
````

New:

````
- **Every file a dispatch, note or ruling refers to is given by full path and SHA, including my own earlier dispatches; the one exception is a sealed judgement, cited by digest only.**
````

### 10

Old:

````
1. Title; written at (check the clock first); recipient named as "the session that delivered `<its latest file>`".
````

New:

````
1. Title; then the tier line and the Action line (research-core §1); written at (check the clock first); recipient named as "the session that delivered `<its latest file>`".
````

### 11

Old:

````
7. Tests or acceptance, with expected results fixed before the run. Name the failure modes to guard against.
````

New:

````
7. Acceptance: the properties, the protected constraint and the must-fail case for each; the executor's acceptance plan (research-core §3). Name the failure modes to guard against.
````

### 12

Old:

````
no sudo; stop and ask when unsure.
````

New:

````
no sudo; stop per the discipline's stop classes, and stop and ask when unsure whether a stop class is touched.
````

### 13

Old:

````
10. Check discipline v3, thirteen rules: `T5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`, SHA `e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`. Append its rules (line 12 to the end), then the three application texts, each by path and SHA: `T5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md` (`7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`; rule 13 applies from receipt, not retroactively); `T5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md` (`60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185`; self-resolved tool failures, and where diagnostics run); `T5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md` (`d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1`). The first version of note 02 (`cl532`) was never sent and is not used.
````

New:

````
10. Check discipline: attach `DISCIPLINE_CURRENT` as named in ENVIRONMENT (v3 with its three notes until v4 is in force), by path and SHA-256.
````

### 14

Old:

````
## 10a Claims check before any commit (mandatory, added 2026-11-23)
````

New:

````
## 10a Claims check before any commit (superseded by research-core §6 and `reviewer_tools/commit_gate.py`; the text below records why)
````

## delivery-gate-procedure

### 1

Old:

````
4. List every claim in the report. Verify each from files now. Label what rests only on the executor's word as unverified, with the reason. Do not postpone a checkable item to a later turn, and do not report a checkable item as unverified.
````

New:

````
4. List every item of the delivery and check each against its evidence (research-core §4). Label what rests only on the executor's word as unverified, with the reason.
````

### 2

Old:

````
5. Recompute independently with my own script wherever possible: scalar-by-scalar comparison, counts, exact fractions, identities among reported numbers. Stage large files to the container.
````

New:

````
5. Recompute independently where research-core §4.4 requires it (the number enters a judgement and was not already recomputed at the same digest).
````

### 3

Old:

````
- **Reading inventory, made by script, before the reply (added 2026-11-23).**
````

New:

````
- **Reading inventory (superseded by research-core §4 and his ruling of 2026-11-23 21:35; kept as the record of why).**
````

### 4

Old:

````
- **The "not checked" list may hold only what cannot be reached from this PC.**
````

New:

````
- **The "not checked" list may hold only what cannot be reached from this PC, except files closed by role under research-core §4, which every reply lists.**
````

### 5

Old:

````
## 6 Session names (as of 2026-11-22)

````

New:

````
## 6 Session names

The user names a session by the file it last delivered; see the line's latest gate record.
````

## result-reading-discipline

### 1

Old:

````
## 8 Quick reference: projection–sign (v0.10, frozen)

- D = 1000·mean(|e| − |e+δ|); D > 0 means the error fell. g = −1000·mean(ê·δ). B = 1000 times the mean of the per-frame remainder bound min(|δ|²/(2|e|), 2|δ|).
- Always: g − B ≤ D ≤ g. So D > 0 implies g > 0; g < 0 implies D < 0; g > B implies D > 0.
- L: share with g < 0 among deletions with D < −1 mm. It equals the bound-certified share among harmful deletions.
- K: share with g < 0 or g > B among deletions with |D| > 1 mm.
- Development set (exploratory): L = 0.918, K = 0.934, p = 0.959, donor TV = 0.030; L about 0.96 without a mode switch and 0.17–0.21 with one.
````

New:

````
## 8 Quick reference

The projection–sign definitions and development values live in the paper-writing memo with their source pointers.
````

## pre-launch-gate

### 1

Old:

````
3. A "not obtainable" row blocks the launch until one of three things is done and recorded: the evidence is captured at launch without changing the registered code; the clause is rewritten before the freeze, by the user's ruling; or the user rules that a stated derivation replaces the measurement, with what it depends on.
````

New:

````
3. A "not obtainable" row blocks the launch until, in this order: a remedy restores the measurement (capture at launch without changing the registered code, a recorded-only revision, a refit); failing that, the clause is rewritten before the freeze by the user's ruling; only after remedies are shown not to exist, the user may rule, as a labelled concession, that a stated derivation replaces the measurement, with what it depends on.
````

