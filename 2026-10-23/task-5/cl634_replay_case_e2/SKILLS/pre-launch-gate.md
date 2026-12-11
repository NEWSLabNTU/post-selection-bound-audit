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
3. A "not obtainable" row blocks the launch until, in this order: a remedy restores the measurement (capture at launch without changing the registered code, a recorded-only revision, a refit); failing that, the clause is rewritten before the freeze by the user's ruling; only after remedies are shown not to exist, the user may rule, as a labelled concession, that a stated derivation replaces the measurement, with what it depends on.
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