# Report 12 dev33 candidate and original records

Tier 1 - A wrong run or file attribution could overstate the synthetic rehearsal. The fixed readback and local reconciliations bind the nine acquisition rows to the retained dev33 records.

Action: none. Scoped completion of the candidate and originals items in the existing English Report 12 evidence report. CL635/v4.

This revision supersedes the local report draft. The first v4 receipt flagged a missing fixture-evidence tag. The draft and receipt are retained, and this revision adds the tag.

## 1. Disposition and retained report sections

**Delivered.** The Codex continuation's dated English [dev33 review candidate](FREEZE_CANDIDATE_CL436_dev33_CODEX.md), its adjacent [PASS receipt](CLAIMS_FREEZE_CANDIDATE_CL436_dev33_CODEX.txt) and the [byte-identical 97-member export](CODE_SHA256SUMS_CL436_dev33.txt) close the current candidate delivery. Historical authorship, drafts and signatures remain unestablished. This delivery has no production freeze, release or execution authority [C01][C02][C04][C05][C06].

**All nine acquisition rows verified.** One foreground invocation, wrapper request #3017 to 241, returned eight byte-preserved original files plus one source-bound layout field. The local acquisition check made 81 comparisons and the evidence reconciliation made 102. Both passed, with zero missing rows and zero conflicts. The old SSH timeout cause remains unresolved [C07][C08][C09][C10][C11][C12].

This revision closes the specific candidate, T1, T3 and budget-source rows in the earlier [local provenance addendum](../report12_local_provenance/REPORT12_LOCAL_PROVENANCE_ADDENDUM_r2.md) using the new artifacts. The existing [Report 12 evidence report](../report12_readback/CL298_REPORT12_EVIDENCE_AND_GAPS_r2.md) remains the source for the package change table and full diff, Supplement 10 stand-ins, dev32/dev33 T2 per-seed profiles and output sizes, and the CL549/CL559 design and release gaps. The six-file readback and prior drafts were preserved [C01][C02][C03][C07][C08][C24].

## 2. Acquisition and original bytes

#3017 used the C06 interpreter, working directory, host and time limits with the C08 payload substituted as directed. The foreground runner recorded an invocation at 15:39:23.632896 and completed at 15:39:34.034285 on 2026-11-25 Taipei time. The wrapper's final rc is 0, stderr is empty, and the remote observation is 15:39:33.588842244. The wrapper limit was 100 s and the outer limit was 200 s. The call completed within both. The logged raw stdout is bound below. Its request, metadata and stderr are retained in the same wrapper directory. The [local artifact receipt](ORIGINALS_RECEIPT.json) records resolved paths, stable identities, sizes and source/local digests [C07][C09][C11][C12][C19][C20][C21].

Sources use the C08 root `/home/thsxw/cl436_womd_reader/t33s`. Local destinations use `originals/` plus the relative name. Each digest below was recomputed after preserving the original byte stream [C07][C09].

| Relative source and local suffix | Bytes | SHA-256 |
|---|---:|---|
| `out/t1_check.txt` | 3275 | `e7c02d4dcaa29c91721105e64b73df51e409e88b0f7f7cbd6cf88a9aa17b7c7e` [C25] |
| `t1/rehearsal_real/REHEARSAL_EVIDENCE.json` | 2039 | `ae7f26acde50c9d4fd31046bffa30b28ff2b0a3e74c6cce0efdb38462e311702` [C26] |
| `out/t3.txt` | 4847 | `f974e1c11ccba83bad9a297c23377e9d43a93d13d41a523359ba80b8f66cb125` [C27] |
| `t3/normal.json` | 1066 | `2a8b99052705be30a4c6c35e1c2b27c1e365a0a6fd3d9448ad3567ffca90d62c` [C28] |
| `t3/frozen_not_on_path.json` | 1213 | `3960b5536d020bce81a52324932ce3047d3ec6f7a126992c34771265910f353e` [C29] |
| `t3/addendum_altered.json` | 1090 | `356ea408b4d422bdf343e8a2df54977214b2f460c99ef8726c04cc393a806ee3` [C30] |
| `t1/rehearsal.time` | 957 | `5aa15c9a8255d9204ec0ddae9fecbe6c333768e33a970179c1f533a030280c38` [C31] |
| `out/release_overhead.txt` | 85 | `b2e0cd0e70cd76a5f2fd3edb1d36f7e33682c0497b40acae91939df7764df62f` [C32] |

