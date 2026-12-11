# CL436 supplement 12 evidence and remaining gaps

Tier 1 - An incorrect identity or interpretation would contaminate report 12. The original receipts, exact-byte readback and local checks bind the available evidence.

Action: none. Scheduled work and authorization are outside this report. Check discipline CL635/v4.

This revision supersedes the local draft of the same report. The first claims gate found four sentences without claim tags. This revision supplies those references. The first draft and its refusal receipt are preserved.

## 1. Report 12 disposition

**All six authorized readback files are present and verified.** SSH request #3016 on 241 ran from 15:04:19 to 15:04:20 Taipei time on 2026-11-25. The remote timestamp was 15:04:19.742122207. The wrapper recorded rc 0 and empty stderr. The manifest, exact resolved paths, file identities, source sizes and source/local SHA-256 values are recorded per file. The 121 local comparisons passed. Request #3015 established DONE for the original dev33 part 3. The #2711 dev32 evidence remains available and its prior 25/25 replay was reused. The earlier SSH connection timeouts remain unexplained. Both readback time limits expired with the call's normal return. [C01][C02][C03][C12][C18][C22]

| Report item | Evidence available |
|---|---|
| dev33 package and six changes | Archive, 97-member digest list, amendment r3 and full dev33–dev32 diff. Local hashes match the build record. See section 2. [C05][C23][C24][C25] |
| Supplement 10 stand-ins | Historical part 1 completion and per-suite totals. See section 3. [C05][C06] |
| Supplement 11 T1, T2, T3 | dev33 T1 and T3-r2 historical totals, dev33 smoke and both formal-scale run summaries. New readback provides full dev33 RUN and formal-check records, byte aggregates and budget. [C03][C04][C05][C06][C09][C15] |
| CL549 A–F and CL559 additions | The existing A–F r6 design and gap table r7 are attached by digest. Section 5 below updates item E and summarizes the four additions. [C07][C08][C17] |
| Standalone dev33 freeze-candidate record and detached production binding | No dev33 candidate document surfaced under the implementation task directory. The build produces a candidate code archive, member manifest and amendment. The standalone candidate and its release binding are separate delivery gaps. [C05][C16][C24][C25] |

## 2. Package and full difference

The existing package archive is [dev33.tar](../../../stage/dev33.tar), the [97-member list](../../../stage/dev33.tar.sha256) accompanies it, and the [amendment r3](../../../src/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md) has the same bytes as its package member. The [full dev33 versus dev32 diff](../../../stage/dev33_vs_dev32.diff) records five changed files and the replacement of amendment r2 with r3. The producer recorded 91 unchanged members. These existing files are the package portion of the handover. [C05][C23][C24][C25]

| Supplement 12 change | Location and evidence |
|---|---|
| Small-cell action counts | `womdr/projection_sign.py` and amendment r3. The two distribution counts are null for support 1–4, zero remains zero, and counts for support above 4 are retained. The boundary suite covers these branches. [C06][C16][C23] |
| Site means | `womdr/projection_sign_joint.py`. Suppressed contributing cells null the corresponding leaves in `site/mean` and `site/companion_mean`, including zero-support cases covered by the amended logic. The changed expectations and boundary suite support the behavior. [C06][C16][C23] |
| Item-12 donor capture isolation | The three recording sites in `womdr/item12.py` are guarded. Test 4b compares registered host products against dev29. The injection suite covers the separate `donor_sequence_absent` S1 failure path. [C06][C16][C23] |
| Cross-seed failure category | `womdr/projection_sign_joint.py` distinguishes a bounded failure-file category from `seed_record_absent`. The boundary and injection suites cover these paths. [C06][C16][C23] |
| Cross-seed failure-file classes | `womdr/writers.py` limits the classes to G and K. The boundary suite is the recorded class and schema check. [C06][C16][C23] |
| Wording and binding | Amendment r3 points to existing companion support counts. `projection_bindings.py` binds its new digest and the joint implementation aligns its descriptions with the amended behavior. The full diff and repeated package checks carry the change. [C05][C06][C16][C23] |

## 3. Existing tests and their package identities

