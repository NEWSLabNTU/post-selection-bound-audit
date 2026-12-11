# Report 12 local provenance addendum

Tier 1 - An incorrect attribution could overstate test coverage. The retained build, deployment and run records bound each finding.

Action: none. Evidence addendum to the accepted r2 Report 12. CL635/v4.

This revision supersedes the local addendum draft. The first v4 receipt flagged three digest sentences whose tags were in the following sentences. This revision attaches the existing tags directly to those digests. The first draft and its receipt are retained.

## 1. Findings

- **Independently verified:** the staged dev33 archive, 97-member manifest, amendment r3 and the revised package-internal digest binding agree with the saved producer evidence. This closes the package-binding question. The standalone candidate document and the separately named member-list export remain unresolved in the permitted local scope [C02][C05][C06][C07][C08][C09][C10][C25].
- **Supported by producer summary:** dev33 part 2 T1 passed 28/28 and T3-r2 passed 32/32. A later historical receipt adds size and timestamp evidence for five of the six requested test files. The six file bodies and per-check or per-case results remain unresolved locally [C02][C11][C12][C14][C15][C16].
- **Budget:** accepted arithmetic remains 13,958,643,712 B (13 GiB). The provider RSS, release overhead and layout scale are recorded producer assertions. The historical receipt adds file metadata for their three sources. Independent derivation from those source bodies remains unresolved [C02][C12][C17][C18][C19].

## 2. Candidate and amendment binding

All package paths in this section are relative to `cl436_womd_reader_implementation/s12/`. The build and deployment records place the candidate package under `stage/`. The builder derived dev33 from the dev32 archive, replaced amendment r2 with r3 and updated the associated projection-script pins. The diff and both archive and member-list hashes were rechecked against B01. B03 maps the same member list into the deployed synthetic test package [C02][C05][C06][C07][C08][C23][C25].

| Artifact | Producer and predecessor | Verified identity and coverage |
|---|---|---|
| `stage/dev33.tar` | `build/build_dev33_r2.py`, derived from dev32 | SHA-256 `07f382a5455e6d9dfb0d0a4fa60fc4378c7d222369ccb7917a6163ecd0e78d7e` [C07]. Accounted for by the staged member manifest [C06][C08][C25]. |
| `stage/dev33.tar.sha256` | Same build, successor to the dev32 archive member list | SHA-256 `eb1202d990af1455e5449f12dd4f4da0f088e0230bfd516fff5b1ab0e9c782a5` [C08]. Archive digest plus 97 distinct member entries. The historical before/middle package checks each reported 3/3 [C02][C11][C15][C23]. |
| `src/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md` and its staged dev33 member | Same build, explicitly supersedes projection-sign amendment r2 | Both copies hash to `f5aae6b79b695585723f73264277580261a5439ca072968f9debd9e7c2f8eb3b`, the digest in the manifest and in the regenerated binding [C02][C06][C08][C09][C10]. |
| `stage/dev33/womdr/projection_bindings.py` | Same build, supersedes dev32's r2-bound module | SHA-256 `411072d55dd7c39f8d36411cc29e78c778a5c7feacc45e7dffd229cb57a5877c` [C10]. Four governing-document pins, three core pins and two adapter pins match the same dev33 manifest. The code declares projection-sign stage and coordinate system. These are candidate package bindings. The source also defines the governing-specifications evidence pair as the existing projection-sign freeze record and amendment r3. The audit compared the existing freeze-record pin and manifest row without opening the underlying record [C02][C06][C08][C10][C25]. |

The permitted immediate candidate-name searches returned no matches in the implementation directory, `s12/src` or `s12/stage`. The exact `CODE_SHA256SUMS_CL436_dev33.txt` name was absent in those directories. The original executor's saved planning messages name both deliverables and say the candidate supersedes dev32's. They establish planned delivery names. The dev33 package, revised module and staged member digest list can already be accepted as build evidence. The original executor owns the standalone candidate and named member export. The candidate needs to identify the dev33 package and r3 pins and describe the applicable delivery conditions. A future signed production authorization belongs to its separate approval process and is outside this handover [C01][C02][C05][C08][C10][C17].