For `layout.json`, #3017 reports `prenative = 5867`, source size 157,479 B, a stable file identity and the source digest recorded in the receipt. The body was outside the response and local delivery. Eight rows agree with the historical #2403 size and nanosecond mtime. The ninth, the T1 JSON, was below that listing's depth. Its exact source path and stable digest are paired with the original T1 checker evidence and the dev33 timer [C07][C08][C09][C10][C23][C25][C26][C31].

## 3. T1 item evidence

The original timer identifies `standin.rehearse_real`, the `t33s/t1/rehearsal_real` root and package `dev_33`. That identity agrees with #2134 and the pinned master previously established in the provenance addendum. The original T1 checker title contains the inherited “on dev32” label. This instance is dev33 [C02][C08][C10][C22][C25][C31].

The 23 JSON checks were true and each maps to an observed original checker success line. The set comprises 11 A checks on the native/wrapper rehearsal, eight B refusal checks and four C order or lifecycle checks. GNU time records rc 0, matching the 24th rehearsal item. The checker then records four further successes for the item count, stored-dev29 comparison, projection-sign identity and governing-document binding. The local verifier matched the checker data, A and B notes to the evidence JSON and matched all 28 listed comparison outcomes to the observed record. The [item inventory](RECONCILED.json) retains every item name. The prior-baseline and binding checks are original producer outcomes. Their underlying inputs were outside this acquisition. The rehearsal excludes per-seed and joint S1 stage evaluation [C02][C08][C10][C25][C26][C31].

## 4. T3-r2 case evidence

The original checker has 32 success lines, zero failures and the same 32/32 total as #2134. For all three cases the original child fields were compared with the predeclared pinned case conditions and with the producer's actual printed checks. The observed launch, seed and joint audit open counts also agree. All nine child records reported zero protected opens and zero provider calls [C02][C08][C10][C22][C27][C28][C29][C30].

| Case | Aggregate return code from producer | Joint core | Joint wording | Audit opens, launch / seed / joint |
|---|---:|---|---|---:|
| Normal | 0 | Pass | Pass | 135 / 192 / 135 |
| Frozen directory absent from search path | 1 | Refused with `unexpected_ModuleNotFoundError` | Pass | 115 / 192 / 126 |
| Altered addendum | 1 | Pass | Refused with `input_digest` | 134 / 192 / 134 |

The missing-path case passed the seed child while the launch and joint core imports were refused. The altered-addendum case passed core load and the seed child, and produced the digest refusal in both the launch child's joint-category field and the joint wording field. Both rc 1 cases are successful negative controls in the 32-check producer result [C08][C10][C27][C29][C30].

## 5. Budget source verification

| Quantity | Readback and local check |
|---|---|
| T1 provider RSS | The original GNU time maximum is 850,388 kbytes. Multiplication by 1,024 gives 870,797,312 B, which matches the original T1 check note and the stored budget input [C08][C10][C25][C31]. |
| Release loading overhead | The original fresh-process JSON records `peak_increase = 26677248` B, `held = 26677248` B and a 5,598,921 B input file. The first value is the original budget input. The emitter calculates post-load VmHWM minus pre-load VmRSS in bytes. The JSON records the delta and held value, so the individual kernel readings cannot be reconstructed from it [C02][C08][C10][C32]. |
| Scale reconciliation | The release JSON counts 5,867 locators. The matching layout field receipt records `prenative = 5867`. The local equality check uses those two source records. Scale is a separate check with no term in the budget formula [C07][C08][C10][C32]. |

The prior independently verified four RUN peaks yield a largest seed peak of 10,069,118,976 B and joint peak of 10,179,301,376 B. The two original overhead inputs give seed plus overhead of 10,966,593,536 B. Taking the larger of this value and the joint peak, applying 1.25 and rounding up to a whole GiB gives **13,958,643,712 B (13 GiB)**. This equals the recorded budget [C08][C10][C24][C31][C32].

