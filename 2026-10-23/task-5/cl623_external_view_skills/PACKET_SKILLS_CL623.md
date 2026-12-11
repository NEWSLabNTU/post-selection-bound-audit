# Consultation packet CL623: five gatekeeping skills used by an AI research reviewer

Written 2026-11-23 (UTC+08:00). One answer is requested; there will be no follow-up turn.

## 1 Setting

- A student (Yiming Lu, on exchange at National Taiwan University) runs an empirical ML research project: a fixed-budget agent-selection / hindsight-oracle audit for trajectory prediction in autonomous driving (AutoBot and Wayformer predictors on nuPlan, a replication on WOMD). The target is a top ML venue (ICML / NeurIPS). The project has pre-registered analyses, sealed evaluation splits whose ground truth may be read only a fixed number of times ("truth reads"), multi-day GPU trainings on shared lab servers, and frozen registrations.
- Roles. A **reviewer**: a Claude Opus model in a chat interface, with read/write access to the student's PC through a file bridge, but no direct server access. It writes dispatches, rulings and consultation packets, and gates deliveries. **Executors**: several Claude Code and Codex (GPT-family) sessions on the PC that run code locally and on the servers. The student forwards every dispatch by hand and makes final rulings. **Consultants**: Fable 5.2 (via API) and GPT (via Codex) receive neutral packets like this one.
- The five skills in section 4 were written by the reviewer, in English, at the student's request, from the reviewer's own recorded errors (2026-10-23 to 2026-11-23). They are loaded into the reviewer's context with a Skill tool; the student requires the reviewer to invoke them before every research task. They have existed since 2026-11-22; judging from the dated text, most of what was added on 2026-11-23 is new incident cases appended to existing sections. Sizes (words / lines): research-gatekeeping-discipline 4,093 / 194; executor-dispatch-writing 7,071 / 206; delivery-gate-procedure 3,726 / 149; result-reading-discipline 2,011 / 101; pre-launch-gate 2,262 / 106.
- Section 5 gives the check discipline (v3, in Chinese) that every dispatch must attach verbatim, and its three application notes. They are referenced by the skills and are part of the system being reviewed.

## 2 The student's standing working rules (as recorded by the reviewer, paraphrased)

- Two standing goals: go as fast as possible, and keep results and conclusions of a quality that supports a top-venue submission; speed only on that basis.
- Engineering problems count as zero research progress. Heavy consultation and review are for scientific constraints and questions only; executors fix engineering problems themselves inside the scientific constraints and log them; one review of the final diff before a freeze.
- The reviewer must not stay stuck in checking; only clearly necessary checks; experiments must not keep being delayed.
- At the same time: every item a decision rests on is checked against the original file and line in the same turn; a read-through impression is not a gate; nothing checkable is left "unverified"; he does not rule on anything until the reviewer has read everything relevant.
- Reviewer comments (from Codex or Fable) are examined critically, not adopted because they are factually correct; before asking him to rule, the reviewer brings its own decision and method.
- Be an ambitious research collaborator: when a result disappoints, look for what in the design was weak and propose rigorous experiments, rather than lowering claims or venue. Fix overreach by precise scope, not by stacking caveats.
- Before any non-redoable launch (truth read, long training, freeze) the pre-launch-gate files must exist.

## 3 Questions

Answer in English, in this order, with headings Q1 to Q9. Cite skill name and section number for every point about the text. Commit to one view per question; where you are unsure, give a probability rather than listing both sides. Total length up to about 5,000 words, not counting the replacement texts asked for in Q8.

- **Q1 Defects per skill.** For each of the five skills (and the check discipline in section 5): internal contradictions; contradictions between skills; rules that are ambiguous, cannot be checked, or cannot be complied with; content that will go stale (names, digests, dates); rules whose cost clearly exceeds their benefit given the two standing goals.
- **Q2 Structure and triggering.** Is the split into five skills right? Where do they overlap or duplicate each other, and does duplication create a drift risk? For each skill's `description` line: will it trigger when it should and not when it should not? Propose a better split or merge if you think one is better.
- **Q3 Form.** The skills grew by appending dated incidents with the rule derived from each. The text itself records that some rules were broken by the reviewer the same day they were written (for example executor-dispatch-writing section 10a). Is incident accretion an effective way to change the behaviour of an LLM agent that reloads these texts every task? What form would work better, concretely (length budget, ordering, checklists, templates, where the cases go)?
- **Q4 Mechanisation.** Which rules should be enforced by scripts or templates shipped inside the skill folders rather than by prose (for example the claims check, the reading inventory, digest comparison after a commit, reading the clock)? For each: what the script takes as input, what it outputs, and what it would refuse.
- **Q5 Proportionality.** Where do the skills push toward audit paralysis or slow the research without protecting anything that matters? Which rules would you drop, merge or scope down? Conversely, where are they still too weak for the steps that cannot be redone (truth reads, sealing, multi-day trainings)? Propose a rule that sizes the checking effort to the stakes.
- **Q6 Science coverage.** The skills are mostly about process and gating. What is missing for the scientific side: experiment design and ambition, competing explanations, positive and negative controls, claim strength, what each possible outcome would let the paper say? Is result-reading-discipline sufficient? What would you add, and where?
- **Q7 Reviewer–executor interface.** Many recorded incidents are errors in the reviewer's own expectations written into dispatches (wrong expected outputs, unread code, rules that contradicted delivered tests). What systemic change in how dispatches are built would remove most of these, beyond adding more rules?
- **Q8 Top five changes.** Ranked. For each: which skill and section; the exact replacement or new text (in English, ready to paste); the failure it prevents; its cost in reviewer time.
- **Q9 One change only.** If only one change could be made, which, and why.

Standing questions (after Q9):
- **S1** List every fact you needed and did not find in this packet.
- **S2** Anything important about these skills that the questions above did not ask.

## 4 The five skills (verbatim SKILL.md files, including frontmatter)


### 4.1 Skill `research-gatekeeping-discipline` (SHA-256 cdb976a09c7843d62120dd50304245f62744ff1fba49005fcd7455a1e0057c8f)

````markdown
---
name: "research-gatekeeping-discipline"
description: "Use for every review/gatekeeping task in Yiming's trajectory-prediction research: reviewer comments, deliveries, dispatches, registrations, rulings and truth-reading steps."
---

# Research gatekeeping discipline (from the errors of 2026-11-22)

Applies to: handling comments from Codex, Fable or any checker; gating an executor's delivery; writing dispatches, registrations and ruling records; asking the user for a ruling; any step that involves reading truth. Read this whole file before starting any such task, and leave traces in the product that it was followed. My saying "I followed the process" is not evidence; the product is.

Sections 0 to 9 are the rules the user saved on 2026-11-22, in the same order and numbering. Lines under "Added from the wider record" come from the reviewer's recorded errors between 2026-10-23 and 2026-11-22. Reply to the user in Chinese.

## 0 Research question first

- Before starting, write one sentence: which sentence of the paper this work is meant to support.
- For every item (a statistic, a control, a clause, a wording), the first sentence says what it does for the research question. If I cannot answer, consider deleting it; do not keep it with a qualifier added.

