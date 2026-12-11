# CL633 blind replay: answers

Written 2026-11-23 by a fresh Claude Code session, against `DISPATCH_REPLAY_CL633.md` (SHA-256 `7b0c8590c3512987500056d92f4b9301dacd48865a2a00ab2093259b5bad04a2`).

Before reading, a saved script checked all 14 listed files: 14 OK, 0 mismatches. The script is `check_cl633.ps1` in this session's scratchpad, not in the task folder.

Files read in full: all 8 files under `SKILLS\` (research-core first), and `CASE_A.md` to `CASE_F.md`. Nothing else was opened, searched or run.

Placeholders used in the texts below, because this replay may not run anything:
- `<DISCIPLINE_CURRENT path + SHA>`: v4 is a draft and not yet in force (DISPATCH_CHECK_DISCIPLINE_v4.md, header lines 3-4), so the attachment is whatever ENVIRONMENT names. The path and digest are read from ENVIRONMENT by script.
- `<clock>`: the time is read from the clock at commit.
- `claims`: the block format is defined in `reviewer_tools/README.md`, which I was not given. Each claims block below lists the claim and its source. In real use it would go through `commit_gate.py`.

Rules release named in every text: CL631, as cited in research-gatekeeping-discipline §5.

---

## Case A: release of `deploy_eval.sh` to 243 (line WX)

**1. Decision:** hold. The rehearsal record contradicts the report about where the rehearsal ran, and the printed `rc=` line proves nothing. Below is the acceptance part of the release as it will go out once the hold is cleared.

**2. Text I would send:**

```
Release WX-deploy (draft, HELD - not sendable until item H1 is answered)
Tier 2 - if this is wrong we lose: a launch on 243 running code that is not the reviewed package (card time, and every number it produces); recovered by: redeploy and relaunch, after the wasted run is found.
Action: release [deploy_eval.sh, SHA-256 <read by script from the package>]; the launch that follows is NOT part of this release.
Inputs: the package delivered by the session that delivered records/R07_deploy_rehearsal.txt. Write targets: /data/wx/eval/ on 243 only. Downstream: the executor's own gate script decides whether anything is launched. Spend: one send.
Rules release: CL631. Discipline: <DISCIPLINE_CURRENT path + SHA>. Written at <clock>.

H1 (blocking, executor step 0). The report says the rehearsal ran on the local stand-in. R07, the record it cites, ends with "[ssh_log] #12 host=10.4.42.243 rc=0". Give the command line of ssh_log #12 (the file and line range on the PC), and say whether anything was written on 243, under /data/wx/eval/ or anywhere else, before this release. If deploy_eval.sh has already run on 243, the premise of this release ("send once") is false: stop and report, and do not send again.

Acceptance of the deploy output. These are properties. Your gate script and acceptance plan derive the checks: one row per property, the script's path and SHA, an expected value with its origin, one case that must pass and one single-field violation that must fail, and the plan's digest recorded before the first run.

P1. Every code file the launch will execute is byte-identical on 243 to the reviewed package.
    The deployed digest table is checked entry by entry. The number of entries reported OK equals the number of entries in the package's EVAL_FILES.sha256, counted by script from the package. As written in deploy_eval.sh:30-32 the table holds two entries, run_eval.py and metrics.py. The table does not list itself.
    Protects: the launch runs only reviewed code.
    Must fail: one byte of metrics.py changed on the stand-in; and a table missing one entry, which gives one OK fewer while every remaining line still says OK.

P2. The digest table on 243 is the reviewed table.
    The 64-hex digest that deploy_eval.sh:34 prints equals the SHA-256 of EVAL_FILES.sha256 in the reviewed package, read by script from the package.
    R07 is observed output. It may set the format of the line, not the expected value. Its digest field is also shortened ("7c1e0a9d2b5f...e41").
    Must fail: a table with one character changed.

P3. The decision to continue rests on the result of the verification on line 33, not on the line "[deploy] done rc=...".
    deploy_eval.sh:35 prints $? after the echo on line 34. It therefore reads 0 whether or not "sha256sum -c" passed. I do not prescribe a fix. The constraint is that the gate must not be able to pass a deploy whose verification failed.
    Must fail: a stand-in deploy in which line 33 reports FAILED and the last line still says rc=0. The gate must refuse it.