## 6. Remaining scope

There are no missing originals among the eight body destinations and the layout field receipt. The historical standalone candidate or signature would require contemporaneous evidence and is outside this handover's established history. The current draft and byte-identical export have independent provenance under section 1. The individual release measurement kernel readings are absent from the emitted measurement schema. The existing production prerequisites stay with the separate review and authorization process [C01][C02][C03][C04][C06][C07][C08][C32].

## 7. Acceptance, premise record and command audit

- **Step 0:** The dispatch SHA, adjacent PASS and eight pins matched. C08's nine fixed paths match C03 section 6 and its layout field contract. C06 determines the exact interpreter and timeout layers. No contradictory input surfaced during preflight [C01][C02][C11][C13][C14][C18][C19][C20].
- **Acceptance:** Before the send, the manifest, both checkers and acceptance plan were saved and hashed. Rehearsal used the bound frame code and the same parser with in-memory stand-ins. Valid and missing cases decoded. Wrong digest, wrong run path, truncation, duplicate identity and a layout body were refused as defined before the send. Tool pins remained unchanged. The first real acquisition and reconciliation passed [C09][C10][C13][C14][C15][C16][C17][C18].
- **Premises for sections 1–2:** dispatch, previous accepted report and addendum, new candidate and export, foreground invocation/result, exact payload and wrapper, raw stdout and artifact receipt. The current candidate and report were authored in this directory [C01][C02][C03][C04][C06][C07][C11][C12][C19][C20][C21].
- **Premises for sections 3–5:** #2134 part-2 receipt, #2403 historical metadata, prior verified process peaks, pinned producer code and the eight originals/field receipt. The local reconciliation script generated `RECONCILED.json` from these sources. The acquisition script generated the artifact receipt from the stored wrapper result, and printed path, identity, size and digest comparisons [C02][C07][C08][C09][C10][C16][C17][C22][C23][C24][C25][C26][C27][C28][C29][C30][C31][C32].
- **Command audit:** Review covers this Codex turn's shell and edit calls, the two local Python checks, and C08 and C07 for the sole wrapper invocation. Deletes 0, moves 0, process signals 0, overwrites of existing task files 0, remote writes 0, launches or test reruns 0. The wrapper created its normal request directory and appended the index row. No exploratory probe, second send or old-chat browse ran. Expected fixture refusals are in the raw rehearsal record [C13]. No unexpected acquisition or reconciliation error occurred [C09][C10][C11][C12][C16][C17][C19][C20].
- **Unread:** layout body at the local destination, prior standalone candidate or signature, formal prediction bodies, protected records and real truth. The original six-file readback was reused as a bound premise [C01][C03][C07][C24].