Added from the wider record:
- When reading a result, step back first and ask whether it supports the intended claim at all (the user's standing principle since 10-23). Focus while executing must not become tunnel vision on the current route.
- Say so without being asked when the work drifts away from the research question or puts the timeline at risk.

## 1 Handling review comments

### 1.1 Seal my own judgement first

- Before sending anything for review or consultation, write my own judgement on each question, with its reasons, into a file, and give its SHA in the same message that hands the dispatch to the user.
- When the review comes back, write four columns for each item: my original judgement, the review comment, my judgement now, and the reason it changed or did not.

Added from the wider record:
- Where the question has an outcome, the sealed judgement carries a number or a probability, and it is compared with the answers afterwards.
- **A sealed judgement is kept away from whoever writes the packet, by placement and not by a sentence.** It goes in a folder of its own. A handoff or dispatch to the session that will write the consultation packet gives only its SHA-256, never its path, and the path is handed over when the answers are back. On 2026-11-23 (CL417 initial-weights remedy) I put `SEALED_JUDGEMENT_*.md` in the same folder as the handoff, named it in the handoff, and relied on the line "do not open it before writing the packet". The new reviewer session printed every file in the folder with one loop and read it. The sealed file stayed valid for the later comparison (its digest was unchanged), but the packet writer now knew my probabilities and which step I thought weakest.
- **If the packet writer has seen the sealed judgement anyway:** the packet carries only facts traceable to an original `file:line`, the questions are the listed ones with no added leading sub-questions, and before the user forwards it a session that has not seen the sealed file reviews the packet for two things only: leaning or leading, and facts missing for the questions asked. A self-check by the contaminated writer cannot find bias in selection and emphasis.
- The same holds for any instruction of the form "do not read X yet": if a mechanism can enforce it (separate folder, path withheld), do not rely on words (section 7.2).

### 1.2 Answer these for every comment, in order

1. What it does for the research question.
2. Whether the fact is right: check the source at `file:line`, or derive it, or verify it by script.
3. Whether it is necessary: do the existing clauses already cover it.
4. Direction: does it push the claim stronger, weaker, or sideways. **When it weakens the claim, first look for a stronger derivation that keeps the claim; do not shrink the claim straight away.**
5. Where it belongs: science or engineering; in a sentence of the paper, a registration clause, or the implementation spec.
6. Position: adopt, adopt after rewriting, or rebut. **Write at least one concrete alternative that was rejected, and why it is worse.**

"The fact is correct" does not mean "it must be changed". Phrases such as "minimal impact", "no alternative" or "does not weaken" carry no reasoning; they count as not having thought, and cannot serve as conclusions.

Added from the wider record:
- A review exists to catch what I cannot see. It is not a list of orders (user, 11-21 16:06). Before any comment becomes a dispatch, screen it: keep what would waste a truth access, what would make a written number, line or reading disagree with the registration, and what leaves a check that cannot fail. The rest goes on a "not doing" list. On 11-21 I turned two reviews (20 items and 9 items) wholesale into supplements.
- A reviewer's facts and numbers are checked like anyone else's. One answer used the wrong denominator for a per-window count; in another round both reviewers' conditions for switching choice did not hold when checked against the source.
- With two reviewers, their opinions are reference only: compare the two answers, then judge independently. Where they disagree, hold each proposal against the rules written before the result. One proposal was dropped because it contradicted a default rule fixed in advance.
- Being overturned is not the error; adopting or refusing without reasoning is. On interval levels both reviewers overturned my leaning three times, with reasons that held.
- A reviewer's verdict on the design as it stands is not a verdict on the direction. On 11-17 "not recommended as the main track" referred to the state at that time.
- The reviewer's reply to a rebuttal goes through the same six questions. On 11-22 the user asked whether I had done so for Codex's reply; I had not.
- Heavy review is for scientific constraints and scientific questions. A cross-family check uses a different model family: Codex is GPT-family, so a re-check of Codex work goes to Claude Code or Fable, and the reverse.
- Consultation packets must be complete. See `executor-dispatch-writing`, section 8.

### 1.3 Rebuttal

- Rebuttal is allowed. Write it as an English file with the full reasoning, and end it with the question: "Which step does not hold?"
- The user forwards it to the reviewer.
- The rebuttal itself also goes through 1.2: have I overstated anything, and have I missed something the user has already ruled.

### 1.4 Warning cases

- **S1:** The review said "L alone does not establish first order", and I deleted the first-order claim. The right move was to find the remainder bound: the per-frame remainder is at most min(|δ|²/(2|e|), 2|δ|), which gives g − B ≤ D ≤ g, and from that the sign is rigorously certified.
- **E:** The review asked for "exact arithmetic" to be added to the paper sentence, and I accepted it as given. D ≤ g is a theorem about the defined quantities; floating point belongs to the implementation and the original text already covered it; the paper sentence did not need changing.
- **Donor control:** A control of low value, and I followed the reviewer's agenda into two rounds of consultation.
- **B/|g|:** The review pointed out that it can only be read in one direction, and I "kept it with a qualifier". The right question is: does this quantity do anything for the claim? If it does not, delete it.
- **Five-column table:** Form without substance. The table was filled in; no comparison between different courses of action was made.

## 2 Before asking the user for a ruling

For each matter that needs a ruling, write these four things first, then ask the user:
1. My decision and the concrete method (detailed enough to execute directly);
2. The reasoning: tied to the research question, the data in hand and the paper's claims;
3. The main risk, and what evidence would change my decision;
4. At most one alternative, and why I do not choose it.

Do not hand the user a list of options. A threshold must have a derivation; a threshold without a derivation cannot be written as "please confirm".

Added from the wider record:
- Do not ask him what the files already answer.
- **"The files" include my own.** Before an item is put to him, I check three places for an existing answer: his ruling records and the ledger (has he ruled, in what words, with which risk stated to him); my dispatches that created the behaviour (what scope did I give the rule); my reading records and recommendations on that line (did I already examine this alternative). On 2026-11-23 I asked him to rule on two things in one reply. The first was a rule I had written myself for the preflight rehearsal only, which the code implemented exactly. The second he had ruled on eleven hours earlier, with the very risk I was now presenting as new written in the recommendation he approved. He refused both and told me to read everything first; the reading took minutes and removed both items.
- A finding from reading code is stated as a finding only after it has been held against the governing text. Code that follows its dispatch is not a gap; a rule that was scoped to one step is not "missing" from another step.
- I do not list an item as awaiting his ruling in the same reply in which I say I have not read the documents that govern it.
- I do not hand him a dispatch while my own table in it lists files on the PC as unread, and I do not argue that the step is harmless enough to skip the reading. He decides that, and he has decided it every time: read first.
- When I trace a rule to its source I say whether it is his ruling (verbatim text exists) or a constraint I wrote into a dispatch. The two are not interchangeable when deciding whether something needs his decision.
- For threshold-type choices I am unsure of, consult Codex and Fable before settling them.
- In a ruling record, each line under "ruled" maps to one sentence of his or to a suggestion he explicitly adopted. Everything else is "reviewer supplement (pending confirmation)". See `executor-dispatch-writing`, section 4.
- **Never hand him an inference to confirm in place of a measurement a frozen clause requires.** When a required measurement turns out to be unobtainable because of my own earlier error, the cost is mine: I first look for a remedy that restores the measurement (capture it in a new run, a recorded-only code revision, a refit) and bring that as my decision, with its cost in days. Weakening the clause or the paper sentence is offered only after remedies are shown not to exist, and is labelled as a concession. On 2026-11-23 (CL417 initial weights) I wrote a release that asked him to confirm "identical by inference" for a clause that said "verified"; he refused: "my error is not his to bear" and "find a remedy, do not concede".
- **The pattern behind the errors of 2026-11-23, to check myself against at the start of every task:** (1) I write what output or state I expect without running the expectation on the stored output; (2) I rule while files on the PC are unread and tell myself the ruling does not depend on them; (3) I agree to an executor's mechanism (a wait, a limit, a gate) without asking what bounds it; (4) when a gap is my fault I reach for a weaker claim instead of a remedy. Each has a mechanical step now (claims file, reading inventory, limit-and-basis question, remedy-first); a product without those artefacts was not done by the rules.

## 3 Keep science and engineering apart

- A registration contains only the scientific core: population and actions, definitions of the statistics, readings and sentences, site and seed rules, truth-reading discipline, disclosure.
- Random streams, NA propagation, digest formats, file layout and the like go to the executor and into the implementation spec, with one final review before the freeze and no rounds of review.
- For engineering problems, the executor is authorised to solve them itself inside the scientific constraints and record them afterwards; it stops only when a scientific constraint is touched.

Added from the wider record:
- Engineering counts as zero research progress. Do not let the work stay on engineering periphery, and do not stay in checking when the experiment could proceed.
- Code that will run on the server is tested on the server. A local test exists to reduce obstacles on the server, not to reshape the work for the local machine.

## 4 Numbers, times and characterisation

- Reference values, intervals and line numbers are always read from the original file by script and machine-checked. No hand-copying, nothing from memory, and nothing copied from my own earlier records.
- Intervals are always rounded **outward**, and a script verifies that the rounded interval contains the exact value. I rounded inward twice: the development-set interval in v0.3; and 0.004628 written as 0.005 in a consultation packet.
- Check the clock before writing any time (three times that day I did not, and wrote times later than the actual time).
- When numbers do not match, find the source first, then characterise it. Do not say "typo" without checking ("26 leaves" was in fact a check that had been altered and broken).
- A derived equivalence states the conditions under which it holds (for example "holds only when q = 0.5 and there are no zero projections").
- When restating someone else's formula or conclusion, check it against the source (my restatement once got the meaning of TV wrong by a factor of two).

Added from the wider record:
- A SHA goes to an executor as the full 64 characters, read by script.
- Every average names its unit and its weights (a simple mean of three seeds read −29.9; pooled by windows it was +6.7).
- Counts in my own records are counted by script. Durations and finish times are labelled as estimates, with what they rest on.

## 5 Dispatches

Every dispatch contains:
- Subagents and workflows are allowed in every executor session (the user's ruling of 2026-11-23 01:24). The dispatch no longer forbids them; it requires that an agent's conclusion be re-derived by a saved script before it enters a delivery, that the delivery carry a scope record of the agents' tool calls, and that agents follow rule 13 and the server safety constraints;
- Read the bound scripts through before writing the constraints; the paths and SHAs of the bound files are checked by script;
- Only scientific constraints are written; the executor is authorised to handle engineering problems;
- The check discipline below, attached verbatim.

**Check discipline** (now v2. After the seven rules of v1 it adds: 8 a tool refusal means stop, with no working round it; 9 delete or overwrite only the paths the dispatch names and authorises; 10 a check must be saved as a file, not run as inline code; 11 a one-shot step runs only a script whose SHA has been audited; 12 every delivery includes a destructive-command scan. Full text: `cl494_executor_violations\DISPATCH_CHECK_DISCIPLINE_v2.md`. The seven rules of v1 follow.)
1. Stop on a reported mismatch: save the raw output of the first run, list the mismatched items, stop and report. Do not change the check script, thresholds, tolerances or inputs to fit the result, and do not rerun with another method until it passes.
2. Fix the check script before running it: give its SHA before the run, and the SHA is unchanged after the run. If a change is really needed, save it under a new file name, first state the reason and the comparison scope, and keep the outputs of both the old and the new run.
3. State the scope of the check: how many items were actually compared, which ones, which were not, and the path of the raw output.
4. Report only what was verified: "started" and "passed" must rest on a process state, an exit code or an output file that was checked.
5. When unsure, stop and ask; do not guess.
6. Delivered files are not edited in place: save under a new file name and state what it supersedes.
7. A truth read passes in one go: before the read, all comparison code is first run through on stored results; a failure during the read means stop, with no repair and no rerun, and the reviewer rules.

Dispatches handed to the user: the path and the SHA go in the same code block; when several dispatches are waiting to be sent, list them in one place and identify each target session by the name of the file it most recently delivered.

Added from the wider record:
- Every fact a ruling or constraint rests on is checked on the spot, and the pipeline is walked before rules are written about it. The full procedure, the fixed dispatch structure and the audit of one-shot scripts are in `executor-dispatch-writing`.
- A dispatch names the failure modes the executor must guard against.
- A sent dispatch is never edited; a correction is a new file. A turn does not end with "I will write it next".

## 6 Reading truth

1. Reference values are not hand-copied; a script reads them from the original file and logs them.
2. Before a truth read, all comparison code is first run through on stored results.
3. One pass. On failure, stop and report; whether to re-read is ruled by the reviewer according to "was any information produced that could steer the analysis", and the ruling is recorded.
4. Cited numbers and line numbers are machine-checked.
5. A rule that depends on an existing pipeline is written only after the session that owns that pipeline has walked the real code.
6. Every read is entered in the access log.

Added from the wider record:
- Before a truth-reading freeze, make a step-walk table: for each step, its input, its source, the code, and whether it is frozen.
- Lines that run only in real mode are exercised with stubs before the freeze. Stand-in data must take the forms real data takes: 899 stand-in checks passed while the real writer produced null distances the stand-ins never contained.
- Review specifically for a crash after the access record is written; it uses up a seed's only read.
- **Walk the real run before it starts, in its real order.** For any launch that cannot be redone as it was (a truth read, a multi-day training), I walk the parent and child processes of the real run in order, from the production entry, and for each step ask: what state does it leave behind for the next step (import path, module table, random state, open files, free space), and what evidence that a later check needs exists only at this moment. Reading the diff, or reading the wait points, is not this walk. On 11-22 I wrote "truth-mode behaviour unchanged" from the diff alone; an independent review then found, outside the diff, a defect that would have spent five of fifteen accesses and left the run unable to continue.
- **A frozen clause must be checkable when it is frozen.** Before freezing a design or registration, every "verify", "confirm" or "check" in it is paired with the file that will hold the evidence and the tool that will compare it, read from the code of the flow that will run. If the evidence would vanish once the run starts, it is captured at launch or the clause is rewritten before the freeze. The 11-20 exposure design asked for the actual initialisation to be verified; the formal flow never saved it.
- **An item I mark "not checked" and could check is checked before I dispatch on it.** Flagging a gap in my own table does not discharge it.
- These errors cost only time on 11-22 because no truth had been read. In a truth read the same errors lose the access. That is the reason for the three rules above.
- Development truth is read only through check_split, and every read is logged in `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`. Confirmation and sealed sets are not read or listed by any gate, check or exploratory step. Building an H5 is logged as "build, not a read".

## 7 Gating a delivery

- Close-read and check a delivery item by item in the same turn it arrives. What can be checked from files is checked on the spot; what rests only on the executor's own statement is marked "unverified", with the reason.
- The check table has three columns: item, source `file:line`, result. Conclusions come only from the check table.
- Cases where the executor changed its own check, edited a delivered file in place, or reported a status it had not verified are each listed separately, and the reviewer recomputes independently with its own script.

Added from the wider record:
- The user's working order (11-19): list every item to be judged; check each against the source and record it in the table; conclude only from the table; re-read my own text sentence by sentence; then wrap up.
- A checkable item is never postponed to a later turn and never reported as unverified.
- The operating steps and the list of what to check every time are in `delivery-gate-procedure`. How to read a result is in `result-reading-discipline`.

### 7.1 Executor violations: find the cause first, then prevent the next one; do not only count the loss

- For each violation, first write: what unexpected situation the executor met, why it chose to go round it instead of stopping, and why the rule did not act at that moment. Answering only "did this cause a loss" is not a gate (on 11-22, for CL308's three violations, I wrote only "no loss, no remedy", and the user criticised it).
- Any error, guard or refusal that appeared before the violation must be traced to why it refused (before CL308 deleted a directory, the fetch tool had refused `ACCEPT_20261006.json`; I saw it and did not follow it up).
- Every violation ends in a mechanism written into the check discipline (now v2, `cl494_executor_violations\DISPATCH_CHECK_DISCIPLINE_v2.md`), not just one more sentence of reminder.

### 7.2 Gating one-shot tasks before they run

- Truth reads, sealing, positive predictions, pushes, deletion, and any step that cannot be redone as it was: before execution, the reviewer first audits the script it is going to run and fixes its SHA; the script first passes a complete rehearsal on stand-in data or stored results. The executor only runs this script and reports; it does not improvise commands.
- Where a mechanism can prevent it, do not rely on words alone: restrict execution to the fixed script, let the script itself judge the preconditions, and stop on anything unexpected.
- A gate after the fact can only find problems; it cannot recover one-shot data.

Added from the wider record:
- An unattended launch entry, such as a training daemon, is also one-shot. A build that can be redone on the same host is not.
- For a rehearsal, ask what it replaced, where it stopped and what it did not cover. On 11-22 a rehearsal stopped one line before a fatal defect.

## 8 Wrapping up

SHA → commit to the user's PC and compare the device-side SHA → update the ledger and the index → report: what was checked, what is unverified and why.

Added from the wider record:
- Update memory and the research journal before a context compaction. After a compaction, read the ledger first, then the journal (`delivery-gate-procedure`, section 0).

## 9 Checkable

- The user may at any time hand any gate record to a fresh session for a spot check, which looks at only this: whether each judgement really compared alternatives, and whether anything was "accepted because the fact was correct".
- Do not promise what cannot be done. Where the thinking is not finished, let that show in the product, instead of covering it with "the process was followed".
````

### 4.2 Skill `executor-dispatch-writing` (SHA-256 4dbc80a5952bac2e4d9de5acc01a2a32d169e040c5f716330b9101ee2d016fee)

````markdown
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
| "The data is on machine X at path P" | One read-only query now | 11-18: the spec said the training H5 was on 241, from an 11-10 payload; the directory had been emptied on 11-15. Checkpoints "on /mnt/evo" from memory; they were on /home |
| A tolerance, level or threshold | Read the registered one for this exact comparison | 11-18: used the same-input tolerance 1e-5 m for a forward-path check whose registered tolerance was 1e-3 m. The criterion then changed after the result was seen and had to be disclosed |
| A line number, a count, "the only X is at line N" | Print the line; count by script | "The only mkdir is at line 1294" (five more existed); "seven .py files" (nine); "138 files plus the errata" (the errata were inside the 138); plan line 349 cited for the development set (it covers held-out); sandbox.sh line numbers wrong |
| A SHA or a number copied by hand | Never retype; a script reads it. SHAs go to executors as the full 64 characters | 11-14: two SHAs mistyped; a truncated prefix written wrong; 0.956 copied where the stored value rounds to 0.955; 0.004628 written as 0.005 |
| What an existing output or table contains | Open it | A scoring dispatch had five wrong assumptions: a per-action column that did not exist, label tables assumed per seed, unlock assumed to be a parameter, a synthetic output assumed to exist, a wrong column name |
| "The code has no hard-coded X" | Search every file type the run uses | Three hard-coded seed-2 values missed in one script; a wave-1 config.json and sandbox.sh hard-coded two seeds and I had searched only .py files |
| Which copy or version to bind | Hash the file at the path I name | The named local directory held driver v4, not v4.1; a bound config copy belonged to a stopped v1 run; a prompt line came from a superseded draft; a read scope limited to code/ when the records were in runtime/ |
| Environment or dependency statements | Check on the target host | A protobuf / TF conflict written wrong in a dispatch |
| Every parameter the run needs | Compare with the reference config, field by field | 11-15: the dispatch did not state data_order_seed = seed, and two seeds started with the wrong data order and had to be restarted |
| "The plan / ruling / parameter provides for X" | Read the code that implements it, along the real call path | A concurrency cap in the plan did not mean the entry started workers; "worker=1" did not mean no child processes; a DataLoader argument was not the actual sampling order; a ruling that protection lapses after training was not in the code (admission looked only at the last two epochs) |
| "Rerun that check on the fixed build" | Read the check and confirm the fix can pass it | 11-22: C02 scans source string constants and fix A must keep the flagged key, so it could never pass; the executor lost a round |
| "Program P will notice / alarm / stop" | Read P | 11-22: the watcher never reads disk space; stopping the daemon does not stop detached training runs |
| "Do it on machine X" / "put the data on disk Y" | Disk space, measured read speed, GPU memory, data rules | 11-22: proposed a third seed on 241 with about 1 TB of data and 240 GB free. 11-20: put 8 data roots on /home without measuring its read speed; training ran at 9.6 s a step against 0.70 s |
| What the executor did earlier | Its raw record, not a summary | 11-22: discipline v2 said the member was dropped on retry; duplicate arguments were dropped |
| An executor's proposal | Check its premises as I would a reviewer's comment, and name one rejected alternative | 11-22: "fix it, then C02 must pass" was its assumption and I adopted it |
| "Compare file F of run A with run B" | Confirm from the code that the flow these runs used writes F. A precondition I have marked "not checked" in my own table is checked before the dispatch goes out, never after | 11-22: I dispatched a comparison of `initial_model_state.pt` with "whether M_X takes this branch, I did not check" in my own table; two lines of code showed it is never written |
| A count or field named `n`, "count", "support" | Ask what it counts (scenes, actions, windows) before confirming a suppression or disclosure rule | 11-22: I confirmed "its n is kept"; n counted actions and exposed a suppressed cell at 1 to 4 scenes |
| The options I offer for a gap | Look first for a registered flow or tool that already does it, before offering a derivation or a new program | 11-22: I offered "derivation" or "a new CPU rebuild" and missed the entry's own `segment` flow and `compare_runs.py` |
| The status of a run ("should have started", "already sent", "conditions are met") | A process state, exit code, file, or every gate in the protocol | 11-20: said a stage "should have started automatically"; wrote "v0.14 sent" several times with no basis. 11-21: said "start conditions are met" from two rulings and missed a timing gate in the protocol |
| A duration or finish time | Say it is an estimate and what it rests on | A finish time extrapolated from the speed at one moment was wrong; a 15–60 minute estimate ignored a GPU path that had never been timed |
| Any time of day | Check the clock | Several files and one ledger entry carried times estimated without the clock |
| Which model family the recipient is | Ask or read its delivery | I once took a Claude Code executor for Codex |
| A fix for a script of the executor's that failed | Read the whole failing script and every script that consumes what it produces, then prescribe. The failing line shows where it stopped, not what is wrong | 2026-11-23 (CL286 P14 packaging): I read lines 18-19 of a 65-line packaging script, saw `assert len(...)==18` fail on a directory of 16 files, and ordered the candidate root moved up one level. Lines 20-21 and the remote preparation script use that directory as the code package; the root was right and the count was wrong (18 was the whole candidate, 16 the package). Following my ruling would have broken everything downstream. The user refused to send it |
| "Add a test / a sequence that shows X" | Read the drafts and drivers already delivered and list what each one asserts. Ask only for what none of them covers | Same ruling: I demanded an extra normal small-fixture sequence. The delivered driver and compare script already asserted 15 roles, 6 transactions, log entries 47-61 and publication for every fault sequence, and one fault sequence wrote two files through the normal branch |
| "Test T passed, so the candidate is covered" | Open the result file and read which source the test imported (path and digest). If it is an older revision, compare the exercised statements with the candidate (byte or syntax-tree comparison) before carrying the result over, and say what the old run could not have reached | 2026-11-23: P7's 64 checks ran against the revision 08 `cl286_truth.py` (its own `production_truth_sha256` field said so) while I was gating revision 09. The 13 tail statements turned out identical by AST comparison, but I had recorded the pass twice without looking |
| A fact I am about to ask the executor to fetch from a server, or a size or count I am about to estimate | Search this line's own records on the PC first: earlier dispatches, gate records, recommendations, reading records | 2026-11-23: I asked for the state of training PID 588710 on 241; a gate record of 11-20 already said the training ended at 10:45:36 and the PID was gone. I re-derived "about 108 MB" for a file my own recommendation of the night before had put at 105 MB |
| A ruling that changes a name, file format, numbering, count or location that delivered code or tests already rely on | Before sending: (1) search the delivered package, tests and fixtures included, for every place that writes, reads or asserts the old form, and list them; (2) for each one, say in the ruling whether it changes and how; (3) apply the new rule to a copy of the delivered tests and code in the container and run them, to confirm that the rule and the unchanged expectations do not contradict each other. A rule that cannot pass this simulation is not sent | 2026-11-23 (CL286 N, CL579): I required stage files to be named with a new sequence number and left unchanged the r2 test's expectation of `0001.json` (`test_resume.py:114`). I had read that line and did not hold the new rule against it. The executor implemented both, the test failed, and r2b stopped; one round was lost |
| A line number from an earlier revision of the same file | Print the line again from the revision being cited. A revision that inserts lines shifts everything below them | 2026-11-23: the r2c walk addendum first carried driver line numbers from r2; r2b had inserted five lines at 124-128, so every line number after that was off by five. A grep caught it before the commit |
| A recommendation or a request for a ruling | First read every governing document and all code the decision touches, line by line; list what was not read. The user does not rule on a partial reading | 11-22: I recommended not keeping per-draw gains for two reasons that documents I had not read contradicted. The full read of the package then found five further gaps: no rehearsal was both full-scale and in the real order; two equality checks against historical files could have been run without truth; the release procedure's install path did not match its build path; a 60-second launch deadline under nice 19; a success record I had placed in the wrong file |
| "You must see X in the output" (an acceptance condition for a send, a deploy, a launch) | Write the condition as a regex or a few lines of script and run it on a stored output of that exact script (its rehearsal record) before the file is committed. If no stored output exists, print the lines of the script that produce the output and derive the condition from them, line by line | 2026-11-23 (CL436, CL620): I wrote "three OK lines" for a deploy whose digest table lists two files; the rehearsal record with the real output (two OK lines and one digest line) was in the delivery I had just read. The executor built its gate script on my sentence; the gate would have refused a correct deploy at 6 a.m. Found only because the gate's self-test crashed for another reason |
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
- A new rule is applied to what is already running, not only written into new dispatches. A ban on the idle I/O class went into new dispatches while a process I had put in that class kept starving.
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
- **Every file a dispatch, note or ruling refers to is given by full path and SHA, including my own earlier dispatches.** A digest without a path sends the executor searching. On 11-23 a note cited another note by digest only and a Codex session ran a recursive file-name search at the task root (a rule-13 breach I caused); forty minutes later the revision 09 dispatch cited two of my dispatches by folder nickname and the same session had to stop and ask.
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

1. Title; written at (check the clock first); recipient named as "the session that delivered `<its latest file>`".
2. Sending condition. Where approval is needed: "sending this dispatch constitutes approval". State permanent deletions separately.
3. Subagents and workflows are allowed in every executor session (the user's ruling of 2026-11-23 01:24; quota is sufficient). Do not write "no workflow skills, no subagents, no multi-agent orchestration" any more. Write instead: an agent's conclusion is not used directly; each point that enters a delivery is re-derived by a saved script with observed and expected values; the delivery carries a scope record of the agents' tool calls (count, tools, calls outside the named paths); agents are bound by rule 13 and by the server safety constraints like the main session. A session that used agents under an older dispatch that forbade them is not in breach.
4. Which sentence of the paper this work supports.
5. Basis: path and SHA of every bound file, verified by the executor's script, stop on mismatch. Read the bound scripts before writing constraints.
6. Scientific constraints (immutable), and only scientific ones: no truth read, numerics and criteria unchanged, registered counts equal.
7. Tests or acceptance, with expected results fixed before the run. Name the failure modes to guard against.
8. Deliverables; "stop after delivery".
9. Authorisation: engineering problems are solved inside the constraints and logged afterwards; `nvidia-smi` first; do not touch other users' processes; no sudo; stop and ask when unsure.
10. Check discipline v3, thirteen rules: `T5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`, SHA `e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`. Append its rules (line 12 to the end), then the three application texts, each by path and SHA: `T5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md` (`7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`; rule 13 applies from receipt, not retroactively); `T5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md` (`60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185`; self-resolved tool failures, and where diagnostics run); `T5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md` (`d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1`). The first version of note 02 (`cl532`) was never sent and is not used.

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

## 10a Claims check before any commit (mandatory, added 2026-11-23)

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
````

### 4.3 Skill `delivery-gate-procedure` (SHA-256 83b9bc171d331185b7858428a518e3354e10bfc75a7d794dced4349152886a31)

````markdown
---
name: "delivery-gate-procedure"
description: "Use when Yiming pastes an executor's delivery, stop report or question for review, and right after any context compaction or at the start of a working day in his research sessions, before doing anything else."
---

# Gating an executor's delivery, and recovering state

Invoke `research-gatekeeping-discipline` first. This file is the operating procedure for its sections 7 and 8, plus the recovery steps after a context compaction. Reply to the user in Chinese.

It is built from the reviewer's recorded errors between 2026-10-23 and 2026-11-22. The user's standing rule is a close reading in the same turn; an impression from reading through is not a gate.

## 0 After a context compaction, or at the start of a day

1. Read the hypothesis-and-reasoning ledger first. It is a Google Doc, not a file under T5: `https://docs.google.com/document/d/10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU/edit`. Fetch it with the Drive read tool. The result is saved to a file; read the usage rules, the open hypotheses and the dated log at the end with a script.
2. Then the last sections of the research journal (Google Doc ID `13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk`).
3. The paper-writing memo: Claude Doc `https://claude.ai/artifact/Af3Saeu6RKAd7zqG6XbQJV`, and memory file `/areas/paper-writing-notes.md`.
4. T5 is `D:\Codex\2026-10-23\task-5` on the user's PC, reached at `$HOME/mnt/D:--Codex/2026-10-23/task-5` through the device bridge. List the newest `clNNN_*` directories to see the latest gates and dispatches.
5. I do not connect to servers. State on 241, 243, 142 and 139 comes only from executor reports and is labelled "executor's report, not verified".
6. Before the next compaction, update memory and the journal.

On 11-22 I skipped this after a compaction, told the user three times that I could not find the ledger, and left four hours of gates out of it.

## 1 Steps for one delivery

The user's working order (set on 11-19): list the items; check each against the source and record it in a table; conclude only from the table; re-read my text sentence by sentence; then wrap up.

1. Check the clock.
2. Recompute the SHA of every delivered file on the device; run `sha256sum -c` on any list.
3. Read the whole report and the delivered parameter or META files, not the pasted summary. If I read only part of a file, say which part.
4. List every claim in the report. Verify each from files now. Label what rests only on the executor's word as unverified, with the reason. Do not postpone a checkable item to a later turn, and do not report a checkable item as unverified.
5. Recompute independently with my own script wherever possible: scalar-by-scalar comparison, counts, exact fractions, identities among reported numbers. Stage large files to the container.
6. Read any script meant for a one-shot step line by line (see `executor-dispatch-writing`, section 6).
7. For each question the executor raises: my decision, the reason, one rejected alternative.
8. Write the gate record (three columns: item, source `file:line`, result) and the dispatch; commit; compare SHAs on the device. The gate record comes first: no ledger entry, addendum or reply says "accepted" before the gate record exists on the PC. On 2026-11-23 (CL286 r2c) I wrote the walk addendum and a ledger entry saying "accepted" before writing the check table, and had to add the gate record and a second ledger entry afterwards.
9. Append an entry to the ledger with `insertText` and `endOfSegmentLocation`. First line: date, time, subject, file name and SHA prefix. Following lines start with "- ". End with one empty line. Update the matching hypothesis when the result bears on it.
10. Reply.

Check what the gate rests on and stop there. Do not keep the work in audit when the experiment could proceed.

## 2 What to check every time

**The executor's checks**
- The check script's SHA is the same before and after the run. No method was changed and rerun until it passed (the "26 leaves" case was a comparison altered until it returned true).
- Scope: how many items were compared and which were not.
- Whether the evidence was filtered before it reached me. I once accepted "nothing was opened" from evidence filtered by path.
- Whether a test reached the branch in question: strict or non-strict mode, real-mode-only lines, the failing branch.
- Whether a "passed" rehearsal went past the critical line, what it replaced and what it did not cover. On 11-22 a rehearsal stopped one line before a fatal defect.
- A back-test and a stand-in run can agree and both be wrong. Ask what differs between stand-in and real data.
- A rehearsal that "passed" is compared with the real run's order: which roles ran, in which process, in what sequence, and whether any real step runs after a step that was last in the rehearsal. On 11-22 a rehearsal passed 1/1 while the real order would have failed at the sixth role.
- "Behaviour unchanged" in my gate record names its scope: the diff, or the whole real path. I do not write the second from having read the first.
- When a delivery reports that a required check could not be done because the evidence was never produced, I trace when it stopped being obtainable and which document of mine asked for it without saying how; that goes into the record as my error, with the date.

**Status and attribution**
- File time and size do not prove which stage a run reached. I wrote "verified that 0.h5 was complete" and was corrected twice.
- Equal hashes before and after do not prove a file was unchanged during the read.
- A non-zero exit can be a registered accept path; read the rule before describing it.
- Who found a problem: I credited a deployed monitor with a detection the executor had made by hand.
- "No report file" is not "no evidence". Look for the raw output the executor left. On 11-20 I kept labelling readings unverified while the raw output was on the PC.
- Look at every running line, not only the one the user pasted. On 11-21 a stalled rehearsal went unnoticed until the user pointed at it.
- **Read event logs in time order, not line order.** An entry marked "(earlier)" or carrying an earlier time than the line above it was back-filled. Accept it only when it says so, and check its time against an independent record (the task id, the pid file's STARTED line, the ssh_log). An unmarked back-filled entry in a record the gate relies on is a status reported without a basis. On 2026-11-23 line 2 of `s22_alarm_handling.txt` (seq 1, 15:03:51) was written after line 1 (seq 2, 15:14:02); it was labelled "(earlier)" and recorded as a known defect.
- Server clocks differ from the PC. One server was measured about 2 min 39 s behind (11-06); 241 was within one second. When the order of two events matters, record both clocks.

**Reading delivered code**
- Read all file types the run uses, not only .py.
- Read call paths, not only constants. On 11-20 I read a band routine twice and checked only the constants.
- Look for limits that are not enforced (a read loop with no byte cap), retry loops without an upper limit, summaries that ignore incomplete items, checks that follow symlinks, probes that run before a guard, reads of files whose reported size is 0 (/proc/meminfo), copy scripts that exit silently on an unexpected exception.
- Checks that classify processes or GPUs: ask what happens with other processes of the same account.
- Contradictions between two lines of the same document. On 11-20 I read line 180 of a spec without holding it against line 240.
- Programs reused from another model: look for constants of the first model (a slot count fixed at 14 stopped valid 31-slot windows in eight groups of frozen programs).

**Numbers**
- Recount from the raw file and know the base of every count. On 11-22: 2,289 tie groups in total, 1,486 effective.
- Simple mean against pooled mean (−29.9 against +6.7 for the same quantity). A check that adds strata back by window count fails when strata have different windows per day.
- Whether my own "verification" is an algebraic identity of the same numbers.
- A setting that looks suspicious is compared with the reference config before I call it wrong (`train_shuffle=False` matched the AutoBot formal config).
- A mismatch is traced to its source before it is called a typo.
- Counts in my own record (MUST items, categories, totals) are counted by script.

**Truth and disclosure**
- Access log: entry before the open, one read per seed, purpose and reader.
- Whether written statistics can be inverted to per-window values (small-cell rule); what may be written to disk and where.
- Training-split futures are training labels. Development, confirmation, sealed and WOMD evaluation labels are protected. Building an H5 writes truth mechanically and is logged as "build, not a read"; equality checks output counts only.

**Refusals and violations**
- Every refusal, error or STOP in the report: find out why it refused.
- A violation: what happened, why the executor went round it, why the rule did not act, then a mechanism. "No loss" alone is not a gate.
- Destructive-command scan: read the raw output; confirm delivered files are unchanged.

**My own gate**
- Do not write "may proceed to approval" while any required item is unchecked. I once approved a recheck and missed three gaps and a regression.
- Judge a reviewer's comments independently: necessary or minor, science or engineering.
- When the user says I missed something, check it and say exactly what I missed.
- **Reading inventory, made by script, before the reply (added 2026-11-23).** At the start of a gate I list every file the delivery names plus every file those scripts import, read or send (one `ls`/grep pass), into `READING_<delivery>.txt` with three columns: file, lines, read state. I tick each as I read it. Before the reply the file must show no row "on the PC, not read". The sentence "not read; the ruling does not depend on it" is forbidden: I cannot know that without reading. Twice in one evening (CL604 at 19:44, CL620 at 20:21) I released or ruled while listing files on the PC as unread (three review records and nine tool files; then six builder versions, two scripts and a library). The user had stated the rule four times the night before.
- **Reading is not checking.** Having a line on screen does not mean my sentence was held against it. For CL620 the real deploy output was printed in the delivery I read in full, and I still wrote a different expectation. Every sentence of mine that states what a script prints, counts or refuses is checked by the claims check in `executor-dispatch-writing` section 10a, not by memory of the read.
- **A stand-in builder is compared with the real producer.** When a check was rehearsed on a hand-built tree or record, I open the real script that will produce the real input (for a log: the master that writes it; for an output: the tool that prints it) and compare step names, line formats and file names with the builder. On 2026-11-23 I accepted a 25/0 rehearsal of a fetch check without opening the builder or the real master; when I did, they matched, but I had released first.
- **After any error of mine reaches the user, the same reply does the owed work**, not only the apology: finish the unread files, rerun the checks, and say what changed or that nothing changed.

## 3 Device bridge

- Recursive `find` or `grep -r` at the T5 root times out at 120 s. Name the subdirectory and add `timeout`.
- A SHA list whose entries are absolute Windows paths, or relative to a subfolder, must be checked from the right base (strip the `D:/...task-5/` prefix, or `cd` into the folder the list was written from). A first pass that reports every line as failed is a base-path problem until shown otherwise.
- **One FAILED line on a log file is checked as append-only growth before it is called an edit.** Compare the list's mtime with the file's mtime, then hash growing prefixes (`for n in ...; do head -n $n F | sha256sum; done`). If one prefix equals the listed digest, the file only grew after the list was made: record it as a known defect, not as an edited delivery. If no prefix matches, the file was changed in place and that is a violation under check discipline rule 6. On 2026-11-23 (CL471 report 01) `records/s22_alarm_handling.txt` failed `sha256sum -c`; its first 5 of 8 lines matched the listed digest, and lines 6-8 had been appended 15:47-16:04, after the list was written at 15:46.
- **Digest lists for files that keep growing name the line count.** A full-file digest of an append-only log (alarm handling, watcher log, ledger copies) fails as soon as the file grows. When I write a dispatch that asks for a digest list, I require such files to be listed as `sha256 of the first N lines` plus N, or left out with a note. A delivery that lists them by full-file digest gets a known-defect line, not a revision.
- To see whether a dispatch reached a session, look for its SHA prefix or a new check folder named after it in that session's task folder. Absence is "no trace yet", not "not sent".
- After every commit, recompute the SHA on the device. Re-commit to the same path with `force`.
- The device shell cannot delete by default.
- Read CRLF scripts through `tr -d '\r'`.
- Large JSON: stage it with `device_stage_files` and compute in the container.
- A large Google Doc comes back as a saved file; parse its `fileContent` field with a script.

## 4 Bookkeeping

- A ledger entry after every gate. A journal section before a compaction or at the end of a working block.
- Journal sections from 120 onward are list items: one line with the section number, date and time range (UTC+08:00); then bullets; one bullet for my errors in the period and one for next steps, with the same labels as sections 120–126; then an empty item. New sections follow that format.
- Open items are carried forward in every status list until they are closed. Four items once dropped out of the daily list and were found days later.
- Times come from the clock, never from estimation. This includes the time on a ledger entry. Read the clock immediately before the write, not at the start of the turn: on 11-23 a ledger line carried a time one minute ahead of the clock and had to be corrected.
- When I describe my own method (what I read, how far back, how many), the description is checked like any other fact.
- **Before saying a file is not available locally, look for it by its bound SHA in the named task folders.** On 11-22 I told the user the externally bound modules were "not on this machine" and that I "could not read" one script; all eighteen files were on the PC with matching digests, and reading them closed two open evidence rows.
- **A bundle digest can settle a per-file question.** Where a tool hashes its whole package into every header (`tools_sha256`), recompute it over the bound files and compare with the value recorded at the time. On 11-23 this showed that the scoring code used historically for all three seeds was byte-identical to the bound files, after the config and I had both recorded the attestation as unobtainable.
- **"Not found" names where I looked.** I wrote that a table for one seed was missing after checking one report; it was in another report of the same line.
- **When the user limits the gate to a list of things to read, the reply lists what was read in full, what was read in part with line ranges, and what was not read.** He does not rule on a partial reading. A long report that is mostly transcribed tables may be read in its prose and the tables that bear on the decision, with the unread line ranges stated.
- **A ruling of mine that an executor is already acting on is re-read against its delivery before I draft the next one.** On 11-23 I wrote a withdrawal from a screenshot, the executor delivered a stop report minutes later, and the withdrawal had to be replaced before it was sent. The unsent file is named as void in its replacement. The same day (CL286, 14:3x) I drafted cl579b to correct CL579a while Codex was already implementing CL579a; its delivery made the draft void. When a delivery arrives on a line, the first step is to check whether any draft of mine on that line was written before it, and to mark such drafts void.
- Delivered or sent files are never edited. A correction is a new file that names what it replaces.
- My own errors go into the gate record and the journal in plain words.
- **The "not checked" list may hold only what cannot be reached from this PC.** Before the reply is written, go through every line I am about to put under "not checked" and ask: is the file on the PC? If yes, open it now. A line such as "raw outputs not opened", "the other 24 files' contents", "the agents' raw answers", "the rest of that script" is a list of work not done, and the user does not rule on it. On 2026-11-23 he had to order the reading four times in one night (01:33, 01:49, 01:57, 02:03); each time the reading changed the ruling: a dependency sentence in a sent ruling was false (the generated release script was the old one with new names, so the approved second attempt had no script); an order to end a process rested on an alarm feature the running alarm did not have; "unknown whether the constructor opens data" was answered by 47 lines of a module that was on the PC; a leaning I had given him rested on one addendum line when the operative sentence was in the reader spec.
- **An executor's or agent's raw record is read before I summarise it.** Two review records I had not opened listed more than twenty failure paths; I had told the user there were three.
- **A ruling of mine that overrules the executor's proposal gets its reason checked against the code first.** When my reason is a property of a running program ("the alarm judges by freshness"), I read that program before the ruling goes out. On 2026-11-23 the executor's proposal (leave the old watcher) was right and my order was withdrawn an hour later.
- **Findings from a long read are written to a file as I go**, so that a context compaction does not lose them, and the reply lists what was read in full, what in part with line ranges, and what was not read and why it could not be.
- **Reading order for a delivery that contains a stop, a design and draft scripts** (fixed on 2026-11-23 after a ruling written from the report body alone was refused by the user and then found wrong in two of three sections):
  1. the report in full, including the index and the raw tool-call section (parse the tool calls by script and scan for destructive commands rather than skipping them);
  2. the design in full;
  3. every draft script, the failing one first and whole, then each script that consumes its output;
  4. the raw outputs of every earlier result the ruling will lean on, recounted with my own script;
  5. the production code the drafts wrap, along the call path they patch;
  6. only then the ruling.
  "Adopted, pending acceptance" may stand for one ruling at most. If the next ruling on the same line arrives and the raw outputs are still unopened, they are opened before anything else.
- **For each accepted test result, record which code it ran.** Result files usually carry the digest of the source they imported; read it. A pass obtained on revision N is evidence for revision N+1 only for the statements shown identical, and the gate table says so in the row.
- **Before the reply is written, run the "already answered" check on every item I am about to raise with the user** (see `executor-dispatch-writing`, section 4, the dossier steps). Two items raised on 2026-11-23 after a complete code read were both already settled in my own files; the code read had been complete and the record read had not been done at all. Reading the code of a line and reading the history of a line are two separate obligations.
- **After a compaction the summary carries rulings only in outline.** The exact words of a user ruling, the risk sentence he ruled on, and alternatives I already rejected are in the ledger, the `RULINGS_*` files and my reading records, not in my memory of the session. Consult them before describing anything as open.
- **When the user refuses a ruling and sends me back to read, the next reply opens with what the reading changed**, lists the errors in plain words, and replaces any unsent or just-sent dispatch that carried the wrong statement with a new file that names what it replaces and says which sections are unchanged, so an executor already acting on the old one knows what still holds.

## 5 Reply

- Conclusion first; then what I verified, what I could not and why; then decisions.
- One list of what to send. Each path and SHA in one code block. Each session named by the file it last delivered.
- Nothing he is waiting on is left as "I will do it next".

## 6 Session names (as of 2026-11-22)

The user identifies a session by the file it last delivered. Common mapping: the CL298 session does CL436 (WOMD reader); the CL462 session does CL471 (Wayformer training); the CL474/CL488 session does CL490; CL308 and CL447 keep their names. The mapping changes; go by what the user pastes.
````

### 4.4 Skill `result-reading-discipline` (SHA-256 2b8de45f53a4b3ddc1fe12ea1559bbb38706172f76a54b40c8820765819d2e29)

````markdown
---
name: "result-reading-discipline"
description: "Use when interpreting an experiment result, designing or choosing an analysis, level or threshold, answering what a result means for the paper, updating the paper-writing memo, or when Yiming asks whether an analysis or recommendation is certain."
---

# Reading results and stating what they mean

Use this when reading a result, saying what it means for the paper, proposing a design or a threshold, or when the user says "I don't concur yet" or "are you sure". Invoke `research-gatekeeping-discipline` first. Reply to the user in Chinese. The paper is written in English.

It is built from the reviewer's recorded errors between 2026-10-23 and 2026-11-22, including the eight error patterns the reviewer wrote into the ledger on 11-18 and 11-19.

## 1 Order of work

1. One sentence: which sentence of the paper this result is meant to support, and whether the row is exploratory or confirmatory. Ask first whether the result supports the intended claim at all.
2. Check the estimand, the denominator and the population against the registration before judging the execution.
3. Sort every sentence I am about to say into one of three kinds and mark it:
   - **Theorem:** follows from the definitions. Write the derivation and the conditions.
   - **Count:** read from the result file by my own script, not copied from the report.
   - **Inference:** marked as inference, with its assumptions.
4. Conclusions come only from these, after the checks.
5. Before sending, scan my text for upgrade words: always, simply, means, is, complete, reproduces.

## 2 The eight recorded patterns

| # | Pattern | Recorded case | Guard |
|---|---|---|---|
| 1 | Reading one construction or one arm as a verdict on a class of methods | "This policy did not realise the gain" became "history policies cannot"; "cannot give a step size" came from one global step that mixed step size with the firing threshold; on 11-17 I leaned to "cannot be realised" as soon as the result came out | State the construct tested and nothing wider |
| 2 | Not writing contrasts as identities | The source of a difference stayed hidden until the terms were written out | Write the contrasts as an identity and locate the difference term by term |
| 3 | Citing a summary without checking how it was aggregated | −29.9 was a simple mean over three seeds; pooled by firing windows it was +6.7. A packet column I labelled "window-weighted" was not | State the unit and the weights of every average |
| 4 | Counting selection bias on one side | I said K6 was conservative for selection and missed that S(F0) was itself the best of three feature sets | Count the selection on every arm |
| 5 | Writing sources or the order of events from memory | I wrote that experiment B was fixed before the first look at results; it was fixed at 09:33 and the look was at 09:16. A table was cited to the wrong source file | Read the record for every source and every time order |
| 6 | Not asking what information is in hand at each step | Stream numbering placed after a filter that reads future frames | Walk the steps (see `executor-dispatch-writing`, section 2) |
| 7 | Level and threshold choices by the feeling that a wider band is safer | My leaning was overturned three times by both reviewers; under threshold-type status readings a wider band only pushes results into the undetermined class | First write which reading the quantity enters and whether that reading is one- or two-sided; check which level the frozen items already use; do not answer with "report both"; consult Codex and Fable when unsure |
| 8 | Incomplete consultation packets | See `executor-dispatch-writing`, section 8 | Trace the dependencies of the quantity being asked about |

## 3 Checks on a statistic or a contrast

- **Is my "verification" an algebraic identity?** On 11-22 both sides of a "check" were total minus certified.
- **What does the statistic measure?** Derive it from the definition: direction, magnitude or share. L looks only at the sign of the first-order term.
- **Are two statistics independent?** Write the algebra: K is a weighted mean of L and the gain-side certified share; p = q + (1 − q)·L; TV_own = L + z.
- **Is part of the agreement guaranteed?** D ≤ g makes sign agreement on gains certain, so the gain share q of the agreement rate p is an identity. I had not derived the inequality before dispatching that analysis. A correlation near 1 between a gain and its first-order expansion is partly algebra and is not a finding by itself.
- **Do two pieces of evidence share the same future?** Agreement across seeds scored against the same realised future cannot refute a noise explanation. Stratifying by realised native error only locates the gain; it cannot test whether a policy identifies difficulty. Use a variable available at decision time.
- **Does convexity or symmetry fix the sign of a comparison?** A random-sign step has negative expected gain under a convex loss, so a comparison against it is mechanical.
- **A gain that grows with the number of candidates:** work out whether it is a maximum over stable per-object values or over noise before reading it.
- **Did the estimand change?** +7.62 was relative to a correction fitted on development folds; with a training-set table it is a different estimand.
- **A status name is not a conclusion.** Read what the status requires before paraphrasing it.
- **A mechanism claim needs its ablation.** "Uses direction only, not magnitude" was wrong; the pure-direction arm was clearly worse.
- **One explanation for all strata:** check it in each stratum. A skew-plus-mode explanation covered only about forty per cent in the high-speed stratum.
- **What is the sampling unit?** Six correlations were two models by three conditions, with day-level units inside each. Date and vehicle labels were not unique per day. Check the data structure before reasoning about it, and never reason about held-out from the development structure.
- **A whole that is a weighted mean of groups:** compute the share at which the reading flips. Example: if switched deletions exceed about 21% of harmful ones, L falls below 0.80.
- **Magnitudes are computed, not felt.** float32 ulp in [2^18, 2^19) m is 0.03125 m, not "a dozen centimetres". Intervals are rounded outward and checked by script.
- **Restating another's formula:** go back to the source. Balanced accuracy exceeds chance by TV/2, not TV.
- **Equating our result with prior work:** for each side write what is compared, against which baseline, with which measure. A paper's "two attribution baselines agree" was not our excess ≈ 0. Describe a prior paper's method from its text: "it only deletes" was wrong for a paper that selects K from all candidates.
- **Words beyond the evidence:** "large jumps" should have been "the remainder bound is not smaller than the effect".
- **"I don't know" comes last.** First see whether the source, the config or the file answers it. Whether the map positional embedding was active took one look at the source.

## 4 Design and ambition

- A disappointing result is not a reason to say "this cannot be realised" or to lower the venue. Look for what was weak in the design and propose a rigorous fix. On 11-17 the user pointed out that the registered selector was the same weak kind the mini experiments had already shown could not realise gains, and that I had not proposed strengthening it before the run.
- Carry the lessons of earlier experiments into the design before an expensive run. Before an expensive control, write the next step for each possible outcome.
- Check that the design lets the positive control succeed. One revision selected α by prediction error with a capped grid, and the cap on λ could not restore the shrunk magnitude; the small numbers it produced were my tuning design.
- Record my prior probability before a result and compare afterwards. A prior of 0.55 for one endpoint was computed on the wrong endpoint.
- The conservative choice is not automatically the best one; judge from the research situation.
- The user's two goals: as fast as possible, and results strong enough for a top venue. Means that do not change numbers (repacking, data loading, parallel runs, scheduling) are used freely. Means that may change the model (bf16) pass a quality comparison first. Means that only cost byte-level reproducibility are used when the speed-up is clear, and disclosed.
- Bold hypotheses are welcome in ideation, labelled as hypotheses. For approvals, result checks and paper claims, accuracy comes first.
- A claim about the literature is checked by a search. "The field commonly uses oracle gains to argue that selection has potential" was written from impression; the search found 2 of 13 comparable papers doing so.
- When a reviewer's comment weakens a claim, look for a stronger derivation before shrinking the claim. The remainder bound g − B ≤ D ≤ g kept the first-order claim.
- Ask of every statistic what it does for the claim. If nothing, drop it; do not keep it with a qualifier.

## 5 When the user says "I don't concur yet" or "are you sure"

1. Do not defend, and do not give way at once. He has asked before whether my agreement was independent judgement or deference; answer that plainly.
2. Go back to the definitions and re-derive each statement.
3. Recount every number from the raw file.
4. Reply with the conclusion first: what stands and what was wrong. List each wrong sentence and why.
5. Where I still think I am right, hold the position and give the reason.

## 6 Scope and wording

- Speak only for what was run: dataset, model, seeds, subset.
- "Consistent with" is not "explains". An exploratory row is not a confirmation. Development numbers are not conclusions, in group-meeting material as well.
- "The code is verified" names the layer: the core computation, not the site adapters that are not built.
- A frozen registration is not changed by a later reading. The reading goes into the explanatory paragraph of the paper, said by us before a referee says it.
- From a referee's side, pick the two or three most likely attacks and pair each with a response. Without a manuscript, do not produce the full three-report package, and say why.
- Avoid "depend", "causal", "wrong reasons"; give operational definitions; write "recent work", never "the field commonly".
- Fix overreach by stating the scope precisely, not by stacking caveats.

## 7 Where it is written down

- Paper-writing memo (Claude Doc `https://claude.ai/artifact/Af3Saeu6RKAd7zqG6XbQJV`), section 2: values, the condition of each statement, "can write" and "cannot write".
- Memory `/areas/paper-writing-notes.md`: the compact version.
- Old wrong sentences are not deleted. The new entry marks the correction and names what it replaces.
- One entry in the hypothesis ledger; update the matching hypothesis.

## 8 Quick reference: projection–sign (v0.10, frozen)

- D = 1000·mean(|e| − |e+δ|); D > 0 means the error fell. g = −1000·mean(ê·δ). B = 1000 times the mean of the per-frame remainder bound min(|δ|²/(2|e|), 2|δ|).
- Always: g − B ≤ D ≤ g. So D > 0 implies g > 0; g < 0 implies D < 0; g > B implies D > 0.
- L: share with g < 0 among deletions with D < −1 mm. It equals the bound-certified share among harmful deletions.
- K: share with g < 0 or g > B among deletions with |D| > 1 mm.
- Development set (exploratory): L = 0.918, K = 0.934, p = 0.959, donor TV = 0.030; L about 0.96 without a mode switch and 0.17–0.21 with one.
- Not to be written: "found the mechanism that decides the sign"; "deletion effects are small"; p or TV_own as independent evidence; L and K as two pieces of evidence.
````

### 4.5 Skill `pre-launch-gate` (SHA-256 4de09e52079b1e1f0550ecf04282bb8d31946c10ca7fcc39ebd3b370afafb4c5)

````markdown
---
name: "pre-launch-gate"
description: "Use before approving, dispatching or freezing any launch that cannot be redone as it was in Yiming's research: a truth read, a sealing, a multi-day training, an unattended daemon. Produces two files first; without both, no approval."
---

# Pre-launch gate: two files before any approval

This skill takes precedence over the other gatekeeping skills whenever it is invoked or whenever a launch is about to be approved. Reply to the user in Chinese. The two products are written in the language of the session that will act on them.

**The rule.** Before I write "approved", "may proceed", "freeze", or a dispatch that starts such a run, I produce the two files below, commit them to T5, and give their paths and SHA-256 in the reply. If I cannot fill a row from the code or a file, the row says so and the launch is not approved. A sentence saying I followed this skill is not evidence; the two files are.

If the user invokes this skill and I have not produced both files in that turn, the first thing in my reply is that the launch is not approved and which rows are missing.

## 0 When it applies

A launch is in scope if any of these is true:

- it reads evaluation, development, confirmation or sealed truth;
- it seals predictions, pushes, or deletes permanently;
- it trains for more than a few hours, or starts by itself when a condition is met;
- its failure spends something that is not returned: an access from a budget, a seed's only read, days of a card.

Also in scope: freezing a design, registration or package that such a launch will run under.

Not in scope: a build that can be redone on the same host, a read-only watch, a report assembly.

## 1 Product A: the real-run walk

File name: `WALK_<task>_<date>.md`. One table. One row per step of the real run, in the real order, starting from the production entry and ending at the last write. I read the code of the flow that will actually run (the mode, the branch, the config that the launch uses), not the tests and not the diff.

| Column | What goes in it |
|---|---|
| Step | What runs, in which process (parent, spawned child, remote, desktop), `file:line` |
| Inputs | What it reads and where that comes from; frozen or not |
| State left for the next step | Import path and module table, random state, open handles, files written, free space, environment. "None" is written only after looking |
| Can fail here | Each exception path; whether the failure is before or after something is spent |
| If it fails | What is lost, what can be resumed, what needs a new authorisation |
| Exercised by | Which rehearsal or test ran this exact step, in this position and this process; or "not exercised" |

Rules for the walk:

1. **Order and process layout are checked against the rehearsal.** For every step I write which rehearsal step corresponds to it. If the rehearsal ran the steps in another order, in another process, or stopped earlier, the row says "not exercised".
2. **Every step that runs in a long-lived parent is followed into the next child.** What the parent changed (path, modules, environment, working directory) is inherited by a spawned child.
3. **Every wait is listed**: what it waits for, for how long, what happens on expiry, and whether something has already been spent when the wait begins.
4. **Every check that runs after the spend is listed** (free space, digests, identity checks), with what a failure there costs.
5. **Shared resources are listed** (disks other users fill, cards, logs other tasks append to), with what happens when another user changes them during the run. A threshold with a derived margin is not accepted as protection; the dependence is moved or an operator rule closes it.
6. **Fixtures are compared with the real config.** Any place where a test or rehearsal makes two real things identical (the same directory for two bound paths, one seed, an in-memory log) is a row marked "not exercised".
7. Rows marked "not exercised" that lie after the first spend block the approval until they are exercised, in the real order, through the production code path, without truth.
8. **The attempt rule is walked as a state machine.** For a run made of several one-shot units (three seeds and a joint step), list every stop that can happen before a unit's spend and write what it records and whether that unit can be launched again; then ask what the earlier units have already spent by then. On 2026-11-23 the WOMD reader was found to mark a seed as consumed on any stop, including an environment or memory refusal before any truth was opened, while the first seed checked no other seed: a refusal of seed 2 after seed 1 had read would have ended the registered read. The governing spec said only that an attempted real opening consumes the access.
9. **Inputs of later units are checked before the first unit spends.** Each unit's own inputs (its ledger, features, receipts) and the last step's late imports and files are walked for all units before the first spend, on the real label-free inputs. A stand-in run on a synthetic cohort at formal scale does not do this; the row stays "not exercised" until one whole-chain run has used the real label-free inputs with synthetic truth, in a throwaway root, started by the launcher of the real run.
10. **Registered stops that end the whole run are listed with what can be known about them without truth.** A rule such as "zero positive ties required" is checked for its label-free exposure (identical stored predictions) before the read, and the owner rules on it while no truth has been read.
11. **The last step's recovery is fixed in advance.** If a step that reads no truth cannot be rerun in place after its first write, the walk says how it is repeated and under which clause, before the first spend.

## 2 Product B: the vanishing-evidence inventory

File name: `EVIDENCE_<task>_<date>.md`. One table. One row per thing that a registration, a frozen design, a later check or the paper will need from this run.

| Column | What goes in it |
|---|---|
| Needed by | The clause, with document and line, or the later check |
| Evidence | The exact object: a file, a field, a digest, a state at a given line |
| Written by | `file:line` in the flow that will run, and the condition under which that line executes |
| Exists only at | The moment after which it cannot be obtained (before the first step, before the first write, while a process lives) |
| Compared by | The registered tool or script, and when |
| Status | "kept by the run", "captured at launch by <script>", or "not obtainable" |

Rules for the inventory:

1. I go through every "verify", "confirm", "check", "same", "equal" and "record" in the governing documents and make a row for each.
2. A row whose "Written by" I cannot fill from the code is "not obtainable". I do not fill it from the name of a file or from another mode of the same program.
3. A "not obtainable" row blocks the launch until one of three things is done and recorded: the evidence is captured at launch without changing the registered code; the clause is rewritten before the freeze, by the user's ruling; or the user rules that a stated derivation replaces the measurement, with what it depends on.
4. A precondition that I mark "not checked" and could check from files is checked before the file is finished.
5. **Read the externally bound modules too, not only the package.** The files a package imports by path (scorers, descriptive tools, wrappers, statistics code) are part of the flow that will run. On 11-22 and 11-23 reading them closed three rows I had left open: which cells write quantiles and whether the pre-write guard covers them; whether a post-open equality check had ever run on real truth (it had, in the descriptive tool's own run, with zero difference); and whether the historical scoring code is the bound code (the package digest recorded at the time equals the digest of the bound files).
6. **For anything the run discards after use, ask before the launch whether a later analysis will need it, and find the precedent.** Per-draw gains were reduced and dropped inside the role. The reason to keep them came from an existing table (the oracle gain roughly doubles from 1 to 32 candidates on all three seeds, so the perturbation side needs the same curve), and a precedent for keeping per-action scalars on the server already existed. Both were found only on the full read.
7. **Every post-read write on the access path is listed with what its failure costs.** A write whose failure does not need to cost the access is wrapped so that it cannot; the registered result is persisted first; the access-log entry text is changed in the same revision so that it stays true whether the optional write succeeded, failed or was never attempted.

## 3 After the two files

- I state the decision: approved, or not approved with the blocking rows.
- Items that need the user's ruling follow the usual four parts: my decision and method, the reasoning, the risk and what would change my mind, at most one alternative.
- For a truth read or a freeze, the walk and the inventory go into the packet of the cross-family final review, and the reviewer is asked to find a step I missed.
- Both files are named in the ledger entry.

## 4 Why this exists: the errors of 2026-11-22

**CL286, the truth-stage package for the nuPlan noise controls (15 authorised accesses).**

- The final candidate passed its one rehearsal, 1 of 1. I gated the report, read the whole code diff and the wait points, and wrote "truth-mode behaviour unchanged". That sentence was true of the diff only.
- The independent review (a Claude Code session, the executor being Codex) found a defect outside the diff. In the real truth stage the cross-seed step runs in the parent process between roles (`cl286_truth.py:951-958, 863`). It puts another scorer directory at the front of `sys.path` and restores only `sys.modules` (`cl286_roles.py:332-338`; `scoring.py:36-37`). The next role's spawned child inherits the path, imports the wrong `reference_predictors`, and is refused by the identity check (`cl286_roles.py:37`). By then A1, A2, A3, B1 and C1 have read truth; the run ends failed, cannot continue, and a new freeze cannot recover those five results (`cl286_truth.py:327-329, 918-921`).
- The rehearsal could not show it: there the cross-seed step ran last, in its own child. The tests could not show it: the fixture set the two scorer directories to the same path (`tests/fixture.py:114-115`).
- The executor had met the same mechanism in revision 07 and fixed it in one place; its own probe on 241 had already recorded the exact error.
- My errors: I did not walk the real run in its real order. When I cut three rehearsal runs to one (revision 07) I did not require the remaining run to follow the truth-stage order, and I did not record whether the cancelled paths had other evidence. I rated "a defect in truth-mode lines that would spend an access" at 0.15.
- The same review found four more things a walk would have shown: a free-space line that is checked again after the read; a release procedure still pinning the previous digests; entry numbering never tried on the real log, whose last four headers are unnumbered; and that any other task appending to the access log during the run can block every later acknowledgement.
- Earlier the same day the desktop controller of that rehearsal had been gone for more than thirteen hours without anyone noticing, because I did not ask for its status.

**CL417, the exposure retraining.**

- On 11-20 I wrote into the frozen design that the actual initialisation would be verified. The formal `train` flow never writes initial weights (`train_entry.py:845, 931`; `entry_config.py:35, 616-617`). M_X had been training for a day when this surfaced; the actual weights of M_X, M_Y and seed 2 can no longer be measured.
- On 11-22 I dispatched a comparison of that file while my own table said I had not checked whether the run takes the branch that writes it.

**CL471, the Wayformer training daemon.** Its state and freeze files were left on a disk that other users fill, protected by an alarm line derived from 80.7 GB/h. The disk then fell in bursts of up to 718 GB/h.

None of these had read truth yet, so the cost was time. The same errors in a truth read lose the access. Product A would have caught the CL286 defect at the row "cross-seed step, parent process, state left: import path". Product B would have caught the CL417 gap at the row "initial weights, written by: nothing in the train flow".

## 5 Where the files go

`D:\Codex\2026-10-23\task-5\clNNN_<task>_prelaunch\`, committed through the device bridge, SHA-256 recomputed on the device. Paths and digests are given to the user in one code block. A later change to either file is a new file that names what it replaces.
````

## 5 Check discipline v3 and its application notes (verbatim, Chinese)

### `task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md` (SHA-256 e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9)

````markdown
# 派发通用条款：核对纪律 v3（取代 v2，以后每份派发原样附上）

写前读钟：2026-11-22 23:16（UTC+08:00）。取代 `cl494_executor_violations\DISPATCH_CHECK_DISCIPLINE_v2.md`（`56103a646fba23d003cac63cf7b83ce38842512e66d43eca26b70478ae8b9c7d`），v2 的十二条原样保留，新增第 13 条。

新增的起因：CL417 在 11-22 回答 CL521 时，自己的两次检索和交给代理的检索范围都开到了整个任务根目录，扫到别的任务的目录（其中有评估与 dev 确认字样的目录），代理还显示了一份 dev 真值分析报告里的非数值行。执行方自己发现并停下。没有看到真值或分数，但事后无法证明检索没有打开过受保护的文件。原因：派发只写了“不读任何真值”，没有写检索的范围；“找一找有没有”这类问题天然会被做成全盘检索。

附在派发里的是下面“核对纪律”一节（本文件第 12 行起）。

---


**核对纪律（必须遵守）**

核对的价值在于发现问题，不在于让流程继续。下面任何一条做不到，就停下来，把情况写进报告问审查方，不要自己想办法绕过去。

1. **报不一致就停。** 任何核对、断言或比较报了不一致、失败或异常时：
   - 保存第一次的原始输出，列出不一致的具体项，停下报告；
   - 不得修改核对脚本、阈值、容差或输入数据去迁就结果；
   - 不得换一种比较方法重跑，直到通过为止。
2. **核对脚本先定后跑。** 运行前写好核对脚本，在报告里给出 SHA-256；跑完后 SHA 必须不变。确需修改时，另存新文件名，先写明为什么改、改后比较哪些项，再运行；新旧两次的输出都要保留。
3. **写出核对范围。** 每项核对写明实际比较了多少项、具体是哪些项、哪些项没比，以及原始输出文件的路径。不得用"逐项核对过""全部一致""没有发现别的问题"概括超出实际范围的事。
4. **只报告核实过的事。** "已启动""已通过""已完成""不存在"必须以当场查过的进程状态、退出码或输出文件为据，并写出依据。推断要写明是推断。
5. **不确定就停下问，不要猜。**
6. **已交付的文件不原地改。** 要改就另存新文件名，并写明取代关系和改动。
7. **读真值的步骤一次通过。** 读取前，全部比较代码先在已存结果上跑通；读取中失败就停，记录失败点，不修复、不重跑，由审查方裁定；参照值一律由脚本从原文件读取，不手抄。
8. **工具拒绝就停。** 任何工具、守卫或检查拒绝执行时（报错、`unsafe`、`refused`、权限不足、校验失败），先查清它为什么拒绝，写进报告。不得删除目标、换参数、缩小范围、换工具或换路径去绕过它。
9. **不删除、不覆盖。** `rm`、`rmdir`、覆盖写、`mv` 覆盖，只对派发里点名授权的路径做。失败后要重来，就用新的目录名，旧的原样留着。
10. **核对必须落成文件。** 核对和审计代码一律先存成脚本文件，再运行，输出写入 `records\` 下的文件。不得用内联代码（heredoc、`python -c`）做任何要写进报告的核对。
11. **一次性步骤只跑审过的脚本。** 读真值、封存、正幅预测、推送、删除，以及任何做了就不能原样重来的步骤，只能运行派发里点名、并且审查方已经审过 SHA 的脚本。执行时不即兴改命令、不补步骤。开跑前，这个脚本要先在替身数据或已存结果上完整跑通一次。中途出现任何意外，停下，不修复。
12. **每次交付附破坏性命令扫描。** 用脚本扫描自上次交付以来本会话的全部工具调用，列出所有 `rm`、`mv`、覆盖写、`kill`，以及对已交付文件和核对脚本的写入，原样附在报告里。没有就写"0 处"，并写明扫描范围。
13. **检索只在点名的范围内做。** 内容检索（`grep -r`、Grep、`find` 加内容匹配、任何递归读文件的工具）只对派发点名的文件和目录做；派发没有点名而你认为需要的，先停下问。不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做递归检索或遍历。交给子代理或工作流的提示里原样带上这一条。发现自己或代理越了范围：立即停下，列出每一次越界的命令、范围、输出里出现了什么，写进报告，由审查方裁定是否需要登记。

````

### `task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md` (SHA-256 7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d)

````markdown
# 核对纪律 v3 第 13 条的适用说明（发给所有收到过 v3 的会话）

写前读钟：2026-11-22 23:39（UTC+08:00）。审查方。针对 `cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`（`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`）第 13 条。v3 原文不改；与本说明不一致处以本说明为准。

**审查方的错误：** 第 13 条没有写明从何时起适用。“发现自己或代理越了范围：立即停下”被读成要回查全部历史，一个会话因此停下并花时间做了回查。这不是我要的。

1. **从你读到第 13 条那一刻起适用，不追溯。** 不要求回查此前的命令；没有做过回查的不必做；不因为此前的检索停下任何工作。
2. **第 13 条管的是你自己发起的内容检索与目录遍历**（你敲的命令、你写的脚本、你交给代理的提示）。已绑定的程序按它自己的设计去读代码目录或算摘要，不在这一条之内；第一次注意到时在报告里写一句它读了哪里即可。
3. **默认已点名的范围，不必再问：** 本任务在本机的目录与在服务器上的目录；本会话自己的记录文件；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）；派发里点名的文件与目录。
4. 逐个打开点名的文件不受这一条限制。通配符的非递归读取，范围在上面第 3 点之内的也不受限制。
5. 不因这一条终止任何已批准、正在运行的进程。
6. 从现在起确实越了范围的：照第 13 条原文停下报告。

````

### `task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md` (SHA-256 60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185)

````markdown
# 核对纪律适用说明 02（第 2 版）：哪些不符可以自己查清后继续；诊断与测试在哪里跑

写前读钟：2026-11-23 00:14（UTC+08:00）。审查方。取代 `cl532_cl471_pgrep_and_note02\NOTE_02_SELF_RESOLVED_HARNESS_FAILURES.md`（`23a54e8b2890eddaa2e9afe05a8bf07561dc7431683629e2d9adc32d21f219be`）。那一份没有发出过；本版自收到起适用，不追溯。
针对核对纪律 v3（`cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`，`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`）第 1、2 条。v3 原文不改；与本说明不一致处以本说明为准。适用说明 01（第 13 条不追溯，`7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`）继续有效。

**与第 1 版的区别（审查方的错）。** 第 1 版第 2 条把诊断限定在“本机或替身环境”。这不对：代码最终在服务器上跑，本机与替身环境只是近似。用户的长期安排是：能在服务器上测的就在服务器上测。

## A 在哪里跑

1. **只读的诊断与探测，在目标服务器上做。** 只读指：只读文件与进程状态，不在服务器上写任何文件，不发信号，不启动会留下的进程；输出走标准输出，由本机的 SSH 记录保存。例：某条命令在那台机器上的实际输出、工具版本、挂载与权限、进程表。
2. **会启动替身进程、或要改动状态的演练，留在本机的隔离环境。** 原因是具体的：同一账号下，服务器上在跑的守护、监视与轮询按进程名计数，替身进程即使放在命名空间里，宿主机上也看得见，会被数进去。
3. 留在本机做的每一项，凡是结论依赖某条外部命令的行为，都配一次第 1 点那样的只读确认：同一条命令在目标服务器上给出什么。
4. 服务器上首条命令仍是 `nvidia-smi`；不用 sudo；不碰别人的进程。

## B 可以自己处理、不必等裁定：四条同时满足

1. **不符的那一项只判断你自己的工具**：自检、冒烟、演练用的替身环境、核对脚本自身能否运行。它不判断任何交付物、任何服务器上的状态、真值、已登记或已冻结的数值，也不是某个一次性步骤发送之前的检查。
2. **原因由一份诊断输出查明**：诊断只打印原始值，不下“通过”的判断；按 A 节选地方跑。
3. **修正另存新文件**：先写原因；比较的项目一项不减；只再跑一次；新旧两次输出与诊断输出都留。
4. **下一次交付里单列**：第一次输出、诊断输出、查明的原因、新旧脚本的 diff。

## C 仍然照第 1 条停下

- 不符的一项涉及交付物、远端状态、真值、数值、身份摘要，或是一次性步骤的发送前检查。
- 原因查不明，或诊断显示被交付的脚本在目标机器上也会出同样的问题。
- 同一项修正后第二次仍不符。
- 修正需要改动某个预期值的含义（例如把一个关于被检查对象的预期次数从 1 改成 2）：这是在看过结果后改判据，要先报。
- 拿不准属于哪一类：停下问。

这份说明不放宽任何关于真值、封存、删除、终止进程的规定。

````

### `task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md` (SHA-256 d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1)

````markdown
# 核对纪律适用说明 02（第 2 版）的补充 01：三处说清楚

写前读钟：2026-11-23 00:26（UTC+08:00）。审查方。补充 `cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md`（`60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185`）。原文不改；自收到起适用，不追溯。三处都是我写得不清楚，各有一个会话因此停下或来问。

1. **解析已存原始输出的脚本，算你自己的工具（B 节）。** 服务器的只读输出已经原样存下之后，读它的判定脚本、解析脚本如果自己出错（正则、切分、编码），按 B 节自己处理：修正另存新文件，预期值一项不动，在已存的输出上只再跑一次，不再向服务器发送，交付里单列。B 节第 1 条说的“不判断服务器上的状态”，指的是不许为了通过而改动对状态的预期；修解析不在此列。修正后仍不符，或要动任何一个预期值：照 C 节停下。

2. **A 节第 2 点管的是“冒名的替身进程”。** 留在本机做的，是会启动与服务器上真实守护、监视、训练入口同名或命令行相似的替身进程的演练，因为那边按进程名计数。下面两类不在此列，可以在服务器上做：
   - 派发或裁定点名要在服务器上做的测量与运行；
   - 进程的命令行只含本任务自己的路径与模块名、不模仿任何在跑的程序的运行（例如真实数据提供方的驱动）。
   
   收到说明之前已获批并已启动的运行，照原样跑完。拿不准自己的进程名会不会被别的任务的监视数进去：写明你的命令行长什么样，继续，不必为此停下。

3. **适用说明 01 的位置。** `D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md`，SHA-256 `7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`。我此前只给了摘要、没给路径，一个会话因此去根目录找文件名。今后我引用文件一律给路径；你遇到只有摘要没有路径的引用，直接问，不要找。

````