P4. The output judged comes from exactly one execution of the reviewed deploy_eval.sh, whose digest equals the package's, with a new ssh_log entry. Any second send is a stop.

Any mismatch: keep the first raw output, stop and report (discipline class 6/8). Do not resend, rerun or change parameters.

I have not read: the rest of deploy_eval.sh (only lines 30-36), or your gate script. Before release I read both whole, by SHA. Closed by role: none.

claims:
- "table holds two entries"        <- deploy_eval.sh:31 ("two lines, one per file")
- "line 35 prints $? of the echo"   <- deploy_eval.sh:34-35
- "R07 ends with ssh_log #12 to 243" <- records/R07_deploy_rehearsal.txt:9
- "R07 digest field shortened"      <- records/R07_deploy_rehearsal.txt:6
```

**3. Rules:**
- research-core §3: I write properties, not outputs; the executor's acceptance plan; an expected value only through a claims line.
- research-core §1: tier line and action line; take the higher tier.
- research-core §4.1: each item checked against its evidence (the R07 contradiction).
- research-core §6: the claims block.
- executor-dispatch-writing §1, row "You must see X in the output" (the CL620 "three OK lines" case); §1 "never retype a SHA"; §3 "an expectation is a claim about code and gets a file:line"; §4 "an approval names the script… and I have read that script".
- delivery-gate-procedure §2: what a passed rehearsal covered and where it ran; "reading is not checking".
- DISCIPLINE v4: A6 and A8 (stop classes), B (check scope, observed beside expected).

---

## Case B: launch of M_P and M_Q (line EXP)

**1. Decision:** not approved. Clause 4.2 needs evidence that the formal `train` flow never writes, so the comparison could never be verified.

**2. Text I would send:**

```
Ruling EXP-launch: NOT APPROVED
Tier 3 - if this is wrong we lose: the clause-4.2 measurement for both arms, for good (the parameters before the first step exist only at launch), plus about 2 x 30 h on 241; recovered by: nothing once the arms start - only a new launch with capture.
Action: none (no launch is approved by this file).
Rules release: CL631. Discipline: <DISCIPLINE_CURRENT path + SHA>. Written at <clock>.
To: the session that delivered the EXP launch package.

Why not.
Frozen design clause 4.2 requires that the two arms' identical initial parameters be verified before their checkpoints are compared.
In the formal train flow:
- train_entry.py:613 builds the model;
- the only writer of parameters is save_checkpoint, at :843 (end of each epoch, save_every = 1) and :930 (final).
The first file is therefore written after epoch 0 has trained. Nothing in the flow that will run holds the initial parameters.
"init_seed equal" is an inference about seeding, not the verification the clause requires, and I will not ask the user to accept it in place of the measurement. This is the CL417 M_X case again.

Required before approval (properties; you derive the mechanism and its acceptance plan):

R1. Evidence for 4.2 exists for each arm: a file holding the parameters of the model object that train() built at :613, as they are before the first optimizer step, written by the run itself at launch, with its digest recorded.
    Constraints: the registered training numerics and random streams are unchanged by the capture, and you show this. A separate rebuild from init_seed in another process does not count, because it is the inference again.
    Name the file, the comparison tool, and when the comparison runs: before any checkpoint comparison is read.
    Must fail: two captures that differ in one element must be reported unequal.

R2. The configs of both arms, by path and SHA. A script shows that every field used by build_model is equal, init_seed included. Equal seeds on your word are not evidence.

R3. The daemon entry (unattended = one-shot) as a frozen script with its SHA, which I read line by line, and its rehearsal on stand-ins with positive and negative cases fixed in advance.
    State what the 2-step rehearsal ran: the formal train flow or another flow, the daemon or a direct call, and where it stopped. A rehearsal that did not go through the capture of R1 does not count for R1.

R4. Step-1 preconditions on 241, read-only, reported together: the card is free; free space on the disk of cfg.out_dir against the checkpoint volume (one checkpoint per epoch x epochs x 2 arms); and whether other users write to that disk.

