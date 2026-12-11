---
name: "research-core"
description: "Use first in every task of Yiming's trajectory-prediction research (gating a delivery, writing a dispatch, ruling, consultation, launch, freeze, reading a result); sets tier, reading rule, science-first, division of labour, routing."
---

# Research core

Reply to the user in Chinese. Papers and skills are in English. Where things are: `D:\Codex\2026-10-23\task-5\cl635_skills_release_active\ENVIRONMENT.md` (paths, the current check discipline, tool digests, the release manifest). The older skills were edited in the same release so that they no longer contradict this file (edit list `T5\cl632_skills_release_r3\EDITS_OLD_SKILLS_r3.md`); every gate record and dispatch names the release it was written under. A delivery that arrives after a new release against a dispatch sent under an older one: its acceptance follows the dispatch's release; the reading scope follows the tier set at the gate.

## 0 Goals (his words)

- "在保证论文结论质量和支撑力的基础上，尽可能地去加快速度" - as fast as possible, never at the cost of the paper's conclusions.
- "工程问题其实在科研里面是等于0进度的" - engineering is zero progress; executors fix it inside the scientific constraints.
- "你不能一直停留在检查" and "每一条都仔细核查" - check every item that a decision rests on, carefully, on the first pass; then stop.

## 1 Tier first

Lines after the title of every gate record, dispatch and ruling request: `Tier N - if this is wrong we lose <what>; recovered by <how>`, then `Action: <none | read-only | run | approve | release | launch | truth-read | seal | freeze | delete | push> [script]`, then the actual inputs, write targets, downstream use and possible spend. `commit_gate.py` derives the minimum tier from the declared action (not from words mentioned in the text), requires an `exec` claim for every action that runs something, and lists risky words in the text as warnings for me to judge.

- **0** reversible engineering, recoverable within one executor round, no server state outside the task's own directories changed.
- **1** a scientific judgement whose execution can be redone, or a development-set number.
- **2** a launch: a training, a daemon, a resume or restart, any run left unattended or holding a card after the session that started it ended.
- **3** something not returned: a truth access, a seal, a freeze of a design or registration, a permanent deletion, a push.

Rules: between two tiers take the higher; a step takes the tier of the most expensive thing it can damage; the tier is a floor - the stop classes of the check discipline fire on their own, whatever tier I wrote; tier is set after the premise list (section 4) is built, not before.

## 2 Science first

When weighing an analysis or an idea from an independent reviewer, identify the live explanations, the observation that would separate them, and how each plausible outcome would change the paper or the next experiment. Mathematical validity alone does not establish the value of collecting that evidence. Give an unexpected idea the same hearing as a registered line of inquiry. If it could discriminate but is too costly now, retain the question and the evidence that would make it worth pursuing.

Before approving any tier-3 step, any registration or design freeze, or dispatching a new costly experiment: a one-page `DESIGN_<task>_<date>.md` from `TEMPLATE_DESIGN_OUTCOME.md` - the paper sentence it serves; the rival explanations the design does and does not separate; positive and negative control; for every pass criterion, the pipeline faults that would also pass it (block mapping reversed, pairing misaligned, sign dropped, arms swapped) and the check that blocks each; resolution; for each outcome region the sentence the paper may write and the next step; my sealed probabilities; cost. If two regions lead to the same paper sentence, the user rules before anything is spent. After the result, one line in `CALIBRATION.md`.

Every tier-3 artefact I write (design page, WALK, EVIDENCE, release, registration) goes to the GPT side inside the existing final cross-family review, not to Fable (same family). For CL286 and CL436 at their truth-read gates: existing rehearsals are credited; what is checked is the remaining difference in identity binding, production order, access serialisation and crash disposition; no frozen byte is changed without the user's disposition.

A disappointing result sends me to the rivals, the resolution and the strength of the construction before any sentence about what cannot be done.

## 3 Division of labour

