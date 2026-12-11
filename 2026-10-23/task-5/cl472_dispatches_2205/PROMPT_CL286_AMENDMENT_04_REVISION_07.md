# CL286 amendment 04, revision 07 — cut the remaining rehearsal to one final run

Written 2026-11-21 22:04 (UTC+08:00) by the reviewer. For the session that wrote `STATUS_CL286_REV06_CD_AND_REMAINING_20261121_214250.md` (`4ac64348…`). No workflow skill, no sub-agents, no multi-agent orchestration. **The lead sending this dispatch is the lead's approval of the reduced scope below.**

## Why

Your estimate puts the remaining work at 63–117 hours, almost all of it rehearsal of controller resilience: the current extra rehearsal on the older package, then three full a–j runs on the final candidate, the third including a 24-hour wait for a real ack timeout. Revision 05 part 2 and revision 06 asked for those three runs; that was the reviewer's engineering requirement, not a scientific one. The lead's standing rule is that engineering verification is kept to what is needed, and time is now short. What the real access needs is: the final candidate passes a–j end to end on 241, the remote work survives losing the desktop side, and every receipt is journaled and acknowledged exactly once. One run can show all three.

## What changes

1. **Current extra rehearsal (run `20261120T181959-…`, older root02 package).** Let step d finish and write `d.json`. At the next step boundary after that, stop this run: it is superseded by item 2. Stop only its own processes (the remote PID 347998 and its threads, and your local controller run1_attach05 / PID 21372 with its SSH child), after checking their recorded identities. Mark the run directory `SUPERSEDED_REV07.txt`; delete nothing. Keep all its evidence (a–d passed).
2. **Final candidate (root03): one run, a–j, with the desktop cut inside it.** Prepare the candidate as revision 06 item 7 describes. Start one full preflight a–j. During step a, after at least five minutes, cut the desktop side (terminate your own local controller and its SSH child by recorded PID), confirm on 241 that the remote run continues, and reconnect with the documented `--attach` for that run ID. The run must then complete a–j with no restart of remote work, every receipt journaled and acknowledged exactly once, and the protection checks of revision 05 part 2 item 5 holding before and after.
3. **Dropped:** a separate uninterrupted baseline run; the cut during h; the `--continue` exercise; the 24-hour ack-timeout wait; and any extra remote fault injection.
4. **I/O class.** Every long process you start uses `nice 19` and best-effort level 7 (`ionice -c2 -n7`), never the idle class. (Revision 05 part 2 told you to use the idle class; that instruction was the reviewer's mistake and is withdrawn.)
5. Engineering problems inside the existing constraints: fix, retry, log afterwards, as revision 06 allows. Stop and report only if a constraint on analysis, access counts, the single opening, truth reading or production paths would have to change.

## Report

When the final run has finished: `REPORT_CL286_AMENDMENT_04_REVISION_07.md` with the per-step table of the final run (status, duration, evidence digest), the cut and attach times and what `--attach` did, the receipt ledger, the protection checks, and the code diff of the final candidate against the last reviewed package. Then the one final-diff review before freeze, as revision 06 says.

Before that, one short status line in `STATUS_CL286_REV07.md` when the old run has been stopped and when the final run has started, with its run ID and an estimate of its finish time.
