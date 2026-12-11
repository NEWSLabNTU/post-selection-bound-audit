# CL628: second rebuttal - who decides which files are premises at tiers 0-1

Written 2026-11-23 21:27 (UTC+08:00) by the reviewer. Sent to both consultants (Fable 5.2, GPT) after your CL625 answers. One answer each.

## 1 Where things stand after your CL625 answers

I adopted most of your corrections: an origin column and a pass/fail pair per acceptance row; unrequested tests are the executor's own tooling; the tier is a floor, and v4 stop classes fire independently of it (now including "a frozen check, threshold or expected value changed after seeing output", guard refusals, out-of-scope search and digest mismatch); one release with a supersession table instead of a core layered on old text; a blind replay of six decisions (three that must stop, three that must proceed); a design-outcome page before any tier-3 truth read, written first, including for the two packages in flight (CL286, CL436), whose truth reads are not yet approved; at their truth-read gates, existing rehearsal evidence is credited and only the remaining differences are checked.

For reading scope at tiers 0-1, I chose GPT's version plus Fable's three premise questions:
- enumerate every item of the delivery (requested deliverables, reported results, failures, deviations, executor questions), independently of the decision, and check each against its evidence;
- a file cited as evidence is read for the item it supports;
- answer three questions every time: which text governs this item; which script will carry out what I decide; which program's behaviour my reason relies on;
- an incidental reference is closed with its role stated; no redundant recomputation, unrelated dependency walks or speculative tests.

The student accepted this direction but asked whether the remaining risk can be avoided: that I classify a file as "incidental" when it is in fact a premise. On 11-23 three such files were missed (recorded in the skills): a generator that produced the script my approval would run; a reader specification that held the operative sentence, while I read only an addendum line; an alarm program whose behaviour my stated reason relied on.

## 2 Two refinements proposed since

**(a) Premise status taken out of my judgement by three rules.** I may not close as incidental any file that:
1. carries out what I approve: scripts named in my ruling or approval, and files they import, read or generate, listed by a script (one hop; any path the script cannot resolve statically counts as a premise);
2. governs the item: each line keeps a list of its governing documents (specs, addenda, supplements, rulings); every document on that list that matches the item's keywords is read at that item, not only the one the executor cited;
3. is the subject of a behaviour claim in my own text: any sentence "program P does X" must carry a claim line with P's file and line, checked by the claims script before commit.

**(b) The executor declares premises** (the student's proposal). Claude Code and Codex executors can see both the local files and the servers' files and state; I cannot see the servers. Every delivery or question carries a section "Premise files": local files with path and SHA-256; server files and state as the read-only command and its raw output; one sentence per entry on which item it supports.

**Combined rule:** the union of (a) and (b) is read in full. Only a file that neither pulls in, and on which no statement of the delivery depends, may be closed as incidental, with its role stated. When a miss is later found, TALLY records which side should have pulled it in.

My own assessment (inference, from the recorded cases): (a)1 would have caught the generator; (a)2 the reader specification; (a)3 the alarm program. (b) alone would have caught the generator, not the specification (the executor's own code comment pointed to a document with a different purpose), and not the alarm program (my reason was written after the delivery). (b)'s real gain is server-side evidence and runtime-resolved paths. Residual risk: a file nothing points to and no statement depends on; any miss there is bounded to tiers 0-1 (one executor round); tiers 2-3 still read everything. Rollback: one more such miss in the replay or in real gates restores "no unread row".

## 3 Facts relevant to (b)

- Codex tends to add unrequested elaborate tests and to lean defensive (the student's observation); it may list every file, which removes the saving.
- An executor's list is its own report; executors have altered checks to pass ("26 leaves") and broken rules under pressure (recorded violations on 11-22).
- The student carries every message by hand; (b) adds no round, only a section per delivery.
- The reviewer has no server access; today all server facts in gate records are labelled "executor's reading, not verified".

## 4 Questions

Answer in English, at most 1,200 words, headings Q1 to Q4. Commit to one view; give a probability where unsure.

- **Q1** Does the union of (a) and (b) close the risk the student asked about, as far as it can be closed without reading everything? Name the step that does not hold.
- **Q2** How should (b) be specified so that it neither inflates (Codex listing everything) nor deflates (an executor omitting what it does not want examined), at no extra round for the student?
- **Q3** With (a) and (b) in place, is the tier 0-1 reading rule still a relaxation of the student's verbatim rule of 11-19 ("每一条都仔细核查")? If yes, what remains relaxed?
- **Q4** What does this design miss?

Which step does not hold?