The historical read shows `t33/DONE` and `t33s/PART2_DONE`. The dev33 Supplement 10 suites reported frozen core tests 5/5, stored-result comparator checks 222/222, boundary 925/925, dev29 repeatability 7/7, dev33-versus-dev29 16/16, full entry 51/51, adapter versus reference 131/131, full-entry injection 199/199 and stand-in harness 14/14. Package checks at the start and end each reported 9/9. The historical 120,901 scalar comparison is adapter/reference agreement on shared frozen core code. Self and round-trip checks verify the comparator. The boundary suite supplies separate suppressed-cell evidence. [C05][C06][C16][C23]

Supplement 11 T1 ran with dev33 in part 2. Its checker retains the old “on dev32” display label. It reported 28/28 checks covering the 24 rehearsal items and binding and comparison checks. The part-2 pretest was 28/28 and smoke T2 was 20/20. T3-r2 on dev33 was 32/32, with normal, missing-frozen-path and altered-addendum cases. The altered-addendum case exercises the added joint `wording()` failure. Per-case T1 and T3 files were outside this acquisition. [C05][C06][C15][C16]

The full-scale T2 on dev32 finished and the #2711 receipt preserves its 20/20 formal check. The dev33 confirmation also reported 20/20. In both, the S1 checker recorded four complete S1 files, no failure file, equal donor digests within each seed, and a cross-seed value formed. Dev33 reported 6,200 listed S1 schema paths, 265 manifest entries recomputed with zero differences, and 5,858 final scenes per seed. Those are synthetic-run evidence. The summaries supply status and checks, with S1 payload values and individual donor digest strings outside scope. [C03][C04][C09][C10][C12]

## 4. Formal-scale run profiles

Every individual rc was 0 for dev32 and dev33. S1 peaks below are producer phase bounds in bytes. `arms.run` start and end numbers are the per-process high-water marks at the exact event boundaries. For all six seed rows the phase flag is `exact=true`, so the within-phase sampled maximum was not retained. The separate sampled peak covers the whole process. The frozen arms guard limit is 12,884,901,888 bytes. The high-water record is an approximate bound on executed arms checkpoints. These measurements leave the real-provider-path margin open. [C04][C05][C07][C09][C10]

| Package | Process | S1 peak interval, B | Arms start → end HWM, B | Whole-process sampled peak, B |
|---|---|---:|---:|---:|
| dev32 | 20261006 | 3,879,489,536 | 3,879,489,536 → 4,149,190,656 | 10,080,858,112 |
| dev32 | 20261007 | 3,879,317,504 | 3,879,317,504 → 4,146,028,544 | 10,134,855,680 |
| dev32 | 20261008 | 3,874,684,928 | 3,874,684,928 → 4,149,510,144 | 9,979,494,400 |
| dev32 | joint | 9,889,054,720–10,178,396,160 | — | 10,173,595,648 |
| dev33 | 20261006 | 3,868,753,920 | 3,868,753,920 → 4,138,483,712 | 10,069,848,064 |
| dev33 | 20261007 | 3,876,397,056 | 3,876,397,056 → 4,144,873,472 | 10,066,194,432 |
| dev33 | 20261008 | 3,883,761,664 | 3,883,761,664 → 4,151,603,200 | 10,056,892,416 |
| dev33 | joint | 9,879,814,144–10,179,301,376 | — | 10,163,752,960 |

Both size documents yield the same file and byte counts. The run-product boundary is the inner `run` directory. The broader dev32 #2711 listing reports 203 files and 6,467,563,903 bytes for the outer formal directory using `du -sb`. For the inner boundary its formal check reports 6,467,423,079 file bytes, matching the size aggregate. The local checks compare byte arithmetic and counts, with the “other” file count derived as a residual from the aggregate. [C03][C04][C09][C11]

| Scope in each run | S1 bytes | Host bytes | S1 files | Host files |
|---|---:|---:|---:|---:|
| 20261006 | 163,966 | 1,807,154,115 | 1 | 22 |
| 20261007 | 163,790 | 1,806,050,181 | 1 | 22 |
| 20261008 | 163,631 | 1,804,921,667 | 1 | 22 |
| Joint | 153,225 | 111,189,385 | 1 | 8 |
| Other top-level products | — | 937,463,119 | — | 112 |
| **Total** | **644,612** | **6,466,778,467** | **4** | **186** |

