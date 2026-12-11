---
name: "executor-dispatch-writing"
description: "Use before writing any dispatch, supplement, ruling record, consultation packet or reply to an executor or reviewer session (Claude Code / Codex / Fable) in Yiming's research, and before approving anything an executor proposes."
---

# Writing dispatches, rulings and consultation packets

Use this before writing anything another session will act on: a dispatch, a supplement, a ruling record, a consultation packet, or an answer to an executor's question. Invoke `research-gatekeeping-discipline` first. Reply to the user in Chinese. Write the dispatch in the language the receiving session has been using.

This file is built from the reviewer's own recorded errors between 2026-10-23 and 2026-11-22 (the research journal, the hypothesis ledger and the evening summary of 11-22). Each rule names the case it came from. An executor acting on a wrong dispatch loses a round or damages a one-shot step, so the dispatch has to be right when it is sent.

## 1 Check every fact a ruling rests on, on the spot

List the facts that each ruling, constraint or suggestion depends on. Give each one a `file:line` or a command run now. A fact that was not checked does not go into the text. My memory, my own earlier records and an executor's summary are not sources.

| What I am about to write | What to do first | Recorded case |
|---|---|---|
| "The data is on machine X at path P" | Executor step-1 precondition, verified read-only and reported together (research-core §3) | 11-18: the spec said the training H5 was on 241, from an 11-10 payload; the directory had been emptied on 11-15. Checkpoints "on /mnt/evo" from memory; they were on /home |
| A tolerance, level or threshold | Read the registered one for this exact comparison | 11-18: used the same-input tolerance 1e-5 m for a forward-path check whose registered tolerance was 1e-3 m. The criterion then changed after the result was seen and had to be disclosed |
| A line number, a count, "the only X is at line N" | Print the line; count by script | "The only mkdir is at line 1294" (five more existed); "seven .py files" (nine); "138 files plus the errata" (the errata were inside the 138); plan line 349 cited for the development set (it covers held-out); sandbox.sh line numbers wrong |
| A SHA or a number copied by hand | Never retype; a script reads it. SHAs go to executors as the full 64 characters | 11-14: two SHAs mistyped; a truncated prefix written wrong; 0.956 copied where the stored value rounds to 0.955; 0.004628 written as 0.005 |
| What an existing output or table contains | Open it | A scoring dispatch had five wrong assumptions: a per-action column that did not exist, label tables assumed per seed, unlock assumed to be a parameter, a synthetic output assumed to exist, a wrong column name |
| "The code has no hard-coded X" | Search every file type the run uses | Three hard-coded seed-2 values missed in one script; a wave-1 config.json and sandbox.sh hard-coded two seeds and I had searched only .py files |
| Which copy or version to bind | Hash the file at the path I name | The named local directory held driver v4, not v4.1; a bound config copy belonged to a stopped v1 run; a prompt line came from a superseded draft; a read scope limited to code/ when the records were in runtime/ |
| Environment or dependency statements | Executor step-1 precondition, verified read-only and reported together (research-core §3) | A protobuf / TF conflict written wrong in a dispatch |
| Every parameter the run needs | Compare with the reference config, field by field | 11-15: the dispatch did not state data_order_seed = seed, and two seeds started with the wrong data order and had to be restarted |
| "The plan / ruling / parameter provides for X" | Read the code that implements it, along the real call path | A concurrency cap in the plan did not mean the entry started workers; "worker=1" did not mean no child processes; a DataLoader argument was not the actual sampling order; a ruling that protection lapses after training was not in the code (admission looked only at the last two epochs) |
| "Rerun that check on the fixed build" | Read the check and confirm the fix can pass it | 11-22: C02 scans source string constants and fix A must keep the flagged key, so it could never pass; the executor lost a round |
| "Program P will notice / alarm / stop" | Read P | 11-22: the watcher never reads disk space; stopping the daemon does not stop detached training runs |
| "Do it on machine X" / "put the data on disk Y" | Executor step-1 precondition, verified read-only and reported together (research-core §3) | 11-22: proposed a third seed on 241 with about 1 TB of data and 240 GB free. 11-20: put 8 data roots on /home without measuring its read speed; training ran at 9.6 s a step against 0.70 s |
| What the executor did earlier | Its raw record, not a summary | 11-22: discipline v2 said the member was dropped on retry; duplicate arguments were dropped |
| An executor's proposal | Check its premises as I would a reviewer's comment, and name one rejected alternative | 11-22: "fix it, then C02 must pass" was its assumption and I adopted it |
| "Compare file F of run A with run B" | Confirm from the code that the flow these runs used writes F. A precondition I have marked "not checked" in my own table is checked before the dispatch goes out, never after | 11-22: I dispatched a comparison of `initial_model_state.pt` with "whether M_X takes this branch, I did not check" in my own table; two lines of code showed it is never written |
| A count or field named `n`, "count", "support" | Ask what it counts (scenes, actions, windows) before confirming a suppression or disclosure rule | 11-22: I confirmed "its n is kept"; n counted actions and exposed a suppressed cell at 1 to 4 scenes |
| The options I offer for a gap | Look first for a registered flow or tool that already does it, before offering a derivation or a new program | 11-22: I offered "derivation" or "a new CPU rebuild" and missed the entry's own `segment` flow and `compare_runs.py` |
| The status of a run ("should have started", "already sent", "conditions are met") | A process state, exit code, file, or every gate in the protocol | 11-20: said a stage "should have started automatically"; wrote "v0.14 sent" several times with no basis. 11-21: said "start conditions are met" from two rulings and missed a timing gate in the protocol |
| A duration or finish time | Say it is an estimate and what it rests on | A finish time extrapolated from the speed at one moment was wrong; a 15–60 minute estimate ignored a GPU path that had never been timed |
| Any time of day | Check the clock | Several files and one ledger entry carried times estimated without the clock |
| Which model family the recipient is | Ask or read its delivery | I once took a Claude Code executor for Codex |
| A fix for a script of the executor's that failed | Superseded by research-core §3: I state the property and the constraint; the executor derives the check, test or fix and its plan | 2026-11-23 (CL286 P14 packaging): I read lines 18-19 of a 65-line packaging script, saw `assert len(...)==18` fail on a directory of 16 files, and ordered the candidate root moved up one level. Lines 20-21 and the remote preparation script use that directory as the code package; the root was right and the count was wrong (18 was the whole candidate, 16 the package). Following my ruling would have broken everything downstream. The user refused to send it |
| "Add a test / a sequence that shows X" | Superseded by research-core §3: I state the property and the constraint; the executor derives the check, test or fix and its plan | Same ruling: I demanded an extra normal small-fixture sequence. The delivered driver and compare script already asserted 15 roles, 6 transactions, log entries 47-61 and publication for every fault sequence, and one fault sequence wrote two files through the normal branch |
| "Test T passed, so the candidate is covered" | Open the result file and read which source the test imported (path and digest). If it is an older revision, compare the exercised statements with the candidate (byte or syntax-tree comparison) before carrying the result over, and say what the old run could not have reached | 2026-11-23: P7's 64 checks ran against the revision 08 `cl286_truth.py` (its own `production_truth_sha256` field said so) while I was gating revision 09. The 13 tail statements turned out identical by AST comparison, but I had recorded the pass twice without looking |
| A fact I am about to ask the executor to fetch from a server, or a size or count I am about to estimate | Search this line's own records on the PC first: earlier dispatches, gate records, recommendations, reading records | 2026-11-23: I asked for the state of training PID 588710 on 241; a gate record of 11-20 already said the training ended at 10:45:36 and the PID was gone. I re-derived "about 108 MB" for a file my own recommendation of the night before had put at 105 MB |
| A ruling that changes a name, file format, numbering, count or location that delivered code or tests already rely on | Superseded by research-core §3: I state the property and the constraint; the executor derives the check, test or fix and its plan | 2026-11-23 (CL286 N, CL579): I required stage files to be named with a new sequence number and left unchanged the r2 test's expectation of `0001.json` (`test_resume.py:114`). I had read that line and did not hold the new rule against it. The executor implemented both, the test failed, and r2b stopped; one round was lost |
| A line number from an earlier revision of the same file | Print the line again from the revision being cited. A revision that inserts lines shifts everything below them | 2026-11-23: the r2c walk addendum first carried driver line numbers from r2; r2b had inserted five lines at 124-128, so every line number after that was off by five. A grep caught it before the commit |
| A recommendation or a request for a ruling | First read every governing document and all code the decision touches, line by line; list what was not read. The user does not rule on a partial reading | 11-22: I recommended not keeping per-draw gains for two reasons that documents I had not read contradicted. The full read of the package then found five further gaps: no rehearsal was both full-scale and in the real order; two equality checks against historical files could have been run without truth; the release procedure's install path did not match its build path; a 60-second launch deadline under nice 19; a success record I had placed in the wrong file |
| "You must see X in the output" (an acceptance condition for a send, a deploy, a launch) | Superseded by research-core §3: I state the property and the constraint; the executor derives the check, test or fix and its plan | 2026-11-23 (CL436, CL620): I wrote "three OK lines" for a deploy whose digest table lists two files; the rehearsal record with the real output (two OK lines and one digest line) was in the delivery I had just read. The executor built its gate script on my sentence; the gate would have refused a correct deploy at 6 a.m. Found only because the gate's self-test crashed for another reason |
| "Loop / wait / poll until X" in something I approve | Ask for its upper limit and the measured duration that limit rests on, before agreeing | 2026-11-23 (CL536 item 3): I agreed that three remote wait loops could end by themselves; one had a 15-hour cap nobody had checked and stopped a run a day early |
| A count in my own gate record or release ("13 kinds", "8 tool files", "26 files") | Count by script from the file; never from the impression left by reading | 2026-11-23 (CL620 gate record): three counts in the draft were wrong and were caught only by a re-check before commit |

