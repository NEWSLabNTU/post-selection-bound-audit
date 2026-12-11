# Unsigned F3 and registered scoring document | Wayformer seed 20261008
Tier 3 - Opening the real development target spends the purpose of each section [C01][C03][C04].
Action: none

**UNSIGNED / HOLD — the coordinator checks this revision first; the owner signs after that gate.** Host 241. Split dev. Seed 20261008 [C01].
Two sections, F3 (purpose minimum_usability_gate) and registered scoring (purpose scoring), each with its own unlock draft and log transaction [C01].
The owner may sign the F3 section alone and the scoring section later; this document supports both [C12].
Built on seed 06's F3 sheet and scoring preparation; the request drafts differ from seed 06's accepted draft in seed-bound references, the blank release fields and the added decision reference [C03][C04][C08][C19].
This document grants no access [C01].

## Section F3 — purpose minimum_usability_gate

**Reviewed command template** (documentary): `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl812_s08_rehearsal_01/candidate_01/scoring_entries.py f3 <final-real-request-path> <final-real-request-sha256>`, with the module search roots in order: /home/thsxw/cl812_s08_rehearsal_01/candidate_01, /home/thsxw/cl131/cl149_gate, /home/thsxw/cl131/formal_s20261007/code [C24][C03].
Request draft: `p5_s08/F3_REQUEST_DRAFT.json` [C17]. Unlock draft: `p5_s08/minimum_usability_gate.unlock.DRAFT.json` [C15], seed 06's draft form with the seed changed [C20].
The F3 entry refuses to open without this seed's production RANK and B10 bound to its seed, checkpoint, formal ledger, cache and window set; both bound receipts are the real CL807 receipts of this seed [C52][C53][C79].
Decision after F3 (carried from seed 06): verify the same-descriptor target digest, matched support and both formal comparisons [C14].
Both mean and upper endpoint must be strictly negative for each computable comparison [C14][C09].

## Section registered scoring — purpose scoring

Reviewed score invocation template (release fields in angle brackets; bwrap view per the owner ruling of 2026-12-07): [C02]

```sh
PYTHONPATH=/home/thsxw/cl812_s08_rehearsal_01/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code bwrap --tmpfs / <every top-level entry of / bound at its own path: directories --bind, /dev --dev-bind, /proc --bind, symlinks recreated> \
  --ro-bind /home/thsxw/cl812_s08_rehearsal_01/pair_01/disposition/decision.json /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_02/decision.json \
  --ro-bind /home/thsxw/cl812_s08_rehearsal_01/pair_01/disposition/investigation.json /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_02/investigation.json \
  --ro-bind /home/thsxw/cl812_s08_rehearsal_01/pair_01/disposition/owner.json /tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_02/owner.json \
  /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl812_s08_rehearsal_01/score_mask_01/scoring_entries.py score <final-request-path> <final-request-sha256>
```

Request draft: `p5_s08/SCORING_REQUEST_DRAFT.json` [C18]. Unlock draft: `p5_s08/scoring.unlock.DRAFT.json` [C16].
The packing comparison of this seed has status investigate with a settled/include disposition, so the entry requires a decision reference; the request names the decision at its original path and the view maps the three byte-identical copies read-only there, nothing else remapped or hidden [C76][C77][C78][C02].
Scoring code, check scripts and decision files are unchanged; the full rehearsal command line and the bwrap version are in the scoring read [C39][C89][C56].
Conditions for scoring: [C01]
1. Scoring starts after the F3 log transaction has reconciled and the F3 receipt passes; the plan's pass rule is each comparison's mean and two-sided 95% upper endpoint strictly below zero, and the entry refuses to score on an F3 receipt that has not passed [C09].
2. The final scoring request differs from the signed draft in the F3 receipt reference and the release fields, and in nothing else [C10].
3. A failed or uncomputable F3, an ambiguous reserved exit, or an unreconciled log returns to the owner, and scoring does not start [C11].

## Static bindings

The full digest for each field is the literal SHA-256 or matched digest in its numbered claim below; the side-by-side attachment repeats every locator and full digest beside its source and the 06 counterpart: `p5_s08/RECONCILIATION_CL1001_S08_r2.md` [C96].