Dev33 budget recomputation used 10,069,118,976 B as the largest seed peak, 10,179,301,376 B as the joint peak, 870,797,312 B as the recorded T1-provider input and 26,677,248 B as the recorded release overhead. The seed sum was 10,966,593,536 B. The producer's factor of 1.25 and upward rounding to whole GiB yield **13,958,643,712 B (13 GiB)**, equal to the stored budget and the budget-check note. Dev32's stored budget is also 13 GiB. The dev33 check reports 5,867 release-scale rows. The independent scope covers the RUN-derived peaks and budget arithmetic. The provider, release and scale inputs remain producer attestations. [C03][C04][C09][C10]

## 5. CL549 and CL559 design material

The complete source designs are [A–F r6](../../../src/SECTION_12_ITEMS_A_TO_F_r6.md) and [release gaps r7](../../../src/SECTION_RELEASE_GAPS_r7.md). Their analysis and proposals remain attached to this evidence. [C07][C08][C17]

- **A, synthetic labels and RSS.** The proposed rehearsal uses real label-free inputs, a separate synthetic provider and a disposable root. Shape, finiteness and 30-frame checks precede use. The design calls for changing only synthetic inputs to target plausible gain magnitudes, checking attained magnitudes and residuals in the run products, and sampling RSS from outside each real-scale process with the 12 GiB guard alongside it [C07][C17]. The formal-scale runs reported above use a synthetic cohort. Whether the proposed rehearsal represents the expected gain scale remains a design dependency [C07][C17].
- **B, ties.** The design counts byte-identical Top-1 trajectory pairs within each seed and window from label-free ledgers. Its inference is conditional on a pair attaining the positive maximum. The actual exposure remains unmeasured in this delivery. [C07]
- **C, import and S1 prechecks.** The proposed serial launcher binds the explicit environment, interpreter and package in a signed record. Separate seed and joint subprocesses replay the relevant imports in their actual order and compare loaded paths and SHA-256 values with their respective bound module lists. For joint, the imported `cl172_analysis` changes the subsequent search order. The launcher also calls the hook imports, `load_core()` and joint `wording()` before each process in the bound environment. T3-r2 supplies the S1 rehearsal checks. The full import walk and production binding are pending design artifacts. [C07][C08][C15][C17]
- **D, pre-access refusal and retry.** The current tests can compare the presence of state files. They leave the stopped-state and same-root retry behavior untested. The design carries ten new synthetic cases, including environment, release and order refusals, cases after seed 1 has read, first-state-write boundaries and the later-seed receipt-failure cases. The proposal distinguishes a refusal before the first access from a refusal mid-run. Its interpretation of spec 503 and addendum 04 clause 559 preserves the mid-run stop. The reading and its strongest counterargument are both in A–F r6. [C07][C08][C17]
- **E, disk location.** The measurement above fills the outstanding size cell. The code permits run root, `task_root` and `TMPDIR` under `/home` when the paths resolve inside the bound root and meet the write and free-space checks. The independent `/mnt/evo` free-space gate remains. This is a code disposition plus measured synthetic output size. [C04][C07][C11]
- **F, joint recovery.** A–F r6 records the executor's reading against restarting joint after an external stop on a byte-identical copy and the counter-reading for that case. The design leaves the production decision with the reviewer. [C07][C08]

## 6. Missing originals and responsible producers