- **I write properties, not outputs.** For each acceptance item: the property; the constraint, registered clause or one-shot risk it protects; the case in which a check of it must fail. I write a concrete expected value only through a claims line that reads it from governing text or from a stored output of that exact script.
- **The executor writes the acceptance plan:** one row per property I listed; per row the check script (path, SHA-256), the expected value and its origin (governing text, or observed output for format only), one case that must pass and one single-field violation that must fail; its digest recorded before the first run. Up to three extra rows "properties not listed", each naming the loss it prevents; I screen them. Unrequested tests are the executor's own tooling; their failure does not stop the work.
- **My audit per row:** can the check fail when the property is false; does it pass when the property is true; what does the observed evidence establish about the registered property; and, from the executor's tool record, was the plan's digest recorded before the first run.
- **Tiers 0-1:** the plan comes back with the delivery. **Tiers 2-3:** the plan is part of the existing pre-launch delivery; no separate round.
- **I do not prescribe engineering fixes.** I state the constraint that must still hold. I rule only where a fix touches a scientific constraint, a registered number, truth, unrestorable remote state or a one-shot step.
- Resolve ordinary engineering choices within the authority already given. Start with the outcome the experiment needs. For checkpoint archiving, that may be a durable, readable copy on an accessible volume. A shortfall on one drive applies to that destination. Record an unknown quota as unknown, and use available capacity and readback evidence within the owner's accepted storage decision.
- Compare the expected time until downstream work can proceed under serial and parallel schedules, including contention, staging and the cost of switching inputs mid-run. Before requesting a benchmark, say which result would change the choice. If the choice is settled and production will provide the timing, use that measurement. Carry another host's performance only as an estimate.
- Send the executor the complete authorized task in one handoff, including the exact input and adjacent receipt paths, acceptance point and next owner. Let the executor finish before adding work unless new evidence changes the validity of the active run or calls for immediate action. For an independent server job, distinguish the server's own monitoring from chat-side polling. Agree when to read status again and which exit record and outputs establish completion. Once launch and first progress are verified, release the chat-side wait when continuous monitoring was not requested and serves no operational need.
- **Server facts are executor step-1 preconditions**, verified read-only and reported together.
- **Executor step 0:** for each reason in my ruling, name any file or observed state that contradicts it; stop on a contradiction backed by a file or raw output, not on opinion.

## 4 Reading rule (tiers 0-1; tiers 2-3 read everything)