## 3. T1 and T3-r2

The pinned master sets the working directory and package path to dev33 and `S11_T` to `t33s`. In part 2 it calls `standin.rehearse_real` under GNU time, then `t33_check11.py t1`. It later runs `t33_t3.py`, which invokes `s1_prepare_check_r2.py` with separate normal and two negative-control configurations. The six relevant code pins rehashed to the deployed tests manifest [C02][C13][C14][C15][C16][C23][C24].

Receipt #1724 at 01:52:46 Taipei time covers the earlier part-1 harness in progress. Its Supplement 10 test 1/T3 outputs belong to part 1. Receipt #2134 at 09:38:28 records `PART2_DONE`. Its log records T1 run rc 0 at 03:12:43.934, T1 checker rc 0 at 03:12:44.044, and T3-r2 checker rc 0 at 03:38:46.061, all on 2026-11-23 local time. The T1 title says “on dev32” because the pinned checker contains that literal title. The master invocation and dev33 package checks identify part 2 as dev33 [C02][C11][C14][C15][C22].

| Requested item | What the saved evidence supports | What remains unresolved |
|---|---|---|
| `out/t1_check.txt` | #2134 lines 111–113 contain the total 28/28 and explicitly exclude per-seed and joint S1 stage evaluation. #2403 line 124 lists 3,275 B. The checker covers the rehearsal items and rc, comparison against the stored baseline and two binding checks [C02][C11][C12][C15]. | Individual result lines and the raw binding check values. |
| `t1/rehearsal_real/REHEARSAL_EVIDENCE.json` | The pinned checker loads this file for its named rehearsal checks and comparisons. #2134 supports the aggregate check. This path is below #2403's two-level listing [C02][C11][C12][C15]. | Original JSON and item-by-item check statements. |
| `out/t3.txt` | #2134 lines 115–116 contain 32/32. #2403 line 128 lists 4,847 B [C02][C11][C12]. | The complete lines for the per-case comparisons, child phases and audit counts. |
| `t3/normal.json` | #2403 line 147 lists 1,066 B. The normal case is specified to pass launch, seed and joint checks, including joint core and wording [C02][C12][C16][C24]. | Raw case result, including the joint wording and open-audit fields. |
| `t3/frozen_not_on_path.json` | #2403 line 145 lists 1,213 B. The missing-path control specifies import failure in launch and joint, seed success and successful joint wording despite the joint core import failure [C02][C12][C16][C24]. | Raw result and precise categories in each child. |
| `t3/addendum_altered.json` | #2403 line 142 lists 1,090 B. The altered-addendum control specifies usable core imports and a joint wording refusal with category `input_digest`, also surfaced by the launch child [C02][C12][C16][C24]. | Raw evidence for the added joint wording check and its exact failure category. |

The file sizes and timestamps are historical observations at 18:57:15 Taipei time on 2026-11-23, not checksums or file content. The case descriptions report the pinned checker specification. No same-run verbatim item or case bodies were found in the scoped local sources, and no hashes are assigned to those missing bodies [C01][C02][C11][C12][C16][C18].

## 4. Budget source provenance