## 2 Walk the pipeline before writing rules about it

- For every step ask what is in hand at that moment: inputs, where they come from, which code, whether it is frozen. A spec draft numbered random streams after an eligibility filter that reads future frames, so the numbering could not be done before the truth read. On 11-19 an independent review found that a frozen package had no production entry chaining the truth stages; I had not seen it in three reviews or at the freeze.
- Any truth-reading task gets a step-walk table (input, source, code, frozen or not) before the freeze. Have the session that owns the pipeline walk the real code.
- Follow a change from the first step to the last. On 11-21 and 11-22 the wave-2 plan was never walked through the code from roster to seal.
- Code that runs only in real mode is exercised with stubs before the freeze. A back-test in non-strict mode never reached the failing branch I had called "already back-tested".
- Stand-in data passing does not show real data works: 899 stand-in checks passed while real data had null distances the synthetic data never contained. Ask what differs between stand-in and real data in shape, nulls and sizes.
- A short start-up check in the real environment comes before a long run. One gate ran 5.84 hours before the model was loaded for real the first time.
- Before an unattended run, all non-model assertions are run on CPU for every case, not only the first window.
- **Evidence that exists only at one moment.** Before any launch (training, truth read, sealing), list what a registration, design or later check will need that the run itself does not keep: initial weights, the state before the first step, a pre-run snapshot, a random state at a given line. For each, find the `file:line` that writes it in the flow that will actually run. If nothing writes it, settle that before the launch: capture it, or change the clause. On 11-20 I wrote "verify the actual initialisation" into a frozen design; the formal `train` flow never saves initial weights (`train_entry.py:845, 931`), M_X had trained for a day when this surfaced on 11-22, and the measurement was gone for good.
- **A clause that says "verify X" names how.** When I write such a clause into a design, registration or dispatch, I write next to it which file will hold X, which registered tool compares it, and when. A clause I cannot complete this way is not ready to freeze.
- **The rehearsal follows the real order.** The same processes, in the same order, in the same parent and child arrangement as the real run, through the production code path. On 11-22 a rehearsal that passed 1/1 ran CL168 last in its own child; the real truth stage runs it in the parent between roles, which left `sys.path` changed and would have failed role B2 after five truth accesses were spent. A fixture that points two bound directories at the same path hides the same defect. Order and process layout are part of what differs between stand-in and real.
- **Do not manage a shared resource by a threshold.** If a run depends on a disk, card or path that other users fill, move the dependence; an alarm line with a derived margin fails when the other user's rate changes. On 11-22 an 82 GB line derived from 80.7 GB/h met bursts of 718 GB/h.
- Anything that can crash after the access record is written uses up a seed's only read. Review for that specifically.
- A check that rejects after the fact is not a bound on what gets written. Say what is actually bounded.
- Long remote runs are detached and resumable, with per-step receipts. A design that restarts from zero after an SSH drop is a defect to fix without asking.
- Before arranging anything on a host, check what it shares with jobs already running there: disk, GPU, data files. A start-up check I arranged read the same data as a running training job and slowed it to about 14 s a step. A rule of mine kept an obsolete run competing with a copy for the same disk.
- A new safety or resource rule reaches work already running only through an explicit dispatch to that session; the check discipline itself applies from receipt and is not retroactive. A ban on the idle I/O class went into new dispatches while a process I had put in that class kept starving.
- Prefer the simplest arrangement that does not touch existing data; do not move existing data to save a little training time.

