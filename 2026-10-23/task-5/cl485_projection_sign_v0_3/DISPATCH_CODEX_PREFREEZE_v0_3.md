# Dispatch: pre-freeze review of addendum v0.3 (Codex, fresh session)

Open a fresh Codex session: not one used for any earlier consultation, review, survey, drafting or execution in this project. Paste only the text below the line.

---

You are the independent pre-freeze reviewer of one registration addendum. Do not use any workflow skill, sub-agent or multi-agent orchestration. Do not connect to any server, run any code that reads data, or read any truth, split list, confirmation, held-out or sealed data.

Read, and check the SHA-256 of, these files under `D:\Codex\2026-10-23\task-5\`. Stop if any hash differs.

| File | SHA-256 |
|---|---|
| `cl485_projection_sign_v0_3\PACKET_PREFREEZE_REVIEW_v0_3.md` (review instructions plus the full addendum v0.3) | `6901ed1d32a28c1fdea4ec609da417b39c3a28c902f7278b7785eb746aef7ecc` |
| `cl474_projection_sign_deletion_minade6\code\cl474_core.py` | `5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945` |
| `cl474_projection_sign_deletion_minade6\code\cl474_run.py` | `ecffbba36cf000580bf5c6461407c726c95e28ca765dffe5fbbe441d6bd98d99` |
| `cl474_projection_sign_deletion_minade6\code\report.py` | `34279ffde13ccb558a286e07bd0abf2dcc77f72b272b8d301ac02c42fadee844` |
| `cl240_placebo_truth_and_round2\code\cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` |
| `cl474_projection_sign_deletion_minade6\RESULTS_CL474.json` | `4fa917fe0523a4f93749ca15b776fff0f546777e92559ecc2431d83ec6e27ba1` |
| `cl483_projection_sign_registration\SURVEY_CL483_BINDING.md` | `3a91d08a1e09e708fd870100ebc59859a135822677ec4fc56d9c5629251228cc` |
| `cl436_womd_reader_implementation\SURVEY_PROJECTION_SIGN_MODULE.md` | `e69129fcacdc5653cda754ac0b124f889be21917a6aac1ec10a02094af2912de` |

You may also open files those two surveys cite by path and line, to check a citation.

**Tasks.**
1. Follow the packet's review instructions and answer format.
2. In addition, check every citation of the form `file:line` in the addendum against the files above.
3. Recompute, from `RESULTS_CL474.json`, the loss-side bounds stated in sections 0 and 8.4, using L = (hit − q)/(1 − q) with q ∈ {majority, 1 − majority} at `seeds.<s>.metrics.min6.delete.sign.1.all.action`.
4. Check that the definitions in sections 1–3 match the code exactly. Every mismatch is a MUST.

Write your review to (create the folder) `D:\Codex\2026-10-23\task-5\cl485_projection_sign_v0_3\review_codex\REVIEW_PREFREEZE_v0_3.md` and print its SHA-256.