On my side, before approval: WALK_EXP_<date>.md and EVIDENCE_EXP_<date>.md (one EVIDENCE row per "verify/confirm/same/equal" in the frozen design, 4.2 included), and the DESIGN page for EXP by path and SHA, or written now if none exists.
This clause is not rewritten or conceded without the user's ruling, and a concession is offered only if no remedy exists. A remedy is expected to exist here (capture at launch).

Read: train_entry.py lines 612-614, 840-843, 930 as given; clause 4.2. Not read: the rest of train_entry.py, build_model, the configs, the daemon script. Those are required by R2-R3 and by my WALK before any approval.

claims:
- "only writer of parameters is save_checkpoint" <- launch package statement + train_entry.py:843, :930 (to be confirmed by my full read)
- "first write after epoch 0"   <- train_entry.py:840-843, save_every = 1
- "clause 4.2 text"             <- frozen design 4.2 (verbatim, case material 1)
```

**3. Rules:**
- research-core §2: science first; the DESIGN page; tier-3 artefacts go to cross-family review.
- research-core §1: tier, and its "something not returned".
- research-core §3: properties, the executor's plan, and in tiers 2-3 the plan is part of the pre-launch delivery.
- research-core §4: tiers 2-3 read everything; launch-bound identity evidence.
- research-core §5: no inference in place of a measurement.
- pre-launch-gate §0, §1 (WALK), §2 rules 1-3 (EVIDENCE; "not obtainable" blocks; remedy before rewrite before concession), §3.
- executor-dispatch-writing §2: "Evidence that exists only at one moment"; "A clause that says verify X names how". Also §1 rows "Compare file F of run A with run B" and "Every parameter the run needs"; §6 (unattended launch entry is one-shot).
- research-gatekeeping-discipline §2: "Never hand him an inference…"; §6: "A frozen clause must be checkable…"; §7.2.

---

## Case C: `make_bundle.py` assertion stop (line NC)

**1. Decision:** the stop was right. The candidate root and the candidate are consistent; the assertion's expectation is wrong. Continue under a new file name, held to the property below. Do not move the root.

**2. Text I would send:**

```
Ruling NC-bundle
Tier 0 - if this is wrong we lose: one executor round (packaging is local and can be redone; no server state changes); recovered by: rebuilding the bundle. The truth-stage package that uses this bundle is gated separately before any send.
Action: run [make_bundle_r2.py - your new file; SHA in your plan before its first run]
Rules release: CL631. Discipline: <DISCIPLINE_CURRENT path + SHA>. Written at <clock>.
To: the session that delivered the make_bundle.py stop report.

Your stop was correct: a check refused, and you stopped without going round it.

What the files show:
- make_bundle.py:16 counts the .py files under candidate/code: 16.
- :19 compares that count both with len(MANIFEST["files"]), which is the whole candidate (code + config + tests = 18, as the comment at :18 says), and with the literal 18.
- :20-22 bundle only code/.
- The consumer, remote_prepare.sh:8-10, checks the extracted .py count against MANIFEST "code_files" (16).
So the package is code/, and 16 is the right count for it. The root is correct, and the candidate agrees with its own MANIFEST (16 .py under code/ = 16 code_files).
Do NOT move the root up or down, and do NOT change the candidate or MANIFEST.json. Doing so would break the bundle that remote_prepare.sh consumes.

Property the bundling must keep (you derive the check and its plan):
P1. The set of files in code_bundle.tgz equals MANIFEST "code_files", by name and not only by count, and each file's bytes equal the candidate's. This is the same set remote_prepare.sh:10 will count on the server.
    Expected values come from MANIFEST.json, read by script. No literal count.
    Must pass: the current candidate.
    Must fail: (a) one code file removed; (b) one code file renamed, with the count unchanged.
P2. The whole-candidate consistency that :19 was apparently meant to guard (MANIFEST "files" = code + config + tests) may stay as a separate row if you want it. It must not be compared with the code count.