## 3 Wording inside a dispatch

- Fix one spot without turning the sentence into a universal. "Numbering must precede the truth read" was written as a universal and contradicted a frozen item.
- Check the dispatch against itself: section 0 against the appendix, "do nothing but read" against a required write, "do not read other batches" against a named reference batch, a count in one section against the list in another, a wildcard path against a named file list.
- Carry every item of the plan it implements; a prompt once dropped eight items of the plan section it was built from.
- Do not carry a rule from one dataset or split to another: WOMD to nuPlan, development to held-out. A matching-unit suggestion was argued from the development structure; held-out has one recording per vehicle-day.
- State how each statistic is aggregated and on which denominator. Check the estimand, denominator and population against the registration.
- Give the reason for any status I report. A status sentence without its reason gets misread by the next reader.
- Strength of wording follows the evidence: not "will certainly stop", not "never writes", not "always non-empty". A coincidence in time does not locate a run, and one observation does not show "every time". The user corrected each of these.
- Do not edit a dispatch after it is sent. Issue a new file. A supplement that arrives after the draft it amends wastes the draft (three drafts were void on 11-20).
- When I foresee that a step may fail for a known reason, give the fallback in the same dispatch.
- An approval or confirmation is not recorded inside a file whose hash the approval binds.
- A new rule says from when it applies, that it is not retroactive, and what happens to work already running. On 11-22 rule 13 (search only in named paths) said none of this; one session audited four days of its own commands and stopped.
- Two requirements of mine in one dispatch are held against each other and against the code they govern. On 11-22 I asked for every write to move to another disk and for the config content to stay unchanged; the paths were config fields.
- A dispatch says what must be done now and what can wait. On 11-22 I asked for a ten-script package at midnight when only the freeze hold was urgent.
- Before requiring a rehearsal or a test to show X, read what that rehearsal runs. On 11-22 I required "S1 complete" from a rehearsal that runs no stage.
- **Before asking any run for a reading, or writing any expected value, read the code that produces or keeps it, along the whole path, not only the file where the quantity is defined.** If the run does not keep the reading, ask first what decision the reading would change; usually a reading the run already keeps answers it. Three cases in one night (11-22 to 11-23): I asked CL436 for peak memory at eight check points after reading only the core file, when the adapter drops that record (`arms.py:151`); the executor built a probe, a rehearsal and a request for a second formal-scale run before I withdrew it, and the stage peak the runs already keep was enough. I wrote "all seven fields identical across six transactions" for CL286 P4 without reading the wrapper's loader, which registers freshly executed modules under fixed names each time (`wrap_cl168.py:102-105`); the executor stopped on a correct observation. I wrote "the intersection should be empty" for CL417 without reading the function.
- **An expectation I write is a claim about code and gets a `file:line` like any other.** When an executor stops on an expectation of mine that was wrong, the ruling says so under "Reviewer's error", states that the expectation is changed after the result was seen, and gives the derivation for the new one.
- **Every file a dispatch, note or ruling refers to is given by full path and SHA, including my own earlier dispatches; the one exception is a sealed judgement, cited by digest only.** A digest without a path sends the executor searching. On 11-23 a note cited another note by digest only and a Codex session ran a recursive file-name search at the task root (a rule-13 breach I caused); forty minutes later the revision 09 dispatch cited two of my dispatches by folder nickname and the same session had to stop and ask.
- **Do not write a threshold into a ruling in passing.** On 11-23 I wrote "above about 10 GiB" into a draft with no derivation and removed it before sending. Ask for the number to be reported and rule when it arrives.
- **A required form has no optional alternative beside it.** If a ruling fixes a name, path or category, it does not also offer "or you may rename it". An optional variant either contradicts the requirement or leaves the executor guessing which one wins. On 2026-11-23 (CL579a) I required `incomplete_records_<uuid>.json` and in the same ruling allowed an optional rename of the diagnostic.
- **Every "exactly N" says where it is counted, whether absolute or as an increase, and at which moment.** "Exactly one diagnostic" in a directory that earlier tests already wrote to is ambiguous. Write, for example, "the count of `incomplete_records_*.json` in R increases by exactly 1 during this test". On 2026-11-23 (CL579a) I left this open; the executor happened to choose the right reading.
- **A correction is checked against what the executor has already done.** Before drafting a replacement for a ruling of mine that has been sent, check whether the executor has delivered against it. If it has, the next step is gating that delivery, not sending the replacement. On 2026-11-23 I drafted cl579b, a corrected version of CL579a, after Codex had already implemented CL579a correctly; the draft was void and never sent.
- **Where a test or diagnostic runs.** Read-only diagnostics and probes go to the target server: they read files and process state, write nothing there, send no signal, leave no process, and their output is kept by the local SSH record. Rehearsals that start stand-in processes imitating the name or command line of a real daemon, watcher or training entry stay on the local machine, because the real ones count processes by name under the same account. Processes whose command lines carry only the task's own paths are not in that class. Each local result that depends on an external command's behaviour gets one read-only confirmation of that command on the server. On 11-23 I approved a pgrep diagnostic in a local stand-in when the only question was what the command returns on 142; the user asked why it was not run on the server.
- **Do not add protection against other lab members.** The user's standing statement (11-23): other members do not delete or tamper with other people's data on the shared servers. No digest checks, sticky-bit requests or mount surveys on that account. Shared disks filling up is a different matter and still applies.