| Missing from this handover | Producer or owning path | Dependent assertion |
|---|---|---|
| Standalone dev33 freeze-candidate document and release binding | Supplement 12 executor candidate delivery under `cl436_womd_reader_implementation/`. The task search used the expected `FREEZE_CANDIDATE_CL436_dev33*` filename [C16]. No binding identified a final destination for the candidate document. | A complete freeze-candidate handover. The archive and listed members are available. [C05][C16][C24][C25] |
| T1 underlying output and T3-r2 case records | Under `/home/thsxw/cl436_womd_reader/t33s/`: master part 2 `out/t1_check.txt`, `t1/rehearsal_real/REHEARSAL_EVIDENCE.json`, `out/t3.txt`, and `t3/{normal,frozen_not_on_path,addendum_altered}.json` from the T3-r2 runner. | Independent item-level reproduction of T1/T3. Historical totals are verified. [C06][C10][C15] |
| Budget auxiliary producer inputs | Under the same root: T1 `t1/rehearsal.time`, release producer `out/release_overhead.txt`, and formal layout `layout.json`. | Independent verification of provider VmRSS, release increase and reported 5,867-row scale agreement. [C03][C04][C10] |
| Per-file S1 bodies and individual terminal categories | The formal run writes `runs/formal/run/seed/{20261006,20261007,20261008}/PROJECTION_SIGN.json`, `runs/formal/run/joint/PROJECTION_SIGN.json` and per-process `runs/formal/stdout_<step>.txt`. | Rederiving S1 status, bounded category strings and donor hashes from original bodies. Producer checks establish aggregate S1 status. The readback contains per-process rc and phase fields. [C03][C04][C10] |
| Exact arms checkpoint counts and phase-local sampled maxima | The phase-local maxima were discarded by the recorder where HWM rose. Counts depend on the swappable-scene tally from arms/Item-12 evidence, absent from the six summaries. | Report the recorded HWM and whole-process sampled peaks. The exact checkpoint count remains open. [C04][C05][C07] |

## 7. Acceptance, source inventory and command audit

- Step 0 verified the contract digest, adjacent PASS and all eight claim inputs. Original #3015 DONE and #2711 replay controlled the baseline. The fresh directory contains the fixed manifest, the actual checker path and its digest, the exact request, and the acceptance plan. Framing stand-ins rejected a missing source, changed digest, truncated frame, duplicate identity and changed resolved path. Content stand-ins exercised the local parser. [C01][C12][C13][C14][C18][C19][C21][C22]
- Premises for sections 1 and 4 are the contract, #3016 wrapper receipt and six raw local streams, #3015 status, #2711, and the pinned producers. Outputs are `ARTIFACT_RECEIPT.json`, `VERIFICATION.txt` and `VERIFIED_SUMMARY.json`. SHA-256 was recomputed after saving each raw stream. [C01][C02][C03][C04][C09][C10][C11][C12]
- Premises for sections 2, 3, 5 and 6 are the local staged package and producer record, prior #2134 check receipt, T3-r2 script, supplement 12 and CL559, and the existing A–F and gap sections. `check_report_inputs.py` generated `REPORT_INPUTS.txt` from the archive, member list, amendment, full diff and the saved receipts. The standalone candidate and original detailed files in section 6 remain open. [C05][C06][C07][C08][C15][C16][C17][C20][C23][C24][C25]
- Tooling includes the locally saved checkers, Bash payload, manifest, path/hash binding and the original SSH wrapper. The only SSH request in this readback was #3016, whose raw files reside under `cl131_post_seed2_tools/phase_b/ssh_log/3016_10.4.42.241/` [C02]. No repeated r20, launches, polling or remote mutations occurred. [C01][C02][C13][C18][C19][C20][C21][C22]
- Unread material includes protected data, formal truth, access logs and the unacquired originals in section 6. Local source discovery was confined to named files and the task's implementation directories, including targeted filename searches for the candidate. [C01][C16]
- Destructive command audit of this Codex turn covers tool call arguments, the generated Python and Bash, and the one observed wrapper request. Deletes 0, moves 0, signals 0, overwrites of task artifacts 0. The wrapper appended its regular index entry. All local delivery outputs used new paths. Local reads found that `m_run.py` and `tlib.py` were absent under s12. The package's same-name producer copies under s11 and s10 have matching pinned digests. [C01][C02][C06][C18][C19][C20][C21]

