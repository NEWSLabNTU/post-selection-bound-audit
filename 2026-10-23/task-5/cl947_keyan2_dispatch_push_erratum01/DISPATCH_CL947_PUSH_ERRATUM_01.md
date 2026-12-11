# Dispatch CL947 · timestamp push of erratum 01 to WOMD registration addendum 05 (frozen)

Tier 3 - a push to the public registration repository is not returned. If it is wrong we lose a clean timestamp for the erratum before reader release; a wrong push is corrected by a later push that names it, never by rewriting history.
Action: push push_cl945.py [C01]
Written 2026-12-05 01:32 by the coordinating session 科研（2）. Recipient: session 「AutoBot WOMD读真值审查」, which ran the held-out v1.1 push at 01:28 today [C07]. CL635 discipline, commit gate v5. [N01]

Sending condition: the owner ruled on 2026-12-05 at 01:28 that the erratum may be pushed if it has been checked and has no wrong item; the ruling record states how the condition is met [C04]. His forwarding this file is his instruction to push. [N01]

Inputs: the prepared folder under the freeze folder, the registration repository at its present head. Writes: one new folder in the repository, one commit, one push; a report and a fresh verification clone beside the script. Downstream: none; the erratum stands beside the pushed addendum 05. Spend: none on servers, no labels. [N01]

```access
READ   | pc | T5\cl945_keyan2_womd_addendum05_erratum01_freeze
READ   | pc | T5\cl946_womd_erratum01_prelaunch
READ   | pc | T5\cl943_keyan2_heldout_v1_1_freeze\REPORT_CL943_PUSH.md
READ   | pc | T5\cl933_keyan2_heldout_v1_1_candidates_r8\ERRATUM_01_DRAFT_r4_WOMD_ADDENDUM_05.md
WRITE  | pc | T5\cl945_keyan2_womd_addendum05_erratum01_freeze\REPORT_CL945_PUSH.md
WRITE  | pc | T5\cl945_keyan2_womd_addendum05_erratum01_freeze\verify
WRITE  | pc | T5\cl141_timestamp_repo\repo\push_cl945_womd_addendum05_erratum01
RUN    | pc | T5\cl945_keyan2_womd_addendum05_erratum01_freeze\push_cl945.py
FORBID | 241 | *
```

## 1 What to do

Step 0: check that the script digest equals claim C01 and that the receipt beside this dispatch ends in PASS. The frozen erratum [C02] carries no receipt of its own: it holds a filled time and is not run through the commit gate; its identity is the digest in the claims below and in the prepared folder's list. The draft it was built from is bound as C03. Then, on the PC, with the machine's configured git credentials: [N01]

1. Run the script with the argument `--check-only`. It changes nothing. Continue when it reports that all pre-checks passed.
2. Run the script with no argument. It verifies the prepared folder against its digest list, verifies the repository is clean, that the parent of its head is the addendum 05 commit and that the folder of the v1.1 push is present, copies the folder, stages, commits with a fixed message, pushes, then clones the remote afresh and verifies the bytes.
3. Report back: the 40-character commit hash and its commit time, the last lines of the push output, and the content of the report file the script writes.

The script body is the one you ran for the v1.1 push; the constants differ, and the start condition is checked against the parent commit and the preceding folder instead of a fixed head. The walk of the differences and the evidence inventory are in the prelaunch folder [C05][C06]. [N01]

## 2 Constraints

- Run this script and nothing else. No manual git command that changes the repository, no force, amend, rebase or reset, no branch, tag or pull request, no change to global configuration, no new token. [N01]
- The script stops on any failed check. On a stop, report the message and stop; do not repair, retry with other credentials, or edit the script, the prepared folder or the repository. A failing check is never edited until it passes. [N01]
- If the push is refused or asks for a login, stop and report. [N01]
- Do not reformat, re-encode or change line endings of any file. [N01]
- No server connection. Protected paths stay closed. [N01]
- The commit time matters: report promptly after the push. If anything here is unclear, ask through the owner; do not guess. [N01]

```claims
C01 | exec | T5\cl945_keyan2_womd_addendum05_erratum01_freeze\push_cl945.py | 3629d7ae25393928931e77b4985dd2f75d47b8c415695df4e0f6fcd1fcc3f0e8
C02 | sha | T5\cl945_keyan2_womd_addendum05_erratum01_freeze\WOMD_REGISTRATION_ADDENDUM_05_ERRATUM_01_FROZEN.md | 2cc536e03e1240c8b570f2809c4ce9d61ed68aa11a04f193a1f45c091d467634
C03 | sha | T5\cl933_keyan2_heldout_v1_1_candidates_r8\ERRATUM_01_DRAFT_r4_WOMD_ADDENDUM_05.md | 90babd4b9d554a4e720bb55d2432638280a6517e4b82d203fb3d9266748cc727
C04 | sha | T5\cl945_keyan2_womd_addendum05_erratum01_freeze\RULINGS_2026-12-05_0128_womd_addendum05_erratum01.md | 0176936b6e1e8d0aa1e355e75ee955b64c474b6dd31eb86abc648e3de6b89906
C05 | sha | T5\cl946_womd_erratum01_prelaunch\WALK_CL945_ERRATUM01_PUSH_20261205.md | 68e6b30462bdf9eb2a586d2e9549217ea30276ac7d7c75e4b6c4e488cf830920
C06 | sha | T5\cl946_womd_erratum01_prelaunch\EVIDENCE_CL945_ERRATUM01_20261205.md | c77d76c342accd9cb47514399bc35456df52fa78394f13a19012bc52dffd801d
C07 | line | T5\cl943_keyan2_heldout_v1_1_freeze\REPORT_CL943_PUSH.md | 5 | contains "commit 62b9fd8cc73f68fa5cbf9caf443a44bc2c66fee1 at 2026-12-05T01:28:17+08:00"
N01 | nocode | Scope, steps and constraints of a fixed-script push; the script carries the exec claim
```