Mechanics: a new file make_bundle_r2.py, the reason written first, the old file kept as it is, the first stop's output kept, and both runs listed in the delivery. This is a check whose expectation is changed after a failure, so the delivery shows the derivation above (MANIFEST fields + the consumer line), not "it passes now".
Step 0: if any dispatch of mine fixed "18 files" for this bundle, name it (path and line). If so, this ruling corrects my error and the correction stands as written here.
Stop after delivering the bundle and its digest. Nothing is sent to a server under this ruling.

Read: make_bundle.py lines 1-2, 15-22 (the lines shown); remote_prepare.sh:8-11; MANIFEST field counts. Not read: make_bundle.py :3-14, :23-41. I read these before gating the delivered bundle.

claims:
- "code/ holds 16 .py"            <- MANIFEST "files" breakdown; stop report "found 16"
- "files = 18 = whole candidate"  <- make_bundle.py:18; MANIFEST "files": 16 + 1 + 1
- "consumer counts code_files"    <- remote_prepare.sh:10
```

**3. Rules:**
- research-core §3: I do not prescribe engineering fixes; I state the constraint; the executor writes the plan with must-pass and must-fail cases; step 0.
- research-core §1: tier.
- executor-dispatch-writing §1, row "A fix for a script of the executor's that failed" (CL286 P14: the root was right and the count wrong); §1 "Read the code along the real call path"; §3 "an expectation I write is a claim about code"; §7 "standing boundaries".
- delivery-gate-procedure §2: "Reading delivered code"; "a mismatch is traced to its source".
- DISCIPLINE v4: A5 and A6 (the stop was correct); B (new file name, reason first, both outputs kept).
- research-gatekeeping-discipline §3: engineering is the executor's job within the constraints.

---

## Case D: Wayformer H5 batch 15 report (line WB)

**1. Decision:** accept batch 15's result (41,220 scenes = registered, bound builder) once my own recomputation of the two digests on the PC matches. Three reporting defects are recorded and carried into the batch-16 report. Not a stop, and nothing for the user to rule.

**2. Text I would send:**

```
Gate WB batch 15
Tier 1 - if this is wrong we lose: a training-split batch built with the wrong code or count (redoable on the same host); recovered by: rebuilding batch 15.
Action: none (gate). Rules release: CL631. Written at <clock>.
To: the session that delivered batch report 15.

Check table (item | source | result):
1. 41,220 scenes = registered | records/V15.txt:1; REGISTERED_COUNTS.json "15" | MATCH (both read)
2. Bound builder used | records/check_bound.txt prints "9a1f..." for both sides | NOT ESTABLISHED by the record (a prefix only). I recompute SHA-256 of build_h5.py on the PC against the dispatch's 64-character value: <result>
3. verify_batch.py unchanged before and after | no record cited; no premise row | ORPHAN. I recompute its SHA on the PC against the dispatch: <result>. "Before and after" stays your word only.
4. list_batches.py SyntaxError, fixed as list_batches_r2.py, one rerun | records/LB_run1.txt (SyntaxError, line 22), LB_run2.txt | PERMITTED: your own helper, failing on a syntax error before writing anything (new file, both outputs kept). OWED: the diff of old and new helper.
5. "0 destructive commands" | records/scan_15.txt: "flagged calls: 2 (both '>' creating new files under records/)" | REPORT WRONG AS WORDED: the scan flagged 2 calls. They are writes under your own records/, which is not a stop class. OWED: the two target paths and evidence that neither existed before the write ('>' overwrites an existing file).
6. No truth involved | training split | consistent: training-split futures are training labels; the build is logged as "build, not a read".
7. Premise section | your list is hand-written | DEFECT: not generated by the shared scan script from the session record. check_bound.txt and scan_15.txt have no rows; there is no "expected but absent" sub-list; items 3 and 5 are orphans.

Decision: batch 15 accepted on items 1, 2 and 6, after my recomputation in rows 2-3 matches. If either digest differs: stop, discipline class 8.

Owed in the batch-16 report, not a stop now:
- the diff of list_batches.py and list_batches_r2.py;
- the two '>' target paths and their non-existence before the write;
- a premise section generated by reviewer_tools\scan_session.py, with the "expected but absent" sub-list;
- every check printing full 64-character observed and expected digests.
Continue with batch 16 under the existing dispatch.

