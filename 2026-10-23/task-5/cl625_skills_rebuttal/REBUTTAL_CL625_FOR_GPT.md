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


## Appendix: the other consultant's answer to CL623 (Fable 5.2, RESPONSE_CL623.md, SHA-256 8748775d429df157917da928407a76797357e88b10963ab3ab7c28dc852945bd)

````markdown
Abbreviations: RGD = research-gatekeeping-discipline, EDW = executor-dispatch-writing, DGP = delivery-gate-procedure, RRD = result-reading-discipline, PLG = pre-launch-gate, CD = check discipline v3 and its notes.

Overall view: most individual rules are true lessons. The system fails in four ways: its form (19,163 words of prose, loaded in layers), a reviewer that prescribes engineering the student's rules assign to executors, no sizing of effort to stakes, and almost no design-stage science.

## Q1 Defects per skill

**RGD**

- **Stale and self-contradictory on the check discipline.** §5 and §7.1 say "now v2", while the first bullet of §5 requires rule 13, which exists only in v3, and EDW §5 item 10 binds v3. §5 says "the check discipline below, attached verbatim", but "below" is an English paraphrase of v1's seven rules. v3 is dated 11-22 23:16, so drift happened within about a day.
- **Who rules on a re-read of truth.** §6 item 3 (and CD rule 7) say the reviewer rules. The packet's setting says the student makes final rulings, and a re-read is a scientific decision.
- **Derivation in place of measurement.** §2 says never hand him an inference in place of a measurement a frozen clause requires. PLG §2 rule 3 offers exactly that as its third option. Both hold only with a missing scope sentence: allowed before the freeze, not after.
- **Six questions against screening.** §1.2 applies six questions, plus a rejected alternative, to every comment. Its added lines say to screen first and put the rest on a "not doing" list. The order is unstated.
- **The screen drops science.** Its three keep-criteria (wasted truth access, disagreement with the registration, a check that cannot fail) are all about process. A comment such as "this control does not separate explanation X" fits none of them. The screen needs a scope: engineering and package reviews only.
- **Own records as sources.** §4 says nothing is copied from my own earlier records, and EDW §1's opening says they are not sources. EDW §1 (the "fact I am about to ask the executor to fetch" row) and §4 (dossier) fault the reviewer for not using them. The missing distinction is that records are authoritative for history (rulings, ended runs) and only pointers for current state and numbers.
- **Who walks the real run.** §6 item 5 and EDW §2 say the owning session walks the code. The added lines of §6 and PLG §1 say "I walk".
- **Uncheckable rules.** "Leave traces that it was followed" (header), "step back first" (§0), and §9.
- **Cost above benefit.** §1.1 sealing with a four-column comparison for every consultation, and §1.2 on every comment. Both are worth it for scientific consultations and tier-3 steps (Q5), not for engineering reviews.

**EDW**

- **Cannot be complied with.** Several §1 rows require a query on a server ("one read-only query now", "check on the target host", disk and read speed, process state). The reviewer has no server access (DGP §0 item 5). These must become executor-verified preconditions.
- **§10a is prose about a script.** No script is shown as shipped (I put 0.8 on it being improvised each time). Step 1 has the reviewer pick out its own claims, so claims it does not recognise as claims escape, which is the original failure.
- **"Stricter or equal, never looser" is undefined.** "Three OK lines" corrected to two is neither. §10a also collides with §4 ("do not propose relaxing the criterion that failed"). Neither separates a registered criterion from a reviewer-written acceptance string.
- **Unbounded reading.** §1 (recommendation row) says "all code the decision touches, line by line".
- **§7 has no carrier.** Its standing boundaries (observed beside expected, fault-injection expectations, exemption lists) are not in CD v3 and have no slot in §5, so they reach executors only if retyped.
- **Second versions of the same rule.** §3 ("where a test runs") restates Note 02 section A in another language. §9 restates RGD §3. §8 restates RGD §1.1 and §1.2.
- **Misfiled.** §4 holds the rules for asking the user for a ruling, which the description line does not mention.
- **Stale.** §5 item 10 hard-codes digests. §5 item 3 is a transition notice. §11 has tool names and "wait a few seconds" (a superstition once size and digest are compared). The rule "largest clNNN plus one" races if executors also allocate numbers.
- **Cost above benefit.** Two §1 rows have the reviewer prescribe a fix or simulate a renaming rule in a container. The reviewer should not be ruling on those matters at all (Q7).