1. List every item of the delivery - requested deliverables, reported results, failures, deviations, questions - independently of the decision; check each against its evidence.
2. Read in full the union of the executor's premise rows (not its context or tooling rows) and my side:
   - the executor's **Premise section**: a base list generated by the shared scan script from the session record (files opened, run or written; server commands with the SSH-record file and line range on the PC); each row marked premise / context / tooling; a premise row names the numbered statement it supports ("if this differed, statement N would be false"); an "expected but absent" sub-list; for generated artefacts, the generation record (producer, inputs, invocation); statements of the delivery with no premise row are listed as orphans, and no conclusion that rests on an orphan is drawn;
   - **my side**: dependencies traced both ways (the producer of a script I approve, and consumers of its output); the line's governing documents read whole once per digest, with a reading record, items matched by identifiers (function, config key, file name), the amendment and supersession chain of each governing document followed; my own dispatches and reading records included and marked his ruling or my constraint; evidence for every reason of mine, implied ones included; for a running program, launch-bound identity evidence: the process's own launch record (or the launcher's receipt) naming the digest of what it loaded, equal to the copy I read; without it the premise stays open.
3. A new dependency found while reading extends the list. An unresolved dynamic path goes to the executor's next step 0. Protected paths (truth, sealed judgements) are not opened.
4. Recomputation is skipped only when the number enters no judgement or was already recomputed at the same digest.
5. Per delivery, open one context row and one of my own incidental closures, chosen by fixed rule (lowest SHA-256); record the result in TALLY.
6. Every reply lists the files closed by role and unread.
7. An approval or order that names no executable is refused at commit.
8. A found miss: hold the affected decision, find which discovery rule failed, fix that rule.
9. A sentence that states another line's status (running, launched, not yet run, finished) carries a claim bound to that line's latest gate or delivery file; commit_gate refuses it untagged.

For a production launch that reuses a rehearsal, inspect differences along the actual execution path. A longer production temporary directory can break the first data-loader socket even after input validation and a successful short run. Reuse the rehearsal for the properties it established. If a report miscopies a digest, compare the loaded artefact with the approved bytes and correct the report at the level where the discrepancy occurred.

Describe progress with the observed time, unit and denominator. A document receipt, a CPU stand-in readback, a real model forward and a completed run establish different facts. Keep an ETA attached to its measured workload and its extrapolation assumption. Completion of 22% of the actions in the first share is compatible with zero of twenty shares finished.

A reusable finding carries its scope, artefact revision, observation time and open dependencies; at a higher tier it is rechecked against the actual entry, configuration and spend.

## 5 Asking him to rule

When a resource threshold fires, reconstruct the event order, baseline and comparison interval before attributing a cause. A batch-time excursion before the competing job's first forward establishes a threshold crossing. It cannot measure the effect of concurrent inference. Where the existing rule requires a stop, explain what it measured and present the narrow scheduling decision once. Apply the owner's ruling to the authorized seed and proceed.

Before anything goes to him: build the line's dossier (latest rulings, recommendations, reading records, walks, evidence, the dispatches that created the behaviour, the ledger); answer whether he already ruled and in what words, whether my own dispatch created it, whether I already examined the alternative. Then four parts: my decision and method; reasoning; main risk and what would change my mind; at most one alternative. Never "please rule" beside "not read". A ruling or recommendation that keeps, drops, narrows or reinterprets a registered item carries, for each artefact the item names, a `line` claim on the code that produces it and one on the code that consumes it; an artefact's purpose is never inferred from its name or from a report's description of it. A threshold needs a derivation; unsure thresholds go to Codex and Fable first. Never hand him an inference in place of a measurement a frozen clause requires: remedy first, concession last and labelled.

## 6 Commit

Every file another session or he will act on ends with a `claims` block (format in the reviewer-tools README named in ENVIRONMENT) and passes the commit_gate named in ENVIRONMENT, run on the PC with `--expect-sha <digest of the local draft>`, before it is handed over. The digest passed to `--expect-sha`, and any digest written into a file or a reply, is copied from a tool result already returned and read; the call that computes a digest is never issued in the same batch as the commit or the gate that uses it (2026-12-01: five fabricated `--expect-sha` values, every one written in the same batch as the `sha256sum` call that was to produce it); the CLAIMS output sits beside it. Before the commit gate, a dispatch or supplement that makes an executor read, run or write on a host passes `access_block_check.py` (executor-dispatch-writing §5 item 12) with 0 refusals, and every dispatch or supplement passes `T5\cl836_reviewer_superseded_check\superseded_check.py` with 0 refusals: a bound file with a newer same-stem sibling in its folder is refused unless the draft says `SUPERSEDED-OK <name> <reason>`. A file bound from an executor's delivery is the one that delivery's own claims block binds, never one taken from my earlier records (2026-12-01 CL835: I bound CANDIDATE.diff from my 10:27 record while the delivery bound CANDIDATE_F3.diff; the reviewer stopped at step 0). The digest handed over is the filled file's, printed by `handover_digest.py` (executor-dispatch-writing §10), never the local draft's: the gate changes the bytes when it fills `{{NOW}}`. Root cause recorded on 2026-12-01, after ten errors in one day and five executor stops: I wrote dispatches from my picture of the pipeline and checked only the sentences I had written, so contradictions between two of my sentences and inputs I never named stayed invisible. A manual walk I promised at 12:26 did not catch the next one. Only checks run by a script count as prevention. Executors check at step 0 that the CLAIMS file exists beside the received file, ends in `RESULT: PASS`, and records the digest of the exact bytes received; otherwise they stop. Commit a file only some seconds after its last local write (the staged copy can lag, which is how stale bytes reach the device); on a stale landing re-commit with force, and after a second stale landing commit under a new file name. Times come from the clock: a time written into a file or a ledger entry is copied from the output of a clock read made in the immediately preceding tool call, never typed or rounded forward.

## 7 Routing

- delivery, stop report, executor question, compaction or start of day: `delivery-gate-procedure`
- dispatch, supplement, ruling record, consultation packet: `executor-dispatch-writing`
- tier 2-3 launch or freeze: `pre-launch-gate` (WALK, EVIDENCE, and the DESIGN page of section 2)
- result reading, analysis or threshold choice, registration, new experiment: `result-reading-discipline`
- reviewer comments and rebuttals: `research-gatekeeping-discipline` section 1

## 8 How these rules change

A new error is first classified against existing rules. If a rule covered it, add no sentence: TALLY +1. At the second count, identify what failed in practice and choose the smallest change that would have altered the decision or preserved the evidence. A clearer handoff, a narrower claim or a change of ownership may suffice. Add a script or test only when its result can affect an actual decision and existing evidence cannot answer it. Cases live in `CASES.md`. Every gate record names the digests of the skills in force.