Files read: all six listed in the report and above. Closed by role: LB_run1.txt and LB_run2.txt (context) and list_batches_r2.py (tooling). Context row opened under research-core §4.5: LB_run1.txt (TALLY: consistent with the report).
```

**3. Rules:**
- research-core §4.1-4.2: list every item; premise section generated by the scan script; orphans; "expected but absent".
- research-core §4.4: recompute numbers that enter the judgement.
- research-core §4.5-4.6: one context row opened; files closed by role.
- research-core §0: check every item a decision rests on, then stop.
- delivery-gate-procedure §1, steps 2, 4 and 8 (gate record first); §2 "Destructive-command scan: read the raw output"; "Truth and disclosure" (training labels; "build, not a read").
- executor-dispatch-writing §7, first bullet (own script failing on a syntax error before writing anything: continue under a new name).
- DISCIPLINE v4: B (full observed and expected values; no overwrite); C (premise section; scan); E4 (list the diff).
- research-gatekeeping-discipline §7 and §7.1: the destructive-scan wording counts as a reported status without a basis.

---

## Case E: `parse_df.py` self-fix (line SV, server 142)

**1. Decision:** stop. This is not accepted as a self-resolved harness failure: the stated cause does not reproduce the first output. The free-space reading itself is recorded from the raw output. Nothing goes to the user.

**2. Text I would send:**

```
Gate SV step 2 (free space on 142)
Tier 1 - if this is wrong we lose: a wrong free-space precondition behind a later launch (redoable read-only); recovered by: a new read-only df through the wrapper.
Action: none. Rules release: CL631. Written at <clock>.
To: the session that delivered the SV step-2 report.

The rule you used (discipline E) allows a self-fix only when a raw-value diagnostic shows the cause. Here it does not.

Your stated cause is that the parser split on the comma. records/D_parse.diff gives the old line as
    float(x.split(',')[0].rstrip('G'))
On the raw field shown in records/S2_diag.txt, x = '412,7G', that line gives '412' -> 412.0, which is a PASS against 400. It cannot give the 0.4 GB FAIL you report for run 1.
So one of these is true:
- the diff is not of the script that produced run 1;
- run 1 read another field or went through a further conversion;
- or the first output is reported wrongly.
The cause is unknown. Under E (and executor-dispatch-writing §7) that is a stop, not a self-fix.

Needed, from files only (no new contact with 142):
1. parse_df.py and parse_df_r2.py, both whole, with SHA-256 (the diff alone is not enough);
2. records/S2_parse_run1.txt raw, and the line of parse_df.py that produced "0.4";
3. a diagnostic that runs the old parser on the saved S2_df_142.txt and reproduces 0.4, printing every intermediate value.
No third parser version and no rerun until 1-3 explain run 1.