| Field | Exact locator | Full SHA-256 evidence |
|---|---|---|
| Dispatch | `cl1001_wayformer_s07_s08_f3_scoring_prep/DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md` | [C01] |
| Owner rulings in chat (bwrap view) | `cl1001_wayformer_s07_s08_f3_scoring_prep/records/OWNER_RULINGS_IN_CHAT_20261207.txt` | [C02] |
| Seed 06 F3 sheet (base) | `cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/UNSIGNED_CL812_S06_MINIMUM_USABILITY_GATE_r2.md` | [C03] |
| Seed 06 scoring preparation (base) | `cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/scoring_preparation/UNSIGNED_SCORING_PREPARATION_r3.md` | [C04] |
| WALK r3 | `cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/WALK_CL812_S06_DEV_r3.md` | [C05] |
| EVIDENCE r3 | `cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/EVIDENCE_CL812_S06_DEV_r3.md` | [C06] |
| Accepted pre-read handoff | `cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/HANDOFF_CL812_S06_PRE_READ_CLOSURE_r2.md` | [C07] |
| F3 unlock draft (PC; unsigned) | `cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/minimum_usability_gate.unlock.DRAFT.json` | [C15] |
| Scoring unlock draft (PC; unsigned) | `cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/scoring.unlock.DRAFT.json` | [C16] |
| F3 request draft | `cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/F3_REQUEST_DRAFT.json` | [C17] |
| Scoring request draft | `cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/SCORING_REQUEST_DRAFT.json` | [C18] |
| Request diff against 06 | `cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/P5_REQUESTS_DIFF_vs_06.txt` | [C19] |
| Bundle diff against 06 (P1) | `cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/P1_DIFF_vs_06.diff` | [C21] |
| Deploy receipt (every member verified at 241) | `cl1001_wayformer_s07_s08_f3_scoring_prep/records/SEND_deploy_s08_01.json` | [C22] |
| Seed bundle manifest | `/home/thsxw/cl812_s08_rehearsal_01/candidate_01/candidate_manifest.json` | [C23] |
| CLI entry (F3) | `/home/thsxw/cl812_s08_rehearsal_01/candidate_01/scoring_entries.py` | [C24] |
| Bundle module | `/home/thsxw/cl812_s08_rehearsal_01/candidate_01/access_io.py` | [C25] |
| Bundle module | `/home/thsxw/cl812_s08_rehearsal_01/candidate_01/f3_inputs.py` | [C26] |
| Bundle module | `/home/thsxw/cl812_s08_rehearsal_01/candidate_01/preconditions.py` | [C27] |
| Bundle module | `/home/thsxw/cl812_s08_rehearsal_01/candidate_01/registered_scores.py` | [C28] |
| Bundle module | `/home/thsxw/cl812_s08_rehearsal_01/candidate_01/packing_gate.py` | [C29] |
| Pinned ordinal source | `/home/thsxw/cl812_s08_rehearsal_01/candidate_01/cl807_forward.py` | [C30] |
| Bundle module | `/home/thsxw/cl812_s08_rehearsal_01/candidate_01/wfledger/__init__.py` | [C31] |
| Bundle module | `/home/thsxw/cl812_s08_rehearsal_01/candidate_01/wfledger/scoring.py` | [C32] |
| Bundle module | `/home/thsxw/cl812_s08_rehearsal_01/candidate_01/wfledger/radii.py` | [C33] |
| Bundle module | `/home/thsxw/cl812_s08_rehearsal_01/candidate_01/wfledger/ledger.py` | [C34] |
| Bundle module | `/home/thsxw/cl812_s08_rehearsal_01/candidate_01/wfledger/history.py` | [C35] |
| Bundle module | `/home/thsxw/cl812_s08_rehearsal_01/candidate_01/wfledger/adapter.py` | [C36] |
| Bundle module | `/home/thsxw/cl812_s08_rehearsal_01/candidate_01/wfledger/packing.py` | [C37] |
| Bundle module | `/home/thsxw/cl812_s08_rehearsal_01/candidate_01/wfledger/storage.py` | [C38] |
| Score entry (scoring_entries.py) | `/home/thsxw/cl812_s08_rehearsal_01/score_mask_01/scoring_entries.py` | [C39] |
| Score entry (registered_scores.py) | `/home/thsxw/cl812_s08_rehearsal_01/score_mask_01/registered_scores.py` | [C40] |
| CL131 imported source | `/home/thsxw/cl131/formal_s20261007/code/cl131/__init__.py` | [C41] |
| CL131 imported source | `/home/thsxw/cl131/formal_s20261007/code/cl131/cache_build.py` | [C42] |
| CL131 imported source | `/home/thsxw/cl131/formal_s20261007/code/cl131/common.py` | [C43] |
| CL131 imported source | `/home/thsxw/cl131/formal_s20261007/code/cl131/ledger.py` | [C44] |
| CL131 imported source | `/home/thsxw/cl131/formal_s20261007/code/cl131/model_adapter.py` | [C45] |
| CL131 imported source | `/home/thsxw/cl131/formal_s20261007/code/cl131/native_rows.py` | [C46] |
| CL131 imported source | `/home/thsxw/cl131/formal_s20261007/code/cl131/scoring.py` | [C47] |
| CL131 imported source | `/home/thsxw/cl131/formal_s20261007/code/cl131/semantics.py` | [C48] |
| Final checkpoint (identity) | `/tmp3/thsxw_wf/train/formal-s20261008-v1/checkpoints/epoch=150-b38af0583069d4375.ckpt` | [C49] |
| Formal ledger INDEX | `/home/thsxw/cl812_s08_rehearsal_01/ledgers/formal/INDEX.json` | [C50] |
| Cache INDEX | `/home/thsxw/cl788/full01_20261130_s05/full/cache/INDEX.json` | [C51] |
| Production RANK | `/home/thsxw/cl812_s08_rehearsal_01/pair_01/production_RANK.json` | [C52] |
| Production B10 | `/home/thsxw/cl812_s08_rehearsal_01/pair_01/production_B10.json` | [C53] |
| Ordered formal window-set identity | `/home/thsxw/cl812_s08_rehearsal_01/ledgers/formal/INDEX.json (registered ordinal projection)` | [C54] |
| Production A1 (this seed) | `/home/thsxw/cl812_s08_rehearsal_01/production_a1_01/A1.primary/A1.json` | [C57] |
| Build-bound group map | `/home/thsxw/cl812_s06_production_01/groups.json` | [C58] |
| Real registration | `/home/thsxw/cl812_s06_production_01/wayformer_plan_v1_0.md` | [C59] |
| Group-map build receipt | `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/build_receipt.json` | [C60] |
| Group-map provenance | `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/provenance.jsonl` | [C61] |
| Matched evaluation identities | `/home/thsxw/cl812_s08_rehearsal_01/production_a1_01/A1.primary/A1.json#identities_sha256` | [C62] |
| Expected real target (stored digest) | `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5` | [C63] |
| F3 sources manifest | `/home/thsxw/cl812_s08_rehearsal_01/candidate_01/S03_INPUTS.json` | [C64] |
| F3 source: windows | `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz` | [C65] |
| F3 source: matched | `/home/thsxw/cl131/cl149_gate/development_v2_matched_recordings.csv` | [C66] |
| F3 source: scene_manifest | `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json` | [C67] |
| F3 source: scorer | `/home/thsxw/cl131/cl149_gate/ego_scorer.py` | [C68] |
| F3 source: references | `/home/thsxw/cl131/cl149_gate/reference_predictors.py` | [C69] |
| F3 source: eligibility | `/home/thsxw/cl131/cl149_gate/eligibility_v1_0_1.py` | [C70] |
| F3 source: cl149 | `/home/thsxw/cl131/cl149_gate/cl149_gate.py` | [C71] |
| Certificate ledger INDEX | `/home/thsxw/cl812_s08_rehearsal_01/pair_01/ledger/INDEX.json` | [C72] |
| Packing comparison receipt | `/home/thsxw/cl812_s08_rehearsal_01/pair_01/compare/RECEIPT.json` | [C73] |
| Packing differences | `/home/thsxw/cl812_s08_rehearsal_01/pair_01/compare/DIFFERENCES.jsonl` | [C74] |
| Disposition (access_check) | `/home/thsxw/cl812_s08_rehearsal_01/pair_01/access_check.json` | [C75] |
| Paired-ledger decision | `/tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_02/decision.json (copy /home/thsxw/cl812_s08_rehearsal_01/pair_01/disposition/decision.json)` | [C76] |
| Decision reference: investigation.json | `/tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_02/investigation.json (copy /home/thsxw/cl812_s08_rehearsal_01/pair_01/disposition/investigation.json)` | [C77] |
| Decision reference: owner.json | `/tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_02/owner.json (copy /home/thsxw/cl812_s08_rehearsal_01/pair_01/disposition/owner.json)` | [C78] |

