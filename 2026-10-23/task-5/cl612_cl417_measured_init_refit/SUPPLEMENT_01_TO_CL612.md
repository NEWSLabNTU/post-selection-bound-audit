# Supplement 01 to CL612: the six comparison items are now rules

Clock read before writing: 2026-11-23 20:16 (UTC+08:00). From the reviewer, to the session that receives `D:\Codex\2026-10-23\task-5\cl612_cl417_measured_init_refit\DISPATCH_CL417_MEASURED_INIT_REFIT.md` (`c245057c2263d2337519cb502ac22562ac83621c6a6dd089722ea95d5295a2e1`). Everything in CL612 not named here is unchanged, including "no launch on 241".

The lead confirmed all six items of the ruling's section 3 (`D:\Codex\2026-10-23\task-5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT_ADDENDUM_01.md`). For your build this means:

1. **Order is fixed: v3 first, then M_Y.** The chaining in your packages follows this order. The v3 vs v2 checkpoint comparison runs per epoch while v3 trains (read-only, after each v3 checkpoint is published); a difference outside `$.cl89_meta.binding_config_sha256` is reported at once and nothing else is done until the lead rules.
2. **No dev scoring of either arm** before the 100-epoch v3 vs v2 comparison has passed. Nothing in your packages may start scoring.
3. **M_Y follows the same failure rule as v3**: a failure mid-run means a fresh start under a new identity with recording, never a resume.
4. **The two arms' recorded initial parameters are compared with each other** (per-parameter digest and state file), expected equal; a difference is a stop.
5. **v3 vs v2 step and exposure logs are compared row by row** over the common length, as CL587 E3/E4.
6. **M_Y's start checks (b2/b3) run the unrevised entry**, and their step rows are compared with the first 64 rows of M_Y's formal run. Build the M_Y package accordingly; say in your note how the smoke runs get the unrevised entry while the formal run gets the revision, and confirm from the code that nothing else differs between them.

The comparison scripts of CL612 section 3.4 are therefore all required, the last one included. Expected values stay as written in CL612 and in the ruling's section 2.