**DGP**

- **Three-way contradiction on reading.** §2 (reading inventory) allows no row "on the PC, not read" and forbids "the ruling does not depend on it". §4 allows a long report to be read in part. §4 also lets "adopted, pending acceptance" stand for one ruling with raw outputs unopened. §1 step 3 presupposes partial reads.
- **Scope of the gate.** §1 steps 4 and 5 say "every claim" and "recompute wherever possible". §1's last line says "check what the gate rests on and stop there". There is no tie-break.
- **The inventory closure is undefined.** "Every file those scripts import, read or send" has no boundary for third-party libraries or terabyte data. Taken literally it lists protected truth paths, against RGD §6's last bullet.
- **Misfiled.** §4 "Bookkeeping" holds about twenty rules that are not bookkeeping (reading order, overruling an executor, the already-answered check).
- **Stale.** §0 URLs and IDs. §6, which voids itself ("the mapping changes"). The 11-06 clock offset in §2. API call names in §1 step 9.

**RRD**

- **§8 hard-codes development numbers** inside a skill, against RGD §4, and it will outlive v0.10.
- **Uncheckable wording rules.** §1 step 5 scans for "is" and "means". §6 bans "depend" and "causal" outright, where its own next clause (operational definitions) is the real rule.
- **Priors without a home.** §4's recorded priors have no file and no tally.
- **Misfiled.** §4's speed-means bullet (bf16 and so on) is a launch rule.
- **Load.** "Invoke RGD first" adds 4,093 words to read one result.

**PLG**

- **Vague scope.** §0 says "more than a few hours".
- **The walk is reading by a party that cannot execute.** Nothing requires a machine trace (Q4).
- **§1 rule 7's "first spend" is undefined for trainings**, where spending starts at step 0.
- **Missing rows.** There is no liveness row (§4 records a controller dead for thirteen hours), no remaining-budget row, and no config comparison.
- **§4 is about 40% narrative** with code line numbers that later revisions will shift.
- **Four definitions of one-shot.** RGD §7.2, EDW §6, PLG §0 and CD rule 11 differ. Rule 11's list omits unattended launches and long trainings, leaving them to its catch-all.

**CD v3 and notes**

- **Four layered texts** with "the note prevails" clauses, carrying the reviewer's error narratives and a reference to a never-sent file. Consolidate into a clean v4.
- **Rule 10 against Note 02 A.1.** Rule 10 requires checks as script files, not inline. A.1 requires server diagnostics that write nothing on the server. The transport (a local script piped over SSH) is unstated.
- **Rule 9** read literally forbids overwriting the executor's own working drafts.
- **Default-stop through a human courier.** Rules 1 and 5 make "stop" the default, and each stop is a hand-carried round. Note 02 sections B and C and Supplement 01 point 2 patch that default case by case, with opposite defaults for "unsure".
- **Rule 12 is self-reported.** It is unclear whether it covers subagent transcripts.

## Q2 Structure and triggering

The split is not right. Every skill says "invoke RGD first", so nothing is really split:

| Task | Skills loaded | Words |
|---|---|---|
| Dispatch | RGD + EDW | 11,164 |
| Gate that ends in a dispatch | RGD + DGP + EDW | 14,890 |
| Launch | RGD + EDW + DGP + PLG | 17,152 |

**Duplication is heavy and has already drifted** (v2 against v3, the one-shot definitions). The same rules sit in several places:

| Rule | Places |
|---|---|
| Sealed judgement | RGD §1.1, EDW §8 |
| Screening comments | RGD §1.2, EDW §8 |
| Four-part ruling request | RGD §2, EDW §4, PLG §3 |
| "Already answered" dossier | RGD §2, EDW §4, DGP §4 |
| One-shot audit | RGD §6 and §7.2, EDW §2 and §6, DGP §2, PLG |
| Stand-in against real data | RGD §6, EDW §2, DGP §2 |
| The −29.9/+6.7 case | RGD §4, DGP §2, RRD §2 |
| The CL417 initial weights | six places |