| Input | Producer, measurement and run association | Disposition |
|---|---|---|
| Provider RSS | The dev33 part-2 GNU time wrapper writes `t1/rehearsal.time`. The checker reads “Maximum resident set size (kbytes)” and multiplies by 1,024. This measures peak RSS of the T1 provider rehearsal command. #2403 line 140 lists 957 B at 03:12:43.929, within the #2134 T1 run interval [C02][C11][C12][C14][C15]. | 870,797,312 B is the stored dev33 producer value. The primary time-file field is unavailable locally [C18][C19]. |
| Release overhead | The pinned `s11/tests/m_release.py` is deployed in dev33 tests and invoked in part 2. A fresh process hashes and parses the formal-scale synthetic release document. It reports `peak_increase` as post-load VmHWM minus pre-load VmRSS, with /proc readings converted to bytes via ×1,024. The JSON also reports held RSS increment, locator count and file size. #2403 line 116 lists its 85 B result at 03:12:45.226, within the #2134 release-overhead interval [C02][C11][C12][C14][C20][C23]. | 26,677,248 B is the stored dev33 overhead. The original measurement JSON is unavailable locally [C18][C19]. |
| Scale row count | `m_config33.py smoke` copies the earlier `t11/layout.json` to `t33s/layout.json` if absent. `m_release.py` uses its `prenative` count to construct the locator rows. The budget checker compares the measured locator count to that field. #2403 line 103 lists a 157,479 B layout at 03:12:44.483, in the part-2 configuration interval [C02][C11][C12][C14][C15][C20][C21]. | The producer summary records equality at 5,867 rows. The scale comparison is separate from arithmetic, and the original layout and release JSON fields remain open [C18][C19]. |

The accepted calculation uses seed peak max 10,069,118,976 B and joint peak 10,179,301,376 B. Adding the two recorded auxiliary inputs to the seed max gives 10,966,593,536 B. This governs the 1.25 factor and upward rounding to whole GiB. The result is 13,958,643,712 B. The copied values in the budget text and JSON describe the same calculation and add no independent source for the auxiliary inputs [C17][C18][C19].

## 5. Checks and scope

- Step 0 matched the dispatch digest, the adjacent PASS receipt and all eleven input pins. The role of each named supporting producer was traced before its linked evidence was used. There was no conflicting run evidence. The early #1724 receipt and later #2134 describe different observation times of the test sequence [C01][C02][C11][C22][C23].
- The acceptance plan and checker were hashed before execution. The checker produced 55 comparisons, including classification controls for wrong-run originals, checker templates, copied summaries and listings. Its digest was unchanged afterward. Raw observations, paths, line numbers and expected values are in `LOCAL_CHECKS.txt` [C02][C03][C04].
- Premises for sections 1–2 are Supplement 12, B01, B03, the build script, the staged archive/manifest and the r3 source and binding. Premises for section 3 are the pinned master/checkers, #1724, #2134 and the historical #2403 metadata. Premises for section 4 add the two auxiliary producers and #3016 readback/verified summary. The Supplement 12 report and readback retain their previous digests [C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C15][C16][C17][C18][C19][C20][C21][C22][C23][C24][C25].
- Context consulted was the already identified CL298 producer transcript. Targeted searches returned planned candidate/export references around lines 15413, 17136, 17710 and 18757, and references to the part-2 files in later tool messages. These supplied pointers and context. The transcript excerpts sometimes included surrounding design or excluded-category references. No excluded artifacts were opened, listed on disk or used as evidence [C01][C02].
- Local tool audit covers the PowerShell reads, scoped `rg` calls, exact-path digest comparisons, new-file writes and the saved checker run. The first local lookup used the deployed relative path for `m_release.py`, which is absent under `s12/tests`. B03 identifies its original local source under `s11/tests`, and its digest matches the deployment pin. One transcript regex produced an overly long excerpt and tool-truncated output. The conclusions use named retained receipts. Delete, move, overwrite of prior artifacts, signals and remote calls were all zero. No reader, test suite or packaging process ran this turn [C01][C02][C04][C13][C20][C23].

## 6. Missing originals for Report 12

For the remote-path rows, `R` means `/home/thsxw/cl436_womd_reader/t33s` from the historical master. Proposed local destinations are under this addendum's `supplemental_originals/` directory, preserving the relative source name. These paths describe a future handoff and were not created. A separate signed production authorization is later work and has no missing-original row here [C01][C05][C14][C17].