```claims
C01 | sha | CL298_REPORT12_DEV33_READBACK_CONTRACT.md | f961ea04508ee60234e6961123404071420e77cb3c83e310b73320d061500ba7
C02 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_readback/ARTIFACT_RECEIPT.json | a3f3577d7477534afb603474b22cd3a6e647bb17cf7da2c7da280d3153daf10d
C03 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_readback/VERIFICATION.txt | dff0172379ea6f6a087332b86c2a7e2a19c24df0bc585f86c55a16c4ed78916e
C04 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_readback/VERIFIED_SUMMARY.json | 3b61cfe25e5979956f54909b76608870543bc85b8852ca146368e9e1df4e6df7
C05 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_readback/REPORT_INPUTS.txt | 1a166eb2ea5a0ed3011e18093a5d84892febe7e06a44a46cd4571b82001f1548
C06 | sha | cl436_womd_reader_implementation/s12/records/POLL_20261123_093829.txt | d05acd79d2515b654127a17bdb2d37765cfa89ddfc4b3530d9ca6df5be14e105
C07 | sha | cl436_womd_reader_implementation/s12/src/SECTION_12_ITEMS_A_TO_F_r6.md | c926c1a0f6394b2c6b5cde5857619f2a7e365f92be1ce87c1a8ce45f96535a8f
C08 | sha | cl436_womd_reader_implementation/s12/src/SECTION_RELEASE_GAPS_r7.md | 4aaa710cea74273053f7a2a9b6973d3009ceb6e9c34c2076685da5c2d03bfd1e
C09 | sha | cl436_womd_reader_implementation/s12/records/SSH_r19r2_fetch_dev32_formal.txt | d8c9ffdb285b7123f65880edd35745b9a9a397e79c08df4e6896536feac82966
C10 | sha | cl436_womd_reader_implementation/s12/tests/t33_check11.py | acf83fa0672aa1cc2c0008781296599143b2aa4b3dcaa561dac08fb447a7c670
C11 | sha | cl436_womd_reader_implementation/s12/tests/m_sizes.py | 171e89d08458571c8af988a210054f87b4e5992033e0d563a5938e529c4c4282
C12 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/CL298_DEV33_STATUS.md | 372ba992e0a584b2f285bb89cb0db3ea6cbd1beb8832ef82a2f3307a214aa862
C13 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_readback/ACCEPTANCE_PLAN.md | 60c878ec0a8a640d87214a46f29ff79b0871260dcd52ac9196a2e78eb886be95
C14 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_readback/REHEARSAL.txt | 0c6b88cb69ff29b11a6dcd9a32c3f96ce1f8349295dedc0ef8ce2df8019856a1
C15 | sha | cl436_womd_reader_implementation/s12/preaccess/s1_prepare_check_r2.py | 2dc8d5fefc28e6e2819c0adf73b165476090bd4dec5bb3f72b2d7df9cd9500aa
C16 | sha | cl518_cl436_s12/PROMPT_CL436_SUPPLEMENT_12.md | 11d9edac276f43c0f18dae82403972d48871e14243fff5bf3adbf7e98ff6a54e
C17 | sha | cl559_cl436_report12_four_points/SUPPLEMENT_CL436_REPORT12_FOUR_POINTS.md | 73e1323498d738247abe6e4633852c318580984da6e85c4228bc921cfd7fabcd
C18 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_readback/binding.json | 89dd82dde784613c3a0f56af5711bde784195da92f4c436e2b77698c09fe3db6
C19 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_readback/check_readback.py | 19352d6a09e963110701d68791b93c72ce82392ef755b8640c5da61b9189e53c
C20 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_readback/check_report_inputs.py | 343ff1ce226ce9a10d5ddcd4d6447c10ffd6c0520a0a77e88834f92fbd39bf26
C21 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_readback/request.sh | 1c3038ccda63787b6553c52deb1abacc17c410d42a113bc462728006f143f34c
C22 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_readback/manifest.json | 787150c685e5702d40496afdef693087974afc28098953c42eedec7d76104f4d
C23 | sha | cl436_womd_reader_implementation/s12/stage/dev33_vs_dev32.diff | ecdb9d73c35e434b5ebfaa9bb09a952ec114ac8978a78166b8091d485a8e5411
C24 | sha | cl436_womd_reader_implementation/s12/stage/dev33.tar.sha256 | eb1202d990af1455e5449f12dd4f4da0f088e0230bfd516fff5b1ab0e9c782a5
C25 | sha | cl436_womd_reader_implementation/s12/stage/dev33.tar | 07f382a5455e6d9dfb0d0a4fa60fc4378c7d222369ccb7917a6163ecd0e78d7e
```
