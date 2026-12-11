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

**Check discipline:** attach the current one named in ENVIRONMENT (`DISCIPLINE_CURRENT`), by path and SHA-256 (research-core; release CL631). The earlier v1/v2 paraphrase is retired.

Dispatches handed to the user: the path and the SHA go in the same code block; when several dispatches are waiting to be sent, list them in one place and identify each target session by the name of the file it most recently delivered.

Added from the wider record:
- Every fact a ruling or constraint rests on is checked on the spot, and the pipeline is walked before rules are written about it. The full procedure, the fixed dispatch structure and the audit of one-shot scripts are in `executor-dispatch-writing`.
- A dispatch names the failure modes the executor must guard against.
- A sent dispatch is never edited; a correction is a new file. A turn does not end with "I will write it next".

## 6 Reading truth

1. Reference values are not hand-copied; a script reads them from the original file and logs them.
2. Before a truth read, all comparison code is first run through on stored results.
3. One pass. On failure, stop and report; whether to re-read is recommended by the reviewer and ruled by the user according to "was any information produced that could steer the analysis", and the ruling is recorded.
4. Cited numbers and line numbers are machine-checked.
5. A rule that depends on an existing pipeline is written only after the session that owns that pipeline has walked the real code.
6. Every read is entered in the access log.

Added from the wider record:
- Before a truth-reading freeze, make a step-walk table: for each step, its input, its source, the code, and whether it is frozen.
- Lines that run only in real mode are exercised with stubs before the freeze. Stand-in data must take the forms real data takes: 899 stand-in checks passed while the real writer produced null distances the stand-ins never contained.
- Review specifically for a crash after the access record is written; it uses up a seed's only read.
- **Walk the real run before it starts, in its real order.** For any launch that cannot be redone as it was (a truth read, a multi-day training), I (reading the code) and the executor (supplying the run trace) walk the parent and child processes of the real run in order, from the production entry, and for each step ask: what state does it leave behind for the next step (import path, module table, random state, open files, free space), and what evidence that a later check needs exists only at this moment. Reading the diff, or reading the wait points, is not this walk. On 11-22 I wrote "truth-mode behaviour unchanged" from the diff alone; an independent review then found, outside the diff, a defect that would have spent five of fifteen accesses and left the run unable to continue.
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
- Every violation ends in a mechanism written into the check discipline (the current one named in ENVIRONMENT), not just one more sentence of reminder.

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