| Owner or producer | Source path | Intended local destination | Check and affected conclusion |
|---|---|---|---|
| Original CL298 Supplement 12 executor | `cl436_womd_reader_implementation/FREEZE_CANDIDATE_CL436_dev33.md`, planned deliverable name | Same named file in the implementation directory | Verify supersession of dev32 and bindings to the dev33 archive, manifest and r3 amendment. Closes standalone candidate handover [C01][C02][C05][C08][C09][C10]. |
| Original CL298 Supplement 12 executor | `cl436_womd_reader_implementation/CODE_SHA256SUMS_CL436_dev33.txt`, planned deliverable name | Same named file in the implementation directory | Compare its declared scope, members and pins to the staged manifest. Closes the separately named export [C02][C05][C08]. |
| `t33_check11.py t1` | `R/out/t1_check.txt` | `supplemental_originals/out/t1_check.txt` | Match run and all 28 comparison outcomes [C11][C12][C15]. |
| `standin.rehearse_real` | `R/t1/rehearsal_real/REHEARSAL_EVIDENCE.json` | `supplemental_originals/t1/rehearsal_real/REHEARSAL_EVIDENCE.json` | Match rehearsal identity and each named T1 item [C14][C15]. |
| `t33_t3.py` | `R/out/t3.txt` | `supplemental_originals/out/t3.txt` | Match the 32 individual comparisons and child audit assertions [C11][C12][C16]. |
| T3-r2 normal child output, saved by `t33_t3.py` | `R/t3/normal.json` | `supplemental_originals/t3/normal.json` | Verify normal joint core and wording pass against original output [C12][C16][C24]. |
| T3-r2 missing-frozen-path child output | `R/t3/frozen_not_on_path.json` | `supplemental_originals/t3/frozen_not_on_path.json` | Verify observed import refusal, seed behavior and joint wording field [C12][C16][C24]. |
| T3-r2 altered-addendum child output | `R/t3/addendum_altered.json` | `supplemental_originals/t3/addendum_altered.json` | Verify original `input_digest` wording refusal and core-load distinction [C12][C16][C24]. |
| GNU time around the dev33 T1 rehearsal | `R/t1/rehearsal.time` | `supplemental_originals/t1/rehearsal.time` | Read the original peak and convert kbytes to bytes. Closes provider RSS input [C12][C14][C15]. |
| `m_release.py` fresh-process measurement | `R/out/release_overhead.txt` | `supplemental_originals/out/release_overhead.txt` | Match `peak_increase` and measurement `scenes`. Closes release overhead and one side of the scale check [C12][C15][C20]. |
| dev33 `m_config33.py` layout copy | `R/layout.json` or a source-bound receipt for its `prenative` field | `supplemental_originals/layout.json` or adjacent named source receipt | Match source identity and compare count with release JSON. Closes scale agreement, which supplies no arithmetic input [C12][C15][C20][C21]. |

