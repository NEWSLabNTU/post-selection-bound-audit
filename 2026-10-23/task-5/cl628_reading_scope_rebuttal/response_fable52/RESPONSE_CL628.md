## Q1

**Not yet. The union closes every file that something points to, but not a premise I rely on without writing it down, and that is what the three misses of 11-23 have in common.** I put about 0.7 on the union as drafted catching a rerun of the generator and the specification, and about 0.5 for the alarm program.

All three rules of (a) start from my own text: the scripts I name, the keywords I choose, the sentences I write as "P does X". Each fails where I failed before.

- **(a)1 needs a named script and follows it only downstream.**
  - An approval of a mechanism ("the loops may end by themselves", "a second attempt") names no script and pulls in nothing.
  - The generator sits upstream of the approved script.
  - The CL286 packaging miss was a consumer of the script's output.
  - Fix: the commit gate refuses an approval or order that names no executable. The hop runs both ways: what produced this script, and what in the line's folders reads its output path.
- **(a)2 puts my judgement back in through the keywords.** An operative sentence can be a general clause that uses none of the item's words (the reader spec's line 12).
  - Fix: read each governing document whole once per digest and keep the reading record. It is not re-read while the digest is unchanged.
  - Match items by the identifiers in them (function, config key, file name), not by words I pick.
- **(a)3 checks that a cited line exists.** It cannot check that I recognised my sentence as a behaviour claim, or that the PC copy is the one running. As recorded, my order rested on a feature the running alarm did not have.
  - Fix: a claim about a deployed or running program needs the deployed file's digest and the process start time, supplied through (b).

One addition closes most of the remainder at no round: the executor checks my premises on receipt. Step 0 of every dispatch reads: "For each reason in this ruling, name any file or observed state that contradicts it; if one does, stop and report it." In the alarm case the executor's proposal was right, and this step would have let it say why.

**The step that does not hold is "any miss is bounded to tiers 0-1".** Two of the three recorded misses sat under an approval of a release attempt and an order to end a process. The unread file is often the one that would have raised the tier.

## Q2

Build the section from the session's record, and have the executor classify entries instead of composing the list.

1. **Mechanical base list.** The shared scan script (v4 rule 12) also emits every file the session opened, executed or wrote since its last delivery, and every server command with the SSH-record file and line range on the PC. No entry is typed by hand.
2. **Three classes.** The executor marks each row `premise`, `context` or `tooling`.
   - A premise row must name the numbered statement of the delivery it supports, the line range, and one sentence: "if this differed, statement N would be false."
   - A row that cannot complete that sentence is context.
   - I read premise rows.
3. **Against inflation.** An entry without a statement number is not a premise, whatever the executor calls it. Codex can add rows but cannot make me read them without tying each to a result. Statements with no premise row are flagged as orphans.
4. **Against deflation.** Omission now takes an affirmative false label, not silence, because every touched file appears in the base list. Three checks sit on top:
   - Every check script and its inputs are premises automatically, taken from the acceptance plan.
   - Every result statement needs at least one premise row.
   - I open one `context` row per delivery, chosen by a fixed rule (lowest SHA-256), not by interest. A context file that turns out to bear on a statement goes to TALLY against that session, and its lists lose credit until the student says otherwise.
5. **Server entries cite the SSH record.** They do not paste text. I can then verify the output bytes on the PC, and the label improves from "executor's reading" to "checked against the SSH record at <time>".
6. **Expected but absent.** One sub-list holds files a statement or the dispatch expects that do not exist, with the listing command. A file never written cannot appear in any list of files read, and that was the initial-weights case.

None of this adds a round. The cost is one script run by the executor and a few minutes of mine for the audit row.

## Q3

Against the 11-19 rule, it is no longer a relaxation, on one condition. You now enumerate every item of the delivery independently of the decision and check each against its evidence. That is what "每一条都仔细核查" asks for.

The condition concerns "no redundant recomputation". Checking a reported number against the executor's own output file shows that the report matches the output, not that the output is right. Recomputation is redundant only when the number enters no judgement, or was already recomputed at the same digest. Without that definition, tier 1 is relaxed in depth.

Against the 11-23 rule ("read and check everything"), exactly one thing remains relaxed. Files that neither side pulls in and no statement depends on are closed by role, unread. The reply should list them, so that the relaxation is visible to him each time and not just ratified once.

## Q4

1. **Misses are not observable, so TALLY will read zero either way.** A missed premise at tiers 0-1 usually produces no visible failure. The rollback trigger then never fires and the zero looks like safety. The fixed-rule audit of one closed file per gate (Q2 item 4, extended to my own "incidental" closures) gives a miss rate with a denominator.
2. **The rollback target is itself unproven.** "No unread row" was written on 11-23 after a similar rule had been stated four times and broken. On a second miss charged to the same side, move that side into a script.
3. **History is missing from (a)2.** Two items on 11-23 dissolved on a read of the record, not of the code. The governing list must include my own dispatches that created the behaviour and my reading records, each marked as his ruling or my constraint (EDW §4).
4. **Premises that are state and not files.** These are the deployed version against the PC copy, a process's start time, and free space. They age, so a server entry needs its clock time, and a decision resting on one states how old it is.
5. **Executor questions, not only deliveries.** A question frames a choice, and the premises of the option the executor does not favour will be thin. For questions, the Premise section must cover each option it offers.
6. **Dynamic paths at one hop.** "Unresolvable statically counts as a premise" names a path I cannot open. The row should go to the executor's next step 0 to be resolved, and should not sit as a premise I cannot read.