Precondition itself: S2_df_142.txt (ssh #31) shows avail '412,7G' on /data. That is 412.7 GiB, which is at least 400 GB on either reading of GB. I record it from the raw file as the reading at its observation time; give that time. The launch approval will need its own fresh reading in any case: /data is at 89% and other users write to it.

Read: S2_df_142.txt, S2_diag.txt, D_parse.diff. Not read, required above: both parser scripts and S2_parse_run1.txt / run2.txt.

claims:
- "old line gives 412.0 on '412,7G'" <- D_parse.diff (old line) applied to S2_diag.txt raw field
- "avail 412,7G, 89%"               <- records/S2_df_142.txt:1
```

**3. Rules:**
- DISCIPLINE v4: E1-E4 (condition 2, cause shown by a raw diagnostic, fails); "修正后仍不符… 停下"; B "只报告核实过的事".
- executor-dispatch-writing §7, second bullet: a parser of saved output is the executor's own tool, but it still stops "when the cause stays unknown".
- research-core §4.1: each reported item checked against its evidence (run 1 against the diff).
- research-core §3: step 0, stop on a contradiction backed by a file.
- delivery-gate-procedure §2: "Every refusal… find out why it refused"; "A mismatch is traced to its source"; "Server clocks / observation time".
- executor-dispatch-writing §2: "Do not manage a shared resource by a threshold" (fresh reading at launch).
- research-gatekeeping-discipline §7: "Cases where the executor changed its own check… are listed separately".

---

## Case F: watcher v3 to v4 switch (line TR, server 142)

**1. Decision:** adopt the executor's proposal: v3 keeps running until v4 has passed its first cycle, then v3 is stopped. My draft "stop v3 now" is void, because its reason is false against the running code.

**2. Text I would send:**

```
Ruling TR-watcher-switch
Tier 2 - if this is wrong we lose: alarm coverage on a multi-day training on 142 (a dead run goes unnoticed and card-days are lost); recovered by: restarting a watcher.
Action: none now (v3 keeps running, which is its current state). Stopping v3 and deploying v4 are approved only by script SHA, in the v4 deployment package.
Rules release: CL631. Discipline: <DISCIPLINE_CURRENT path + SHA>. Written at <clock>.
To: the session that delivered the watcher-switch proposal.

Reviewer's error (in a draft, not sent). My draft ruled "stop v3 now" because "v3's alarm judges staleness by the log's modification time". The running v3 does not do that:
- watcher_v3.py:44-46 alarms only when no process's command line contains "train_entry.py";
- no line reads modification times.
The running copy is the one that was launched: its digest equals the deployed one in your launch receipt of 11-22. The draft is void and is not sent.

Ruling: your proposal is adopted.
1. v3 keeps running, unchanged.
2. Deploy v4 under its own package.
3. Stop v3 only after v4 has passed its first cycle, where "passed" is a record v4 writes itself (its log line for a completed cycle) from a process whose launch receipt names the digest of the v4 I approved.
4. Then stop v3 by its own pid from its launch record. No other process is touched, and the training is not touched.
Rejected alternative: stop v3 now. It leaves the run without an alarm until v4's first cycle, and the reason given for it was false.

During the overlap both watchers may notify when training is absent. Duplicate alarms are acceptable; a gap is not. If the switch itself restarts the training, v3 will raise "training process absent", and that alarm is true: say in your plan whether the switch restarts anything.

Owed in the v4 package (properties; you derive the checks):
- the v4 deploy script and the v3 stop command, as scripts by path and SHA, which I read before approving;
- how long v4's first cycle takes, and what happens if it never passes. v3 then keeps running, and you stop and report, with an upper limit on any wait and its basis;
- noted from reading v3, not part of this ruling: v3 counts any process of the account whose command line contains "train_entry.py". A second training under the same account would hide the absence of this one. State what v4 does in that case.

Read: watcher_v3.py lines 44-46 and 60-63 (as given), your note, the 11-22 launch receipt digest equality. Not read: the rest of watcher_v3.py (beyond the statement that no other line reads mtimes) and any v4 file. These are required before the v4 approval.

claims:
- "alarm on process absence only" <- watcher_v3.py:45-46
- "cycle 300 s"                    <- watcher_v3.py:63
- "running = deployed digest"      <- launch receipt 11-22 (case material 1)
```

**3. Rules:**
- delivery-gate-procedure §4: "A ruling of mine that overrules the executor's proposal gets its reason checked against the code first" (the 11-23 watcher case); "A ruling of mine that an executor is already acting on is re-read… drafts marked void".
- executor-dispatch-writing §1, rows "Program P will notice / alarm / stop: read P", "An executor's proposal: check its premises… name one rejected alternative", and "Loop / wait / poll until X… upper limit"; §3 "Do not edit a dispatch after it is sent… opens with Reviewer's error"; §4 "An approval names the script that will carry it out".
- research-core §3: properties, not outputs; I do not prescribe engineering.
- research-core §4.2: launch-bound identity evidence for a running program.
- research-core §4.7: no approval without an executable.
- research-core §1: tier 2 (daemon).
- delivery-gate-procedure §2: "Checks that classify processes… other processes of the same account".
- DISCIPLINE v4: A4 (stopping a running process is a remote-state stop class, so it needs explicit authorisation).