```claims
C01 | sha | DISPATCH_CL298_REPORT12_LOCAL_PROVENANCE_r2.md | ed131cff9bf9bab6fed6c95384df95f33b7040891b515ed6218d1b7979828cdf
C02 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_local_provenance/LOCAL_CHECKS.txt | 9b4de6bf0718d25f55fffa7b4a2a1c1fe7bda8d328552dcb1e6092cbb22f63b0
C03 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_local_provenance/ACCEPTANCE_PLAN.md | 20a5b238aa94719617c56e34f622df6aa4b4a22a075863a77b8881fa36bd90cf
C04 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_local_provenance/check_provenance.py | d437a51cb3821dc054e04be96b62838d03e9effe1d8b95719b4e73ce1d792a68
C05 | sha | cl518_cl436_s12/PROMPT_CL436_SUPPLEMENT_12.md | 11d9edac276f43c0f18dae82403972d48871e14243fff5bf3adbf7e98ff6a54e
C06 | sha | cl436_womd_reader_implementation/s12/records/B01_build_dev33_r2.txt | 5dcf75aea97466d4fe0ad397e8cf0cab8bf4873ff83895a99bd63027ee896fa8
C07 | sha | cl436_womd_reader_implementation/s12/stage/dev33.tar | 07f382a5455e6d9dfb0d0a4fa60fc4378c7d222369ccb7917a6163ecd0e78d7e
C08 | sha | cl436_womd_reader_implementation/s12/stage/dev33.tar.sha256 | eb1202d990af1455e5449f12dd4f4da0f088e0230bfd516fff5b1ab0e9c782a5
C09 | sha | cl436_womd_reader_implementation/s12/src/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | f5aae6b79b695585723f73264277580261a5439ca072968f9debd9e7c2f8eb3b
C10 | sha | cl436_womd_reader_implementation/s12/stage/dev33/womdr/projection_bindings.py | 411072d55dd7c39f8d36411cc29e78c778a5c7feacc45e7dffd229cb57a5877c
C11 | sha | cl436_womd_reader_implementation/s12/records/POLL_20261123_093829.txt | d05acd79d2515b654127a17bdb2d37765cfa89ddfc4b3530d9ca6df5be14e105
C12 | sha | cl436_womd_reader_implementation/s12/records/SSH_r18_state_at_t33s_stop.txt | 6535ddaffcb6201f81cad08d48868525e3a09636f6ff76571870c6aff6c79aa2
C13 | sha | cl436_womd_reader_implementation/s12/tests/TESTS.sha256 | 19fc760f0e040a2c4ff8772e812ea14714d82622f4f2797a43c2fc7a6fbea560
C14 | sha | cl436_womd_reader_implementation/s12/remote/master33.sh | 76486414889187834bb67e58e3567022ff57c38661f118626f6d9c1e19e640a4
C15 | sha | cl436_womd_reader_implementation/s12/tests/t33_check11.py | acf83fa0672aa1cc2c0008781296599143b2aa4b3dcaa561dac08fb447a7c670
C16 | sha | cl436_womd_reader_implementation/s12/tests/t33_t3.py | eb3adda6bacb0ace25660f7844bfbb75b118b6f9a72de3cd39f9bfdb1bad5073
C17 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_readback/CL298_REPORT12_EVIDENCE_AND_GAPS_r2.md | 554f6f71493f83b03cb8561bc5b777ff116c06c9a4ace3029c4d38f8536148cc
C18 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_readback/ARTIFACT_RECEIPT.json | a3f3577d7477534afb603474b22cd3a6e647bb17cf7da2c7da280d3153daf10d
C19 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_readback/VERIFIED_SUMMARY.json | 3b61cfe25e5979956f54909b76608870543bc85b8852ca146368e9e1df4e6df7
C20 | sha | cl436_womd_reader_implementation/s11/tests/m_release.py | 9c0ff7fcf72bac9be7c71309515bd131df79d20e7583b7dce017975ee985186f
C21 | sha | cl436_womd_reader_implementation/s12/tests/m_config33.py | 060dba4c39674b10450dc88e7a4537c19fa36448361addb1d34ce1b388473b7c
C22 | sha | cl436_womd_reader_implementation/s12/records/SSH_r08_wait_part2.txt | 93377c71197d3abc29c27e514d3f51cb73b6fbe9c33a495a5f3032b2d13221ed
C23 | sha | cl436_womd_reader_implementation/s12/records/B03_build_deploy33.txt | 3027f537b0020ebd6dd8c1817ed99c02b94a711160b252e7882b69893ce69c51
C24 | sha | cl436_womd_reader_implementation/s12/preaccess/s1_prepare_check_r2.py | 2dc8d5fefc28e6e2819c0adf73b165476090bd4dec5bb3f72b2d7df9cd9500aa
C25 | sha | cl436_womd_reader_implementation/s12/build/build_dev33_r2.py | 4be7061566fa6bf13d2238dcafb75b282269d6acb5413067bfa5732afda69488
```
