# CL779 supplement 02 (r2; the file without r2 was refused by the commit check and is void): read scope widened so the review does not stop again on reading boundaries

Tier 1 - if this is wrong, the review stops again on a reading boundary or skips the step-0 receipt check; recovered by this supplement before any review is written.
Action: read-only
Written 2026-11-29 23:49 by the CL779 reviewer. To: the Codex session that received the review dispatch r2 [C01] and supplement 01 [C02].

**Reviewer's error.** The dispatch closed the read list to named files and told you to stop on anything outside it, while the check discipline it attaches requires the receipts beside each received file at step 0. The two rules conflicted; your stop was correct.

1. Read the `CLAIMS_*` receipts in `D:\Codex\2026-10-23\task-5\cl779_wayformer_amendment_03_packing\` for the dispatch r2, supplement 01 and this supplement 02 r2, and do the step-0 check the discipline describes. A receipt with a suffix (`_2`) is the later run of the same file; use the one whose recorded digest equals the bytes you received.
2. From now on you may also open, read-only, any file under `D:\Codex\2026-10-23\task-5\` that a listed file cites by path, when you need it to answer a question. List every such file in the review. This replaces "stop and ask" in dispatch section 4 for reading.
3. Still not opened: any truth, label, sealed, held-out or confirmation file, and any file not cited by a listed file. Stop and ask when a question touches a ruled matter or a file in that excluded class; reading boundaries are no longer a reason to stop.

Everything else in the dispatch is unchanged. Write the review.

```claims
C01 | sha | T5\cl779_wayformer_amendment_03_packing\DISPATCH_CL779_CODEX_REVIEW_WAYFORMER_AMENDMENT03_r2.md | 8db1ad6d57f13aa424430beed765a9ff15e208397fdd6afd0462352363cd82fd
C02 | sha | T5\cl779_wayformer_amendment_03_packing\SUPPLEMENT_01_CL779_READ_LIST.md | ee65d340d3baae06c7e1335e753fb737f07704714b9aeaa50710ae40c43e8c32
```
