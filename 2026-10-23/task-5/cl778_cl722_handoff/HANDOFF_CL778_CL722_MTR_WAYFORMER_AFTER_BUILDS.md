# Handoff CL778: the CL722 line (MTR third model and Wayformer evaluation packing) after the full-input build dispatch

Tier 1 - if this is wrong, the next reviewer session repeats ruled questions, misses a pending gate, or registers clauses in the wrong form; recovered by the files named below, which carry the full record.
Action: none
Written 2026-11-29 23:32 by the CL722 reviewer session (opened 11-28 16:18 from handoff CL718), at the owner's request. To: the new reviewer session that takes over this line. Skills release `T5\cl635_skills_release_active`. Read the ledger Google Doc entries from 11-28 16:31 to 11-29 23:28 first; this file is the index to them, not a substitute.

## 1 Where things stand

- **Owner's rulings this session, verbatim records:**
  - 09:58: Wayformer single-sample; later replaced at 21:52 [C01].
  - 21:46: compression, routes and 241 [C02].
  - 21:52: Wayformer evaluation is batched forward plus the single-sample certificate on both datasets, using the CL772 two-direction strict ranges, with the tie clause registered before the ledger is built [C03].
  - 22:51: deletions and 241 GPU 1 [C04].
  - 23:22: builds; MTR evaluation is batched forward plus certificate; the WOMD evaluation input is built on 241 as a build, not a read, with no future field opened and the evaluation shards staying on 241 [C05].
- **Decided by the pre-stated rules** [C06]:
  - MTR map scheme 乙: 768 polylines, micro-batch 64 with accumulation 4, `expandable_segments`, inputs stored lzf.
  - WOMD MTR inputs are built on 241.
  - The WOMD training host is open: compare completion dates once the 241 card measurement exists. If no 241 card is free when the WOMD input is complete, train on 142.
- **Owner's other rulings, quoted from his messages and not in the verbatim files:**
  - "接受，方案乙压缩存放、WOMD 在 241 上建，照你的规则办" (22:51, recorded in [C04]).
  - If WOMD trains on 241, the short determinism acceptance segment runs on 241 (same file).
- **Measurements accepted:**
  - Phase B and C trial readings [C07].
  - Disks, counts and noise-control forwards [C08].
  - Compression, routes and 241 [C09].
  - Schedule and card-hours, see the schedule [C10] and addenda 01-02 [C11][C12].
  - Noise controls: 30,051,639 forwards per seed on nuPlan; 36,420,498 on WOMD. The WOMD arms are registered for AutoBot (addendum 04, frozen) and drafted for the new models (Wayformer WOMD module v0.4, unsigned).
- **Sent and running:**
  - Supplement 06, the full MTR input builds [C13]: nuPlan batches 0002-0020 on 243, lzf, relayed to 142; WOMD 100 training shards and the 5,858-window evaluation input on 241.
  - No delivery yet.
- **Closed:** the 241 test-file cleanup [C14].
- **Accepted from CL775:** the packing clauses (tie clause, strict two-direction ranges, scope sentence), in the r3 acceptance [C15].

## 2 Pending, in order

1. **Gate the supplement 06 deliveries** (partial deliveries per dataset).
   - Check the per-batch key equality with Wayformer, the lzf per-record verification, and the formal Wayformer step times around transfers (10% guard).
   - Check the WOMD evaluation build's access-log entry follows the earlier WOMD evaluation-cache precedent; the executor stops if none is found.
2. **Wayformer evaluation-packing amendment.** Draft, then the final cross-family (GPT) review, then the owner's signature. It must be done before Wayformer seed 20261008 ends and its ledger is built; the end is extrapolated to about 12-01 and is unverified. Content:
   - batched formal ledger plus the single-sample certificate ledger on both datasets;
   - the CL772 supplement section 3 strict two-direction ranges with rulings r2 S1, plus the scope sentence "the bound holds with each fitted policy's choices fixed";
   - the CL775 tie clause (a).
   Amendment 02 (theta reading) is a different subject.
3. **MTR design page r10.** It records:
   - scheme 乙, micro-batch 64 x 4, `expandable_segments`, lzf storage;
   - batched evaluation plus certificate, as ruled at 23:22;
   - the two certificate clauses with the scope sentence, and the MTR tie rule (lowest query index at an exact tie);
   - the LambdaLR `verbose` adapter, disclosed as an engineering change: deployed MTR passes `verbose=True`, which Torch 2.11 rejects;
   - WOMD 21/60 frames, sourced to the WOMD training registration v1.0 frozen, line 40.
   Then the final cross-family review.