## Release-time fields — blank for owner review

F3 section: final real request path and SHA-256: ____ . Signed purpose-specific unlock path and SHA-256: ____ . Distinct fresh primary and backup paths: ____ / ____ . Named PC log custodian: ____ . Exclusive interval and sole launch owner: ____ . Current PC log base SHA-256: ____ . Verified dedicated 241 copy path and SHA-256: ____ . Actual reservation identity and purpose/request/formal-ledger binding: ____ . Owner decision, signature and time: ____  [C03].
Scoring section: reconciled real F3 receipt path and SHA-256: ____ . Final real request path and SHA-256: ____ . Signed purpose-specific unlock path and SHA-256: ____ . Distinct fresh primary and backup paths: ____ / ____ . Named PC log custodian: ____ . Exclusive interval and sole launch owner: ____ . Current PC log base SHA-256: ____ . Verified dedicated 241 copy path and SHA-256: ____ . Actual reservation identity and purpose/request/formal-ledger binding: ____ . Owner decision, signature and time: ____  [C04][C10].

The one-use rule below is seed 06's F3 sheet line 70, word for word; it applies to each section's transaction [C13].

**One-use accounting.** From snapshot through reconciliation, the named custodian excludes simultaneous writers and duplicate launches. Verify the dedicated remote copy and durable numbered reservation before opening. A successful OS open spends the access even if handle construction, hashing, receipt writes or closing fails. An ambiguous reserved exit stays charged pending owner reconciliation, including open_failed, missing counts, or missing ACCESS.json. A retry requires positive evidence of a pre-open refusal or failed OS open with no descriptor, plus express owner disposition. Preserve request, launcher error, both log versions, available ACCESS, counts, F3 copies and partial outputs. Append only the verified remote suffix against the unchanged PC base under exclusion [C05][C07]. Preserve both versions on conflict. Record final digest after reconciliation. [C05][C06][C07]

