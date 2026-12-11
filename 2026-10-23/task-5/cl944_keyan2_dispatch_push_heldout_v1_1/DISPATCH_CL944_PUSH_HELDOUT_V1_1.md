# Dispatch CL944 · timestamp push of nuPlan held-out round-2 registration v1.1 (frozen)

Tier 3 - a push to the public registration repository is not returned. If it is wrong we lose a clean timestamp for registration v1.1 before step 7b; a wrong push is corrected by a later push that names it, never by rewriting history.
Action: push push_cl943.py [C01]
Written 2026-12-05 01:25 by the coordinating session 科研（2）. Recipient: session 「AutoBot WOMD读真值审查」, which ran the addendum 05 push on 2026-12-04. CL635 discipline, commit gate v5. [N01]

Sending condition: the owner ruled the freeze on 2026-12-05 at 01:19 [C04]; his forwarding this file is his instruction to push. [N01]

Inputs: the prepared folder under the freeze folder, the registration repository at its present head. Writes: one new folder in the repository, one commit, one push; a report and a fresh verification clone beside the script. Downstream: step 7b cites the version page digest. Spend: none on servers, no labels. [N01]

```access
READ   | pc | T5\cl943_keyan2_heldout_v1_1_freeze
READ   | pc | T5\cl942_heldout_v1_1_freeze_prelaunch
WRITE  | pc | T5\cl943_keyan2_heldout_v1_1_freeze\REPORT_CL943_PUSH.md
WRITE  | pc | T5\cl943_keyan2_heldout_v1_1_freeze\verify
WRITE  | pc | T5\cl141_timestamp_repo\repo\push_cl943_heldout_v1_1
RUN    | pc | T5\cl943_keyan2_heldout_v1_1_freeze\push_cl943.py
FORBID | 241 | *
```

## 1 What to do

Step 0: check that the script digest equals claim C01 and that the receipt beside this dispatch ends in PASS. The two frozen files [C02][C03] carry no receipt of their own: they hold a filled time and are not run through the commit gate; their identity is the digest in the claims below and in the prepared folder's list. Then, on the PC, with the machine's configured git credentials: [N01]

1. Run the script with the argument `--check-only`. It changes nothing. Continue when it reports that all pre-checks passed.
2. Run the script with no argument. It verifies the prepared folder against its digest list, verifies the repository is clean and at the start commit, copies the folder, stages, commits with a fixed message, pushes, then clones the remote afresh and verifies the bytes.
3. Report back: the 40-character commit hash and its commit time, the last lines of the push output, and the content of the report file the script writes.

The script body is the one you ran on 2026-12-04; the constants differ. The walk of its steps and the evidence inventory are in the prelaunch folder [C05][C06]. [N01]

## 2 Constraints

- Run this script and nothing else. No manual git command that changes the repository, no force, amend, rebase or reset, no branch, tag or pull request, no change to global configuration, no new token. [N01]
- The script stops on any failed check. On a stop, report the message and stop; do not repair, retry with other credentials, or edit the script, the prepared folder or the repository. A failing check is never edited until it passes. [N01]
- If the push is refused or asks for a login, stop and report. [N01]
- Do not reformat, re-encode or change line endings of any file. [N01]
- The freeze folder holds a Python cache folder left by the coordinator's import of the script for a tree check; ignore it. [N01]
- No server connection. Protected paths stay closed. [N01]
- The commit time matters: report promptly after the push. If anything here is unclear, ask through the owner; do not guess. [N01]

```claims
C01 | exec | T5\cl943_keyan2_heldout_v1_1_freeze\push_cl943.py | 10b75b1ba46eb8b6a0a185f60f03eac473d3f2d417a6f9517e140e7a4545aee7
C02 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C03 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md | 3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164
C04 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\RULINGS_2026-12-05_0119_heldout_v1_1_freeze.md | 5e24e15fb0a25e8a3a2fefbc777279808a1f22bcf48f1390fbeec54c5af9f59f
C05 | sha | T5\cl942_heldout_v1_1_freeze_prelaunch\WALK_CL943_HELDOUT_V1_1_FREEZE_PUSH_20261205.md | b2472a90bdd4a4e04933823603a5d9413936f775a3b2488b72d30e883cb2d4da
C06 | sha | T5\cl942_heldout_v1_1_freeze_prelaunch\EVIDENCE_CL943_HELDOUT_V1_1_20261205.md | cb2e365ceb8a5c9734cf39ba1cf702839fbf197536a6fc6f0c329b1bc94b312f
N01 | nocode | Scope, steps and constraints of a fixed-script push; the script carries the exec claim
```