```claims
C01 | sha | DISPATCH_CL298_REPORT12_CANDIDATE_AND_ORIGINALS_r2.md | 8282fb2e7dedba4c1d03973d66631bc4d11b0b98db439840243386043e126c11
C02 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_local_provenance/REPORT12_LOCAL_PROVENANCE_ADDENDUM_r2.md | 6d17aa1bbca44d745147aa449351a644340371ac446b9bc46d67b49cda5fbc99
C03 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_readback/CL298_REPORT12_EVIDENCE_AND_GAPS_r2.md | 554f6f71493f83b03cb8561bc5b777ff116c06c9a4ace3029c4d38f8536148cc
C04 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/FREEZE_CANDIDATE_CL436_dev33_CODEX.md | b546c97c6d5de780126fc80d6938ae8c1f7cfc7d215d3775c685d2428f455f57
C05 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/CLAIMS_FREEZE_CANDIDATE_CL436_dev33_CODEX.txt | d8febbc930c3be309f604d512bd1916edb55f48e2c30f1cdc19fd6900c9a039e
C06 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/CODE_SHA256SUMS_CL436_dev33.txt | eb1202d990af1455e5449f12dd4f4da0f088e0230bfd516fff5b1ab0e9c782a5
C07 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/ORIGINALS_RECEIPT.json | b707fff3f24c89dde83c4ae8d028c5bb8a48ebe4ffbf5a0238d680d8d4133a8e
C08 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/RECONCILED.json | 09ad723f29fa2a568dfc0c22dbbf8a7daffb3e33fd1fa12f5736142de73b403b
C09 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/ACQUISITION_CHECKS.txt | 5c78cb920125f47440fe14e172266cafe6f927854ca46b9cb4388a748fc1e68c
C10 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/RECONCILIATION_CHECKS.txt | d172ecabbe49a063abe23bfc799268309884b4bc731b05c9898df36266b6ec0b
C11 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/INVOCATION.json | 5aa48b8d93b3e70f873736985864c0387966b5d9c36a20810d87cef19e7a775c
C12 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/FOREGROUND_RESULT.json | b4c23622b43640656bb306796b6df8f361d0eb88195ec98ca7fd47da2c1fe4c9
C13 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/REHEARSAL.txt | efce7503d1961f3cb7b3534e06585e992f197bb85e8bbe9f5eeef96dce2a92dc
C14 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/PREFLIGHT_PINS.json | a0532694c2e40cbac9c92547ab87c15dc01a285b4e177b1822d7be79cb0de742
C15 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/ACCEPTANCE_PLAN.md | fe79e2b25a781c941b4e1fa3a40ae950b08e1b0a897c4b5fd9d78e12d7f9f8d3
C16 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/originals_receipt.py | 13276d538ee71b59d6ff157a6cac000ec0b38106e669832fb4b7bdffc267f72c
C17 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/reconcile_originals.py | a197aacac22ac35b937354fa09725a207f7a651b3f73c5d2fd573264bcdc92ab
C18 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/manifest.json | 66973d45959f9de7f438872d8b1ea5b8a3d0c17dd5a457b1c05f22c9b8022a5b
C19 | sha | CL298_REPORT12_NINE_READONLY.sh | 69f411867a59eb307388352a22ddc8ac9d34010d5bd25d79de5c3ee769620a3d
C20 | sha | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C21 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3017_10.4.42.241/stdout.txt | c88b1bd59fe3d1c97316871d47114c55a6a0c6d1f216afe4f0f0e6c283d16c54
C22 | sha | cl436_womd_reader_implementation/s12/records/POLL_20261123_093829.txt | d05acd79d2515b654127a17bdb2d37765cfa89ddfc4b3530d9ca6df5be14e105
C23 | sha | cl436_womd_reader_implementation/s12/records/SSH_r18_state_at_t33s_stop.txt | 6535ddaffcb6201f81cad08d48868525e3a09636f6ff76571870c6aff6c79aa2
C24 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_readback/VERIFIED_SUMMARY.json | 3b61cfe25e5979956f54909b76608870543bc85b8852ca146368e9e1df4e6df7
C25 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/originals/out/t1_check.txt | e7c02d4dcaa29c91721105e64b73df51e409e88b0f7f7cbd6cf88a9aa17b7c7e
C26 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/originals/t1/rehearsal_real/REHEARSAL_EVIDENCE.json | ae7f26acde50c9d4fd31046bffa30b28ff2b0a3e74c6cce0efdb38462e311702
C27 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/originals/out/t3.txt | f974e1c11ccba83bad9a297c23377e9d43a93d13d41a523359ba80b8f66cb125
C28 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/originals/t3/normal.json | 2a8b99052705be30a4c6c35e1c2b27c1e365a0a6fd3d9448ad3567ffca90d62c
C29 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/originals/t3/frozen_not_on_path.json | 3960b5536d020bce81a52324932ce3047d3ec6f7a126992c34771265910f353e
C30 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/originals/t3/addendum_altered.json | 356ea408b4d422bdf343e8a2df54977214b2f460c99ef8726c04cc393a806ee3
C31 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/originals/t1/rehearsal.time | 5aa15c9a8255d9204ec0ddae9fecbe6c333768e33a970179c1f533a030280c38
C32 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_candidate_and_originals/originals/out/release_overhead.txt | b2e0cd0e70cd76a5f2fd3edb1d36f7e33682c0497b40acae91939df7764df62f
```
