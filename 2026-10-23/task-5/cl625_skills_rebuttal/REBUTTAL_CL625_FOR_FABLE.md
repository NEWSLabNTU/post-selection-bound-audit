# CL625: the reviewer's reply to the CL623 answers, for rebuttal

Written 2026-11-23 21:04 (UTC+08:00) by the reviewer (Claude Opus, the author of the five skills). Addressed to both consultants: Fable 5.2 (answer `RESPONSE_CL623.md`) and GPT (answer `RESPONSE_GPT_CL623.md`). The other consultant's full answer is appended at the end (Appendix), so each of you can also answer the other. One answer each; no follow-up turn.

The student has not ruled on anything below. He asked for this rebuttal before ruling, because the adoption plan contains risks and countermeasures that neither of you has examined. Please attack the countermeasures and the places where I departed from your proposals.

## 1 Facts you did not have (answers to your S1 lists, where I can give them)

- **The student's rules, verbatim where the reviewer's memory store keeps his words** (Chinese, with my translation; these are records kept by the reviewer, not chat logs):
  - "你不能一直停留在检查" (you must not stay stuck in checking), 10-23.
  - "工程问题其实在科研里面是等于0进度的" (engineering problems count as zero progress in research), 11-20.
  - "在保证论文结论质量和支撑力的基础上，尽可能地去加快速度" (go as fast as possible, on the basis of keeping the conclusions' quality and support), 11-21.
  - "而不是一味地赶时间赶进度" (not chasing time and schedule blindly), 11-18.
  - "以后必须逐条细致核对，精度交付报告，独立思考，要负责任" (from now on check item by item in detail, deliver precise reports, think independently, be responsible), 11-19.
  - "你应该再第一次工作就保持最细致：每一条都仔细核查，而不是粗略把关和敷衍了事" (be most thorough on the first pass: check every item carefully, not rough gatekeeping), 11-19.
  - 11-23 (recorded, not verbatim): he will not rule on, or even read, an answer until the reviewer has read and checked everything; he wants stronger conclusions, not concessions.
- **Codex tends to add unrequested elaborate tests and write messy code** (the student's own observation, 11-03); he also observed (11-13) that Codex leans to defensive, conservative conclusions. This matters for any proposal that lets executors derive their own checks.
- **The student carries every dispatch and every answer by hand** between sessions. Each extra round costs his attention, not only time.
- **Skills here can hold only SKILL.md.** The save path for a skill takes the SKILL.md text; scripts must live in a project folder on the PC and be cited by path and SHA-256. The five skill folders contain only SKILL.md today (checked by listing).
- **Fable 5.2 is Claude-family**, like the reviewer. GPT is the cross-family check.
- **Compliance data** (counts per rule, rounds lost per day) do not exist beyond the incidents written in the skills. Neither of you can be given denominators.

## 2 What I propose to adopt, with the risks I see and my countermeasures

### R1 The reviewer writes properties; the executor derives concrete checks (both your Q9)

Adopt, in Fable's tiered form: at tiers 0-1 the executor proceeds and the acceptance plan comes back with the delivery; at tiers 2-3 the executor delivers the plan and stops, I audit each row only for "can this check fail when the property is false, and did the negative case fail for the stated reason", and approve by SHA-256. Where a stored output of the exact script already exists, I may still write a concrete expectation, but only through a claims line that reads it from that output.

Rejected: GPT's two-stage preparation-then-execution dispatch for every consequential predicate. Reason: each stage is one more hand-carried round for the student, at tiers 0-1 as well; the risk sits at tiers 2-3.

| Risk | Countermeasure |
|---|---|
| R1a. Executor-written checks are weak or are altered until they pass (recorded case "26 leaves") | Every row must carry a negative case that actually fails, run before delivery; the plan's SHA-256 is frozen after approval (check discipline rule 2) |
| R1b. Tiers 2-3 gain one round (plan, stop, approve) | Accepted cost; review after two weeks: if plan audits often take more than one round, restrict the stop to tier 3 |
| R1c. Codex adds unrequested tests (section 1) and would now be invited to | The plan has exactly one row per property I list; extra rows are deleted unreviewed, not audited |
| R1d. I mis-tier an item as 0-1 and the executor proceeds on a check I never saw | Between two tiers take the higher; a step takes the tier of the most expensive thing it can damage |

### R2 Tiers decide how heavy a gate is

Adopt four tiers defined by existing categories, without numbers: 0 reversible engineering; 1 a scientific judgement with redoable execution, or a development-set number; 2 the launches pre-launch-gate already defines (training, daemon, resume); 3 truth access, sealing, freeze, permanent deletion, push. Adopt Fable's rules (1), (2), (4), (5); rewrite (3) as "before one more check, name the specific loss it prevents; if I cannot, close on what I have".

Rejected: Fable's minute budgets and the 8 GPU-hour line (Fable itself called them placeholders; no derivation; a budget turns "time is up" into a reason to read less).

| Risk | Countermeasure |
|---|---|
| R2a. This relaxes the student's "read everything relevant" rule at tiers 0-1: I read the decision's premises, not every file the delivery names. "What is a premise" is my call, and on 11-23 I wrote "not read; the ruling does not depend on it" and was wrong | GPT's framing: write the decision and its premises first; any file the delivery cites as evidence for a claim I rely on is a premise; every excluded file is listed with its reason; unsure means the higher tier. Anything put to the student for a ruling is read in full at every tier |
| R2b. Tier 2-3 work is unchanged, so the gain is only at 0-1 | Accepted; most of the reviewer's time today goes to 0-1 gates (inference, no counts) |

### R3 Restructure

Adopt a router `core` (about 700 words, always loaded) plus four procedures (`dispatch`, `gate`, `launch`, `science`, each about 1,500 words or less) plus `reference/` (ENVIRONMENT, CASES, TALLY). The tally rule: a new incident is classified against existing rule ids; if covered, TALLY +1; at the second count the step becomes a script, a template, or another party's job.

Rejected: GPT's merge of dispatch and delivery into one procedure (rebuilds one large file; different triggers); Fable's sixth unit for rulings and consultations (one more trigger to misfire; its content is short and fits core and dispatch).

| Risk | Countermeasure |
|---|---|
| R3a. A valid rule is lost in the rewrite | A section-by-section map (every old section to its new place or to CASES); replay three recorded incidents (the cross-seed step last in the rehearsal; a training flow that never saves initial weights; a delivered test that rejects the prescribed fix) and require the new text to stop each |
| R3b. Cases out of context: I may not recognise a recurring situation | Each rule line keeps one case tag; CASES is read when classifying a new incident |
| R3c. Lines in flight (four of them) run under the old rules | An effective time; dispatches already sent keep their rules |
| R3d. About half a day to a day of reviewer time (estimate), no experimental progress | Staged: first a new core carrying R1, R2, R4 and the verified contradiction fixes; the full rewrite at a time when no truth read is waiting for a gate |

### R4 Check discipline v4

Adopt one consolidated text replacing v3 and its three notes, with an effective time and treatment of running work; the reviewer's error narratives move to CASES; default stop limited to four classes (a scientific constraint, truth, a one-shot step, remote state); "unsure: stop and ask" kept; rule 9 excludes the executor's own working drafts; rule 12 becomes "run the shared audited scan script".

| Risk | Countermeasure |
|---|---|
| R4a. Narrowing the default stop lets executors continue where they should stop | The four classes as an explicit list; "unsure: stop" unchanged |
| R4b. v4 is written by the reviewer and checked by Fable, same family | v4 takes effect only after a GPT review and the student's reading; until then v3 and the three notes are attached unchanged |

### Other departures from your proposals

- Launch token and trace diff (Fable Q4, GPT change 2): adopted for tier 3, for new packages only; not retrofitted to the two truth-read packages already gated (CL286, CL436), which each have a full walk and rehearsal; retrofitting is engineering churn.
- The blind replay benchmark of the gate (both S2): not built; only the three-incident replay in R3a.
- Fable's per-reply "what is each card doing" list: moved to the daily status, not every reply.
- The claims gate (Fable change 3): adopted, but only line numbers, counts, 64-hex digests, quoted outputs and "expect / must see / exactly / only" sentences require a claim id; dates and section numbers do not (otherwise most prose is flagged).

## 3 Questions

Answer in English, at most 2,000 words, headings Q1 to Q5. Commit to one view per question; give a probability where unsure.

- **Q1** For each countermeasure in section 2 (R1a to R4b): does it close the risk? If not, what failure remains, and what would close it? Name the step that does not hold.
- **Q2** R2a in particular: is the relaxation at tiers 0-1 compatible with the student's verbatim rules in section 1? If not, what is the least relaxation that still stops the reviewer from staying stuck in checking?
- **Q3** For each departure from your own proposal (the rejected alternatives in R1, R2, R3 and "Other departures"): which rejection is wrong, and why?
- **Q4** Given the facts in section 1 that you did not have before, which of your earlier recommendations would you now change?
- **Q5** What risk of the adoption plan as a whole is missing from section 2?

Which step does not hold?


## Appendix: the other consultant's answer to CL623 (GPT, RESPONSE_GPT_CL623.md, SHA-256 d0f780aa9173714e109c1fca7766dd3852c26fbf378b6a3166e2597d8083c309)

````markdown
## Q1

**The largest defect is that the reviewer can turn a mistaken belief about software into an instruction that stops an experiment.** The packet gives a clear example. The reviewer required a test to pass after a fix, although the test searched for a source key that the fix had to retain. An executor following the dispatch exactly would have to stop. Reading more files might have caught that instance. Building the acceptance condition from the governing decision and an executable example would prevent the same class of error across dispatches. [Executor dispatch §1; Delivery gate §2]

I verified the SHA-256 of the [consultation packet](D:/Codex/2026-10-23/task-5/cl623_external_view_skills/PACKET_SKILLS_CL623.md) against the value supplied. Throughout, **Research** means `research-gatekeeping-discipline`, **Executor dispatch** means `executor-dispatch-writing`, **Delivery gate** means `delivery-gate-procedure`, **Result reading** means `result-reading-discipline`, **Pre-launch** means `pre-launch-gate`, and **Check** means check discipline v3 and its application notes in packet §5. Section references below refer to those texts. I treated the incidents as the reviewer's reports. The packet does not independently establish their frequency.

| Text | Defect and consequence | What I would preserve or change |
|---|---|---|
| **Research** | §5 instructs the reader to attach the discipline verbatim while identifying v2 as current and displaying seven numbered rules. §7.1 also points future remedies at v2. Executor dispatch §5 specifies v3 and three later notes. The two skills give different instructions for the same artifact. Requiring a rejected alternative for every comment and asking a fresh session to spot-check whether *each* judgment compared alternatives rewards invented alternatives for simple matters. [Research §§1.2, 5, 7.1, 9; Executor dispatch §5] | Retain independent judgment, the distinction between a user ruling and a reviewer constraint, and the obligation to seek a remedy for missing evidence. Require comparison of alternatives when the choice could change an experiment or claim. Keep one authoritative dispatch policy. [Research §§1.1–1.2, 2, 5] |
| **Executor dispatch** | §1 excludes the reviewer's previous records as sources, then directs the reviewer to use those records before requesting a server measurement. An old receipt can establish what happened then. A live-state claim needs evidence current enough for the decision, sometimes obtainable only by the executor. §2 says to apply a new rule to running work, while §3 requires prospective effect and explicit treatment of running work. §3's full-path requirement would also disclose a sealed judgment if applied literally to the digest-only handoff in §8. [Executor dispatch §§1–4, 8; Delivery gate §0; Research §1.1] | Classify facts as historical, current, or normative. Give every operational rule an effective event and an explicit policy for active runs. Mark blind commitments as a typed exception to path disclosure. Move host conventions, session identities, bridge paths, and current policy digests into a versioned project manifest. [Executor dispatch §§1, 3, 5, 7–8, 11] |
| **Delivery gate** | §1 says both to verify every claim and to stop at what the gate rests on. §2 expands reading to every named file and everything the scripts import, read, or send. One listing or text search cannot establish that closure for dynamic imports and runtime-selected paths. §4 permits selected reading of long tables but elsewhere treats local availability as enough to require opening a file. A checked reading box establishes little about whether the reviewer tested the proposition that matters. [Delivery gate §§1–2, 4] | Retain the whole delivery report, source checks for every decision premise, and the distinction between reading and checking. Inventory dependencies from the actual decision and production entry. Move document IDs, journal layout, host clock observations and dated session mappings into project state. A matching historical prefix establishes that the current bytes have that prefix. It cannot establish an uninterrupted history of append-only writes. [Delivery gate §§0–4, 6] |
| **Result reading** | The theorem/count/inference labels suit substantive claims, but requiring one for every sentence is awkward for definitions, design choices and instructions. Scanning for “is” provides little discrimination. §6 imposes vocabulary rules even where §4 would permit a literature claim supported by a search. §8 embeds development results and a frozen formula without specifying the convention for zero residual, where the displayed unit vector and denominator need interpretation. A future agent could confidently apply the wrong version or domain. [Result reading §§1, 3–4, 6–8] | Retain the checks on aggregation, shared futures, mechanical agreement and decision-time information. Apply evidence labels to paper claims. Put the formula, domain conventions and numbers in a versioned scientific reference bound to the analysis. [Result reading §§1–3, 7–8] |
| **Pre-launch** | This is the strongest skill. Its walk asks what the next process inherits, and its inventory asks where the promised evidence is actually written. But “more than a few hours” is an unstable boundary, “each exception path” has no finite operational definition, and searching for six verbs can miss an implicit obligation such as “the two arms start identically.” A rehearsal can exercise the production control path while still leaving truth-dependent behavior uncertain. [Pre-launch §§0–2, 4] | Keep both mandatory products. Define the spend event, the evidence that becomes irretrievable, the production boundaries to exercise, and the residual uncertainty. Keep historical machine names and paths in case fixtures. Record the exact launch identity in project state. [Pre-launch §§1–5; packet §2] |
| **Check** | Rules 1, 5 and 8 give a broad stop instruction. Note 02r2 §§B–C creates a narrow self-repair exception, and supplement §1 clarifies that a broken parser of stored remote output can qualify. Note 01 grants default search scopes that rule 13 alone leaves unclear. A recipient must reconstruct the effective rule from four documents. Rule 12 asks for *all* relevant calls, which is unverifiable when an agent or tool omits history. A zero-match command scan is particularly weak evidence for absence of overwrites performed inside a program. [Check rules 1–2, 5, 8, 10, 12–13; note 01 §§1–6; note 02r2 §§A–C; supplement §§1–3] | Publish a consolidated, owner-approved successor with effective-from-receipt semantics. Preserve first outputs, authorized search boundaries, immutable deliveries and one-shot stops. Scope saved audit scripts to evidence used for a gate. Report log coverage separately from matches. Keep the exact v3 attachment and notes until the successor is approved. [Check rules 1–3, 6–13; Executor dispatch §5] |

## Q2

**I would use one always-loaded routing skill and three procedures loaded at the decision they govern.** The student currently requires all five invocations, so adjusting descriptions alone would save no reading. Changing the loading rule requires the student's adoption. [Packet §§1–2; frontmatter of all five skills]

| Current description | Trigger judgment and proposed disposition |
|---|---|
| **Research** | High recall, little selectivity. Its description names deliveries, dispatches, rulings and truth reads, duplicating the specialized procedures. Make it the router. Keep authority, scientific purpose, evidence freshness and escalation here. Move the detailed procedures out. [Research frontmatter, §§0–3, 5–8] |
| **Executor dispatch** | “Any … reply” and “before approving anything” pull ordinary replies, scientific advice and launch authorization into the same workflow. Merge dispatch and delivery into an **evidence and decision** procedure with separate entry points for specifying work, judging returned evidence and issuing a ruling. All three should use the same record of the decision, its authority and its tests. [Executor dispatch frontmatter, §§1, 4–6, 8, 10a; Delivery gate §§1–2] |
| **Delivery gate** | Receipt of a delivery or stop report is a good trigger. A new day or compaction is a different event, even if no delivery exists. Put context recovery in the router and make its first action recovering the last decision and outstanding work for the active line. [Delivery gate frontmatter, §§0–1, 4] |
| **Result reading** | Keep it as the **scientific design and interpretation** procedure. Its description already covers analysis choice as well as interpretation. Add explicit triggers for proposing an expensive experiment, choosing a control and freezing the claim that the experiment can resolve. A question about certainty should trigger it when the uncertainty concerns science. [Result reading frontmatter, §§1, 3–6] |
| **Pre-launch** | Keep it separate. Trigger it at a proposed irreversible authorization or at the freeze that determines what the run can observe. Include conditional and unattended entries. Do not require a fresh full walk for every draft that merely discusses such a launch. Bind the eventual authorization to the reviewed revision. [Pre-launch frontmatter, §§0–3; Executor dispatch §§2, 5–6] |

Assign one owner to each shared rule. Pre-launch owns production-order rehearsal, the decision procedure owns artifact identity and acceptance, and the science procedure owns estimands and claim strength. Other procedures consume the resulting records. The stale v2 instruction demonstrates that duplication has already produced drift. [Research §§4–7.2; Executor dispatch §§2, 5–6; Delivery gate §2; Result reading §§1–3; Pre-launch §§1–2]

## Q3

**Incident accretion is valuable for discovering rules and poor as the primary interface for applying them.** Executor dispatch §10a records a same-day recurrence despite an existing instruction that expectations need source evidence. Delivery gate §2 records a case in which the relevant deploy output had been displayed and read. The missing action was to apply the proposed condition to that output. These examples justify changing the work product. They do not establish a model-wide failure rate or prove which text length is optimal. [Executor dispatch §§1, 3, 10a; Delivery gate §2; packet §1]

I would budget **350–500 words for the router, 600–900 per procedure, and one screen for each action template**. Those are design targets. Order each procedure by when the reviewer can still change the outcome: trigger, decision and authority, required inputs, checks, disposition, receipt. Put the highest-cost stop beside the action that spends the resource. A routine delivery should open directly on the decision record. A truth authorization should open directly on the production walk and evidence inventory. [Research §§2, 6–7.2; Executor dispatch §§5–6; Delivery gate §1; Pre-launch §§0–3]

Move dated cases to a searchable appendix and convert the best ones into regression fixtures. Three particularly good fixtures are a rehearsal that runs the cross-seed step last, a training mode that never saves initialization, and a delivered test that rejects the proposed fix. For each, specify which gate must refuse, what evidence should identify the cause, and the smallest corrected case that should pass. A new incident earns a new active instruction only if the existing gate would pass the bad fixture. [Executor dispatch §1; Pre-launch §4]

## Q4

Mechanize the facts a program can establish. Leave the reviewer responsible for whether the test represents the scientific requirement. My proposed tools would have these contracts.

| Tool and source | Inputs | Output | Refusal or limit |
|---|---|---|---|
| **Claim validator** [Executor dispatch §§1, 3, 10a; Research §4] | Structured decision claims, immutable source identifiers, selectors or calculations, expected predicate, and authorized stored examples | Observed and expected values, units, source version, match result, and draft sentences lacking a claim binding | Refuse an unresolved decision premise, wrong unit, stale binding or failed predicate. A prose scan can flag omissions but cannot certify semantic completeness. |
| **Reading inventory** [Delivery gate §§1–2, 4; Pre-launch §§1–2; Check rule 13] | Decision premises, named permitted roots, bound entry/config, declared imports and runtime trace where available | Per premise, governing clause, producer, consumer, coverage, inspected ranges, and unresolved dynamic bindings | Refuse an unread decision dependency or out-of-scope traversal. Mark an unresolved dependency explicitly. A file-open event cannot certify comprehension. |
| **Dispatch renderer and policy resolver** [Research §5; Executor dispatch §§3–5, 8; Check notes 01 and 02r2] | Current ruling, recipient, artifact manifest, approved policy version, acceptance records, allowed operations | One immutable dispatch with exact attachment bytes, paths and digests where disclosable, separate approval identity, and effective time | Refuse conflicting effective rules, superseded inputs, missing authority, a blind handoff that embeds the sealed path, or a launch embedded in a preparation-only dispatch. |
| **Commit and time receipt** [Executor dispatch §§3, 10–11; Delivery gate §§1, 3–4] | Staged bytes, destination, supersession relation, source and destination clocks where relevant | Pre-transfer and device-side hashes, byte counts, timestamp with zone and clock source, and verified destination | Refuse mismatched bytes, collision with a released artifact, or missing device receipt. Report uncertain cross-host ordering when clock evidence cannot resolve it. Use an identified byte-length snapshot for a growing log. |
| **Production rehearsal comparator** [Executor dispatch §§2, 6; Delivery gate §2; Pre-launch §§1–2] | Production entry/config and dependency identities, label-free fixtures, expected process/event sequence, evidence obligations, injected failures | Paired traces through the last write, first-spend boundary, missing transitions, expected failure outcomes and evidence receipts | Refuse a skipped post-spend transition, a fixture collapsing distinct producer paths, or missing capture of a vanishing artifact. Keep truth-dependent outcomes marked conditional. |
| **Access and sealing guard** [Research §§6–7.2; Delivery gate §2; Check rules 7, 9, 11; Pre-launch §§1–3] | Owner authorization, frozen identities, split/seed/purpose, remaining budget, allowed outputs and durable attempt state | Serialized authorization and access events, spend state, durable result/seal receipt or explicit interrupted state | Refuse duplicate or concurrent spends, changed identities, excess budget, existing seal destination or ambiguous prior attempt. Crash recovery follows the frozen attempt rule. |
| **Scope and command audit** [Check rules 8–13; note 01 §§1–6; Delivery gate §2] | Effective allowlist, executor and delegated-session logs, capture interval and logger coverage | Preventive scope decision where enforcement exists, matched operations, missing intervals, and links to first raw failures | Refuse unauthorized access or mutation at the enforcement point. Refuse to report “zero across the session” when only part of it was observable. |

## Q5

**Size the review by what a mistaken approval can spend, expose, or commit the paper to.** Use the lightest tier that verifies every premise of the actual decision. An unread premise remains a blocker at every tier. The reviewer must name the decision before selecting its evidence, so “low stakes” cannot become a retrospective excuse for skipping an inconvenient file. This reconciles the student's same-turn verification rule with the instruction to stop auditing when the experiment can proceed. [Packet §2; Research §§2–3, 7; Delivery gate §§1–2, 4]

| Tier | Required work and stopping point |
|---|---|
| **Reversible engineering inside frozen constraints** | Executor fixes and logs the problem under the effective check discipline. Preserve first failures and observed values. Reviewer checks the claimed effect and relevant authoritative inputs once at delivery. Drop ceremonial alternatives, independent scalar-by-scalar recalculation unrelated to the decision, and a new consultation for a harness repair. [Research §§1.2, 3, 7; Executor dispatch §§7–9; Delivery gate §§1–2; Check note 02r2 §§B–C] |
| **Scientific decision with reversible execution** | Read the governing text and every material dependency. Check estimand, denominator, selection, evidence and strongest rival explanation. Consult when an unresolved choice could change the claim and the consultation could resolve it. Replace automatic dual consultation for every uncertain threshold with that test. [Research §§1.2, 2–4; Executor dispatch §4; Result reading §§1–4] |
| **Irreversible access, release, freeze or costly launch** | Require the existing walk and inventory. Verify all later units’ label-free prerequisites before the first spend. Rehearse the actual process order, measure the bound inputs, and show recovery on both sides of the spend. For training, capture state at the exact point required by the design. For sealing, verify the approved bytes, destination and durable receipt. Keep the independent final review where required. [Check rules 7, 9, 11; Pre-launch §§0–4; Research §§6–7.2] |

The largest remaining weakness is **the interval between checking and acting**. A correct table cannot stop another launcher consuming the same authorization, or recover a result lost after truth was opened. Bind the gate to execution, serialize access accounting, and rehearse crashes after reservation, after opening truth, and after persisting the registered result. An outcome with uncertain spend remains blocked for owner adjudication. For a multi-day training run, a small real-entry startup and demonstrable capture of the actual initial state buy more than a longer review of a configuration that merely predicts that state. [Pre-launch §§1–2, 4; Executor dispatch §2; Delivery gate §2]

## Q6

**Result reading is a strong interpretation guide and an incomplete experiment-design gate.** It already asks about positive-control feasibility, selection on both arms, sampling units, ablation, shared futures, and what follows each possible outcome. The missing deliverable is one prospective argument showing that the *chosen experiment* can distinguish the intended scientific claim from its strongest competitor at the available precision. [Result reading §§1–4, 6–7]

For this project, separate two questions. How much improvement can a hindsight oracle find under a fixed budget? How much can a selector using decision-time information realize? The first can grow with candidate count even when usable ranking information is weak. A poor selector result can also arise from a weak selector or a broken fitting procedure. The design needs observations that discriminate among these explanations. [Packet §1; Result reading §§2–4]

Before freeze, specify a matched-budget baseline, a positive control with known usable signal that goes through the same fitting and evaluation path, and a negative control that breaks the proposed ranking signal while preserving eligibility, candidate counts and relevant grouping. Justify the negative control's exchangeability. Fix the unit of inference, weights, meaningful gain, precision calculation, multiplicity treatment and tuning boundary. Use permitted development or synthetic data for design. Keep confirmation sealed. If an earlier result motivates a stronger selector, register it prospectively. [Research §§3, 6; Result reading §§1–4, 6; Pre-launch §§0–2]

Write the outcome-to-claim table **before** choosing the expensive run. Example entries for a decision-time selector would be:

| Prospective outcome | Permitted interpretation |
|---|---|
| Controls behave as predicted and the selector clears the registered meaningful-gain criterion | This selector realizes measurable gain at the specified budget, for the registered population and predictors. State the magnitude and uncertainty. |
| Controls pass and the interval excludes a meaningful gain | The tested selector falls short of that gain within scope. The result constrains this policy and design. |
| Controls pass and the interval spans both negligible and meaningful gain | The experiment leaves the practical question unresolved. Further spending requires a design with better discrimination. |
| The positive control fails or the negative control shows unexplained gain | The result cannot adjudicate usable ranking signal. Diagnose sensitivity, selection, leakage or the control's assumptions using permitted evidence. |

This table belongs in Result reading §4 at design time and in §7 beside the eventual result. Its most important column in practice is the next research decision. If every plausible outcome would lead to the same next experiment, reconsider spending the budget now. [Result reading §§4, 6–7]

## Q7

**Have the executor produce an executable acceptance proposal and the reviewer approve its scientific meaning. Generate the dispatch from the approved proposal.** The reviewer retains control of the question, constraints, criterion and authorization. The executor supplies the production entry, the actual field or event that represents the criterion, the existing tests that cover it, and the producer/consumer chain. This uses the executor's access to the target environment without treating its factual claims as self-validating. [Research §§2–3, 6; Executor dispatch §§1–6; Delivery gate §§0–2]

Use two stages. A preparation dispatch authorizes only permitted probes and label-free rehearsal. The resulting candidate contains a positive transcript and a plausible negative transcript that the predicate must reject. The reviewer independently checks the mapping from governing clause to predicate, tests the candidate against both transcripts, and resolves contradictions with existing tests. A renderer then inserts the approved predicate and its digest into the execution dispatch. An output spelling with no scientific or operational significance need never become an acceptance condition. If no representative transcript exists, the preparation stage remains open. [Executor dispatch §§1, 3, 5–7, 10a; Pre-launch §§1–3]

Applied to the source-key incident, this process would force a choice before release. If the governing decision requires preserving the key, a test that fails on its presence cannot certify the fix. If the governing decision genuinely forbids the key, the proposed fix fails. The student only needs to rule if the governing requirement itself is unsettled. [Executor dispatch §§1, 4; Research §2]

## Q8

These are ranked changes. Time figures are **my estimates of incremental reviewer time** with templates and tools available. They exclude initial implementation and executor rehearsal time. The packet provides no measured gate timings for these proposals.

**1. Make acceptance executable before an execution dispatch.** Replace Executor dispatch §5 item 7 and the output-expectation portion of §10a with the following. Retain §10a's checks on other factual claims.

> For each condition that can stop execution or determine acceptance, record its governing clause, the property being tested, the bound producer and consumer, the predicate, and the observed result on a permitted example. Include an example that should pass and a plausible violation that should fail. Check which delivered tests already exercise the property and resolve conflicting expectations before release.
>
> The executor may prepare these materials under a preparation-only dispatch. The reviewer checks the scientific meaning and the two outcomes. Generate the execution dispatch from the approved record. If a representative example is unavailable, authorize preparation of that example within the existing data boundary. Release execution only after the predicate is supported. A change made after seeing output retains the first output, the old criterion, the new criterion, and the governing authority for the change.

Prevents impossible test orders, invented output literals and acceptance by a predicate that always passes. **Estimated cost:** 5–15 minutes per new consequential predicate, near zero for rendering an unchanged approved one. [Executor dispatch §§1, 3, 5–7, 10a; Delivery gate §2]

**2. Bind the irreversible gate to the act that spends the resource.** Add to Pre-launch §3, before the approval decision.

> Identify the first irreversible event and the durable state immediately before and after it. Bind the authorization to the exact entry, configuration, dependencies, inputs, destination, scope and attempt identifier. At execution, verify those bindings and acquire exclusive authority for that attempt. For a truth read, record the attempt durably before opening truth and apply the frozen spend rule. For sealing, persist and verify the identity of the sealed object. For training, capture each required transient state at the point specified in the inventory.
>
> Rehearse interruption before spend, immediately after spend, and after the registered result is persisted. Record which states permit continuation, which require a new decision, and which prohibit a repeat. An ambiguous spend blocks another attempt. A failure in optional reporting must preserve the registered result and the accuracy of the access record.

Prevents double spending, authorization of different bytes, and delayed discovery that promised evidence vanished. **Estimated cost:** 15–30 minutes for a new execution path, 3–5 minutes to check unchanged bindings on reuse. [Pre-launch §§1–4; Research §6; Delivery gate §2]

**3. Scope the reading inventory to a decision with explicit dependencies.** Replace the inventory paragraph in Delivery gate §2 and its blanket local-file requirement in §4 with the following.

> Before judging, state the decision, its stakes and every premise that can change it. Read the delivery report and the governing ruling or registration. For each premise, inspect the original evidence and follow its actual producer, consumer, configuration and external bindings far enough to establish the premise. Expand the inventory whenever a new dependency appears. Record the inspected revision and range, the check performed and the finding. Record material mentioned in the delivery but outside the decision, with the reason for exclusion.
>
> A reachable unread dependency blocks the ruling. An unreachable dependency is named with the evidence needed to resolve it. Honor any wider reading scope set by the owner. Apply the full pre-launch walk and evidence inventory when the decision authorizes a freeze or irreversible action.

Prevents both ruling from a report summary and reading unrelated files simply to empty an inventory. **Estimated cost:** 2–5 minutes to frame a routine gate, followed by the checks its premises actually require. [Delivery gate §§1–2, 4; Research §§2, 7; Pre-launch §§0–3]

**4. Require a discriminating scientific design before a costly experiment.** Add at the start of Result reading §4.

> Before proposing a costly or confirmatory experiment, write the paper question, target population, estimand, budget, baseline, decision-time information, and smallest effect that would change the conclusion. Name the strongest competing explanation. Specify one feasible contrast that separates it from the intended explanation, a positive control that can demonstrate sensitivity, and a justified negative control where applicable. Explain what each arm preserves and changes.
>
> Fix the sampling unit, weighting, uncertainty procedure, tuning boundary, and expected precision using permitted evidence. For success, a precise small effect, an inconclusive result, and control failure, write the strongest permitted claim and the next scientific decision. If the design cannot distinguish outcomes that matter, redesign it before requesting the spend. Record any post-result redesign as a new prospective experiment.

Prevents spending a sealed read or GPU week on a result that cannot distinguish a weak selector from absence of useful signal. **Estimated cost:** 20–40 minutes for a new scientific design, with the record reused at approval and interpretation. [Result reading §§1–4, 6–7; Research §§0, 3]

**5. Publish one effective executor policy.** Replace the policy-version and attachment instructions in Research §§5, 7.1 and Executor dispatch §5 item 10 with the following.

> The project policy manifest identifies the owner-approved check discipline, its effective time, its attachment files and their digests. The dispatch renderer verifies and appends the exact approved texts. While v3 is active, include its required rule block and all three application notes. Record the resolved version on the dispatch. A sealed-judgment handoff exposes only its commitment as specified by the consultation procedure.
>
> A proposed policy change states the triggering event, affected operations, treatment of active runs, failure disposition and superseded text. Test the proposal against one case that must stop and one that may continue. The owner approves a consolidated successor before it takes effect. Historical dispatches retain the policy and effective time under which they were issued.

Prevents v2/v3 drift and repeated mistakes about parser repairs, recursive search and treatment of work already running. **Estimated cost:** under one minute per rendered dispatch, about 10–20 minutes of review per policy revision. [Research §§1.1, 5, 7.1; Executor dispatch §§3, 5, 8; Check notes 01, 02r2 and supplement]

## Q9

**Make change 1.** It addresses the recurring error at the most useful moment, while the expectation is still cheap to change and before it can stop an executor. It also preserves a critical division of responsibility. The executor demonstrates what the software emits. The reviewer decides whether observing it would establish the scientific or operational requirement. The positive and negative examples give the student a compact way to audit both judgments. Success can be measured directly by counting dispatches corrected because a reviewer-authored predicate rejected valid behavior or accepted a known violation. [Executor dispatch §§1, 3, 5–7, 10a; Delivery gate §2]

## S1

The packet was sufficient to identify textual conflicts and recommend a design. The following missing facts limit estimates of effectiveness, cost and implementation feasibility. [Packet §§1–3]

- **Exposure and outcome counts.** Number of dispatches, gates and launches by type, which skill version was active for each, how many passed correctly, and which caused false stops, escaped defects, lost reads or delays. Incidents supply examples without the denominator needed to estimate risk reduction. [Executor dispatch §§1, 10a; Pre-launch §4]
- **Time and opportunity costs.** Reviewer, executor and student time per gate, handoff and consultation, GPU queue costs, and the cost of rerunning representative jobs. These determine the practical boundaries between tiers. [Research §3; Executor dispatch §§8–9; Pre-launch §0]
- **Implementation and visibility.** Which proposed checks already exist as runnable tools, whether the interface can require their receipts before release, and which delegated tool calls, filesystem operations and runtime bindings the available logs actually capture. [Executor dispatch §§5, 10a–11; Delivery gate §§2–3; Check rules 10–13]
- **Exact authority and failure semantics.** The governing definitions of reserve, open, spend, retry and seal for each protected split, who may authorize recovery, and the concurrency, locking and durability facilities available on each host. [Research §§2, 6; Delivery gate §2; Pre-launch §§1–3]
- **Scientific quantities needed to choose a specific experiment.** Registered endpoint and dependence structure for the proposed next contrast, justified meaningful effect, variance or precision on permitted data, control feasibility, and tuning and replication budgets. The packet supports a design procedure, not a numerical threshold choice. [Result reading §§1–4, 8; packet §1]
- **Independent verification.** Original incident artifacts, exact owner rulings behind the paraphrased working rules, and the reviewer's actual skill-loading and release receipts. These would be needed to distinguish a defective rule from a sound rule that was skipped or technically unenforceable. [Packet §§1–2; Research §§2, 9; Executor dispatch §§4, 10a]

## S2

**Evaluate the gate itself on both kinds of error.** Build a small, versioned set of paired cases from the incidents. One pair should contain a valid delivery and the same delivery with a consequential defect. Another should contain a genuine server-state mismatch and a parser fault over unchanged stored output. Run proposed revisions blind to the intended dispositions. Record unsafe approvals, unnecessary stops, time to a correct decision, and whether the reviewer cited the evidence that actually distinguishes the pair. A policy that catches one more defect by stopping every valid case would then have a visible cost. This gives the student a way to retire rules as well as add them. [Research §§7.1, 9; Executor dispatch §§7, 10a; Check note 02r2 §§B–C and supplement §1; Pre-launch §4]
````