4. **241 short training-speed measurement** once a 241 card is free.
   - The staged inputs, the operators built for sm_120 and the requests are kept in `/home/thsxw/cl722_supp04_20261129` on 241.
   - Then compute the two WOMD completion dates by the 21:52 rule.
5. **Intention-point re-clustering** per dataset after the full training builds.
6. **Formal MTR training dispatch**, with pre-launch WALK and EVIDENCE.
7. **Other owed items:**
   - the WOMD noise-control module for the new models needs his signature before those arms count as registered;
   - research journal entries for this session (none written).

## 3 Watch-outs learned here

- commit_gate recognises tags of the form C plus digits only.
- Never bind a placeholder executable to pass the gate. Supplement 05 bound a dataset reader for a delete action; the executor stopped, correctly.
- Never write a SHA before computing it. A ledger line carried an invented prefix and was corrected at 23:28.
- Read the whole governing chain before saying "not registered". Supplement 03 missed the frozen WOMD addendum 04, which sits in another folder.
- 142: /tmp3 is the one disk with room and is shared with the formal Wayformer run.
- 241: /mnt/toshiba is not ours. The test there landed in `/mnt/toshiba/allen0814` through group write and has been deleted.
- The direct routes 243→142 and 241→142 time out before SSH. The PC relay with four streams runs at about 15 MB/s.

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_0958_wayformer_single_sample_and_measurements.md | bf08b7d51dc9d649a2b2be8234cdbc5376c560aa46f96564653725242bb3e9ae
C02 | sha | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2146_compression_routes_241_wayformer_cert.md | 08369dd51e858ebe1cae18660101ec3df9ad20ed08868e87d5993860a166e798
C03 | sha | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2152_wayformer_cert_supp04_r2.md | 29d616fc13afca0128b5999c707782bd0c5e1c371d4613ba2e411951ff1f51c5
C04 | sha | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2251_accept_delete_testfiles_gpu1_process.md | dd8d55a4239865f5fb4dba7ffb5ad04c99c9e6bc3690524e8f84136800db47d0
C05 | sha | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2322_builds_and_mtr_packing.md | f446b49b179f4d35958c710b2e9441eeac1dd84c918b148bd7762fb251158437
C06 | sha | T5\cl722_mtr_trial_dispatch\GATE_SUPP04_AND_DECISIONS_MAP_SCHEME_WOMD_HOST.md | 6d6d6919e81a31b4005032832bd1fbd6efbf28bce871015529179a13cd2984b4
C07 | sha | T5\cl722_mtr_trial_dispatch\GATE_CL722_PHASE_C_AND_RECOMMENDATION.md | 5021347fccbaef6dfad6e65229e8d9b3f6ab4b38a46490c785ca502072133f9d
C08 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_03_20261129.md | 4171d0c83d4aeca8f5c3cb1c251e53ab875868e3276a0ef90097aa4c86e63465
C09 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_04_20261129.md | 99f151ab123b18f9300fb03de01f84eca42768ef9353b813933c2b2444fb7cc3
C10 | sha | T5\cl722_mtr_trial_dispatch\SCHEDULE_MTR_WAYFORMER_AND_DECISIONS_20261129_r2.md | abb4ee0f0f66f1fcf38e3954bc7e40446d97aee7aeea43b365e8d838550d524e
C11 | sha | T5\cl722_mtr_trial_dispatch\SCHEDULE_ADDENDUM_01_WAYFORMER_BATCHED_WITH_CERTIFICATE.md | 53a8c3639a2b6f15879b8617ed83342d04e5eea39a60f57200add18388dc903e
C12 | sha | T5\cl722_mtr_trial_dispatch\SCHEDULE_ADDENDUM_02_WOMD_NOISE_CONTROLS.md | 2d17a0b3e2d82a9926f1128e8d6eeeb8016c65bb2f9416a5b9c349c895cc7b35
C13 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_SUPPLEMENT_06_MTR_INPUT_BUILDS.md | 11dc278fd55fb59fd2e0cbc0a936115cff4b6b3a4ede51e016ada0610f7a8f8c
C14 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_05_CLEANUP_CLOSEOUT_20261129.md | f3dd2201aa8ea5a33f7621de6cea723488dee98327809dccf937de4597ed36ba
C15 | sha | T5\cl722_mtr_trial_dispatch\ACCEPT_CL775_HANDOFF_PACKING_CLAUSES_r3.md | e7e1207831e16dd5e503cb548083f2ef7002f97760aabb32996b612924f4d7ca
```
