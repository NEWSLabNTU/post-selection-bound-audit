# Dispatch CL909 · timestamp push of WOMD registration addendum 05 (frozen)

Tier 3 - a push to the public registration repository is not returned. If it is wrong we lose a clean timestamp for addendum 05 before reader release; a wrong push is corrected by a later push that names it, never by rewriting history.
Action: push push_cl909.py [C01]
Written 2026-12-04 22:12 by the coordinating session 科研（2）. Recipient: session 「AutoBot WOMD读真值审查」, which arranged the amendment 02 r5 push earlier today. CL635 discipline, commit gate v5. [N01]

Sending condition: the owner ruled the freeze at 22:08 [C03]; his forwarding this file is his instruction to push. [N01]

Inputs: the prepared folder under the freeze folder, the registration repository at its present head. Writes: one new folder in the repository, one commit, one push; a report and a fresh verification clone beside the script. Downstream: reader release may bind nothing new; addendum 05 is timestamped separately. Spend: none on servers, no labels. [N01]

```access
READ   | pc | T5\cl909_keyan2_womd_addendum05_freeze
WRITE  | pc | T5\cl909_keyan2_womd_addendum05_freeze\REPORT_CL909_PUSH.md
WRITE  | pc | T5\cl909_keyan2_womd_addendum05_freeze\verify
WRITE  | pc | T5\cl141_timestamp_repo\repo\push_cl909_womd_addendum05
RUN    | pc | T5\cl909_keyan2_womd_addendum05_freeze\push_cl909.py
FORBID | 241 | *
```

## 1 What to do

Step 0: check that the script digest equals claim C01 and that the receipt beside this dispatch ends in PASS. Then, on the PC, with the machine's configured git credentials: [N01]

1. Run the script with the argument `--check-only`. It changes nothing. Continue when it reports that all pre-checks passed.
2. Run the script with no argument. It verifies the prepared folder against its digest list, verifies the repository is clean and at the start commit, copies the folder, stages, commits with a fixed message, pushes, then clones the remote afresh and verifies the bytes.
3. Report back: the 40-character commit hash and its commit time, the last lines of the push output, and the content of the report file the script writes.

## 2 Constraints

- Run this script and nothing else. No manual git command that changes the repository, no force, amend, rebase or reset, no branch, tag or pull request, no change to global configuration, no new token. [N01]
- The script stops on any failed check. On a stop, report the message and stop; do not repair, retry with other credentials, or edit the script, the prepared folder or the repository. A failing check is never edited until it passes. [N01]
- If the push is refused or asks for a login, stop and report. [N01]
- The frozen file [C02] is byte-identical to candidate r3 after its kept heading line; do not reformat, re-encode or change line endings of any file. [N01]
- No server connection. Protected paths stay closed. [N01]
- The commit time matters: report promptly after the push. If anything here is unclear, ask through the owner; do not guess. [N01]

```claims
C01 | exec | T5\cl909_keyan2_womd_addendum05_freeze\push_cl909.py | 329ed2a7a190c3770a980647e327ebcc4bedd75f9ccea871dd3e679d10b86ff7
C02 | sha | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | aec00634c446159585d1c051978fd11d9da50f22c2ae2fa5b98519439685434e
C03 | sha | T5\cl909_keyan2_womd_addendum05_freeze\RULINGS_2026-12-04_2208_womd_addendum05_freeze.md | 3eb2813e6a7cb38d439e44103289adb68dbda71af165a0535bc662873e4cb422
N01 | nocode | Scope, steps and constraints of a fixed-script push; the script carries the exec claim
```
