# 118 archive received; ordered-candidate readback stopped

Tier 1 - Incorrect ordered identities would change physical replacement actions; recovery requires disposition of the failed bound reader.
Action: none

1. After the owner's VPN reconnection instruction, the foreground retry completed archive transfer and destination SHA verification (`native_v1.tar: OK`), then the bound reader exited 1 at its ordered-ID assertion. The archive is at `/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1.tar`; the extracted input directory is its sibling `native_v1`. This is not acceptance of A [C01][C02][C03].

2. Read-only diagnosis identifies the first mismatch at zero-based window index 1492, window `c9584e07f386939f`, SDC 3242. Both lists contain the same 271 members. The archived table equals the registered order. The uncompressed payload's expected and observed SHA agree [C04]. The diagnostic records 37 changed positions, with candidate validity, distance and registered rank for each. Recomputed order is therefore not interchangeable with the registered table. The mechanism behind the ordering difference is not yet established [C04][C05].

3. The reader writes its complete per-window proof and summary only after every window passes [C03]. Its failure cannot establish alignment of all 5,858 windows. The reader, registered order, payloads and action table have not been revised to accommodate this result. The lab-drive final copy and final accepted-root handback remain pending; prior B rehearsal evidence is retained in the partial delivery [C01][C03][C06][N01].

Step 0 and disposition: the prior ruling authorized archive retransmission and this exact reader, not changing its ordered-ID assertion after observing a failure. The new evidence contradicts an assumption of cross-host recomputation agreement, not the recorded archive identity. Under the governing discipline A5/A6, hold A acceptance and request coordinator disposition before altering or rerunning acceptance. Do not rebuild or reread raw shards [C01][C03][C04][C07][N01].

Acceptance plan: retain the already bound reader and its full-population ordered comparison. No new passing criterion is proposed here. Diagnosis is limited to the first mismatch, not a census of subsequent differences [C03][C04][C05][N01].

Premises closed by role: governing continuation and discipline C01/C07; execution failure C02 and reader C03; diagnostic producer/output C05/C04; prior handback context C06. Statement 1 depends on C02; statement 2 on C04; statement 3 on C03 and the retained scope account. Remote diagnostic output is stored in the PC record C04. Its script reads the named recovery payloads and indexes, prints raw comparisons, and performs no remote writes. Unread/unresolved: later windows' recomputed orders and the cause of the tie ordering discrepancy. No full-target acceptance proof is available from this failed run [C02][C03][C04][C05][N01].

Scope disclosure: this addendum binds the new execution and diagnostic records directly. It does not claim a new complete desktop-session scan. The earlier partial delivery's scan remains limited to its stated capture scope. The desktop continuation additionally parsed these saved records locally; those exploratory projections are not substituted for the bound raw diagnostic [C06][N01].

This r2 corrects claim-tag placement in the initial report draft; its REFUSE receipt is preserved and no acceptance comparison changes [N01].

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\RULING_118_ARCHIVE_RETRANSFER_AND_READBACK.md | c6f71832dc0a0a35dd70910325fd07b855924821edcb448f43ddfe334b5a5f79
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\records\resume_upload_118_vpn_retry.txt | 0119e0e1e70e0212e643c506e27764f1f5f0151d53a4b28ff285fd14d2b40b72
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\readback_118_r2.py | 55472e68247151635d9a70b752e4e3c4bc423f6066a66a527b25e1ff30661499
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\records\diagnose_order_118.txt | 43c55355984e5282ebe163ece71fb13773727b59b8ec7fa08cd6e0d0cf8256d7
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\diagnose_order_118.sh | 382e5ea813df14a34e074271ff1e05f8f4e0bb16b7dda6273de553129b922355
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\DELIVERY_WOMD_NATIVE_INPUTS_SHARED_ACTIONS_PARTIAL_r2.md | de597e546530107443df5c1e13b88bff22bc8d7bd5caaed8a25649be4b74407f
C07 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | Executor scope disclosure and stop disposition; no changed acceptance rule or new authorization.
```