## Rehearsal on synthetic targets (P4, this seed root)

Paired inputs verified at the receiver and the production RANK and B10 fields checked against the seed binding [C79][C55].
Production A1 computed without opening any H5; its matched identities equal seed 06's [C57][C80].
In production mode the bundle refused seed 06's formal ledger [C81][C80].
Synthetic F3 passed with primary equal to backup [C87][C88].
The three must-fail cases (seed 06 RANK with this formal ledger, F3 with passed=false, seed 06 certificate INDEX) were refused with the log unchanged and no output [C93][C94].
Scoring in the bwrap view: write order, read counts and coverage of 2915 windows per ledger, score and radii receipts, primary equal to backup [C83][C84][C85][C86][C82].
The disposition copies kept their digests after the run and /tmp3 is still absent on the host [C91][C90][C92].

## Rulings record

The bwrap ruling bound above stays in force [C02].
The second rulings record of 12-07 holds a later and separate ruling, the handover of the Delta_WF lock release [C95].
SUPERSEDED-OK OWNER_RULINGS_IN_CHAT_20261207.txt the newer sibling _02 records a separate later ruling and leaves the bwrap ruling in force


```claims
C01 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 9149c9212462bd5504e3aed684e3346a774948622ba016214efcc2cebc6bc36d
C02 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/OWNER_RULINGS_IN_CHAT_20261207.txt | 8ca333b718d6d82b4758dc58fca72b71f3e589b38d0a736c59c4debac9481d4e
C03 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/UNSIGNED_CL812_S06_MINIMUM_USABILITY_GATE_r2.md | 0a36b18bb0758ec8107b84869c8663e3e949348185241865c53f8da9d0b46379
C04 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/scoring_preparation/UNSIGNED_SCORING_PREPARATION_r3.md | a3ce6ee785a1ed484b96bb30b7425070fc58fde8260c1aa12c52754064d961fa
C05 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/WALK_CL812_S06_DEV_r3.md | 7c3d1ec6ed9b1d28ffbed32d683ab3b4399fa1655eae17d239389650ff373a69
C06 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/EVIDENCE_CL812_S06_DEV_r3.md | 51bba4da131282048228bf97eac01b4cfae96847f4d3086372add43f882d7f16
C07 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/HANDOFF_CL812_S06_PRE_READ_CLOSURE_r2.md | 46e847c63817555d1de88b3948c1d5b191ad84789388a74b7e020ef15e463974
C08 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/scoring_preparation/SCORING_REQUEST_DRAFT.json | e55e0f7d2d2b00919f291c5fe827f3cf41318d631d2ff66ed72c2e395e53c224
C09 | line | cl1001_wayformer_s07_s08_f3_scoring_prep/DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 23 | contains "Scoring starts after the F3 log transaction has reconciled and the F3 receipt passes"
C10 | line | cl1001_wayformer_s07_s08_f3_scoring_prep/DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 24 | contains "differs from the signed draft in the F3 receipt reference and the release fields, and in nothing else"
C11 | line | cl1001_wayformer_s07_s08_f3_scoring_prep/DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 25 | contains "returns to the owner, and scoring does not start"
C12 | line | cl1001_wayformer_s07_s08_f3_scoring_prep/DISPATCH_CL1001_WAYFORMER_S07_S08_F3_SCORING_PREP.md | 27 | contains "The owner may sign the F3 section alone and the scoring section later"
C13 | line | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/UNSIGNED_CL812_S06_MINIMUM_USABILITY_GATE_r2.md | 70 | contains "**One-use accounting.** From snapshot through reconciliation"
C14 | line | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/UNSIGNED_CL812_S06_MINIMUM_USABILITY_GATE_r2.md | 72 | contains "Both mean and upper endpoint must be strictly negative for each computable comparison"
C15 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/minimum_usability_gate.unlock.DRAFT.json | 526c1ff717506199639e17045053e6bcaaa37a5eb89cd454da067cefc2305057
C16 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/scoring.unlock.DRAFT.json | 2e711103d81517a3347c81f32486d90b0e5d60b261063b48757e73c62ff392b3
C17 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/F3_REQUEST_DRAFT.json | 126794a21ca55e3a0de7c49c824dc4b8cff19f03dd25a19b1a63b43881b71ee4
C18 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/SCORING_REQUEST_DRAFT.json | ca39ecd79f6272f5330d487927aeb8c1ce6a85892c0823ecc1bb1519959ed630
C19 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/P5_REQUESTS_DIFF_vs_06.txt | d71b4ad85364b053fa75fdc0d6b261b78861577cb4bb50a6d56b5ab8adb96723
C20 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/drafts/minimum_usability_gate.unlock.DRAFT.json | 057fa9f0d36409efed116c6f5e2d96e58a75eee8a3984105c0a4d9356168b8d9
C21 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/P1_DIFF_vs_06.diff | ddad134c22554844c7040ed658b3f1351edc6114a9767788b7d4c8bd014b53d3
C22 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/SEND_deploy_s08_01.json | 727efc2014019a812d65d401a70aea35ee4383b0b3ad428c866c5701e2670233
C23 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/candidate_01/candidate_manifest.json | 150e91b7b10b342cf9539e73c0bc480039e379ca1bf1696bb07d3a000391db20
C24 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/candidate_01/candidate_manifest.json | regex 732929964a9c6ae284579589243667a21b2d803ed183d3946944677a8dd712b9 | exactly 1
C25 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/candidate_01/candidate_manifest.json | regex 67bd2eca56b5e368cbfef116428d1830a5f165ad6b928fd8d53cf2ea162d6bf3 | exactly 1
C26 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/candidate_01/candidate_manifest.json | regex 7069c303dd60ce63e160236f1da569454d6620852450280fdbc9388a973cc0ae | exactly 1
C27 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/candidate_01/candidate_manifest.json | regex 75aa2f477be3ecc518bd7460c3da5fb01415c3e9fb1ac6c93bac603ff29df76e | exactly 1
C28 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/candidate_01/candidate_manifest.json | regex ed0331919dc0915201a8344eaa9bf7d3e566049fb0575e8a05a85d48ae4eef4d | exactly 1
C29 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/candidate_01/candidate_manifest.json | regex 9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45 | exactly 1
C30 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/candidate_01/candidate_manifest.json | regex 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d | exactly 1
C31 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/candidate_01/candidate_manifest.json | regex 1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782 | exactly 1
C32 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/candidate_01/candidate_manifest.json | regex a6bc9aa3adb6c30304396de6aa97e1eab4e48bd4ab55a08a3e77aecdd4ab8e12 | exactly 1
C33 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/candidate_01/candidate_manifest.json | regex 9f505e3a7f76ecf1261246a59933cc61cc605b7c64f0371951c4a68321f395b8 | exactly 1
C34 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/candidate_01/candidate_manifest.json | regex 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a | exactly 1
C35 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/candidate_01/candidate_manifest.json | regex 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f | exactly 1
C36 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/candidate_01/candidate_manifest.json | regex 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a | exactly 1
C37 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/candidate_01/candidate_manifest.json | regex 6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457 | exactly 1
C38 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/candidate_01/candidate_manifest.json | regex 3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65 | exactly 1
C39 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/score_mask_01/scoring_entries.py | 732929964a9c6ae284579589243667a21b2d803ed183d3946944677a8dd712b9
C40 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/bundle_s08/score_mask_01/registered_scores.py | bec7fac511609dba68e08cc67ff7325388a13a729559b2128be338aee84ef6ec
C41 | sha | cl131_post_seed2_tools/tools/cl131/__init__.py | 989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126
C42 | sha | cl131_post_seed2_tools/tools/cl131/cache_build.py | b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3
C43 | sha | cl131_post_seed2_tools/tools/cl131/common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C44 | sha | cl131_post_seed2_tools/tools/cl131/ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C45 | sha | cl131_post_seed2_tools/tools/cl131/model_adapter.py | 24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb
C46 | sha | cl131_post_seed2_tools/tools/cl131/native_rows.py | a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa
C47 | sha | cl131_post_seed2_tools/tools/cl131/scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C48 | sha | cl131_post_seed2_tools/tools/cl131/semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C49 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/STEP1_142_RAW.txt | regex 112099a1fc6f7e1a8368616cf1ea99ed418860bde45c550aedfb959f941f33d5 | exactly 2
C50 | output | cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json | regex 23f2999d931aea3be7bf47bd66779e51d908a7cc11ec2df4e437e9023b04a798 | exactly 1
C51 | output | cl807_wayformer_noise_production/final_delivery_20261203/FINAL_EVIDENCE.json | regex 7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d | exactly 27
C52 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELAY_s08_receipts_MANIFEST.txt | regex c874881ff3648ff5300e4fae5031c783fb39a043393fc7bffcd2d200d6f8add3 | exactly 1
C53 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELAY_s08_receipts_MANIFEST.txt | regex d39cca3dfe906f3e9476cf4cfbdb5a5ba4015b09465ac9431eda9845229b2843 | exactly 1
C54 | output | cl807_wayformer_noise_production/final_delivery_20261203/FINAL_EVIDENCE.json | regex eca005f9d6fd9b929cfe270bb1f6a7319a29314ac4842b4ee4171eed8448e3a6 | exactly 39
C55 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | 9c169e969625a0da0eeea3419b39930ae5f38b9d91a49ee12d0ddd60669bc9af
C56 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | 9c169e969625a0da0eeea3419b39930ae5f38b9d91a49ee12d0ddd60669bc9af
C57 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex PRODUCTION_A1 5b9acfa2865f6d51fc5ab2d7dbf5bf7414d25fe34c6a5f71f9d1c004612279c9 | exactly 1
C58 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/S08_PRODUCTION_PREPARATION.json | regex 9fad0f6727af72800210fe1d81eac018b80124a301096d5979bea52abd4add8c | exactly 1
C59 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/S08_PRODUCTION_PREPARATION.json | regex 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e | exactly 1
C60 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/S08_PRODUCTION_PREPARATION.json | regex 9430b15d284523afa9c0675391239dfc278a92f0e5c81cb9aaa95b4d245c0d55 | exactly 1
C61 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/S08_PRODUCTION_PREPARATION.json | regex 631e65ae6077ae08e6cd9d56eadeed034b756005caac7ebfa627f666200c51be | exactly 1
C62 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/S08_PRODUCTION_PREPARATION.json | regex e20e418b8c7fc1f7db4e591f2ca5d852de01e8d8467d2a9fe45050bbf456fd35 | exactly 1
C63 | output | cl447_wayformer_train_h5_build/evidence/s14/real/real/h5/dev-v1-wayformer-full/build_receipt.json | regex b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560 | exactly 1
C64 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S03_INPUTS.json | 56e7527fdb2db98f58fb2b1314dccbd59bfa53d8f5ec675986c7ba85ef1a9af9
C65 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/S03_INPUTS.json | regex b8437ddb1b3bac204eeed86d3a992d6efeeb65127414cdf5af593395439c8b28 | exactly 1
C66 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/S03_INPUTS.json | regex fcbe0c2d94d85558d448c0eee92b1fbfba409a09bef02d74159d5a2fbc313c3d | exactly 1
C67 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/S03_INPUTS.json | regex 31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75 | exactly 1
C68 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/S03_INPUTS.json | regex 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5 | exactly 1
C69 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/S03_INPUTS.json | regex c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb | exactly 1
C70 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/S03_INPUTS.json | regex 0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945 | exactly 1
C71 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/S03_INPUTS.json | regex 3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8 | exactly 1
C72 | output | cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json | regex ebf1b7eff4b334ca3bdd3f13393e95713f7bc2eea38bc2e8d5fe4e1e2434c4da | exactly 1
C73 | output | cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json | regex 000eee38f3ac801ed740c7be57392086d0bb653a77da2dc4740c1a59a99b1e35 | exactly 1
C74 | output | cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json | regex 9aba683352e8f3e53fbba547e396f0078d8bdb3c139a71c8a54441eb8c6eba56 | exactly 1
C75 | output | cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json | regex ef0e694064eda5d5aeefb93fffb90e1dff6b582065737166475948612467b694 | exactly 1
C76 | output | cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json | regex 955b07884435176a3f577ba1626fa5a5a58b4560ea0ca265d36ace0bc1298546 | exactly 1
C77 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELAY_s08_disposition_r3.txt | regex dfdcc55274978afede858b1a4bbf8d627c05246726ad825db6bf726f141d36cb | exactly 5
C78 | output | cl1001_wayformer_s07_s08_f3_scoring_prep/records/RELAY_s08_disposition_r3.txt | regex e41f56a6dffebbf3778ee66c9674092f7ab5e075741116ae4be38c593006c982 | exactly 5
C79 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex RESULT inputs PASS | exactly 1
C80 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex RESULT a1 PASS | exactly 1
C81 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex P1_RUNTIME_REFUSAL | exactly 1
C82 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex RESULT rehearsal PASS | exactly 1
C83 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex CHECK order .* PASS | exactly 1
C84 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex CHECK read_counts observed=\[2915, 2915\] | exactly 1
C85 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex window_coverage observed=\[2915, 2915, true\] | exactly 2
C86 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex primary_equals_backup observed=\[true, true, true\] | exactly 2
C87 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex CHECK f3_passed_synthetic .* PASS | exactly 1
C88 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex CHECK f3_primary_equals_backup .* PASS | exactly 1
C89 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex BWRAP_VERSION bubblewrap | exactly 1
C90 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex CHECK host_tmp3_absent .* PASS | exactly 2
C91 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex RESULT disposition after PASS | exactly 1
C92 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex SCORE_DONE | exactly 2
C93 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex REFUSAL .* log unchanged and no output | exactly 3
C94 | output | cl131_post_seed2_tools/phase_b/ssh_log/6356_10.4.42.241/stdout.txt | regex CHECK mustfail_.*_refused .* PASS | exactly 4
C95 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/OWNER_RULINGS_IN_CHAT_20261207_02.txt | dff8f0f437a08c0ff0ef91fd2aec6696e078e0859ffe5e85b4f24bbf595652cc
C96 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/p5_s08/RECONCILIATION_CL1001_S08_r2.md | 8d1f4f299ac37291934b6defdd5e80112028b455b688c59311d42c47312d8809
```