**Description lines**

- **RGD** fires on everything by design. That is acceptable for a core, not for 4,093 words.
- **EDW** fires on nearly every turn ("any reply to an executor"). It omits "asking the user for a ruling" and "recommendation", although §4 governs both.
- **DGP** binds two unrelated triggers, a pasted delivery and compaction or start of day. Recovery deserves its own short unit.
- **RRD** is good, but it lacks "writing or revising a registration or design" and "before dispatching a new experiment". It will under-trigger when results arrive inside a delivery, because DGP fires instead.
- **PLG** will under-trigger on launches that arrive in disguise: "second attempt", "resume", "restart after crash", "redeploy the daemon", "extend the wait". Add those words.

**Proposed split.** Each rule lives in one place and the others cite its id.

1. `core` (700 words or fewer, always loaded): goals, the tier rule (Q5), the science/engineering boundary, four root checks (RGD §2's pattern list), and a routing table.
2. `dispatch`: template plus claims block.
3. `gate`: delivery procedure.
4. `launch`: PLG, absorbing RGD §6 and §7.2, EDW §2 and §6, and the one-shot items of DGP §2.
5. `science`: the design memo plus RRD.
6. `rulings-and-consultations`: RGD §1 and §2, EDW §4 and §8.
7. `reference/` (not skills): `ENVIRONMENT.md` (URLs, bridge quirks, session names, the current discipline pointer), `CASES.md`, `TALLY.md`.

## Q3 Form

Incident accretion is not effective as the primary form. I put about 0.85 on it making compliance worse within weeks at the present growth rate.

1. **The texts are their own evidence.** EDW §10a says the rule was broken the day it was written. DGP §2 says the rule had been stated four times the night before. RGD §2 lists four patterns that recur under different surface details.
2. **These are not failures of knowledge.** At the moment of error the rule was in context. What drove the action was the most salient thing on screen, the executor's report. Rule 212 of about 300, loaded 20,000 tokens earlier, did not. More text lowers the salience of each rule.
3. **Cases bind to surface features.** "Three OK lines" and "pgrep" teach those cases. The four-pattern compression in RGD §2 is the part that generalises, and it is buried mid-file.
4. **Accretion only ratchets.** Nothing is retired, merged or measured. One day (11-23) added a large share of the text.
5. **Hand-made artefacts add error surface.** Every artefact written by hand (gate record, claims file, inventory) is a new place for the same errors. DGP §1 step 8 and EDW §1's last row record exactly that.

The reviewer's own diagnosis in EDW §10a is correct: "a step that cannot be skipped". But a paragraph saying "I run one script" can be skipped. Only a script on the only path to commit cannot.

**A better form, concretely**

- **Budget.** Core 700 words or fewer; each procedure skill 1,200 or fewer; one line in means one line out.
- **Ordering.** The tier line comes first. Then numbered steps in order of action, each ending in an artefact that a script produces or validates. The refusal conditions are repeated in the last five lines.
- **Rule style.** Imperative, with one clause of reason and at most one bracketed case tag.
- **Cases.** They go to `reference/CASES.md`, keyed by rule id. They are loaded only when classifying a new incident or when a rule is disputed.
- **New incidents.** Classify against existing ids first. If a rule already covered it, add no sentence and add one to the tally. On the second count, move the step into a script or template or to another party.
- **Templates over rules.** Dispatch, ruling request, gate record, walk, evidence and design memo each get a template with required fields that a linter checks.
- **Test the form.** Replay five recorded incidents (same inputs, fresh session, new skills) and count recurrences. `CASES.md` doubles as the regression suite.

## Q4 Mechanisation

| Script (in the skill folder) | Input | Output | Refuses when |
|---|---|---|---|
| `commit_gate.py` (claims, clock, commit) | Draft with a `claims` block (text in Q8 change 3) | `CLAIMS_<file>.txt` with observed beside expected; `{{NOW}}` filled from the clock; device size and digest receipt; the reply block to paste | A claim fails; a number, 64-hex string, `path:line` or "expect/exactly/only" in the prose has no claim id; a referenced file lacks full path and SHA; a time of day was typed; device digest differs from local; the attached discipline differs from `DISCIPLINE_CURRENT` |
| `basis.py` | List of paths | Basis block with 64-character digests; next `clNNN` | Path missing; path on the protected denylist |
| `inventory.py` | Delivery folder; tier; denylist | `READING_<delivery>.txt`: named files plus one hop of project imports and reads, with line counts and digests. A read wrapper logs the ranges actually printed | Closing while a row within the tier's scope is unread; an unread row without an allowed class (not on PC, protected, third-party, outside tier scope) |
| `manifest_check.py` | SHA list and base path | Per file: OK, GREW (prefix of N lines matches, DGP §3), or CHANGED | Nothing; it classifies, and CHANGED is flagged as a rule-6 violation |
| `dossier.py <line>` | Line name, topic words | `DOSSIER_<line>.txt`: the line's folders, latest RULINGS, RECOMMENDATION, READING, WALK and EVIDENCE files, ledger hits | The ruling-request linter refuses a request with no dossier path, more than one alternative, a threshold without a derivation field, or the words "not read" |
| `trace_launch` (executor side) | The production launcher, real label-free inputs, synthetic truth, throwaway root | Ordered trace per step: pid and ppid, `sys.path` hash, cwd, environment diff, files written, free space. Also the same trace for the rehearsal and a diff of the two | Its consumer `walk_check.py` refuses approval when the orders or process layouts differ, a walk row has no trace line, or a "verify/confirm/check/same/equal/record" hit in the governing documents has no evidence row |
| `budget.py` | Access log, registration | Reads used and remaining per seed and split | Unnumbered or unparseable entries; a count that disagrees with the registration |
| `round_out.py` | Exact value, digits | Outward-rounded interval with a containment assertion | Containment fails |
| Launch token | SHA-256 of the one-shot script, WALK, EVIDENCE and DESIGN files in `APPROVAL.json` | The one-shot script reads it as its first precondition | Any digest is missing or different (RGD §7.2: "let the script itself judge the preconditions") |
| Shared `destructive_scan` and scope scan | Session transcripts, including subagents | The rule-12 and rule-13 report, from one audited script instead of one per executor | Transcript gaps |

Where the executor platform supports pre-tool hooks or sandbox policy, rules 9, 11 and 13 should be enforced there. I do not know if it does (S1).

## Q5 Proportionality

The student's own rules pull two ways: "only clearly necessary checks" and "nothing checkable is left unverified; read everything relevant". The skills have no tie-break, and every 11-23 addition resolves the tension toward more checking.

**Where the skills push toward paralysis**

- DGP §2's zero-unread inventory, on every gate at any stakes.
- DGP §1 steps 4 and 5.
- EDW §10a, for every reply.
- RGD §1.1 and §1.2, for every consultation and comment.
- The EDW §1 rows that have the reviewer design engineering fixes and tests, then verify its own designs.
- CD's default-stop, where each stop is a round carried by the student.

**Drop**

- DGP §6.
- RRD §8 (move it to the memo with source pointers).
- RGD §5's v1 paraphrase.
- EDW §5 item 3's transition sentence.
- EDW §11 "wait a few seconds".
- RRD §1 step 5's "is/means".
- The clock-offset datum in DGP §2.
- The EDW §1 rows on prescribing fixes, demanding extra tests and simulating renames, which Q8 change 1 replaces.

**Scope down**

- Inventory closure and independent recomputation, by tier.
- Sealing and six questions, to scientific consultations and tier 3.
- Stop-and-ask, to constraint, truth, one-shot and remote-state matters. Everything else is "proceed, log, list in the delivery".

**Merge**

- All one-shot material into `launch`.
- All ruling and consultation material into one skill.

**Still too weak for what cannot be redone**

1. **Enforcement.** Nothing forces the PLG files to exist except the reviewer's word. Use the launch token.
2. **The walk is prose** by a party that cannot run code. The CL286 defect (PLG §4) was found by an independent session, and the executor's own probe had already recorded the error. A machine trace diff would have shown it.
3. **Trainings.** There is no field-by-field config comparison with the reference at launch (EDW §1's data_order_seed case). There is no first-hour gate: step time against the reference, first checkpoint written and reloaded, resume tested. There is no liveness rule.
4. **Freezes.** A freeze is the largest scientific commitment and gets only an engineering gate. Nothing asks if the frozen design can succeed (Q6).
5. **Reviewer contamination.** Rule 13 binds executors. The reviewer's own searches of T5 (dossier, inventory) have no path denylist, and CD v3's preamble shows that truth-bearing reports sit in that tree.
6. **Budget.** No pre-launch row counts remaining accesses from the log.
7. **Reviewer's own work.** Before a tier-3 send, a session that did not write the dispatch should cold-read it.

**Sizing rule.** The tiers are given as paste-ready text in Q8 change 2. One sentence decides the tier: "if this is wrong, what is lost and can it be got back?" Tiers decide how much is gated. They never reduce how much of a ruling's basis is read, which keeps the student's "read everything relevant" intact while defining "relevant".

## Q6 Science coverage

RRD is not sufficient. It is a good post-hoc reading discipline (§3 is the strongest text in the set), but design is ten bullets in §4 with no artefact and no trigger. Its first bullet is reactive ("a disappointing result…"). The 11-17 case it cites, a registered selector of a kind already known to be weak, is the costliest class of error in the record. No gate anywhere would catch it, because PLG checks that a run will execute, not that it is worth running.

**Missing**

1. **A design memo before any registration, freeze or new experiment** (text in Q8 change 4):
   - the claim sentence and its strongest supportable version;
   - rival explanations, each with the observation that separates it from the claim;
   - a positive control (planted or known effect recovered) and a negative control (a placebo that must read zero);
   - resolution: sampling unit, number of independent units, smallest distinguishable effect;
   - an outcome table: for each region of the primary reading, the sentence the paper may write, the next step, and my probability;
   - a strongest-construction check;
   - cost in GPU-hours and truth accesses.
2. **A check for uninformative experiments.** If two outcomes lead to the same sentence and the same next step, the experiment is redesigned.
3. **A claim-strength ladder.** RRD §1 step 3's three kinds should map to paper verbs: theorem → "we prove"; confirmatory count on sealed data → "we find"; exploratory development count → "we observe on development data"; inference → "is consistent with".
4. **A paper-level claims map** in the memo: three to five claim sentences, each with evidence status, the experiment that closes it, its truth-access cost and a date. RGD §0's "which sentence of the paper" then points at a row, not at a sentence invented per task.
5. **Proactive ambition.** At each claims-map review, name the one result that would raise the headline claim and its cheapest rigorous test.
6. **Calibration.** `CALIBRATION.md` gets one line per sealed probability and outcome. RGD §1.1, RRD §4 and PLG §4 all record probabilities and nothing aggregates them.
7. **Multiplicity.** Count the registered readings against the truth budget, and keep exploratory and confirmatory rows apart at design time, not only at reading time.

This goes in `science`: the design memo as its first section, RRD's §1 to §3 and §5 to §6 after it, and PLG requiring the DESIGN file's digest in the launch token for tier 3.

## Q7 Reviewer–executor interface

**Invert who writes concrete expectations.** The reviewer cannot execute code or see the servers. It nevertheless writes expected strings, counts, file names, fixes and extra tests. Roughly a third of the 11-23 incidents in the texts are of this kind. Examples: "three OK lines", "all seven fields identical", "the intersection should be empty", the packaging root, the stage-file renaming, the extra fixture sequence, and the overruled watcher proposal. The student's rule already assigns engineering to executors. The skills answer each incident by making the reviewer verify its engineering prescriptions harder, when it should stop making them.

1. **The reviewer writes properties, not outputs.** Each property names what it protects (a scientific constraint, a registered clause, a one-shot risk) and the case in which a check must fail.
2. **The executor derives the concrete checks from execution.** It delivers an acceptance plan with scripts, expected values read from a stored output or dry run, and one negative case per check. The reviewer audits one question per row: can this check fail when the property is false? That guards against the "26 leaves" failure (DGP §2). CD rule 2 then freezes the plan.
3. **Server facts become step-1 preconditions.** The executor verifies them and reports mismatches in one batch. They are no longer reviewer assertions.
4. **Dispatches are assembled.** The basis block, discipline text, times and digests are generated. Prose is written only for the property and constraint sections.
5. **Fewer reviewer files.** Corrections of corrections (the notes, cl579b, the withdrawal written from a screenshot) show that each extra reviewer artefact is an error opportunity. Consolidate, and check for an in-flight delivery before drafting (EDW §3 already says so).

## Q8 Top five changes

**1. EDW §5 item 7, replaced; delete the EDW §1 rows on prescribing a fix, adding a test, name-changing rulings and "you must see X".**

*Prevents:* wrong expected outputs, rules that contradict delivered tests, wrong fixes from partial reads. *Cost:* negative; about five minutes of audit per plan replaces writing and verifying expectations.

```
7. Acceptance, in two steps.
(a) I write the property, not the output. For each thing the delivery must
show: the property in one sentence; the scientific constraint, registered
clause or one-shot risk it protects; the case in which a check of it must
fail. I write no expected string, count, line number, file name or exit code
unless a claims-block line reads it from a stored output of that exact script.
(b) The executor derives the checks. It delivers ACCEPTANCE_PLAN_<task>.md:
one row per property with the check script (path, SHA-256), the expected
value, the stored output or dry run it was read from, and one negative case
that makes the check fail. Tier 0-1: it proceeds, and the plan arrives with
the delivery. Tier 2-3: it stops after the plan; I audit each row for one
thing - can this check fail when the property is false, and did the negative
case fail for the stated reason - and approve the plan by SHA. After that,
no expected value changes without a new file and a stated reason.
Engineering fixes. When an executor's script, test, name or layout fails, I
do not prescribe the fix. I state which constraint must still hold and ask
for the fix and its test. I rule only when the fix touches a scientific
constraint, a registered number, truth, remote state that cannot be
restored, or a one-shot step.
Server facts. Anything I believe about a server goes in as step 1: "verify
<fact> read-only; report all mismatches together; stop only if a mismatch
touches the constraints."
```

**2. New RGD §0.1 (later the core); amends DGP §1 steps 4 and 5, DGP §2 inventory and EDW §10a scope.**

*Prevents:* audit paralysis on engineering, and under-checking of launches. *Cost:* one line per file; saves most gate time at tiers 0 and 1. The 8-GPU-hour line and the minute budgets are my placeholders for the student to set.

```
0.1 Tier first. First line of every gate record, dispatch and ruling
request: "Tier N - if this is wrong we lose <what>; recovered by <how, cost>".
Tier 0 - at most one executor round; no server state changed; no number that
enters the paper. Do: scope and constraints; paths and digests by script;
the one item the next step rests on. Budget 10 min. Do not: recompute,
prescribe, or ask the user to rule.
Tier 1 - a lost round plus up to 8 GPU-hours, restorable server state, or a
development-set number. Do: check from file:line every item the decision
rests on; read whole the files those items are in; claims gate. Budget 40 min.
Tier 2 - more than 8 GPU-hours or a day of wall time; a training or daemon
launch, restart or resume; a data move. Do: tier 1 plus pre-launch-gate,
config comparison with the reference by script, first-hour check.
Tier 3 - something not returned: a truth access, a seal, a frozen
registration or design, a permanent deletion, a push. Do: tier 2 plus
inventory closed on the launch path, design memo, trace diff, a cold read of
my dispatch by a session that did not write it, cross-family review, the
user's ruling.
Rules. (1) Between two tiers, take the higher. (2) A step takes the tier of
the most expensive thing it can damage, not of what it is meant to do.
(3) Over budget: write which specific loss the next check prevents; if I
cannot name one, close the gate on what I have. (4) What I put to the user
for a ruling is read in full for everything that ruling rests on, at every
tier. (5) Tier 0-1 engineering matters are not put to the user.
```

**3. EDW §10a, replaced; EDW §11 and RGD §8 reduced to "run commit_gate".**

*Prevents:* wrong line numbers, counts, digests, times, stale device bytes, citing the wrong discipline version, and self-selected claim extraction. *Cost:* about half a day for an executor to build it once, then 3 to 5 minutes per file.

```
10a Claims block and commit gate.
Every file another session or the user will act on ends with a fenced block
"claims", written while drafting, one line per claim:
  C07 | line   | <path> | 114 | contains "0001.json"
  C08 | count  | <path> | glob records/*.json | 16
  C09 | sha    | <path> | <64 hex>
  C10 | output | <stored output path> | regex ^OK | exactly 2
  C11 | ruling | <RULINGS file> | 31 | "<his words>"
  C12 | server | <fact> | executor verifies in step 1
In the prose, every line number, count, digest, quoted output, file name and
"expect / must see / exactly / only" carries its claim id.
tools/commit_gate.py <file> is the only way a file reaches the device. It
runs every claim and writes CLAIMS_<file>.txt (observed beside expected);
scans the prose for numbers, 64-hex strings, path:line patterns and
expectation words without a claim id; checks the tier line, a full path and
digest for every referenced file, and that the attached discipline equals
reference/DISCIPLINE_CURRENT; fills {{NOW}} from the clock; commits,
re-hashes on the device, compares size and digest; prints the reply block.
It refuses on a failed claim, an uncovered token, an "output" claim with no
stored output, or a typed time of day. I paste its reply block and do not
write those lines myself.
A wrong acceptance condition of mine found after sending: new file, opens
with "Reviewer's error", gives the derivation from the producing code. A
registered criterion is never changed this way; that is the user's ruling.
```

**4. RRD §4, replaced by a design memo; PLG §0 gains "no tier-3 approval without the DESIGN digest in the launch token".**

*Prevents:* freezing or launching an experiment that cannot support the claim, and discovering rival explanations after the read. *Cost:* 30 to 60 minutes per experiment, tier 2 and 3 only.

```
4 Design memo. Before any registration, freeze, or dispatch that starts a new
experiment or control: DESIGN_<task>_<date>.md, one page, SHA given before
the run.
1. The claim sentence this serves (row of the claims map) and the strongest
version a clean result would support.
2. Rival explanations: each one that would give the same headline number
(a maximum over noise, selection on one arm, a shared realised future, an
algebraic identity, a tuning cap, clustering by seed or day), and the
observation that separates it from the claim. A rival with no separating
observation is a design gap, fixed before the run.
3. Positive control: a known or planted effect of the size of interest, and
the run showing the pipeline recovers it. Negative control: a placebo arm
that must read zero, and the value it must give.
4. Resolution: sampling unit, number of independent units, the smallest
effect distinguishable from zero and how that was computed. If it exceeds
the effect the claim needs, change the design.
5. Outcome table: for each region of the primary reading under the
registered thresholds - the sentence the paper may write, the next step, my
probability. Two regions with the same sentence and the same next step mean
the experiment is not worth its cost as designed.
6. Strongest construction: is the method under test the strongest that
earlier results allow, and which earlier lesson was carried in.
7. Cost: GPU-hours, truth accesses, days.
After the result: fill "observed", compare with my probabilities, append one
line to CALIBRATION.md.
A disappointing result sends me to items 2, 4 and 6 before any sentence
about what cannot be done.
```

**5. Header of every skill (form rule); replaces the "Added from the wider record" convention and all hard-coded pointers (RGD §5 and §7.1, EDW §5 item 10, DGP §0 and §6).**

*Prevents:* drift, dilution and stale pointers. *Cost:* one day to restructure, about ten minutes a week after.

```
How this skill changes.
1. Budget: core 700 words, each procedure skill 1,200. One line in, one out.
2. A new error is first classified against existing rule ids. If a rule
already covered it, no sentence is added: reference/TALLY.md gets +1. At the
second count the step moves into a script or a template, or to another
party.
3. Cases live in reference/CASES.md (id, date, one paragraph, rule id). A
rule line carries one clause of reason and at most one case tag.
4. Each rule lives in one skill; the others cite its id. Paths, URLs,
digests, session names and version numbers live only in
reference/ENVIRONMENT.md and are read by script. The check discipline is
attached from reference/DISCIPLINE_CURRENT (path and SHA-256), never from a
skill's text.
5. Every gate record states the digests of the skills in force.
6. Weekly: lines with no tally and no use move to CASES.md.
```

## Q9 One change only

Change 1: the reviewer writes properties and audits whether checks can fail; executors derive concrete expectations and engineering fixes from execution.

It is the only candidate that removes errors at their source. It also returns reviewer time, and it enforces a standing rule of the student that the 11-23 record shows the reviewer breaking. By my rough classification it would have removed about a third of the 11-23 incidents. The commit gate would catch about a fifth. Reading and dossier discipline would catch a quarter to a third.

I put about 0.6 on this being the best single change. The main rival is the tier rule (about 0.25), which serves speed more directly but prevents fewer errors.

## S1 Facts needed and not found

1. Whether any script exists today in the skill folders (claims check, inventory), and whether the Skill tool supports bundled files or loads only SKILL.md.
2. The reviewer environment's capabilities: hooks, persistent tools across sessions, how often compaction happens, and whether loaded skills survive it.
3. Compliance data since 11-22: per-rule violations, rounds lost per day, reviewer time per gate, how often the student refused to send, and whether CLAIMS and READING files have reduced errors.
4. The student's rules verbatim. Section 2 is a paraphrase, and the exact scope of "everything relevant" and "clearly necessary" decides Q5.
5. The submission deadline, the remaining experiments, and remaining truth accesses per split (only CL286's fifteen are given).
6. The registration and the paper's claim sentences, needed for anything project-specific in Q6.
7. CD v2's text; the ledger's usage rules; the paper memo.
8. The executor platforms' enforcement options (pre-tool hooks, sandbox policy), and how rule 12 scans reach subagent transcripts.
9. Which model family Fable 5.2 belongs to (see S2).
10. Whether executors also allocate `clNNN` numbers.
11. Typical GPU-hours of a training and the number of cards, needed to set the tier-1/tier-2 line.
12. Which lines were added on 11-23. The packet itself infers this.
13. Any calibration record of the reviewer's sealed probabilities.

## S2 What the questions did not ask

1. **The author is the agent whose errors are being corrected.** The skills never ask "should I be ruling on this at all?", which is the blind spot Q7 addresses. Audit the skills periodically from outside, and version them. They changed mid-day on 11-23 with work in flight, and no gate record says which version governed it.
2. **The student is the real last gate.** The texts show him refusing wrong dispatches again and again, and he also carries every message. Nothing in the skills protects his attention. Measure the files and digests he handles per day and the stops per day that needed him. Batched executor questions and pre-authorised branches in dispatches would cut both.
3. **Cross-family review is defined only for executor work** (RGD §1.2, EDW §8). The reviewer's own tier-3 artefacts (walks, registrations, dispatches) are Claude-authored, so their independent check should go to the GPT side. If Fable is Claude-family, a "Claude Code or Fable" check of them is same-family.
4. **Compliance theatre.** "Leave traces" plus ten kinds of artefact invites filling forms; RGD §1.4's "five-column table" case records exactly this. Only machine-produced artefacts count as evidence that a step happened.
5. **Three languages of one rule.** English skills paraphrase a Chinese discipline (RGD §5, EDW §3 and §7). Keep one authoritative text and cite it by rule number.
6. **Idle capacity is unmanaged.** One line (EDW §9) covers hosts waiting on gates. A standing "what is each card doing, and what is it waiting for" list in every reply would serve the speed goal more than any single check removed.
7. **The first-person confessional register** costs words and, I suspect (about 0.6), biases the reviewer toward apology and further self-audit over the remedy-first behaviour the student asks for. State rules neutrally and keep the confessions in the case file.
````