## 4 Ruling records and suggestions

- Every line under "ruled" maps to one sentence of the user's, or to a suggestion he explicitly adopted. Everything else goes under "reviewer supplement (pending confirmation)". On 11-19 two records listed five things he had not ruled and needed two errata. On 11-21 a plan wrote several of my supplements as "confirmed by the owner".
- Do not mark an item "ruled" without his verbatim text. Do not put open items I am unsure of under "sending this counts as ruling".
- Do not produce a "frozen" version before he confirms. Do not ask him something the files already answer.
- Read the original ruling text before drafting a registration from it. Before writing a suggestion, re-read the rulings and frozen text it touches: on 11-20 a suggestion of mine contradicted a ruling made the same morning.
- After a failure, do not propose relaxing the criterion that failed.
- **A leaning given to the user is a recommendation and needs the same reading.** Before I say which way I lean on a clause, I read every governing document that speaks to it, not only the one the executor cited: for the WOMD reader that is the reader spec (`T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md`), addendum 04, and the supplement whose item the code comment names. On 2026-11-23 I gave a leaning from addendum 04 line 559 alone; the operative sentences were spec lines 12 and 503, and the supplement the code cited had a different purpose from the one I assumed.
- **An approval names the script that will carry it out, and I have read that script.** If I approve "a second attempt", "a rerun", "an end of process", I open the file that will run and confirm it does what the approval says. On 2026-11-23 I approved a second release attempt and wrote that its scripts would come from a generator I had not read; the generator only renamed files, the attempt marker and the failing condition were unchanged, and the approval could not have been executed. The correction had to be sent as a second file within minutes.
- **Before I ask an executor to find something out, I check whether a file on the PC already answers it.** The same night I asked for a reading of an external module that was in a named task folder, and for the inputs of the formal-scale runs, which three lines of code answered.
- A reason I give for a ruling must itself hold. "Only the checkpoints matter" was my reason for allowing non-deterministic training; the user's actual goal was speed without loss of evidential quality.
- **Before anything goes to the user as "needs your ruling", build the dossier of that line and look for the answer in it.** Steps, in this order, before the sentence is written:
  1. List the line's folders (`ls -d cl*<line>*` under T5) and its task folder's authority copies.
  2. Read the latest `RULINGS_*`, `RECOMMENDATION_*`, `READING_RECORD_*`, `WALK_*`, `EVIDENCE_*` and the dispatches that created the code in question.
  3. Search the ledger for the topic.
  4. Answer three questions in writing: has the user already ruled on this, and in what words; did a dispatch of mine create the behaviour, and what scope did it give; did I already examine the alternative I am about to offer.
  Only what survives goes to him. On 2026-11-23 I brought two items for ruling after a full code read and both dissolved on this check: (a) "the 30-minute training rule is not enforced in the truth stage" - the rule had been written by me, in three dispatches, as a protection of the preflight rehearsal for one named training that had already finished, and the code matched; (b) "the raw-gain file is written before the receipt, so a kill voids the access" - my recommendation had stated exactly this risk and the user had ruled on it eleven hours earlier ("你要我裁定的全部照办"), a test had recorded the behaviour, and my own reading record had already shown that moving the receipt earlier changes nothing. He refused to rule and sent me back to read.
