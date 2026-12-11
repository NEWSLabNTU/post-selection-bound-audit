# CL159C: check of the frozen policy-stage registration v1.0

This continues your closing confirmation in this session. In `CONFIRM_CL159.md` you found one item NOT RESOLVED (F19) and no new defects. The author fixed F19 (v0.4) and, with the user's agreement, froze that text unchanged as v1.0 without sending it for another full round. Write in English.

## 1. Files (verify SHA-256 first; stop on mismatch)

| File | SHA-256 |
|---|---|
| `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md` | `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de` |
| `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v0_4_FREEZE_CANDIDATE.md` | `0b23391aeeab98427ebc55af87141b9cb6daacbd8dc3d8c1d74b622f4911eac7` |
| `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v0_3_FREEZE_CANDIDATE.md` | `ee8cd9600ab9779af269a748de6305c9d11c9b7491f0d82fae2c79d60eaeb9b4` |
| `D:\Codex\2026-10-23\task-5\cl159_policy_registration_cross_review\CONFIRM_CL159.md` | `c806355c9a7a176843b59b917e885c5ef37101e6cc0517bed38f271785c3fa0e` |

You may also re-read files from the earlier CL159 reading list. Same hard limits as before: nothing else read, no network, no servers, no code written or run (comparing the listed files is allowed), no file modified, one output file only.

## 2. The author's reasons for freezing without another full round

Judge these reasons; do not take them as given.

1. Your confirmation closed 26 of 27 findings and reported no new defect. The only open item was F19.
2. F19 was a fidelity error, not a design choice: v0.3 restricted nominal bands to all-window means, while the frozen amendment and its Addendum 1 attach bands to day-equal means of window scalars, including means defined on a subset of windows. The author accepted this as simply wrong.
3. The fix is one rule in P7's general provisions: unstratified scalar day-equal means receive the band, including the conditional means of P7 item 8 (replaceable windows) and item 9 (executed windows) and their difference; a conditional mean's band uses only days with retained windows, under the same effective-day and unusable-band rules. Nothing else in the body changed between v0.3 and v0.4.
4. v1.0 is v0.4 with only the title, the status line, the effectiveness line and the revision log changed.
5. No label has been joined to any policy code; freezing the text now does not create exposure. The registration itself still requires regenerated features, synthetic-label tests and a code freeze before any real label is joined, so remaining implementation detail is bound at that step.

## 3. What to do

**K1.** Is F19 resolved in v1.0? Quote the sentence that resolves it, or the text that still conflicts.

**K2.** State every difference between v0.3 and v0.4, and between v0.4 and v1.0, as you find them by comparing the files. Do they match reasons 3 and 4? List any difference not covered by those reasons.

**K3.** Does the F19 fix introduce a defect of the kind in your C2 scope (different outputs from two careful implementers, contradiction with an upstream document, leakage)? If yes, quote it and give a one-sentence fix, which would go into a dated addendum because v1.0 is frozen.

**K4.** One line: do you concur that v1.0 could be frozen as it is? Answer on the merits of K1–K3 only.

## 4. Output

Write `D:\Codex\2026-10-23\task-5\cl159_policy_registration_cross_review\FREEZE_CHECK_CL159.md` with the computed SHA-256 values and K1–K4. Reply in the chat with that file's SHA-256 and the K4 line.