- **A code fact that looks like a gap is held against the text that created the code before it is called a gap.** Read the dispatch or ruling that introduced the function, its scope sentence and its "not changed" list. Code that does exactly what its governing text says is not a finding.
- **A constraint in one of my dispatches is not a user ruling.** When I trace a rule to its origin I record which it is. The 30-minute rule appeared in none of the three ruling records of that day; it was a reviewer constraint, and I had been treating it as a standing rule of his.
- **"I have not read the governing documents yet" and "please rule" never appear in the same reply.** An item whose governing text is unread is listed as work I owe, not as a decision he owes.
- **A dispatch whose own facts table says "not read" for files on the PC is not handed to the user**, whatever the reason given ("redoable", "no truth involved", "I will read before the next ruling"). On 2026-11-23 I handed over such a ruling with that justification; he did not send it, and the reading overturned two of its three sections.
- Before asking for a ruling: my decision and exact method, the reasoning, the risk and what would change my mind, at most one alternative. A threshold needs a derivation. For threshold-type choices I am unsure of, consult Codex and Fable first.

## 5 Fixed structure of a dispatch

1. Title; then the tier line and the Action line (research-core §1); written at (check the clock first); recipient named as "the session that delivered `<its latest file>`".
2. Sending condition. Where approval is needed: "sending this dispatch constitutes approval". State permanent deletions separately.
3. Subagents and workflows are allowed in every executor session (the user's ruling of 2026-11-23 01:24; quota is sufficient). Do not write "no workflow skills, no subagents, no multi-agent orchestration" any more. Write instead: an agent's conclusion is not used directly; each point that enters a delivery is re-derived by a saved script with observed and expected values; the delivery carries a scope record of the agents' tool calls (count, tools, calls outside the named paths); agents are bound by rule 13 and by the server safety constraints like the main session. A session that used agents under an older dispatch that forbade them is not in breach.
4. Which sentence of the paper this work supports.
5. Basis: path and SHA of every bound file, verified by the executor's script, stop on mismatch. Read the bound scripts before writing constraints.
6. Scientific constraints (immutable), and only scientific ones: no truth read, numerics and criteria unchanged, registered counts equal.
7. Acceptance: the properties, the protected constraint and the must-fail case for each; the executor's acceptance plan (research-core §3). Name the failure modes to guard against.
8. Deliverables; "stop after delivery".
9. Authorisation: engineering problems are solved inside the constraints and logged afterwards; `nvidia-smi` first; do not touch other users' processes; no sudo; stop per the discipline's stop classes, and stop and ask when unsure whether a stop class is touched.
10. Check discipline: attach `DISCIPLINE_CURRENT` as named in ENVIRONMENT (v3 with its three notes until v4 is in force), by path and SHA-256.

When I was wrong, the dispatch opens with "Reviewer's error" and says which sentence was wrong and how.

For every executor, spell out scope, allowed files, the exact test list and the stop conditions, so the task is not widened.

## 6 One-shot steps (discipline rule 11)

One-shot: truth reads, sealing, positive predictions, pushes, permanent deletion, an unattended launch entry such as a training daemon. Not one-shot: a build that can be redone on the same host.

Sequence: the executor writes the script, freezes its SHA, rehearses on stand-ins with positive and negative cases whose expected results are fixed in advance, delivers the SHA and stops. The reviewer reads the script line by line and approves by SHA. The user confirms a permanent deletion. Only that script runs.

When reading the script:
- Paths are literals; no wildcard or variable in a removing line.
- A failed precondition stops; an exception counts as a refusal.
- What file decides "finished", and which disk it is written to. On 11-22 a training result line went to a /home that other users fill; a full disk would have marked a finished run as interrupted and restarted it.
- Whether anything existing is overwritten.
- How wide a temporarily relaxed tool is (a wrapper copy that matched by prefix).
- What the rehearsal replaced, where it stopped, what it did not cover. On 11-22 a rehearsal stopped one line before a fatal defect.
- Whether a check follows symlinks, and whether a probe runs before its guard.
- Whether a retry loop has an upper limit.

## 7 Standing boundaries to give executors

- Its own build or deploy script failing on a locator or syntax error before writing anything: continue under a new file name and report both runs. A failed check, test or comparison of the thing being delivered, or a failure after something was written: always stop.
- A failure of the executor's own harness (a self-check, a smoke test, a stand-in environment, a check script that cannot run) is not a failure of the thing checked. The executor settles it without a ruling when all four hold: the item judges only its own tooling; the cause is shown by a diagnostic that prints raw values (run on the target server when it is read-only, locally when it starts stand-in processes); the fix is a new file with the reason written first, nothing dropped from the comparison, one rerun, all outputs kept; the next delivery lists it. Two cases the first wording left out and executors had to stop for (11-23): a parser or judge script that mis-reads server output already saved to a file is the executor's own tool (fix it, expected values untouched, rerun once on the saved output, send nothing again); and rehearsal cases that judge a deliverable but fail because of the stand-in environment may be self-resolved when the deliverable's bytes and every case and expectation are unchanged, a raw-value diagnostic places the cause in the stand-in, the fix only moves the stand-in closer to a value measured read-only on the target server, and all cases are rerun. It still stops when the item touches a deliverable, remote state, truth, a registered number or a one-shot pre-send check, when the cause stays unknown, when the fix changes what an expectation means, or on a second failure. On 11-22 one line stopped twice in half an hour, on a grep locale and on a pgrep count its self-check had not printed, and each stop cost a ruling round.
- Every check an executor writes prints the observed value beside the expected one.
- Fault-injection tests: the expected failure file and category are written into the test before the run.
- "Byte-identical" tests: the exemption list is fixed before the run and confirmed by running the old package twice on the same input.
- A sealed file that was appended to or overwritten is not restored; save the as-sealed copy and say so.
- A temporarily relaxed tool is retired after use and kept as evidence.
- Check free space before writing on a disk other users write to.

## 8 Consultation packets and review dispatches

- Seal my own judgement, with a probability, in a file before sending. Give its SHA in the same message. Compare afterwards.
- When another session writes the packet, the sealed file sits in its own folder and the handoff names only its SHA, not its path. A handoff folder holds only what the receiving session should read at once: a session reads a whole folder in one loop. On 2026-11-23 the CL417 handoff folder also held the sealed judgement, and the new session read it before writing the packet (details in `research-gatekeeping-discipline`, section 1.1).
- Start from the quantity being asked about and trace its dependencies: which frozen readings it enters, how those were set, what premises earlier rounds were given, what independent reviews said. Describe documents from the documents. On 11-19 the user noted that packets were incomplete in nearly every round. The four causes I recorded: listing only the facts used in the current question; describing document state from memory; not checking the packet against itself; mistaking "neutral" for "sparse".
- Include the numbers the question needs. One round asked for matching by number of interventions and the packet did not give the counts.
- Add a question asking the reviewer to list missing facts. Attach a source list with SHAs.
- Neutral wording means no stated leaning; the present state, history and earlier review comments still go in. Do not add an exception of my own to a packet as if it were frozen text.
- A review that binds scripts includes their paths and SHAs.
- A cross-family check must be a different model family: Codex is GPT-family, so an independent re-check of Codex work goes to Claude Code or Fable, and the reverse.
- Heavy consultation is for scientific questions. Engineering gets one review of the final diff before a freeze.
- Review comments are screened before they become dispatches. Keep those that would waste a truth access, make a written number, line or reading disagree with the registration, or leave a check that cannot fail. The rest go on a "not doing" list. On 11-21 I turned two reviews (20 and 9 items) wholesale into supplements.

## 9 Science first, engineering bounded

- Engineering counts as zero research progress. Recorded cases: half a day patching read-only tools and reading WAL files until the user asked what we were doing; on 11-20 three review rounds on a desktop installer. Hand engineering to the executor inside the scientific constraints.
- Code that will run on the server is tested on the server. The split between server and local is in section 3 ("Where a test or diagnostic runs").
- Do not let a slow host hold up idle ones; say what can run elsewhere in the meantime.

## 10 Reply to the user

- Chinese, conclusion first, each judgement labelled verified / inferred / unverified.
- All pending dispatches in one list; each path and SHA together in one code block; say which button to press in the executor's prompt.
- Never end with "I will write it next". Write, commit, verify the SHA, then reply.
- Never write "sent" or "done" for something I have not checked.

## 10a Claims check before any commit (superseded by research-core §6 and `reviewer_tools/commit_gate.py`; the text below records why)

The rules above already said "an expectation I write is a claim about code and gets a file:line". I broke that rule again the same day it was written (E5 expectation in the morning, "three OK lines" in the evening). More sentences do not fix this; a step that cannot be skipped does.

Before a dispatch, ruling, release or correction is committed, I run one script over my own draft and keep its output next to the file as `CLAIMS_<file>.txt`:

1. Extract from the draft every line number citation, every count, every digest, every quoted output string and every "you must see / expect" sentence.
2. For each: print the cited source line(s) from the device, or run the condition on the stored output, and print match / no match.
3. Any "no match", and any claim for which I cannot name a source, is fixed or removed before commit.
4. The reply to the user states the number of claims checked and where the claims file is.

A file without its claims file is not handed to the user. This is in addition to, not instead of, reading the bound scripts.

When a condition of mine turns out wrong after sending: the correction opens with "Reviewer's error", says the expectation is changed after output was seen, and may only make the judgement stricter or equal, never looser, without the user's ruling.

## 11 Commit

Write to `/mnt/user-data/outputs/clNNN/`, commit with `device_commit_files` to `D:\Codex\2026-10-23\task-5\clNNN_<name>\`, then run `sha256sum` on the device. A re-commit of an edited file needs `force` and a fresh comparison; stale bytes were left on the device several times on 11-20 and once on 11-22. A first commit can also land an earlier draft: on 2026-11-23 the first commit of a new file wrote a 7,169-byte draft while the local file was 7,301 bytes, and only the device digest showed it. Compare size and digest after every commit, the first included; after a late edit wait a few seconds before committing. The ledger entry that names the file's digest is written after the final device comparison, not before: an entry written early carried a digest that changed minutes later and needed a correction entry. A "finalised at" time added during a late edit is read from the clock like any other (I wrote 11:08 at 11:06). The task number is the largest `clNNN` under T5 plus one.