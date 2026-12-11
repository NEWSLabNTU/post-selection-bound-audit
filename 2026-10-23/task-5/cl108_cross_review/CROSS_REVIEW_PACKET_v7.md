# CROSS-REVIEW PACKET v7 — CL108b: targeted re-check of the v6 review

## 0. Purpose of this packet

1. This packet is a targeted re-check of your own v6 review of the CL107 v3 material.
2. Section 1 contains the v6 review in full. It lists every finding: E1, E2, E3, A1, C1, P1, P2, P3, P4, V1, V2 and V3.
3. The authors have since revised the material in response to v6. The diff for this round is in section 2, and the revised files are in section 3, in full.
4. The authors also wrote a source audit for C1 and P1 (`SOURCE_AUDIT_C1_P1.md`, in section 3). The user has released the stop on item (i) of that audit. The reasoning behind that release is written in the audit file itself.
5. The user's ruling on the evaluation-side additions is in section 4, in full.
6. Section 5 holds the evaluation-side reference excerpts, the same ones as in the v6 packet. Section 6 is a `train_entry.py` (rev10) excerpt showing the order of model construction and data assembly.
7. Full attachments are pasted byte-for-byte, with each file's SHA-256 in its heading. Excerpts carry the file's line numbers as a `NNNNN| ` prefix on each line; that prefix is the only change made to them.
8. All paths are relative to the project root `task-5/`. Most source documents are written in Chinese and are attached unchanged.
9. Section 7 holds the questions.

## 1. The v6 review (full text)

### 1. `cl108_cross_review/cross_review_06/response.md` (full text, SHA-256 1360a2c7840f119b01e0b6bb833b61376f1a802e0c7ae9c11703bd6c01ed20ef)

````markdown
## Review scope and conclusion

This is a static review of the supplied material; I have not rerun the tools or independently authenticated the server evidence.

**The supplied evidence supports the narrowly defined content-equivalence claim. It does not yet establish ring ③ or authorize formal training.** I found one blocker affecting reliance on the workers-4 verdict, plus several assurance and wording issues. None establishes that the repacked data are wrong.

## Q1. Equivalence claim

### Coverage of the definition

For the supported, flat HDF5 schema, the verifier covers the substantive definition:

- Top-level sample keys, sample-group membership and dataset names are checked.
- Dataset HDF5 type, dtype representation, shape and serialized value bytes are compared.
- Root attributes—and additionally sample-group and dataset attributes—are compared.
- `file_list.pkl` keys and their order, field names/order and every non-`h5_path` field are compared.

These checks are present in `cl104_repack/verify_repack.py:109–131,153–203,253–303`. Unsupported structures/types cause failure rather than being silently accepted. I do not find a missing substantive property among the four properties in the addendum, subject to the following precision in wording.

**[MINOR — E1] “Only `h5_path` differs” establishes destination equivalence, not exact pathname spelling.**  
The verifier checks `realpath` equality and requires the new path to be absolute; it does not require literal equality to the canonical pathname printed in the addendum. An absolute path containing redundant components, for example, could pass.

Use “`h5_path` is absolute and resolves to the corresponding new `0.h5`; all other fields are unchanged,” unless exact pathname spelling is separately checked.  
**Sources:** `cl107_formal_v3/FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md:16–18`; `cl104_repack/verify_repack.py:153–183`.

**[MINOR — E2] Define “data bytes” as logical dataset-value bytes, not raw HDF5 storage bytes.**  
For fixed-width types, the verifier hashes the array representation. For variable-length strings, it hashes length-prefixed element contents. This is an appropriate content-equivalence test, but it is not a comparison of raw heap/storage representations. The addendum already excludes whole-file equivalence; one sentence making this distinction explicit would eliminate ambiguity.  
**Sources:** `cl104_repack/verify_repack.py:98–106,186–203`; `cl107_formal_v3/FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md:14,22`.

**[MAJOR — E3] The table generator’s `v3_freezable` flag is not a validity gate.**  
`root_row()` records summary/verdict success and problem counts without requiring success. `build()` then sets:

```python
'v3_freezable': filled == len(rows)
```

Consequently, complete evidence containing a failed verification can still produce `v3_freezable=true`. The shared order-only result is also copied from the done records rather than independently resolved and validated by this generator.

This does **not** invalidate the current supplied results, which report success. It does mean the flag must not be used as sufficient authorization to freeze.

Recommended repair:

- Rename it to `evidence_complete`, or give it an explicitly narrower documented meaning.
- Separately require summary and verdict `passed is True`, zero problems, and a matching root/mode.
- Validate the **one shared** order-only output and its bound inputs once—not twenty supposed independent checks.
- Keep signature and prerun readiness separate from evidence completeness.

**Source:** `cl107_formal_v3/make_addendum.py:191–225,279–288`.

### HDF5 versions

The server/local version difference does **not** by itself undermine the server comparison: the comparison actually ran on the server library against both original and new files. Local 1.10.7 tests support tool logic, not server-format compatibility.

For training, the relevant question is which h5py/HDF5 runtime the formal reader actually loads. Record that runtime and ensure it reads the new files successfully. I would not require repeating twenty content checks merely because local tests used an older library.  
**Sources:** `cl107_formal_v3/FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md:24`; `cl104_repack/verify_repack.py:325–329`.

### The three order rings and reruns

The three-ring design is sufficient **when each ring retains its stated scope and ring ③ subsequently passes**:

1. Ring ① establishes the original-input replay.
2. Ring ② establishes preservation of the inputs relevant to that replay, along with content equivalence.
3. Ring ③ tests their integration through the v3 dataset-construction path.

At present, the conclusion is **“① and ② complete; ③ pending prerun,”** not “full post-repack order check passed.” No repetition of ① or all twenty ② checks is indicated merely to repair that wording. Run ③; repeat other checks only if their bound inputs/artifacts change or a concrete evidence defect emerges.  
**Sources:** `cl107_formal_v3/FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md:72–78`; `cl104_repack/verify_repack.py:337–353`.

## Q2. Acceptance chain

I find **no weakening of the cited v2 acceptance checks solely from the ruled state/basis changes**:

- The root-table checker still permits the same two pairs and requires a bound acceptance basis.
- The formal reader still checks usable acceptance state, actual basis-file SHA, actual H5 SHA, actual `file_list.pkl` SHA and the relationship between used files and frozen roots.

Thus, changing the basis from individual original receipts to a signed equivalence addendum does not eliminate the byte-binding checks.  
**Sources:** `cl98_server_test_d0_tools/tpack_t8r2/run_t8.py:181–204`; `cl98_server_test_d0_tools/cl99_formal/rev10/src/entry_samples.py:65–89`.

The chain is sound in principle:

> original accepted artifact and its conditions → verified old/new content correspondence → user acceptance of the identified new artifacts through the signed addendum.

The old exceptions for 0001/0008 should remain historical acceptance conditions; repacking does not erase them. The supplied application expressly preserves that interpretation. There is no reason to reopen the ruled `(COMMITTED, COMMITTED)` pair.  
**Source:** `cl107_formal_v3/FORMAL_RUN_APPLICATION_v3_DRAFT.md:72–79,110`.

**[MINOR — A1] Make the signed version’s operative meaning explicit.**  
The draft appropriately says it grants no recognition. When producing—not merely renaming—the signed version, make clear that the signature accepts the identified new artifacts **for the stated content-equivalence scope**, preserves the original acceptance conditions, and does not certify ring ③ or authorize training.

This is a signed-version finalization check, not evidence that the present draft has bypassed acceptance.  
**Source:** `cl107_formal_v3/FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md:3,7,72–78`.

## Q3. Config v2→v3 and workers

### Scope of differences

**Not literally only the narrow list in the question.** The root table also changes acceptance bases, tokens, some ledger/acceptance states, and adds repack/audit metadata. Those changes are separately ruled and disclosed; they are not unapproved scientific hyperparameter changes. The application distinguishes them from the training-config changes.  
**Sources:** `cl107_formal_v3/FORMAL_RUN_APPLICATION_v3_DRAFT.md:40–59,69–79,110–111`.

Within the supplied runner diff and comparison report, I see no demonstrated change to model settings, learning rate, seed, batch, precision, root counts or root ordering outside the approved changes.

### Scientific effects of workers 2→4

The attached `base_dataset.__getitem__` **has no random operation**: it selects a key, opens/caches the H5 file and reads the named record. Therefore, the supplied implementation provides no reason for changing the number of worker seeds to alter those returned values. The shuffles shown elsewhere are dataset-loading operations, not calls made by this `__getitem__`.  
**Source:** `readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py:498–513,520–535`.

With an unchanged sampler and FIFO DataLoader delivery, worker count should change scheduling and throughput, not optimizer sample order.

**[MAJOR — C1] Dataset-manifest identity is not, by itself, proof of optimizer-order or full reproducibility equivalence.**  
The manifest follows `dataset.data_loaded_keys`. The formal loader separately applies `train_shuffle` and does not explicitly specify `in_order`. The excerpts do not establish the loaded DataLoader implementation’s ordering behavior, nor the complete effective fetch/collate/tracking path.

Before making a stronger scientific-equivalence statement, record/check:

- Resolved `train_shuffle` and sampler behavior.
- FIFO delivery/default `in_order` behavior in the pinned runtime.
- That the effective dataset class does not override the reviewed fetch behavior with worker-dependent randomness.
- That collate/tracking transformations do not add such randomness.

This is **not** a claim that the current loader is unordered. Standard FIFO behavior is consistent with the intended result; the assurance should explicitly cover it.  
**Sources:** `cl98_server_test_d0_tools/cl99_formal/rev10/src/entry_samples.py:34–45`; `cl98_server_test_d0_tools/cl99_formal/rev10/src/train_entry.py:332–337`.

For resume, the appropriate claim is determinism under the frozen v3 configuration, not interchangeability of a two-worker checkpoint and a four-worker continuation. The current fresh-run/no-parent decision avoids needing the latter guarantee.  
**Sources:** `cl107_formal_v3/FORMAL_RUN_APPLICATION_v3_DRAFT.md:5–7`; `cl98_server_test_d0_tools/cl99_formal/rev10/src/train_entry.py:334–337,825–827`.

## Q4. Prerun

### What a pass would establish

The identity step uses the formal configuration-construction rule, checks the resulting configuration, builds the dataset using rev10 functions and compares the resulting ordered identities with the SHA-bound old manifest. That is useful evidence for ring ③.  
**Sources:** `cl107_formal_v3/job_prerun.py:275–315,321–360`; `cl104_repack/compare_manifest_identity.py:27–45`.

Its scope remains **dataset-index sequence identity**, rather than a full training execution or an all-root H5-content revalidation.

**[MAJOR — P1] The “same formal path” assertion needs two qualifications.**

1. **Model construction is omitted.** The source asserts that this consumes only torch RNG, but the supplied excerpts do not establish that assertion for the complete model-construction path. A source audit establishing that it cannot change the NumPy state relevant to dataset ordering would close this gap without building a model in the prerun.
2. **The prerun does not call `check_read_binding()`.** Its manifest attaches artifact SHAs from the configured roots; it does not independently hash every H5. Therefore, changed H5 contents can leave identity unchanged and let the identity step pass. The formal reader’s existing actual-byte check is what should reject that case.

Do not present the identity result as proof of unchanged file contents or completed acceptance.  
**Sources:** `cl107_formal_v3/job_prerun.py:335–359`; `cl98_server_test_d0_tools/cl99_formal/rev10/src/entry_samples.py:38–44,48–89`.

**[MAJOR — P2] Preserve the connection between the prerun result and the eventual launch.**  
The shown v3 runner delta binds the signed addendum but adds no visible binding to a successful prerun result. The application makes both workers confirmation and sequence identity prerequisites.

An explicit approval-time checklist can satisfy this; modification of rev10 is not inherently necessary. It should compare the final launch against the tested roots, artifact/list SHAs, ordering-relevant configuration and source bindings. Allow the expected signature/basis/frozen-record changes explicitly. Any other relevant change requires renewed assessment or rerunning the affected test.

Otherwise, a successful result can become stale while still being cited as approval evidence.  
**Sources:** `cl107_formal_v3/DIFF_run_formal_v2_to_v3.diff:66–86`; `cl107_formal_v3/FORMAL_RUN_APPLICATION_v3_DRAFT.md:27,104`; `cl107_formal_v3/PRERUN_REQUEST_DRAFT.md:112`.

### Workers decision

**[BLOCKER — P3; before relying on `workers4_confirmed` for formal start] Memory-measurement failures can still produce confirmation.**

The sampler:

- Discards incomplete observations but retains earlier complete peaks.
- Does not propagate an unexpected sampling-thread exception into the verdict.
- Reports sample/incomplete counts, but `workers_verdict()` does not use them.

The verdict only requires a non-null peak satisfying the inequality. Thus, an early low complete observation followed by incomplete observations—or a dead sampler—can still support `workers4_confirmed`. That is not adequate evidence for the intended sampled-memory guard.

**Minimal repair:** establish a sampling-validity result, propagate sampler exceptions, and require valid coverage of the timed worker interval before confirming. Predeclare treatment of incomplete observations; missing required coverage should yield `inconclusive`, not confirmation. This does not require claiming a continuous peak from one-second sampling.

**Source:** `cl107_formal_v3/job_prerun.py:133–158,380–395,412–456`.

The speed comparison is adequate as a **limited operational decision rule**, not proof that four workers are generally faster. Its principal weakness is the single fixed-order comparison: eviction and a residency threshold do not remove all order/cache effects. A single-root, model-free PSS result also cannot establish the memory peak of full training. The request already discloses the principal timing and sampling limitations; no automatic fallback to two workers should be introduced.  
**Sources:** `cl107_formal_v3/PRERUN_REQUEST_DRAFT.md:57–65,108–109`.

**[MINOR — P4] “Does not touch the old run directory” is inaccurate.**  
The prerun deliberately reads the old run’s manifest. Say “does not modify the old run directory or load its checkpoints; reads the bound old manifest only.”  
**Sources:** `cl107_formal_v3/PRERUN_REQUEST_DRAFT.md:74`; `cl107_formal_v3/run_prerun_start.py:34–35`.

## Q5. Evaluation-side additions

These recommendations do not retroactively become preregistration. Record the exploratory motivation and freeze any adopted specification and validation plan before formal training; do not choose its details after D2/dev inspection.  
**Source:** `plan_2026-10-31_first_training/RULINGS_2026-11-01_1614_F2_T7_values.md:15–17`.

### (a) Worst achievable loss and its correlation with headroom — **ADD**

**[MINOR — V1] Add it as a descriptive sensitivity diagnostic, not evidence that headroom is “merely symmetric sensitivity.”**

The exploratory observation motivates the analysis but does not establish its interpretation. Shared action-set size, eligibility and scene difficulty can affect both extrema. Use exactly the action set, loss metric, window population and aggregation underlying the registered headroom—not a separately chosen adverse-action search.

Minimal wording:

> For each window, define worst loss as  
> \(L_w=\max_{a\in\mathcal A_w\cup\{\mathrm{abstain}\}}[\ell_w(a)-\ell_w(S_0)]\),  
> using the same admissible actions and loss metric as oracle headroom. Aggregate to \(L_d\) using the same window weighting as \(H_d\). Retain structural-zero windows/days. Report paired day-level \(H_d,L_d\), missingness and action-set coverage, and a prespecified Spearman correlation using average ranks for ties; report undefined correlation when either variable is constant. Failed/missing evaluations are not converted to zero. This analysis is descriptive only, with no gate, threshold or confirmatory use.

If actions are searched incompletely, label the extrema as **observed over the evaluated action set**, not globally achievable oracle extrema.

**Sources:** `cl70_stage2_protocol/STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md:21–28`; `plan_2026-10-31_first_training/RESEARCH_CLAIM_FRAMEWORK_v1.md:78–89`.

### (b) G_direct learning curve at 20/30/40 days — **DO NOT ADD in this release as currently specified**

**[MAJOR — V2] The requested training-size interpretation lacks a leakage-free evaluation definition.**

The protocol describes only 40 dev days. A point trained on all 40 cannot also be evaluated out of sample on those same 40 days. If “40” instead means a 40-day cohort evaluated through OOF, each fit trains on fewer than 40; that is a different estimand and must be labelled accordingly.

Fixed seeds and repeated subsampling do not resolve this. A defensible design would additionally freeze evaluation populations, outer/inner grouping, threshold fitting, repetition counts and aggregation. That is disproportionate additional method specification immediately before this freeze. The proposed prohibition on significance extrapolation is sensible but does not cure the design ambiguity.

**Source:** `cl70_stage2_protocol/STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md:58,77–78`.

### (c) Pin G_direct OOF grouping to vehicle-day — **ADD**

**[MAJOR — V3] Make vehicle-day the explicit minimum grouping unit throughout the relevant OOF computations.**

“Day-equally weighted grouped OOF” does not unambiguously specify that all action rows and windows from the same day remain together. Day weighting alone does not prevent action/window leakage.

Minimal wording:

> The OOF grouping unit is vehicle-day. All windows and all action rows from one vehicle-day belong to one fold; no action-level or window-level random split is permitted. Every required inner/outer split respects this grouping. OOF predictions for a day come from models and fitted preprocessing that excluded that day. Threshold selection, precision screening and positive-control calculations use the prespecified day-weighted OOF procedure and frozen fold assignment. Before use, validation must assert group disjointness and absence of held-out-day leakage.

Also preserve the protocol’s existing qualification: vehicle-day grouping does **not** remove shared vehicle/date dependence across days. Any coarser grouping must follow the predeclared dependence-handling procedure, not a post-result preference.

**Sources:** `cl70_stage2_protocol/STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md:23–24,58,77–80`; `plan_2026-10-31_first_training/RULINGS_2026-11-01_1614_F2_T7_values.md:15–17`.

## BLOCKERs only

- **P3:** Prevent incomplete or failed PSS sampling from supporting `workers4_confirmed`; fix the measurement-validity gate before using that verdict to authorize formal v3.

## Overall judgement

The user can sign a narrowly scoped, properly finalized content-equivalence addendum without pretending ring ③ has already run. The evidence supplied does not justify repeating the entire repack or all twenty content verifications. I recommend repairing the PSS validity gate before authorizing the prerun, then proceeding under its separate approval. Formal training should remain unauthorized until sequence identity and a valid workers-4 verdict are obtained, the final launch is checked against the tested bindings, and the adopted evaluation specifications satisfy F2.
````

## 2. Diff for this round (full text)

### 2. `cl107_formal_v3/DIFF_CL107_r4_to_r5.diff` (full text, SHA-256 3d37e6723ef80663d3a6662ca28a3ec634e7748e6a70bb09fb175f97c9a611ff)

```diff
# CL107 r5 (cross review v6 fixes: items 1-6; audit (i) stop released by the user 2026-11-08), 2026-11-07: unified diff of each changed file against its state before this round.
# Listed by SHA only (large, generated): CONFIG_DIFF_v2_TO_v3.json, DIFF_run_formal_v2_to_v3.diff; see FINAL_SHA_CL107.txt.
--- r4/EQUIVALENCE_TABLE.json
+++ r5/EQUIVALENCE_TABLE.json
@@ -12,6 +12,8 @@
   "pending": 0,
   "roots": 20
  },
+ "evidence_complete": true,
+ "evidence_complete_meaning": "only that every root has its evidence; each filled root passed evidence_valid or no table is written; signature and prerun readiness are separate",
  "notice": "草稿：只汇总证据，不是验收；待填项不猜",
  "original_basis_source": {
   "path": "cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json",
@@ -39,6 +41,7 @@
      "sha256": "3449f7b6b83bce1812eadc44d5618db0771731b8f496706093669ccdb328cfbf"
     }
    },
+   "evidence_valid": true,
    "h_count": 15772,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "38c461be8f734afea03d5d11f7b188cf",
@@ -96,6 +99,7 @@
      "sha256": "832e09f6ab863a54aaf7e982408c8026de81701070ae4241d023b06ed5335ab9"
     }
    },
+   "evidence_valid": true,
    "h_count": 37292,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "e724ea167c754cfaaf360b8f39f43d77",
@@ -152,6 +156,7 @@
      "sha256": "d1a7e07ffd18bb8052e4f2abc7945a9b2c470a81be6cf0faa4ac270e6a55961d"
     }
    },
+   "evidence_valid": true,
    "h_count": 37194,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "76472d646b864801bfa853daa8db5500",
@@ -208,6 +213,7 @@
      "sha256": "af4896dd9bc4270ab0b3d2bd8b27b0487d07f600f795bfed7dce5c0088eba2dd"
     }
    },
+   "evidence_valid": true,
    "h_count": 33900,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "f78ba5584254467596347cc0cb9e8721",
@@ -264,6 +270,7 @@
      "sha256": "411dfd1f3efcadfb8d6b22bfefc22bc2569b8958d88eb5916102aeb19e116fd1"
     }
    },
+   "evidence_valid": true,
    "h_count": 34287,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "3d8f55eb9e9a4aee9ad30a8d732e4602",
@@ -320,6 +327,7 @@
      "sha256": "92fbe10f2637299f7f8329a3f3ccb9e3c49fbd1d9987fb374b71c78958d54312"
     }
    },
+   "evidence_valid": true,
    "h_count": 41600,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "a26b2c56a5ab43c78d2476b92514be99",
@@ -376,6 +384,7 @@
      "sha256": "a2fa9b5b76d8e812941288e7bbb2e37c598caf0a373dea62d50af57ca7a988d8"
     }
    },
+   "evidence_valid": true,
    "h_count": 38063,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "507669f9926d45b5b1c224bbf33d6279",
@@ -432,6 +441,7 @@
      "sha256": "a072b95447426921a5b440f9b4d5cab72bb4116b14676bd7f7275a8febf0ddae"
     }
    },
+   "evidence_valid": true,
    "h_count": 33590,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "68bd31e30de34eed8d801648f2bb77fb",
@@ -489,6 +499,7 @@
      "sha256": "342123ca54e4a6f9eaf3eafa062a6417d81c5691b74c7cee39ce184380a83639"
     }
    },
+   "evidence_valid": true,
    "h_count": 35485,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "a52a069a4d264ab08936d9b42139603a",
@@ -545,6 +556,7 @@
      "sha256": "46c6e31ec9039e1be8281d20d9eccb39a854f0c51f81cf544bde9aa038a2abed"
     }
    },
+   "evidence_valid": true,
    "h_count": 35179,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "68c469d8f2584f8496f27355c1b34e2f",
@@ -601,6 +613,7 @@
      "sha256": "2de5e072bcb8a69cd0318e0bdbc32896184ced3828657a8ee0ee1f74ca2bbdb6"
     }
    },
+   "evidence_valid": true,
    "h_count": 34902,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "6ed040b806114cf58acbea01901bdf3e",
@@ -657,6 +670,7 @@
      "sha256": "4a8b4dab12076669b9033e8cb11d9571649252f7e2155df78e3c9bed91384044"
     }
    },
+   "evidence_valid": true,
    "h_count": 35005,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "88c563a23f6e42f3a78fe44a8af4c3c4",
@@ -713,6 +727,7 @@
      "sha256": "261197c2ccb4a0f545712bc540f2c31a1b5fb0bc5364ee52643b1ffa250dce33"
     }
    },
+   "evidence_valid": true,
    "h_count": 33947,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "15eb1d56c350496bb48cefcbe5d74436",
@@ -769,6 +784,7 @@
      "sha256": "aae12d13da420093dc038b3535de4566365f8ddaff3c763944f0c6c438ecf9be"
     }
    },
+   "evidence_valid": true,
    "h_count": 35426,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "7d6def9bb77f452394a4ecef092a030b",
@@ -825,6 +841,7 @@
      "sha256": "bb6ff521ecc84480b1a089ade10c283c03c35ed3f3e5fc6dcaa620d4a192532a"
     }
    },
+   "evidence_valid": true,
    "h_count": 43764,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "c186858950a84941a37e0c6257091dbe",
@@ -881,6 +898,7 @@
      "sha256": "d344752c1cfcac3ac05443d1a4f467a2a1d37b3d073a519ed2de65d67d20d81d"
     }
    },
+   "evidence_valid": true,
    "h_count": 31464,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "5dde4ce7d41f4b0fbb1839c3f1a98ceb",
@@ -937,6 +955,7 @@
      "sha256": "a20e519cc8c9b2fdbccbb1f8d4d23cb5734172ab34c59d8eaf4352286ad7e3a2"
     }
    },
+   "evidence_valid": true,
    "h_count": 42567,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "fca064ec80f442bc81104b62acc242f2",
@@ -993,6 +1012,7 @@
      "sha256": "08760c4c800fc166a6ff3797bba62c4ea3257a5e06933426cdec0e3df0261d77"
     }
    },
+   "evidence_valid": true,
    "h_count": 37754,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "c7526d067fbe4c21962fc57ecb061e04",
@@ -1049,6 +1069,7 @@
      "sha256": "40f1e0782f4ce6c52b603059d697cae6acd62c0951744f55be98f6e209c58af7"
     }
    },
+   "evidence_valid": true,
    "h_count": 37185,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "6f6f3907f90b4f8f9ade0d84661f3f4a",
@@ -1105,6 +1126,7 @@
      "sha256": "209f759e495c83287989d6012f24acd0361bb067740eca7940c5c5cc047fc68f"
     }
    },
+   "evidence_valid": true,
    "h_count": 31456,
    "hdf5_version_server": "2.0.0",
    "ledger_artifact_id": "e7b74c46fd2f421cbe702cc076d1cc9d",
@@ -1143,6 +1165,16 @@
   }
  ],
  "schema": "cl107-equivalence-table-v0",
+ "shared_order_only": {
+  "mismatched_rows": 0,
+  "note": "一次共享结果：剩余阶段预检时运行一次 --order-only，只读原始 file_list；各根 done 的 order_only_same_inputs 都是它的副本（0007 来自 pilot 预检，字节相同）",
+  "passed": true,
+  "path": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/81f8db08aa8d2cda_order_only.jsonl",
+  "replay_rows": 705832,
+  "seed": 20261006,
+  "server_path": "/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL106_repack_rest_s01/job/order_only.jsonl",
+  "sha256": "5aa2b4b54a6b621d361b33bfddfae3cd2f29927fca5a45cd671376b444413543"
+ },
  "sources": [
   {
    "entries": 4,
@@ -1184,6 +1216,5 @@
    "file_name_map_sha256": "937f3f9460bb3a368785c18486c0bc2d90caa0e7e82362615bf5f2cdc711e971",
    "files_dir": "cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files"
   }
- ],
- "v3_freezable": true
+ ]
 }
--- r4/EQUIVALENCE_TABLE.md
+++ r5/EQUIVALENCE_TABLE.md
@@ -2,7 +2,11 @@
 
 生成依据：application v2 `cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md`（943b222c44dcd980ab211456584a2e6970cb4f155de421428c3e92f317cea9a3）；证据目录 8 个，见 EQUIVALENCE_TABLE.json 的 `sources`。已填 20 根，待填 0 根。
 
-| # | root_id | h_count | 旧 0.h5 SHA | 新 0.h5 SHA | 旧 file_list SHA | 新 file_list SHA | verify passed / problems | 同输入 order-only | small drift count / max / p99 / median (MiB) | u_before / u_after close | committed 字节 | 账本 artifact_id / token | 原依据（v2 根表 basis） |
+`evidence_complete` = True：只表示证据齐全；每根都通过了 evidence_valid（不通过就不生成表）。签字与预跑是否就绪另计。
+
+共享 order-only（只核一次）：`cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/81f8db08aa8d2cda_order_only.jsonl`（`5aa2b4b54a6b621d361b33bfddfae3cd2f29927fca5a45cd671376b444413543`），重放 705832 行，0 处不一致。一次共享结果：剩余阶段预检时运行一次 --order-only，只读原始 file_list；各根 done 的 order_only_same_inputs 都是它的副本（0007 来自 pilot 预检，字节相同）
+
+| # | root_id | h_count | 旧 0.h5 SHA | 新 0.h5 SHA | 旧 file_list SHA | 新 file_list SHA | verify passed / problems | 同输入 order-only（一次共享结果的副本） | small drift count / max / p99 / median (MiB) | u_before / u_after close | committed 字节 | 账本 artifact_id / token | 原依据（v2 根表 basis） |
 |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
 | 0 | `train-s02-batch-0001-autobot-full` | 15772 | `0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486` | `80b83101e3b55f547a9bfa4750fc53b9fda1d9de6e725d9a0a5845bb91afa7d6` | `29deab0ecae6e287a7e755a36b2402a776f9f59d2df618e2651dc6ad4d13cfdd` | `afd48d7c783d9f1111bb53b5681a2627c7487807ec4f84a665a612ca95bb9861` | True / 0 | True | 236580 / 22.74 / 1.3 / 1.526e-05 | 10747768832 / 10747768832 | 10756526080 | `38c461be8f734afea03d5d11f7b188cf` / `2ac9008374584d85a472e2d6ac06e1a3` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_675f6a5dba724b13a7c382cb01884083.json` (`2a3c203d4ab23724fc4dcadccf5672763925502b696f2726e660005de256cf85`)；原为 CLOSED_RESIDUAL 经裁定接收，重排只改物理布局，不改变内容与接收条件 |
 | 1 | `train-s02-batch-0002-autobot-full` | 37292 | `38ed09cc00e794cb1986c3a13587528a871bcabbe222d9012940e562da60a947` | `72d32ec75d5c551933ae5b660aa2af0ab41a25d1ac065d64b785c6abd3bd37ae` | `330bfde26dee68a703bd873d3e5bc59c5f0eb802fa564542f23cea2741021a3e` | `ae3ac09814fa379554229a42cae2d1d1565cc62874f74ec3fb5944a160150f95` | True / 0 | True | 559380 / 11.77 / 1.3 / 1.526e-05 | 25413627904 / 25413627904 | 25432616960 | `e724ea167c754cfaaf360b8f39f43d77` / `99af2a7d3dd0466b987a275402adbece` | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0002/run-1793324090858532204/BATCH_RECEIPT.json` (`c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2`) |
--- r4/EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md
+++ r5/EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md
@@ -0,0 +1,46 @@
+# 评估侧登记补充 v0（草稿，2026-11-08）
+
+**依据该裁定；措辞待定稿后写定 SHA，须在正式训练启动前冻结。**
+
+- 裁定：`plan_2026-10-31_first_training/RULINGS_2026-11-08_0030_eval_side.md`，SHA-256 `bba0e6359c84243d2f8267942c06f31d729b06ce9da30040d4532d8588449f1d`。用户原文：「我决定(a) 加、(b) 不加、(c) 加。」
+- 措辞来源：跨家族复审 v6 `cl108_cross_review/cross_review_06/response.md`（`1360a2c7840f119b01e0b6bb833b61376f1a802e0c7ae9c11703bd6c01ed20ef`）Q5 节。下面的 Minimal wording 原样收录，未改动。
+- 效力按裁定：(a) 和 (c) 以本补充的定稿措辞为准，按 F2 须在正式训练启动前冻结（写定 SHA），并且不得在看到 D2/dev 结果之后修改；(b) 不加入。
+- 本稿尚未定稿，也未冻结，因此还不是登记记录。
+
+## (a) 最坏可得损失及其与 headroom 的相关 —— 加入（用户裁定）
+
+**定位：** 只作描述性的敏感性诊断，不作为「headroom 只是对称敏感性」的证据，不进入任何门槛（复审 V1）。
+
+Minimal wording（复审 V1 原文）：
+
+> For each window, define worst loss as
+> \(L_w=\max_{a\in\mathcal A_w\cup\{\mathrm{abstain}\}}[\ell_w(a)-\ell_w(S_0)]\),
+> using the same admissible actions and loss metric as oracle headroom. Aggregate to \(L_d\) using the same window weighting as \(H_d\). Retain structural-zero windows/days. Report paired day-level \(H_d,L_d\), missingness and action-set coverage, and a prespecified Spearman correlation using average ranks for ties; report undefined correlation when either variable is constant. Failed/missing evaluations are not converted to zero. This analysis is descriptive only, with no gate, threshold or confirmatory use.
+
+附加说明（复审 V1 原文）：
+
+> If actions are searched incompletely, label the extrema as **observed over the evaluated action set**, not globally achievable oracle extrema.
+
+## (b) G_direct 在 20/30/40 个 vehicle-day 上的学习曲线 —— 不加入
+
+不加入（用户裁定，理由见复审 V2）。
+
+## (c) G_direct 的 dev OOF 分组单位定为 vehicle-day —— 加入（用户裁定）
+
+**定位：** vehicle-day 是相关 OOF 计算中明确的最小分组单位（复审 V3）。
+
+Minimal wording（复审 V3 原文）：
+
+> The OOF grouping unit is vehicle-day. All windows and all action rows from one vehicle-day belong to one fold; no action-level or window-level random split is permitted. Every required inner/outer split respects this grouping. OOF predictions for a day come from models and fitted preprocessing that excluded that day. Threshold selection, precision screening and positive-control calculations use the prespecified day-weighted OOF procedure and frozen fold assignment. Before use, validation must assert group disjointness and absence of held-out-day leakage.
+
+附加说明（复审 V3）：保留协议原有的限定。vehicle-day 分组不能消除跨天共享的车辆和日期依赖。复审原文：
+
+> Also preserve the protocol’s existing qualification: vehicle-day grouping does **not** remove shared vehicle/date dependence across days. Any coarser grouping must follow the predeclared dependence-handling procedure, not a post-result preference.
+
+## 定稿与冻结
+
+| 项 | 状态 |
+|---|---|
+| 定稿措辞 | 待定稿 |
+| 定稿版 SHA-256 | 待定稿后写定 |
+| 冻结时点 | 须在正式训练启动前 |
--- r4/FORMAL_RUN_APPLICATION_v3_DRAFT.md
+++ r5/FORMAL_RUN_APPLICATION_v3_DRAFT.md
@@ -28,7 +28,7 @@
 | `paths.deploy_dir` | `…/code/task_CL99_formal` | `…/code/task_CL107_formal_v3` | 新建 |
 | `paths.write_domain` | `…/runtime/task_CL99_formal` | `…/runtime/task_CL107_formal_v3` | 新建 |
 | 批准行 | `批准 CL v0.99：正式运行等卡脱离启动` | `批准 CL107：正式运行 v3 等卡脱离启动` | v2 的批准行不能启动 v3 |
-| 根表绑定 | `tpack_t8r2/T8_ROOTS_FINAL.json` `8b6c1a8a…` | `cl107_formal_v3/T8_ROOTS_V3.json` `8aca303b…`（本稿版本，签字后会变） | 裁定 B.2 a |
+| 根表绑定 | `tpack_t8r2/T8_ROOTS_FINAL.json` `8b6c1a8a…` | `cl107_formal_v3/T8_ROOTS_V3.json` `2167f64a…`（本稿版本，签字后会变） | 裁定 B.2 a |
 | stdin SHA | `91fcfb1f…` | 暂无（`PENDING`） | 见上 |
 
 其余 a1 值都与 v2 相同：`target_epochs`、`samples`、`batch`、`expected_steps_per_epoch`、`expected_tail_samples`、`SSH_TIMEOUT_S`、`stage`、`reservation_bytes`、`deploy_ceiling_bytes`、`floor_bytes`、`account`、`hostname`、`rng_sources`、`decisions` 的其余 5 项、`paths` 的其余项、`wait.*`、`caps.*`、`gpu_target.*`、`logind.*`。
@@ -96,12 +96,15 @@
 
    服务器的 HDF5 是 2.0.0，本机测试用的是 1.10.7。
 2. **workers：** v2 第 7 条（2、4、8 档之间分不出高下）仍然成立。改为 4 是用户的同意，并以预跑判定为前提。预跑的判定规则如下：
-   - samples/s(4) ≥ samples/s(2)，且 workers 4 的峰值进程树 PSS ≤ M，判 `workers4_confirmed`；
-   - 否则判 `workers4_not_confirmed`，停下等用户裁定，不自动退回 2；
-   - 任一次测量开始计时时驻留比例 ≥ 10%，或样本数、顺序不符，判 `inconclusive`。
+   - 任一次测量开始计时时驻留比例 ≥ 10%，或样本数、顺序不符，判 `inconclusive`；
+   - 任一次的 PSS 采样记录无效，判 `inconclusive`。有效要同时满足：采样线程无异常、运行到 `stop()`、`incomplete == 0`、样本数 ≥ max(3, floor(wall_s / 间隔) − 1)（r5，复审 P3）；
+   - 两次测量都有效时，samples/s(4) ≥ samples/s(2)，且 workers 4 的峰值进程树 PSS ≤ M，判 `workers4_confirmed`；
+   - 否则判 `workers4_not_confirmed`，停下等用户裁定，不自动退回 2。
 
    测量顺序固定为先 2 后 4，所以存在顺序效应风险，见 `PRERUN_REQUEST_DRAFT.md`。
 3. **身份：** 启动前，预跑要确认 v3 配置读出的 705,832 行 `(root_id, h5_name, record_key)` 序列与旧 manifest `a5a28b88…` 逐行相同。
+   - **证明范围（复审 P1(2)）：** 预跑只证明数据集索引序列的身份，不重新哈希 H5。文件字节由正式入口核对，即 `entry_samples.check_read_binding` 实际哈希每个 `0.h5` 和 `file_list.pkl`。
+   - **loader 行为（复审 C1）：** 预跑还会记录 loader 的 sampler 类、`in_order`、torch 版本、dataset 类继承链和 collate 名，只做记录，不作判定。这些记录不能当作优化器顺序等价或完整可复现性的证明。静态审计见 `SOURCE_AUDIT_C1_P1.md`。
 4. **COMMITTED 只代表空间。** 新根在账本中是 COMMITTED。数据层面以签字后的等价补充为依据。
 5. **从头运行：** 不使用旧运行的任何 checkpoint，不设 parent，不做 F8② 续跑。
 
@@ -111,4 +114,18 @@
 2. **`token` 和 `ledger_state` 写新根证据中的实际值（已确认）。**
 3. **仍待补齐：** 等价补充的签字。另外，正式读取路径上的序列身份（顺序证据第 ③ 环）要等预跑。
 
+## (d) 启动前必做步骤：核对启动材料与预跑（复审 P2）
+
+申请正式 v3 启动之前，必须在本地运行 `check_launch_vs_prerun.py`，并把它的输出结果文件附在批准材料里。`run_formal_v3.py` 的检查逻辑不改，这一步在批准环节完成。
+
+- **输入：** 都是路径加 SHA。
+  - 预跑结果：`identity.json`、`workers_verdict.json`、`config_v3.json`、`job.json`，取自预跑的状态读取；
+  - 启动材料：签字版 `T8_ROOTS_V3.json`，以及由 `make_config_diff_v3.py` 生成的 `FORMAL_CONFIG_v3_DRAFT.json`。
+- **通过条件：**
+  1. 身份核对通过：`identity_passed`，且它引用的配置 SHA 就是所给的 `config_v3.json`；
+  2. 预跑判定为 `workers4_confirmed`；
+  3. 启动根表与预跑实际读取的根表逐根相同，只允许每根 `basis.sha256` 不同，且启动一侧必须是签字后的完整 SHA；
+  4. 启动配置与预跑解析的配置逐字段相同，只允许 `frozen_h_manifest.sha256` 和 `frozen_root_record.sha256` 不同，且启动一侧必须是 `MADE_AT_START` 标记（按 a4 在启动时生成）。
+- **其余任何差异都判失败，** 包括根、artifact 或 file_list 的 SHA、与顺序相关的配置、源码绑定、workers。失败时须重新评估，或重跑受影响的测试。
+
 门 3 待用户签定。服务器启动授权未授予。本草稿不申请启动。
--- r4/FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md
+++ r5/FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md
@@ -11,11 +11,11 @@
 一个新根与对应的旧根「等价」，指下面四条同时成立：
 
 1. HDF5 组的集合与组名（键）相同。
-2. 每个数据集的 dtype、shape 和数据字节都相同。
+2. 每个数据集的 dtype、shape 和数据字节都相同。这里比较的是数据集的逻辑值字节：定长类型比较数组的值，变长字符串比较带长度前缀的元素内容。比较对象不是 HDF5 的原始存储字节（堆或块的布局）。
 3. 根组的 attrs 相同。
-4. `file_list.pkl` 的键和键顺序相同。每行只有 `h5_path` 不同，从旧目录 `P/data/h5/<root_id>/0.h5` 改成新目录 `P/data/h5_trainorder/<root_id>/0.h5`。
+4. `file_list.pkl` 的键和键顺序相同。每行的 `h5_path` 为绝对路径，并解析（realpath）到对应的新 `0.h5`，即 `P/data/h5_trainorder/<root_id>/0.h5`；其他字段不变。
 
-这四条由 `verify_repack.py`（`9a38222f…`）逐根检查，结果写在 verify 输出的 `passed` 和 `problem_count` 中。`repack_h5.py`（`36560d15…`）只改 `h5_path`，保留 `file_list.pkl` 的键和键顺序。
+这四条由 `verify_repack.py`（`9a38222f…`）逐根检查，结果写在 verify 输出的 `passed` 和 `problem_count` 中。`repack_h5.py`（`36560d15…`）只改写 `h5_path`，保留 `file_list.pkl` 的键、键顺序和其他字段。verify 核对的是 `h5_path` 解析后的目标，不核对路径字面写法。
 
 ## 2. 不等价之处（披露）
 
@@ -29,10 +29,10 @@
 
 ## 4. 等价表
 
-逐根的表由 `make_addendum.py`（`74648398…`）生成，只读取 `cl104_repack/evidence/` 下的状态读取证据。每个文件都先按 `FILE_NAME_MAP.json` 核对 SHA 和大小；旧 SHA 必须与 application v2 逐一相等，否则脚本停下，什么也不写。
+逐根的表由 `make_addendum.py`（`21986f28…`）生成，只读取 `cl104_repack/evidence/` 下的状态读取证据。每个文件都先按 `FILE_NAME_MAP.json` 核对 SHA 和大小；旧 SHA 必须与 application v2 逐一相等，否则脚本停下，什么也不写。
 
-- `EQUIVALENCE_TABLE.json`（本轮生成：`473776f77c8e4c72eb799fd37721074392918e8c27e1a617518722b28cdcc3f0`）
-- `EQUIVALENCE_TABLE.md`（本轮生成：`526738ecb0cfec7c3d328faa522befb0ff53b2a5098844e2a996a04494f4f6a6`）
+- `EQUIVALENCE_TABLE.json`（本轮生成：`2e57cd44ec5094f799434932118caf3f5a0feb8787a7b61d69ee51df87986587`）
+- `EQUIVALENCE_TABLE.md`（本轮生成：`b59616164d80bb85595788af531e7231df46fcf418de0a014bc174a42e4372a9`）
 
 本轮状态：20 根全部已填（0007 来自 pilot，其余来自剩余阶段），没有待填。依据截至剩余阶段 read_05。20 根都满足：verify `passed=true`、`problem_count=0`、同输入 order-only `passed=true`、`u_before_close = u_after_close`。服务器 HDF5 都是 2.0.0，committed 合计 481,355,632,640 B。
 
@@ -79,6 +79,14 @@
 
 ## 6. 签字
 
+**签字段落（草稿，签字版定稿时写入）：**
+
+> 签字人在本补充第 1 节所定义的「内容等价」范围内，接收第 4 节等价表所列的 20 个新文件（新 `0.h5` 及其 `file_list.pkl`，以表中的新 SHA-256 为准），作为对应原冻结根的训练输入。
+>
+> 原有的接收条件全部保留：各根的原依据见第 4 节；其中 0001、0008 原为 CLOSED_RESIDUAL 经裁定接收（残余接收），重排只改物理布局，不改变内容与接收条件。
+>
+> 本签字不证明第 5 节第 ③ 环（正式读取路径上的序列身份，待预跑），也不授权训练；正式训练另需单独批准。
+
 | 角色 | 签字 | 日期 |
 |---|---|---|
 | 用户 | | |
--- r4/PRERUN_REQUEST_DRAFT.md
+++ r5/PRERUN_REQUEST_DRAFT.md
@@ -15,7 +15,7 @@
 
 | 步骤 | 批准行 | stdin SHA-256 |
 |---|---|---|
-| 启动（一次 SSH，不重试） | `批准 CL107：重排后预跑作业脱离启动` | `ee70489a9b3f01a1c2030b5baa15ab8053d0ff41b7ca71b98ce99a6a6357d79d`（由 `set_prerun_sha.py` 生成，绑定 `T8_ROOTS_V3.json` `8aca303b…`） |
+| 启动（一次 SSH，不重试） | `批准 CL107：重排后预跑作业脱离启动` | `19ccb000d106574ea36c96ccb05bae7b69ddc17aa04c0077f33147155e957ca6`（由 `set_prerun_sha.py` 生成，绑定 `T8_ROOTS_V3.json` `2167f64a…`） |
 | 状态读取（每次一 SSH，每次另批，各占一个 `read_NN` 组） | `批准 CL107：重排后预跑作业状态读取` | `05b3ba9ffa36fac4fd75f670e31e12d802cbb913af45f1c908c60645f97d97d3` |
 
 - **启动 SSH：** 限时 300 s，只用一次。退出码、超时或结果不明时都不重试，也不第二次启动。SSH 结束不能证明远端作业已经结束。
@@ -59,10 +59,15 @@
    - 读一次驻留比例；
    - 调用 `job_repack.Job.loader_pass`：根 0002 的新文件，按旧 manifest 的请求顺序读 20,000 个样本，batch 128，SequentialSampler。
    - 计时开始前那一刻，读 `/proc/meminfo`（用 WK r2 的 `meminfo()`，M = min(MemTotal, MemAvailable) / 2），读驻留比例（mincore），并开始每 1 s 采样一次进程树 PSS（用 WK r2 的 `proc_tree` / `proc_kib`）。
-5. 判定（`workers_verdict`）：
-   - samples/s(4) ≥ samples/s(2)，且 workers 4 的峰值 PSS ≤ M → `workers4_confirmed`；
-   - 否则 → `workers4_not_confirmed`，停下等用户裁定，不自动退回 2；
+5. 判定（`workers_verdict`），先核两道有效性门，再比较：
    - 任一次计时开始时驻留比例 ≥ 10%，或样本数、顺序不符 → `inconclusive`。
+   - **PSS 采样有效性（r5，复审 P3）：** workers 2 和 4 两次中，任一次 PSS 记录的 `valid` 不为真 → `inconclusive`，并写明原因。`valid` 为真要同时满足四条：
+     - 采样线程没有出现异常（异常会被记下，采样随即停止，线程不会静默死掉）；
+     - 线程一直运行到 `stop()`；
+     - `incomplete == 0`；
+     - 样本数 ≥ `expected_min_samples` = max(3, floor(wall_s / 间隔) − 1)。
+   - 只有两次测量和两次 PSS 记录都有效，才比较：samples/s(4) ≥ samples/s(2)，且 workers 4 的峰值 PSS ≤ M → `workers4_confirmed`；
+   - 否则 → `workers4_not_confirmed`，停下等用户裁定，不自动退回 2。
 
 **写入：** 都以独占方式创建，合计不到 1 MB。
 
@@ -71,7 +76,9 @@
 
 两份各约 100 MB 的 manifest 只放在内存中，不写入磁盘。
 
-**不做的事：** 不删除，不发信号，不碰 GPU，不碰账本，不碰旧运行目录，也不碰 v3 正式运行的部署目录和写入域。
+**不做的事：** 不删除，不发信号，不碰 GPU，不碰账本；不修改旧运行目录、不加载其 checkpoint，只读取已绑定的旧 manifest（`a5a28b88…`）；也不碰 v3 正式运行的部署目录和写入域。
+
+**证明范围（复审 P1(2)）：** 预跑只证明数据集索引序列的身份，即 `(root_id, h5_name, record_key)` 逐行相同。它不重新哈希 H5：manifest 行中的 `artifact_sha256` 取自所配置的根，不是对文件字节的独立核对。文件字节由正式入口核对，即 `entry_samples.check_read_binding` 会实际哈希每个 `0.h5` 和 `file_list.pkl`。所以预跑通过不能当作文件内容未变或接收已完成的证明。
 
 ## 4. 账本
 
--- r4/SOURCE_AUDIT_C1_P1.md
+++ r5/SOURCE_AUDIT_C1_P1.md
@@ -0,0 +1,108 @@
+# SOURCE_AUDIT_C1_P1（CL107 r5，2026-11-08，只做静态审计，未改代码）
+
+本文件回应跨家族复审 v6（`cl108_cross_review/cross_review_06/response.md`，`1360a2c7…`）的 C1 和 P1(1)。依据是 `PROMPT_CL107r5_review_fixes_local.md`（`5e0de902…`）第 3 条。
+
+**结论先行：第 (i) 项触发了 PROMPT 的停止条件——模型构建早于数据集打乱。** 第一次交回时在这里停下。用户已于 2026-11-08 放行，放行推理写在 (i) 的末尾；随后第 4–6 条已完成。第 (ii)、(iii) 项照常完成。
+
+## 核对的文件
+
+本地副本的 SHA 都与 application v2 的 `bound_source_sha256` / `entry_code_sha256` 逐一相同。
+
+| 文件 | 本地副本 | SHA-256 |
+|---|---|---|
+| `train_entry.py`（rev10） | `cl98_server_test_d0_tools/cl99_formal/rev10/src/train_entry.py` | `4cb72ba63f6a0a5ef1d23b6c959936ef2eb5afe96509bb0301d9d20330ed3329` |
+| `entry_samples.py`（rev10） | 同目录 | `24295974a598970de1109a2dc9f94d517c6b73841a5a55cc64399cee468f5452` |
+| `entry_determinism.py`（rev10） | 同目录 | `62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e` |
+| `unitraj/datasets/base_dataset.py` | `readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py` | `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3` |
+| `unitraj/datasets/autobot_dataset.py` | 同上目录 | `620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41` |
+| `unitraj/datasets/common_utils.py` | 同上目录 | `f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a` |
+| `unitraj/models/autobot/autobot.py` | `…/unitraj/models/autobot/autobot.py` | `ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431` |
+| `unitraj/models/base_model/base_model.py` | `…/unitraj/models/base_model/base_model.py` | `86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65` |
+
+## (i) `seed_all`、`build_dataset`（含 base_dataset 第 528 行打乱）与模型构建的先后顺序 —— **停止条件**
+
+`train_entry.py`（`4cb72ba6…`）的训练流程按下面的顺序执行：
+
+| 顺序 | 行号 | 代码 |
+|---|---|---|
+| 1 | 663 | `entry_determinism.enable_strict_determinism(rt.torch)` |
+| 2 | 665 | `seeded = entry_determinism.seed_all(values['seed'], rt.torch, rt.np, rt.pl)` |
+| 3 | 669 | `cfg = resolve_model_config(rt, values)` |
+| 4 | **673** | **`model = rt.build_model(cfg)`**：模型构建 |
+| 5 | 674 | `dataset, rows = build_data(rt, values, cfg, events)` |
+| 5a | 532–534 | `build_data` 内部：先记 `numpy_state_sha`（532），再在 `ShuffleTrace` 中调用 `rt.build_dataset(cfg, val=False)`（533–534） |
+| 5b | base_dataset 39–53、528 | `build_dataset` → `AutoBotDataset.__init__` → `BaseDataset.load_data`；`use_cache` 为真时走第 53 行的 `get_data_list`，在第 **528** 行执行 `np.random.shuffle(data_list)` |
+
+`rt.build_model` 就是 `train_entry.py:186–188` 的 `model_class(config=config)`，即 `AutoBotEgo(config=config)`。
+
+**模型构建（第 673 行）早于数据集打乱（第 528 行，在第 674 行的调用之内）。** 所以不能写「模型构建不可能影响数据顺序」。按 PROMPT 第 3 条 (i) 和文末的规定，在此停下报告。
+
+供裁定参考的静态事实如下。它们只是对源码的阅读，不改变上面的结论。
+
+1. **`AutoBotEgo.__init__` 和 `BaseModel.__init__` 里没有找到调用 NumPy 随机数的地方。**
+   - `autobot.py` 中 NumPy 只出现在 `np.sqrt(2)`（第 24、62、142、174 行），用作初始化增益，不是随机调用。
+   - 参数初始化用的是 `nn.init.xavier_normal_` / `xavier_uniform_`（第 24、62、142、174、213、230 行），它们消耗 torch 的随机数。
+   - `base_model.py` 的 `__init__`（第 14–21 行）只在 `config['eval_nuscenes']` 为真时加载 NuScenes。`configs/config.yaml:29` 中它是 `False`。
+   - `base_model.py:341–363` 的 `torch.rand` 在 `convert_to_fmae_format` 里，不在构造路径上，而且是 torch 随机数。
+2. **无法判断：** `pytorch_lightning.LightningModule` 和 `torch.nn.Module` 构造器内部是否会触碰 NumPy 的全局随机数状态。这两部分本地没有绑定 SHA 的副本，没有审计。
+3. **方向：** 预跑不构建模型。如果模型构建实际上消耗了 NumPy 随机数，预跑在第 528 行的打乱结果就会和旧运行（构建了模型）不同，身份比较会得到 `identity_mismatch`，不会出现误判通过。反过来，正式 v3 运行和旧运行一样会构建模型，所以不受预跑这一省略的影响。
+4. **可用的旁证：**
+   - 入口在打乱之前记录 `numpy_state_before_build`（`train_entry.py:532`、`537`），写进旧运行的 `run_events.jsonl`；
+   - 预跑的 `identity.json` 也会记录同一个值（`job_prerun.py` 的 `build_manifest`）；
+   - 两者相等，就说明在这台服务器上模型构建没有改变 NumPy 状态。
+   - 旧运行的事件文件在服务器上，本地没有，本轮没有读取。
+
+可能的处理方向（由用户裁定，本轮未做）：
+- 接受上面的静态阅读和预跑结果（不一致时会失败）；
+- 或者让预跑比对 `numpy_state_before_build` 与旧运行事件；
+- 或者让预跑在打乱之前构建模型、但不使用它。
+
+后两种都要改 `job_prerun.py`，不涉及 rev10。
+
+**用户裁定（2026-11-08，放行停止条件 3(i)）及推理：**
+
+1. **对预跑：** 模型构建早于打乱，最多只会让预跑出现 `identity_mismatch`，也就是误判失败，不会误判通过。原因是预跑不构建模型。如果模型构建消耗了 NumPy 随机数，预跑在 `base_dataset.py:528` 的打乱就会与旧运行不同，身份比较因此失败；如果没有消耗，两者相同，身份比较通过。不存在模型构建让一个错误序列看起来正确的路径。
+2. **对正式 v3：** 正式 v3 与旧运行（`formal-s20261006-main`）走的是同一条 rev10 路径：同一个 `train_entry.py`（`4cb72ba6…`）、同一个 `autobot.py`（`ab3e1f1e…`），并且都按第 673 → 674 行的顺序先构建模型、再装配数据。所以模型构建对 NumPy 状态的影响在两边完全相同，不会造成正式 v3 与旧运行之间的序列差异。
+3. **出现 mismatch 时的对照：** 预跑在打乱之前已记录 `numpy_state_before_build`，见 `job_prerun.py` 的 `build_manifest`，写在 `identity.json` 的 `build.numpy_state_before_build` 中，与 `train_entry.py:532、537` 是同一个函数。若预跑出现 `identity_mismatch`，就先把这个值与旧运行 `run_events.jsonl` 中 `shuffle_trace` 事件的同名值 `numpy_state_before_build` 对比：
+   - 两者不同，说明差异来自省略的模型构建；
+   - 两者相同，说明差异另有来源，须另查。
+
+   旧运行事件文件在服务器上（`…/runtime/task_CL99_formal/formal-s20261006-main/runs/bdd7bd7001924031be56297455f9bca2/`），读取它需要另批一次状态读取。
+
+## (ii) 实际 dataset 类与 collate 路径中的随机调用
+
+实际路径：
+- dataset 是 `AutoBotDataset`（`autobot_dataset.py:4–7`，只调用 `super().__init__`），父类是 `BaseDataset`（`base_dataset.py:26`）；
+- 外层包装是 `IdentityTrackingDataset`（`entry_samples.py:137–152`）；
+- 读取走 `BaseDataset.__getitem__`（`base_dataset.py:502–513`）；
+- collate 走 `IdentityTrackingDataset.collate`（`entry_samples.py:149–152`），它再调用 `BaseDataset.collate_fn`（`base_dataset.py:472–493`）；
+- DataLoader 由 `train_entry.py:332–337` 的 `build_loader` 构建，没有传 `worker_init_fn`。
+
+在上述文件中搜索 `random`、`np.random`、`torch.rand*`、`torch.randperm`、`shuffle`、`seed`、`worker_init`，命中如下：
+
+| 位置 | 调用 | 是否在训练读取路径上 |
+|---|---|---|
+| `base_dataset.py:528` | `np.random.shuffle(data_list)`（`get_data_list`） | **在**。属于数据集装配阶段（`__init__` → `load_data`，第 53 行），不在 `__getitem__` 或 collate 中，就是第 (i) 项里的那次打乱 |
+| `base_dataset.py:92` | `np.random.shuffle(data_list)`（`load_data` 的建缓存分支） | 不在。只有 `use_cache` 为假且没有缓存时才走这一分支；v3 的 `use_cache` 为 `true`，走第 53 行 |
+| `base_dataset.py:979` | `np.random.choice`（`sample_from_distribution`，第 951 行） | 不在。`datasets/` 下找不到调用方 |
+| `base_dataset.py:1043、1048、1090、1102` | `set_seed`、`DataLoader(shuffle=True)`（模块级函数 `draw_figures`、`split_data`） | 不在。这是调试或拆分用的独立函数，训练路径不调用 |
+| `common_utils.py:250–253` | `set_random_seed`（`random.seed`、`np.random.seed`、`torch.manual_seed`） | 不在。`datasets/` 下找不到调用方 |
+| `common_utils.py:528` | `np.random.choice`（`DynamicSampler`，第 494 行起） | 不在。`build_loader` 没有传 sampler，`DynamicSampler` 没有被使用 |
+| `entry_samples.py:211–217` | `torch.randperm`（`distributed_order`） | 不在。这是曝光记录核对用的重放函数，不在 dataset 或 collate 中 |
+| `BaseDataset.__getitem__`（502–513） | 无 | 只按键读取 H5 记录 |
+| `BaseDataset.collate_fn`（472–493） | 无 | 只做 `np.stack` / `torch.from_numpy` |
+| `IdentityTrackingDataset`（137–152） | 无 | 只附带索引 |
+| worker_init | 无 | `build_loader` 不传 `worker_init_fn` |
+
+结论：在 dataset 的 `__getitem__` 和 collate 路径上，没有找到任何随机调用。唯一处于训练读取流程中的随机调用是装配阶段第 528 行的打乱，即第 (i) 项。
+
+还有两项无法静态判断，它们会由预跑新增的记录（`loader_record`）实际记下：
+- torch DataLoader 的 worker 会用 generator 生成的 base seed 给每个 worker 设置 torch 和 Python 的 `random` 种子（torch 的内部行为）。上面的数据路径不调用这些随机数，所以按源码不影响读出的值；但服务器上 torch 2.11 的内部实现没有绑定副本，无法静态确认。
+- 实际 dataset 的类继承链以及 collate 的限定名。
+
+## (iii) 申请 v3 中 `train_shuffle` 的值及其对 sampler 类型的决定
+
+- **取值：** application v2 a2 表（`FORMAL_RUN_APPLICATION_v2.md:132`）中 `train_shuffle` 为 `false`；v3 没有改这个字段（`CONFIG_DIFF_v2_TO_v3.json` 中它属于相同字段）。`FORMAL_CONFIG_v3_DRAFT.json` 中的值也是 `false`。
+- **传递：** `train_entry.py:335–336` 的 `build_loader` 把它作为 `shuffle=values['train_shuffle']` 传给 `rt.DataLoader`，训练流程中 `sample_indices` 为 `None`（`train_entry.py:684`，传入的是完整数据集），同时传 `generator` 和 `persistent_workers=False`，不传 `sampler`、`batch_sampler`、`worker_init_fn` 和 `in_order`。
+- **对 sampler 的决定：** torch DataLoader 的规则是 `shuffle` 为假时用 `SequentialSampler(dataset)`，再包一层 `BatchSampler(sampler, batch_size, drop_last)`。在本地 torch 2.8.0（`dataloader.py`，`6161c128…`）中是第 388、390、394 行；`in_order` 默认是 `True`（第 261 行）。
+- **局限：** 服务器上的 torch 是 2.11.0，它的 `dataloader.py` 没有绑定副本，`bound_import_sha256` 只绑定了 `torch/utils/data/sampler.py`（`817f818a…`）。所以服务器上的实际类名和 `in_order` 的值，由预跑的 `loader_record` 记录，不在这里推定。
--- r4/T8_ROOTS_V3.json
+++ r5/T8_ROOTS_V3.json
@@ -5,7 +5,7 @@
  },
  "equivalence_table": {
   "path": "cl107_formal_v3/EQUIVALENCE_TABLE.json",
-  "sha256": "473776f77c8e4c72eb799fd37721074392918e8c27e1a617518722b28cdcc3f0"
+  "sha256": "2e57cd44ec5094f799434932118caf3f5a0feb8787a7b61d69ee51df87986587"
  },
  "freeze_record": {
   "path": "plan_2026-10-31_first_training/freeze_candidate/TRAINING_DATA_FREEZE_RECORD_v1_SIGNED.md",
--- r4/check_launch_vs_prerun.py
+++ r5/check_launch_vs_prerun.py
@@ -0,0 +1,124 @@
+# -*- coding: utf-8 -*-
+"""CL107 r5 item 4 (review P2): the pre-launch check that ties a formal v3 launch to the prerun that was actually run.
+Local only; reads files, writes one result file; changes nothing in run_formal_v3.py or rev10.
+
+Inputs, each a path with its SHA-256 (a file whose bytes differ from the given SHA stops the check):
+  prerun   identity.json, workers_verdict.json, config_v3.json, job.json (as a prerun status read saved them)
+  launch   the roots table the start will bind (T8_ROOTS_V3.json, signed version) and the formal v3 config the start rule makes
+           (FORMAL_CONFIG_v3_DRAFT.json from make_config_diff_v3.py, frozen SHAs as the MADE_AT_START mark)
+Pass needs all of:
+  1. identity.json state identity_passed, and its config_sha256 is the SHA of the given config_v3.json;
+  2. workers_verdict.json state workers4_confirmed;
+  3. the launch roots equal the roots the prerun job read, root for root and in order, except each root's basis.sha256
+     (the signed addendum's SHA), which in the launch table must be a full SHA-256;
+  4. the launch config equals the config the prerun resolved, field for field, except frozen_h_manifest.sha256 and
+     frozen_root_record.sha256 (made at the start by the a4 rule; the launch side carries the MADE_AT_START mark).
+Any other difference (a root, an artifact or file_list SHA, order-relevant config, source bindings, workers, ...) fails.
+usage: python -B check_launch_vs_prerun.py --identity P SHA --verdict P SHA --prerun-config P SHA --prerun-job P SHA
+                                           --launch-roots P SHA --launch-config P SHA [--out FILE]
+exit: 0 passed; 1 failed (differences listed); 3 an input could not be used."""
+import argparse
+import hashlib
+import json
+import re
+import sys
+
+SHA_RE = re.compile(r'^[0-9a-f]{64}$')
+FROZEN_MARK = 'MADE_AT_START_FROM_THE_FILE_LISTS'
+ALLOWED_CONFIG_PATHS = ('fields.frozen_h_manifest.value.sha256', 'fields.frozen_root_record.value.sha256')
+ALLOWED_ROOT_FIELD = 'basis.sha256'
+
+
+class InputError(Exception):
+    pass
+
+
+def load(path, want):
+    with open(path, 'rb') as fh:
+        data = fh.read()
+    got = hashlib.sha256(data).hexdigest()
+    if got != want:
+        raise InputError('%s: SHA-256 %s, given %s' % (path, got, want))
+    return json.loads(data.decode('utf-8')), got
+
+
+def flatten(value, prefix, out):
+    if isinstance(value, dict):
+        if not value:
+            out[prefix] = {}
+        for k in sorted(value):
+            flatten(value[k], '%s.%s' % (prefix, k) if prefix else k, out)
+    elif isinstance(value, list):
+        if not value:
+            out[prefix] = []
+        for i, x in enumerate(value):
+            flatten(x, '%s[%d]' % (prefix, i), out)
+    else:
+        out[prefix] = value
+    return out
+
+
+def diff_paths(a, b):
+    fa, fb = flatten(a, '', {}), flatten(b, '', {})
+    return [k for k in sorted(set(fa) | set(fb)) if fa.get(k, '<absent>') != fb.get(k, '<absent>')]
+
+
+def check(identity, verdict, prerun_config, prerun_config_sha, prerun_job, launch_roots, launch_config):
+    """Pure rule; returns (problems, allowed differences seen)."""
+    problems, allowed = [], []
+    if identity.get('state') != 'identity_passed':
+        problems.append('prerun identity state %r, needed identity_passed' % (identity.get('state'),))
+    if identity.get('config_sha256') != prerun_config_sha:
+        problems.append('identity.json names config %r, the given config_v3.json is %s' % (identity.get('config_sha256'), prerun_config_sha))
+    if verdict.get('state') != 'workers4_confirmed':
+        problems.append('prerun workers verdict %r, needed workers4_confirmed' % (verdict.get('state'),))
+    tested, launch = prerun_job.get('roots') or [], launch_roots.get('roots') or []
+    if [r.get('root_id') for r in tested] != [r.get('root_id') for r in launch]:
+        problems.append('roots differ in membership or order: tested %s, launch %s' % ([r.get('root_id') for r in tested], [r.get('root_id') for r in launch]))
+    else:
+        for t, l in zip(tested, launch):
+            for path in diff_paths(t, l):
+                if path == ALLOWED_ROOT_FIELD:
+                    allowed.append('%s: %s' % (t['root_id'], path))
+                else:
+                    problems.append('%s: root field %s differs between the prerun and the launch' % (t['root_id'], path))
+            if not SHA_RE.match(str((l.get('basis') or {}).get('sha256'))):
+                problems.append('%s: the launch basis SHA %r is not a signed full SHA-256' % (l.get('root_id'), (l.get('basis') or {}).get('sha256')))
+    for path in diff_paths(prerun_config, launch_config):
+        if path in ALLOWED_CONFIG_PATHS:
+            got = flatten(launch_config, '', {}).get(path)
+            if got != FROZEN_MARK:
+                problems.append('config %s: the launch side is %r, not the start-made mark' % (path, got))
+            else:
+                allowed.append('config %s' % path)
+        else:
+            problems.append('config %s differs between the prerun and the launch' % path)
+    return problems, allowed
+
+
+def main(argv=None):
+    ap = argparse.ArgumentParser()
+    for name in ('identity', 'verdict', 'prerun-config', 'prerun-job', 'launch-roots', 'launch-config'):
+        ap.add_argument('--' + name, nargs=2, metavar=('PATH', 'SHA256'), required=True)
+    ap.add_argument('--out', default=None)
+    a = ap.parse_args(argv)
+    try:
+        docs = {k: load(*getattr(a, k.replace('-', '_'))) for k in ('identity', 'verdict', 'prerun-config', 'prerun-job', 'launch-roots', 'launch-config')}
+    except (OSError, ValueError, InputError) as exc:
+        print(json.dumps({'kind': 'input_error', 'reason': str(exc)}, ensure_ascii=False))
+        return 3
+    problems, allowed = check(docs['identity'][0], docs['verdict'][0], docs['prerun-config'][0], docs['prerun-config'][1], docs['prerun-job'][0],
+                              docs['launch-roots'][0], docs['launch-config'][0])
+    result = {'schema': 'cl107-launch-vs-prerun-v1', 'passed': not problems, 'problems': problems, 'allowed_differences': allowed,
+              'inputs': {k: {'path': getattr(a, k.replace('-', '_'))[0], 'sha256': v[1]} for k, v in docs.items()},
+              'note': 'attach this result to the formal v3 approval material; a failure needs renewed assessment or a rerun of the affected test'}
+    data = (json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + '\n').encode('utf-8')
+    if a.out:
+        with open(a.out, 'xb') as fh:
+            fh.write(data)
+    sys.stdout.write(data.decode('utf-8'))
+    return 0 if not problems else 1
+
+
+if __name__ == '__main__':
+    sys.exit(main())
--- r4/job_prerun.py
+++ r5/job_prerun.py
@@ -27,6 +27,7 @@
 import hashlib
 import io
 import json
+import math
 import os
 import stat
 import subprocess
@@ -131,8 +132,11 @@
 
 
 def workers_verdict(p2, p4, resident_limit):
-    """The CL107 C.3 rule.  Either pass not valid (resident at the timing start >= the limit, or not the exact count in request
-    order) -> inconclusive.  Else samples/s(4) >= samples/s(2) and the workers-4 peak tree PSS <= M -> workers4_confirmed;
+    """The CL107 C.3 rule, with the r5 PSS validity gate (review P3).  Either pass not valid (resident at the timing start >= the
+    limit, or not the exact count in request order) -> inconclusive.  Either pass's PSS record not valid (pss['valid'] is not True:
+    a sampler exception, the thread not running up to stop(), incomplete > 0, or fewer samples than expected_min_samples =
+    max(3, floor(wall_s / interval) - 1)) -> inconclusive, with the reason.  Only with both passes and both PSS records valid:
+    samples/s(4) >= samples/s(2) and the workers-4 peak tree PSS <= M -> workers4_confirmed;
     otherwise workers4_not_confirmed (no fall back to 2: the user rules).  M = min(MemTotal, MemAvailable before the pass) / 2,
     compared as WK r2 does: over M is 2 x peak > min(...), in whole KiB.  A peak not read whole is not <= M."""
     reasons = []
@@ -142,6 +146,10 @@
             reasons.append('workers %s: %r of the file resident when the timing started (limit %s)' % (label, frac, resident_limit))
         if p.get('samples') != p.get('requested') or p.get('in_request_order') is not True:
             reasons.append('workers %s: %r of %r samples, in request order %r' % (label, p.get('samples'), p.get('requested'), p.get('in_request_order')))
+        pss = p.get('pss') or {}
+        if pss.get('valid') is not True:
+            reasons.append('workers %s: PSS sampling not valid (error %r, alive at stop %r, incomplete %r, samples %r of at least %r)' % (
+                label, pss.get('error'), pss.get('alive_at_stop'), pss.get('incomplete'), pss.get('samples'), pss.get('expected_min_samples')))
     base = {'resident_limit': resident_limit, 'order': 'workers 2 first, then 4: cache and order effects are not separated (WK r2 saw them strong)',
             'samples_per_s': {'2': p2.get('samples_per_s'), '4': p4.get('samples_per_s')},
             'peak_pss_kib': {'2': (p2.get('pss') or {}).get('peak_pss_kib'), '4': (p4.get('pss') or {}).get('peak_pss_kib')},
@@ -352,12 +360,35 @@
         rows = entry_samples.build_manifest(dataset, values['train_roots'])
         manifest = entry_samples.manifest_bytes(rows)
         membership = entry_samples.check_membership(rows, entry_samples.parse_manifest(frozen_manifest), values['train_roots'])
+        loader_record = self.loader_record(rt, values, dataset, entry_samples, train_entry)
         getattr(dataset, 'close_files', lambda: None)()
         build = {'samples': len(rows), 'manifest_sha256': sha_bytes(manifest), 'build_dataset_s': build_s, 'seeded': seeded,
                  'numpy_state_before_build': numpy_before, 'shuffle_calls': len(trace.calls), 'shuffle_problems': shuffle_problems,
                  'membership_problems': (list(membership) + list(shuffle_problems))[:50], 'load_num_workers_in_config': values['load_num_workers'],
+                 'loader_record': loader_record,
                  'note': 'no model was built (train_entry builds one before build_data: torch RNG only, not the numpy RNG the shuffle trace binds)'}
         return manifest, build
+
+    @staticmethod
+    def loader_record(rt, values, dataset, entry_samples, train_entry):
+        """r5 (review C1, P1(1)): what the formal loader would be, recorded only, no judgement.  Built as train_entry.py:687-693
+        builds it for a train run (seeded generator, IdentityTrackingDataset, build_loader with sample_indices None); never iterated,
+        so no worker starts and no record is read."""
+        def qual(cls):
+            return '%s.%s' % (cls.__module__, cls.__qualname__)
+        generator = rt.torch.Generator()
+        generator.manual_seed(values['seed'])
+        tracking = entry_samples.IdentityTrackingDataset(dataset)
+        loader = train_entry.build_loader(rt, values, tracking, None, generator)
+        cf = loader.collate_fn
+        collate = (qual(type(cf.__self__)) + '.' + cf.__name__) if hasattr(cf, '__self__') else getattr(cf, '__qualname__', repr(cf))
+        record = {'train_shuffle': values['train_shuffle'], 'sampler': qual(type(loader.sampler)), 'batch_sampler': qual(type(loader.batch_sampler)),
+                  'in_order': getattr(loader, 'in_order', None), 'torch_version': rt.torch.__version__, 'num_workers': loader.num_workers,
+                  'batch_size': loader.batch_size, 'dataset_mro': [qual(c) for c in type(dataset).__mro__],
+                  'tracking_mro': [qual(c) for c in type(tracking).__mro__], 'collate_fn': collate,
+                  'note': 'recorded only; no judgement is made from these values'}
+        del loader
+        return record
 
     # --- parent: the two passes ------------------------------------------------------------------------------------
     def throughput(self, identity):
@@ -390,7 +421,7 @@
                 run = job_repack.Job.loader_pass(stub, rid, {}, h5, keys, just_before)
             finally:
                 sampler.stop()
-            result = dict(run, workers=workers, pss=sampler.record(), meminfo=got.get('meminfo'), evict=evicted, resident_after_evict=after,
+            result = dict(run, workers=workers, pss=sampler.record(run.get('wall_s')), meminfo=got.get('meminfo'), evict=evicted, resident_after_evict=after,
                           requested=len(keys))
             write_new(os.path.join(self.out, 'throughput_w%d.json' % workers), json_bytes(result))
             self.log('loader_pass', **{k: result[k] for k in ('workers', 'samples', 'samples_per_s', 'wall_s', 'getitem_p50_s', 'getitem_p90_s', 'pss', 'meminfo')})
@@ -411,12 +442,16 @@
 
 class _PssSampler:
     """Peak PSS of this process tree (the job and its loader workers) every interval during the timed loop, by WK r2's
-    proc_tree / proc_kib; a sample with any member unreadable is counted as incomplete and not used for the peak."""
+    proc_tree / proc_kib; a sample with any member unreadable is counted as incomplete and not used for the peak.
+    CL107 r5 (review P3): any exception in the loop is recorded and ends the sampling (the thread never dies silently);
+    record(wall_s) states validity: no exception, the thread still running when stop() is called, incomplete == 0 and
+    samples >= expected_min_samples = max(3, floor(wall_s / interval) - 1).  An invalid record makes the verdict inconclusive."""
 
     def __init__(self, proc_tree, proc_kib, interval):
         self.proc_tree, self.proc_kib, self.interval = proc_tree, proc_kib, interval
         self.samples, self.incomplete, self.peak, self.peak_tree = 0, 0, None, None
         self.halt, self.thread = threading.Event(), None
+        self.error, self.alive_at_stop = None, None
 
     def sample(self):
         tree = self.proc_tree(os.getpid())
@@ -438,22 +473,30 @@
             self.incomplete += 1
 
     def loop(self):
-        while not self.halt.is_set():
-            self.sample()
-            self.halt.wait(self.interval)
+        try:
+            while not self.halt.is_set():
+                self.sample()
+                self.halt.wait(self.interval)
+        except BaseException as exc:  # recorded and the sampling ends; never a silent death
+            self.error = '%s: %s' % (type(exc).__name__, exc)
 
     def start(self):
         self.thread = threading.Thread(target=self.loop, daemon=True)
         self.thread.start()
 
     def stop(self):
+        self.alive_at_stop = self.thread is not None and self.thread.is_alive()
         self.halt.set()
         if self.thread is not None:
             self.thread.join()
 
-    def record(self):
+    def record(self, wall_s=None):
+        expected = None if wall_s is None else max(3, int(math.floor(wall_s / self.interval)) - 1)
+        valid = (self.error is None and self.alive_at_stop is True and self.incomplete == 0 and expected is not None and self.samples >= expected)
         return {'peak_pss_kib': self.peak, 'peak_tree_size': self.peak_tree, 'samples': self.samples, 'incomplete': self.incomplete,
-                'interval_s': self.interval, 'scope': 'process tree of the job during the timed loop, at the samples only'}
+                'interval_s': self.interval, 'error': self.error, 'alive_at_stop': self.alive_at_stop, 'wall_s': wall_s,
+                'expected_min_samples': expected, 'valid': valid,
+                'scope': 'process tree of the job during the timed loop, at the samples only'}
 
 
 def main(argv=None):
--- r4/make_addendum.py
+++ r5/make_addendum.py
@@ -25,6 +25,8 @@
 ROOTS_TABLE_REL = 'cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json'  # read for each root's original basis (原依据)
 ROOTS_TABLE_SHA = '8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67'  # T8_ROOTS_FINAL.json, what each done record binds
 OLD_MANIFEST_SHA = 'a5a28b884f8a0f97400a5a8ba7b73926266db347093617377c12929bf2772430'  # formal-s20261006-main sample_manifest.jsonl
+ORDER_ONLY_SHA = '5aa2b4b54a6b621d361b33bfddfae3cd2f29927fca5a45cd671376b444413543'  # the one shared precheck --order-only output (r5, review E3)
+ORDER_ONLY_ROWS = 705832
 EVIDENCE_GLOBS = ('cl104_repack/evidence/repack_status_pilot/read_*/attempt_*/files',
                   'cl104_repack/evidence/repack_status_rest/read_*/attempt_*/files')
 P = '/mnt/disk1/thsxw/unitraj_av2_v1'
@@ -164,7 +166,36 @@
     return done, verify_by_sha, committed, reserved
 
 
-def root_row(app_root, done, verify_by_sha, committed, reserved, original):
+def shared_order_only(evidences, want_sha):
+    """r5 (review E3): the one shared precheck --order-only output, checked once here (not twenty times): the latest evidence
+    directory holding job/order_only.jsonl, its SHA (already matched against FILE_NAME_MAP), the replay row (passed, 705,832 rows
+    each way, 0 mismatched) and the verdict row (order-only, passed).  Any failure stops the table."""
+    found = None
+    for ev in reversed(evidences):
+        hits = ev.by_suffix('/job/order_only.jsonl')
+        if hits:
+            found = dict(hits[0][1], remote=hits[0][0])
+            break
+    if found is None:
+        raise Stop('no job/order_only.jsonl in the evidence')
+    if found['sha256'] != want_sha:
+        raise Stop('order_only.jsonl %s SHA %s, bound %s' % (found['local'], found['sha256'], want_sha))
+    rows = read_json_lines(found['local'])
+    replay = [r for r in rows if r.get('kind') == 'order_replay']
+    verdict = [r for r in rows if r.get('kind') == 'verdict']
+    if len(replay) != 1 or len(verdict) != 1:
+        raise Stop('order_only.jsonl: %d replay rows and %d verdict rows' % (len(replay), len(verdict)))
+    rp, vd = replay[0], verdict[0]
+    if not (rp.get('passed') is True and rp.get('mismatched_rows') == 0
+            and rp.get('expected_rows') == rp.get('manifest_rows') == rp.get('replay_rows') == ORDER_ONLY_ROWS
+            and vd.get('passed') is True and vd.get('mode') == 'order-only'):
+        raise Stop('order_only.jsonl does not show a passed %d-row replay with 0 mismatches: %r %r' % (ORDER_ONLY_ROWS, rp, vd))
+    return {'path': rel(found['local']), 'sha256': found['sha256'], 'server_path': found['remote'], 'replay_rows': rp.get('replay_rows'),
+            'mismatched_rows': rp.get('mismatched_rows'), 'seed': rp.get('seed'), 'passed': True,
+            'note': '一次共享结果：剩余阶段预检时运行一次 --order-only，只读原始 file_list；各根 done 的 order_only_same_inputs 都是它的副本（0007 来自 pilot 预检，字节相同）'}
+
+
+def root_row(app_root, done, verify_by_sha, committed, reserved, original, shared_sha):
     rid = app_root['root_id']
     base = {'root_id': rid, 'h_count': app_root['h_count'], 'old_h5_sha256_application_v2': app_root['artifact_sha256'], 'original_basis': original}
     if rid not in done:
@@ -194,6 +225,18 @@
     if len(summary) != 1 or len(verdict) != 1:
         raise Stop('%s: verify output has %d summary rows and %d verdict rows' % (rid, len(summary), len(verdict)))
     s, vd = summary[0], verdict[0]
+    bad = []  # r5 (review E3): evidence_valid, required of every filled root; any failure stops the table
+    if s.get('passed') is not True or vd.get('passed') is not True:
+        bad.append('summary passed %r, verdict passed %r' % (s.get('passed'), vd.get('passed')))
+    if s.get('problem_count') != 0:
+        bad.append('problem_count %r' % (s.get('problem_count'),))
+    if vd.get('root') != rid or vd.get('mode') != 'root':
+        bad.append('verdict root %r mode %r' % (vd.get('root'), vd.get('mode')))
+    oo_sha = (d.get('order_only_same_inputs') or {}).get('output_sha256')
+    if oo_sha != shared_sha:
+        bad.append('order_only_same_inputs output %r is not the shared order-only result %s' % (oo_sha, shared_sha))
+    if bad:
+        raise Stop('%s: evidence not valid: %s' % (rid, '; '.join(bad)))
     if s['old_h5_sha256'] != app_root['artifact_sha256']:
         raise Stop('%s: old 0.h5 SHA %s differs from application v2 artifact_sha256 %s' % (rid, s['old_h5_sha256'], app_root['artifact_sha256']))
     if s.get('samples') != app_root['h_count']:
@@ -209,7 +252,7 @@
     oo = d.get('order_only_same_inputs') or {}
     occ = d.get('occupancy_close') or {}
     drift = s.get('small_data_drift') or {}
-    return dict(base, status='filled',
+    return dict(base, status='filled', evidence_valid=True,
                 old_h5_sha256=s['old_h5_sha256'], new_h5_sha256=s['new_h5_sha256'],
                 old_file_list_sha256=s.get('old_file_list_sha256'), new_file_list_sha256=s.get('new_file_list_sha256'),
                 new_h5_dir=new_dir, new_train_data_path='data/%s/h5_trainorder' % rid,
@@ -237,7 +280,11 @@
     out = ['# 冻结等价表（由 make_addendum.py 生成，草稿，不是验收）', '',
            '生成依据：application v2 `%s`（%s）；证据目录 %d 个，见 EQUIVALENCE_TABLE.json 的 `sources`。已填 %d 根，待填 %d 根。' % (
                doc['application']['path'], doc['application']['sha256'], len(doc['sources']), doc['counts']['filled'], doc['counts']['pending']), '',
-           '| # | root_id | h_count | 旧 0.h5 SHA | 新 0.h5 SHA | 旧 file_list SHA | 新 file_list SHA | verify passed / problems | 同输入 order-only | small drift count / max / p99 / median (MiB) | u_before / u_after close | committed 字节 | 账本 artifact_id / token | 原依据（v2 根表 basis） |',
+           '`evidence_complete` = %s：只表示证据齐全；每根都通过了 evidence_valid（不通过就不生成表）。签字与预跑是否就绪另计。' % doc['evidence_complete'], '',
+           '共享 order-only（只核一次）：`%s`（`%s`），重放 %s 行，%s 处不一致。%s' % (
+               doc['shared_order_only']['path'], doc['shared_order_only']['sha256'], doc['shared_order_only']['replay_rows'],
+               doc['shared_order_only']['mismatched_rows'], doc['shared_order_only']['note']), '',
+           '| # | root_id | h_count | 旧 0.h5 SHA | 新 0.h5 SHA | 旧 file_list SHA | 新 file_list SHA | verify passed / problems | 同输入 order-only（一次共享结果的副本） | small drift count / max / p99 / median (MiB) | u_before / u_after close | committed 字节 | 账本 artifact_id / token | 原依据（v2 根表 basis） |',
            '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
     for i, r in enumerate(doc['roots']):
         o = r['original_basis']
@@ -264,7 +311,7 @@
     return '\n'.join(out).encode('utf-8')
 
 
-def build(evidence_dirs, application, application_sha, roots_table, roots_sha):
+def build(evidence_dirs, application, application_sha, roots_table, roots_sha, order_only_sha=ORDER_ONLY_SHA):
     app_roots = application_roots(application, application_sha)
     originals = original_bases(roots_table, roots_sha)
     missing = [r['root_id'] for r in app_roots if r['root_id'] not in originals]
@@ -276,7 +323,8 @@
     extra = sorted(set(done) - known)
     if extra:
         raise Stop('done records for roots outside application v2: %s' % extra)
-    rows = [root_row(r, done, verify_by_sha, committed, reserved, originals[r['root_id']]) for r in app_roots]
+    shared = shared_order_only(evidences, order_only_sha)
+    rows = [root_row(r, done, verify_by_sha, committed, reserved, originals[r['root_id']], shared['sha256']) for r in app_roots]
     filled = sum(r['status'] == 'filled' for r in rows)
     return {'schema': SCHEMA, 'notice': '草稿：只汇总证据，不是验收；待填项不猜', 'pending_marker': PENDING,
             'application': {'path': rel(application), 'sha256': application_sha},
@@ -284,7 +332,9 @@
             'original_basis_source': {'path': rel(roots_table), 'sha256': roots_sha},
             'sources': [{'files_dir': rel(e.dir), 'file_name_map_sha256': e.map_sha, 'entries': len(e.map)} for e in evidences],
             'counts': {'roots': len(rows), 'filled': filled, 'pending': len(rows) - filled},
-            'v3_freezable': filled == len(rows),
+            'evidence_complete': filled == len(rows),
+            'evidence_complete_meaning': 'only that every root has its evidence; each filled root passed evidence_valid or no table is written; signature and prerun readiness are separate',
+            'shared_order_only': shared,
             'roots': rows}
 
 
@@ -302,18 +352,19 @@
     ap.add_argument('--application-sha', default=APPLICATION_SHA)
     ap.add_argument('--roots-table', default=os.path.join(T5, ROOTS_TABLE_REL))
     ap.add_argument('--roots-sha', default=ROOTS_TABLE_SHA)
+    ap.add_argument('--order-only-sha', default=ORDER_ONLY_SHA)
     ap.add_argument('--out', default=HERE)
     a = ap.parse_args(argv)
     dirs = a.evidence if a.evidence is not None else default_evidence()
     try:
-        doc = build(dirs, a.application, a.application_sha, a.roots_table, a.roots_sha)
+        doc = build(dirs, a.application, a.application_sha, a.roots_table, a.roots_sha, a.order_only_sha)
     except Stop as exc:
         print(json.dumps({'kind': 'stopped', 'reason': str(exc)}, ensure_ascii=False))
         return 3
     data = (json.dumps(doc, ensure_ascii=False, indent=1, sort_keys=True) + '\n').encode('utf-8')
     write_new_or_replace(os.path.join(a.out, 'EQUIVALENCE_TABLE.json'), data)
     write_new_or_replace(os.path.join(a.out, 'EQUIVALENCE_TABLE.md'), markdown(doc))
-    print(json.dumps({'kind': 'written', 'filled': doc['counts']['filled'], 'pending': doc['counts']['pending'], 'v3_freezable': doc['v3_freezable'],
+    print(json.dumps({'kind': 'written', 'filled': doc['counts']['filled'], 'pending': doc['counts']['pending'], 'evidence_complete': doc['evidence_complete'],
                       'table_sha256': hashlib.sha256(data).hexdigest()}, ensure_ascii=False))
     return 0
 
--- r4/run_formal_v3.py
+++ r5/run_formal_v3.py
@@ -42,7 +42,7 @@
 TEMPLATE_REL = TOOL_REL + '/rev10/RUN_CONFIG_TEMPLATE_v2.json'
 T8_REL = 'cl98_server_test_d0_tools/tpack_t8r2'
 ROOTS_REL = 'cl107_formal_v3/T8_ROOTS_V3.json'  # CL107 ruling B.2 a; T8_ROOTS_FINAL.json stays as it is
-ROOTS_SHA = '8aca303bca76093ddeffdb66c12d803067619b3658ea69fc2ff298db549e78f5'  # filled by make_run_formal_v3.py from the current table
+ROOTS_SHA = '2167f64ac4dd05f3af9f2a625a8a77cbf7d99973a35a8d031e39adc75530f15c'  # filled by make_run_formal_v3.py from the current table
 ENTRIES_REL = 'cl98_server_test_d0_tools/tpack_t7r1/APPROVED_ENVIRONMENT_EXCEPTIONS.json'
 ENTRIES_SHA = '6660749d44be988cb0a89cb1f3d0b74a0386836864d40c3bd935d0be4aa058b0'
 T1R2 = 'cl98_server_test_d0_tools/route_a/evidence/t0t1_r2/offline_judge_01'
--- r4/run_prerun_start.py
+++ r5/run_prerun_start.py
@@ -24,7 +24,7 @@
 import make_config_diff_v3 as D  # noqa: E402
 
 APPROVAL_LINE = '批准 CL107：重排后预跑作业脱离启动'
-EXPECTED_STDIN_SHA = 'ee70489a9b3f01a1c2030b5baa15ab8053d0ff41b7ca71b98ce99a6a6357d79d'  # written by set_prerun_sha.py; changes whenever T8_ROOTS_V3.json changes
+EXPECTED_STDIN_SHA = '19ccb000d106574ea36c96ccb05bae7b69ddc17aa04c0077f33147155e957ca6'  # written by set_prerun_sha.py; changes whenever T8_ROOTS_V3.json changes
 MIB, GIB = 1 << 20, 1 << 30
 P = '/mnt/disk1/thsxw/unitraj_av2_v1'
 PATHS = {'interpreter': P + '/env/miniforge3/envs/unitraj_cu128/bin/python', 'deploy_dir': P + '/code/task_CL107_prerun_s01',
--- r4/tests/test_cl107.py
+++ r5/tests/test_cl107.py
@@ -27,9 +27,16 @@
     return sha(('old-h5-' + rid).encode())
 
 
+ORDER_ONLY_BYTES = (json.dumps({'expected_rows': M.ORDER_ONLY_ROWS, 'first_mismatches': [], 'kind': 'order_replay', 'manifest_rows': M.ORDER_ONLY_ROWS,
+                                'mismatched_rows': 0, 'passed': True, 'replay_rows': M.ORDER_ONLY_ROWS, 'seed': 20261006}) + '\n'
+                    + json.dumps({'kind': 'verdict', 'mode': 'order-only', 'root': None, 'passed': True}) + '\n').encode()
+
+
 class Fixture:
-    def __init__(self, base, with_evidence=('train-s02-batch-0001-autobot-full', 'train-s02-batch-0002-autobot-full'), app_override=None):
+    def __init__(self, base, with_evidence=('train-s02-batch-0001-autobot-full', 'train-s02-batch-0002-autobot-full'), app_override=None,
+                 verify_fail=None, order_only_sha=None):
         self.base = base
+        self.oo_sha = order_only_sha or sha(ORDER_ONLY_BYTES)
         lines = ['# fixture application', '', '| 子字段 | 最终值 |', '|---|---|']
         for i, (rid, n) in enumerate(ROOTS):
             a = (app_override or {}).get(rid, old_sha(rid))
@@ -52,20 +59,21 @@
                 continue
             token, new = 'tok%d' % k, sha(('new-h5-' + rid).encode())
             verify = [{'root_id': rid, 'old_h5_sha256': old_sha(rid), 'new_h5_sha256': new, 'old_file_list_sha256': sha(b'ofl' + rid.encode()),
-                       'new_file_list_sha256': sha(b'nfl' + rid.encode()), 'passed': True, 'problem_count': 0, 'problems': [], 'samples': n,
-                       'hdf5_version': '2.0.0', 'small_data_drift': {'count': 10, 'max_mib': 2.5, 'p99_mib': 1.25, 'median_mib': 0.0}},
-                      {'kind': 'verdict', 'mode': 'root', 'root': rid, 'passed': True}]
+                       'new_file_list_sha256': sha(b'nfl' + rid.encode()), 'passed': rid != verify_fail, 'problem_count': 0 if rid != verify_fail else 1,
+                       'problems': [], 'samples': n, 'hdf5_version': '2.0.0', 'small_data_drift': {'count': 10, 'max_mib': 2.5, 'p99_mib': 1.25, 'median_mib': 0.0}},
+                      {'kind': 'verdict', 'mode': 'root', 'root': rid, 'passed': rid != verify_fail}]
             vb = ''.join(json.dumps(r) + '\n' for r in verify).encode()
             done = {'root_id': rid, 'token': token, 'actual_bytes': 1000 + k, 'ledger': 'COMMITTED (space only, not data acceptance)',
                     'roots_table_sha256': M.ROOTS_TABLE_SHA, 'manifest_sha256': M.OLD_MANIFEST_SHA, 'repack': {'new_h5_sha256': new},
                     'occupancy_close': {'u_before_close': 900, 'u_after_close': 900}, 'verify': {'output_sha256': sha(vb), 'passed': True},
-                    'order_only_same_inputs': {'passed': True, 'returncode': 0, 'output_sha256': 'ab' * 32}}
+                    'order_only_same_inputs': {'passed': True, 'returncode': 0, 'output_sha256': sha(ORDER_ONLY_BYTES)}}
             db = json.dumps(done).encode()
             self.put(fmap, P + '/runtime/task_CL106_repack/done/%s.json' % rid, 'd%d_%s.json' % (k, rid), db)
             self.put(fmap, P + '/runtime/task_CL106_repack/verify/%s.jsonl' % rid, 'v%d_%s.jsonl' % (k, rid), vb)
             rows.append({'kind': 'committed', 'root_id': rid, 'token': token,
                          'result': {'artifact_id': 'art%d' % k, 'committed_bytes': 1000 + k, 'path': P + '/data/h5_trainorder/' + rid, 'token': token}})
         self.put(fmap, P + '/code/job/rows.jsonl', 'rows.jsonl', ''.join(json.dumps(r) + '\n' for r in rows).encode())
+        self.put(fmap, P + '/code/job/order_only.jsonl', 'order_only.jsonl', ORDER_ONLY_BYTES)
         with open(os.path.join(self.files, 'FILE_NAME_MAP.json'), 'wb') as fh:
             fh.write(json.dumps(fmap).encode())
 
@@ -78,7 +86,7 @@
         out = io.StringIO()
         with redirect_stdout(out):
             rc = M.main(['--evidence', self.files, '--application', self.app, '--application-sha', self.app_sha,
-                         '--roots-table', self.roots_table, '--roots-sha', self.roots_sha, '--out', self.base])
+                         '--roots-table', self.roots_table, '--roots-sha', self.roots_sha, '--order-only-sha', self.oo_sha, '--out', self.base])
         return rc, out.getvalue()
 
     def table(self):
@@ -97,7 +105,8 @@
         self.assertEqual(rc, 0, out)
         doc = f.table()
         self.assertEqual(doc['counts'], {'roots': 2, 'filled': 2, 'pending': 0})
-        self.assertTrue(doc['v3_freezable'])
+        self.assertTrue(doc['evidence_complete'])
+        self.assertEqual(doc['shared_order_only']['sha256'], sha(ORDER_ONLY_BYTES))
         r = doc['roots'][1]
         self.assertEqual((r['root_id'], r['h_count'], r['old_h5_sha256'], r['ledger_artifact_id'], r['ledger_token']), (ROOTS[1][0], 2, old_sha(ROOTS[1][0]), 'art1', 'tok1'))
         self.assertEqual((r['verify_passed'], r['verify_problem_count'], r['order_only_same_inputs_passed']), (True, 0, True))
@@ -123,12 +132,34 @@
         self.assertEqual(rc, 0, out)
         doc = f.table()
         self.assertEqual(doc['counts'], {'roots': 2, 'filled': 1, 'pending': 1})
-        self.assertFalse(doc['v3_freezable'])
+        self.assertFalse(doc['evidence_complete'])
         r = doc['roots'][1]
         self.assertEqual(r['status'], '待填')
         self.assertNotIn('new_h5_sha256', r)
         self.assertTrue(r['pending_reason'])
         self.assertEqual(r['original_basis']['path'], '/fixture/%s/BASIS.json' % ROOTS[1][0])  # 原依据 is written for a 待填 root too
+
+
+class TestAddendumE3(unittest.TestCase):
+    """r5 E3: complete evidence with one failed verify stops; the shared order-only SHA not the bound one stops."""
+
+    def setUp(self):
+        self.tmp = tempfile.TemporaryDirectory()
+        self.addCleanup(self.tmp.cleanup)
+
+    def test_complete_evidence_with_failed_verify_stops(self):
+        f = Fixture(self.tmp.name, verify_fail=ROOTS[1][0])
+        rc, out = f.run()
+        self.assertEqual(rc, 3, out)
+        self.assertIn('evidence not valid', out)
+        self.assertFalse(os.path.exists(os.path.join(self.tmp.name, 'EQUIVALENCE_TABLE.json')))
+
+    def test_order_only_sha_mismatch_stops(self):
+        f = Fixture(self.tmp.name, order_only_sha='cd' * 32)
+        rc, out = f.run()
+        self.assertEqual(rc, 3, out)
+        self.assertIn('order_only.jsonl', out)
+        self.assertFalse(os.path.exists(os.path.join(self.tmp.name, 'EQUIVALENCE_TABLE.json')))
 
 
 import copy  # noqa: E402
@@ -210,9 +241,62 @@
         self.assertEqual(out['result']['new_rows'], 5)
 
 
-def one_pass(sps, peak_kib=1000, m_twice_kib=10000, resident=0.0, samples=20000):
+def one_pass(sps, peak_kib=1000, m_twice_kib=10000, resident=0.0, samples=20000, pss=None):
     return {'samples_per_s': sps, 'samples': samples, 'requested': 20000, 'in_request_order': True, 'resident_at_start': {'fraction': resident},
-            'pss': {'peak_pss_kib': peak_kib}, 'meminfo': {'m_twice_kib': m_twice_kib}}
+            'pss': pss if pss is not None else {'peak_pss_kib': peak_kib, 'valid': True}, 'meminfo': {'m_twice_kib': m_twice_kib}}
+
+
+def sampled(proc_tree, proc_kib, run_s=0.4, wall_s=0.1, interval=0.02):
+    """A real _PssSampler run for run_s seconds; its record for a timed loop of wall_s seconds."""
+    import time as _t
+    s = J._PssSampler(proc_tree, proc_kib, interval)
+    s.start()
+    _t.sleep(run_s)
+    s.stop()
+    return s.record(wall_s)
+
+
+GOOD_TREE, GOOD_KIB = (lambda pid: [pid]), (lambda pid, path, name: 1000)
+
+
+class TestPssValidity(unittest.TestCase):
+    """r5 P3: a sampler exception, incomplete > 0, or too few samples -> inconclusive; both valid -> the old rule decides."""
+
+    def test_sampler_exception_inconclusive(self):
+        def broken(pid):
+            raise RuntimeError('proc gone')
+        bad = sampled(broken, GOOD_KIB)
+        self.assertFalse(bad['valid'])
+        self.assertIn('proc gone', bad['error'])
+        v = J.workers_verdict(one_pass(150.0, pss=sampled(GOOD_TREE, GOOD_KIB)), one_pass(200.0, pss=bad), 0.10)
+        self.assertEqual(v['state'], 'inconclusive')
+        self.assertTrue(any('PSS sampling not valid' in r for r in v['reasons']))
+
+    def test_incomplete_inconclusive(self):
+        calls = []
+
+        def flaky(pid, path, name):
+            calls.append(1)
+            return None if len(calls) % 3 == 0 else 1000
+        bad = sampled(GOOD_TREE, flaky)
+        self.assertGreater(bad['incomplete'], 0)
+        self.assertEqual(J.workers_verdict(one_pass(150.0, pss=bad), one_pass(200.0, pss=sampled(GOOD_TREE, GOOD_KIB)), 0.10)['state'], 'inconclusive')
+
+    def test_too_few_samples_inconclusive(self):
+        bad = sampled(GOOD_TREE, GOOD_KIB, run_s=0.1, wall_s=10.0)
+        self.assertLess(bad['samples'], bad['expected_min_samples'])
+        self.assertFalse(bad['valid'])
+        self.assertEqual(J.workers_verdict(one_pass(150.0, pss=sampled(GOOD_TREE, GOOD_KIB)), one_pass(200.0, pss=bad), 0.10)['state'], 'inconclusive')
+
+    def test_both_valid_rule_met_confirmed(self):
+        p2, p4 = sampled(GOOD_TREE, GOOD_KIB), sampled(GOOD_TREE, GOOD_KIB)
+        self.assertTrue(p2['valid'] and p4['valid'], (p2, p4))
+        self.assertEqual(J.workers_verdict(one_pass(150.0, pss=p2), one_pass(160.0, pss=p4), 0.10)['state'], 'workers4_confirmed')
+
+    def test_both_valid_four_slower_not_confirmed(self):
+        p2, p4 = sampled(GOOD_TREE, GOOD_KIB), sampled(GOOD_TREE, GOOD_KIB)
+        self.assertTrue(p2['valid'] and p4['valid'], (p2, p4))
+        self.assertEqual(J.workers_verdict(one_pass(150.0, pss=p2), one_pass(140.0, pss=p4), 0.10)['state'], 'workers4_not_confirmed')
 
 
 class TestWorkersVerdict(unittest.TestCase):
@@ -235,5 +319,70 @@
         self.assertEqual(J.workers_verdict(one_pass(150.0), one_pass(200.0, resident=0.10), 0.10)['state'], 'inconclusive')
 
 
+import check_launch_vs_prerun as L  # noqa: E402
+
+
+class TestLaunchVsPrerun(unittest.TestCase):
+    """r5 P4: only the allowed differences -> pass; an artifact SHA differs, workers differ, or the prerun verdict is inconclusive -> fail."""
+
+    def setUp(self):
+        self.tmp = tempfile.TemporaryDirectory()
+        self.addCleanup(self.tmp.cleanup)
+        roots = [{'root_id': rid, 'artifact_sha256': sha(b'new' + rid.encode()), 'file_list_sha256': sha(b'fl' + rid.encode()), 'h_count': n,
+                  'basis': {'path': '/frozen/ADDENDUM_SIGNED.md', 'sha256': '__CL107_PENDING_USER_SIGNATURE__'}} for rid, n in ROOTS]
+        self.job = {'roots': roots}
+        self.launch_roots = {'roots': [dict(r, basis={'path': '/frozen/ADDENDUM_SIGNED.md', 'sha256': 'ab' * 32}) for r in copy.deepcopy(roots)]}
+        fields = {'load_num_workers': 4, 'train_shuffle': False, 'seed': 20261006,
+                  'train_roots': [{'root_id': r['root_id'], 'artifact_sha256': r['artifact_sha256']} for r in roots],
+                  'frozen_h_manifest': {'path': '/f/m.jsonl', 'sha256': '11' * 32}, 'frozen_root_record': {'path': '/f/r.json', 'sha256': '22' * 32}}
+        self.prerun_config = {'schema': 'x', 'fields': {k: {'value': v} for k, v in fields.items()}}
+        self.launch_config = copy.deepcopy(self.prerun_config)
+        for name in ('frozen_h_manifest', 'frozen_root_record'):
+            self.launch_config['fields'][name]['value']['sha256'] = L.FROZEN_MARK
+        self.config_sha = '33' * 32
+        self.identity = {'state': 'identity_passed', 'config_sha256': self.config_sha}
+        self.verdict = {'state': 'workers4_confirmed'}
+
+    def run_check(self):
+        return L.check(self.identity, self.verdict, self.prerun_config, self.config_sha, self.job, self.launch_roots, self.launch_config)
+
+    def test_only_allowed_differences_pass(self):
+        problems, allowed = self.run_check()
+        self.assertEqual(problems, [])
+        self.assertEqual(len(allowed), len(ROOTS) + 2)
+        files = {}  # the same through main(): every input by path and SHA
+        for name, doc in (('identity', self.identity), ('verdict', self.verdict), ('prerun-config', self.prerun_config), ('prerun-job', self.job),
+                          ('launch-roots', self.launch_roots), ('launch-config', self.launch_config)):
+            p = os.path.join(self.tmp.name, name + '.json')
+            data = json.dumps(doc).encode()
+            with open(p, 'wb') as fh:
+                fh.write(data)
+            files[name] = (p, sha(data))
+        identity = dict(self.identity, config_sha256=files['prerun-config'][1])
+        with open(files['identity'][0], 'wb') as fh:
+            fh.write(json.dumps(identity).encode())
+        files['identity'] = (files['identity'][0], M.sha_file(files['identity'][0]))
+        argv = sum((['--' + k, p, s] for k, (p, s) in files.items()), [])
+        out = io.StringIO()
+        with redirect_stdout(out):
+            rc = L.main(argv)
+        self.assertEqual(rc, 0, out.getvalue())
+
+    def test_artifact_sha_differs_fails(self):
+        self.launch_roots['roots'][1]['artifact_sha256'] = 'ee' * 32
+        problems, _ = self.run_check()
+        self.assertTrue(any('artifact_sha256' in p for p in problems), problems)
+
+    def test_workers_differ_fails(self):
+        self.launch_config['fields']['load_num_workers']['value'] = 2
+        problems, _ = self.run_check()
+        self.assertTrue(any('load_num_workers' in p for p in problems), problems)
+
+    def test_prerun_inconclusive_fails(self):
+        self.verdict = {'state': 'inconclusive'}
+        problems, _ = self.run_check()
+        self.assertTrue(any('workers4_confirmed' in p for p in problems), problems)
+
+
 if __name__ == '__main__':
     unittest.main()
--- r4/test_results/WSL_TESTS_CL107_r5.txt
+++ r5/test_results/WSL_TESTS_CL107_r5.txt
@@ -0,0 +1,27 @@
+numpy 1.21.5 h5py 3.6.0 hdf5 1.10.7
+== r5 P3 + E3 tests, and original items 1-4
+test_complete_evidence_with_failed_verify_stops (tests.test_cl107.TestAddendumE3) ... ok
+test_order_only_sha_mismatch_stops (tests.test_cl107.TestAddendumE3) ... ok
+test_other_config_field_fails (tests.test_cl107.TestConfigV3Diff) ... ok
+test_root_count_or_launch_field_fails (tests.test_cl107.TestConfigV3Diff) ... ok
+test_v3_diff_only_allowed_fields (tests.test_cl107.TestConfigV3Diff) ... ok
+test_fixture_evidence_makes_table (tests.test_cl107.TestMakeAddendum) ... ok
+test_old_sha_differs_from_v2_stops (tests.test_cl107.TestMakeAddendum) ... ok
+test_root_without_evidence_is_pending (tests.test_cl107.TestMakeAddendum) ... ok
+test_missing_row_mismatch (tests.test_cl107.TestPrerunIdentity) ... ok
+test_same_sequence_passes (tests.test_cl107.TestPrerunIdentity) ... ok
+test_swapped_rows_mismatch (tests.test_cl107.TestPrerunIdentity) ... ok
+test_both_valid_four_slower_not_confirmed (tests.test_cl107.TestPssValidity) ... ok
+test_both_valid_rule_met_confirmed (tests.test_cl107.TestPssValidity) ... ok
+test_incomplete_inconclusive (tests.test_cl107.TestPssValidity) ... ok
+test_sampler_exception_inconclusive (tests.test_cl107.TestPssValidity) ... ok
+test_too_few_samples_inconclusive (tests.test_cl107.TestPssValidity) ... ok
+test_equal_is_confirmed (tests.test_cl107.TestWorkersVerdict) ... ok
+test_faster_but_over_m_not_confirmed (tests.test_cl107.TestWorkersVerdict) ... ok
+test_resident_at_limit_inconclusive (tests.test_cl107.TestWorkersVerdict) ... ok
+test_slower_not_confirmed (tests.test_cl107.TestWorkersVerdict) ... ok
+
+----------------------------------------------------------------------
+Ran 20 tests in 4.824s
+
+OK
--- r4/test_results/WSL_TESTS_CL107_r5b.txt
+++ r5/test_results/WSL_TESTS_CL107_r5b.txt
@@ -0,0 +1,31 @@
+numpy 1.21.5 h5py 3.6.0 hdf5 1.10.7
+== r5 P3 + E3 tests, and original items 1-4
+test_complete_evidence_with_failed_verify_stops (tests.test_cl107.TestAddendumE3) ... ok
+test_order_only_sha_mismatch_stops (tests.test_cl107.TestAddendumE3) ... ok
+test_other_config_field_fails (tests.test_cl107.TestConfigV3Diff) ... ok
+test_root_count_or_launch_field_fails (tests.test_cl107.TestConfigV3Diff) ... ok
+test_v3_diff_only_allowed_fields (tests.test_cl107.TestConfigV3Diff) ... ok
+test_artifact_sha_differs_fails (tests.test_cl107.TestLaunchVsPrerun) ... ok
+test_only_allowed_differences_pass (tests.test_cl107.TestLaunchVsPrerun) ... ok
+test_prerun_inconclusive_fails (tests.test_cl107.TestLaunchVsPrerun) ... ok
+test_workers_differ_fails (tests.test_cl107.TestLaunchVsPrerun) ... ok
+test_fixture_evidence_makes_table (tests.test_cl107.TestMakeAddendum) ... ok
+test_old_sha_differs_from_v2_stops (tests.test_cl107.TestMakeAddendum) ... ok
+test_root_without_evidence_is_pending (tests.test_cl107.TestMakeAddendum) ... ok
+test_missing_row_mismatch (tests.test_cl107.TestPrerunIdentity) ... ok
+test_same_sequence_passes (tests.test_cl107.TestPrerunIdentity) ... ok
+test_swapped_rows_mismatch (tests.test_cl107.TestPrerunIdentity) ... ok
+test_both_valid_four_slower_not_confirmed (tests.test_cl107.TestPssValidity) ... ok
+test_both_valid_rule_met_confirmed (tests.test_cl107.TestPssValidity) ... ok
+test_incomplete_inconclusive (tests.test_cl107.TestPssValidity) ... ok
+test_sampler_exception_inconclusive (tests.test_cl107.TestPssValidity) ... ok
+test_too_few_samples_inconclusive (tests.test_cl107.TestPssValidity) ... ok
+test_equal_is_confirmed (tests.test_cl107.TestWorkersVerdict) ... ok
+test_faster_but_over_m_not_confirmed (tests.test_cl107.TestWorkersVerdict) ... ok
+test_resident_at_limit_inconclusive (tests.test_cl107.TestWorkersVerdict) ... ok
+test_slower_not_confirmed (tests.test_cl107.TestWorkersVerdict) ... ok
+
+----------------------------------------------------------------------
+Ran 24 tests in 4.269s
+
+OK
```

## 3. Files after revision (full text)

### 3.1. `cl107_formal_v3/job_prerun.py` (full text, SHA-256 3e88496956a23ac00dc2903b571f9b6f3d28c96ce5115f7542579ce9bbbf7009)

```python
#!/usr/bin/env python3
"""CL107 part C: the prerun job before the formal v3 start.  Data identity of the v3 config, then workers 2 and 4 on one root.
No model, no optimizer, no GPU (CUDA_VISIBLE_DEVICES='' from the start), no ledger call, no reservation.

argv: job_prerun.py JOB_DIR            the job (parent)
      job_prerun.py JOB_DIR identity   the identity step, run by the parent as its own process so the throughput passes are
                                       measured in a process that never held the full dataset
Writes only: JOB_DIR/{rows.jsonl, terminal.json, identity.stdout, identity.stderr} and <write_domain>/prerun/{config_v3.json,
frozen_summary.json, identity.json, throughput_w2.json, throughput_w4.json, workers_verdict.json}, each created exclusively.
Deletes nothing, signals nothing.  Takes flock(LOCK_EX|LOCK_NB) on the repack write domain's repack.process.lock for its life.

Everything that decides is the original code, deployed byte for byte and checked by SHA:
* frozen manifest and root record: read_frozen() of remote_formal_start.py with its helpers (definitions taken by ast and run
  here, nothing else of that file runs); the config: run_config() of job_formal.py the same way, over the v3 payload;
* the data read: rev10 entry_config.resolve, train_entry.load_runtime / check_bound_sources / check_read_layout /
  resolve_model_config, entry_determinism seeding and shuffle trace, rt.build_dataset, entry_samples.build_manifest and
  manifest_bytes (the functions train_entry uses for sample_manifest.jsonl), entry_samples.check_membership;
* the identity compare: compare_manifest_identity.main() (CL104, 93cae7ff), the new manifest handed over in memory;
* the throughput pass: job_repack.Job.loader_pass / evict / manifest_keys and resident_fraction (CL106r2, 2b177d61);
* the memory reading: proc_tree / proc_kib of tpack_wk_r2/job_rb.py and meminfo() of tpack_wk_r2/job_wk.py (M rule).
Terminal states: stopped_env, stopped_files, stopped_precondition, stopped_locked, stopped_frozen, stopped_config,
identity_mismatch, stopped_membership, workers4_confirmed, workers4_not_confirmed, inconclusive, error."""
import ast
import base64
import contextlib
import gc
import hashlib
import io
import json
import math
import os
import stat
import subprocess
import sys
import threading
import time
from fractions import Fraction

NEW_MARK = '<new manifest in memory>'
FROZEN_SHA_FIELDS = ('frozen_h_manifest', 'frozen_root_record')
EXTRACT = {
    'remote_formal_start.py': ('KIB', 'TEXT_CAP', 'Refused', 'check_components', 'guard', 'bounded_read', 'sha', '_Anything', '_KeysOnly',
                               'file_list_rows', 'canonical_row', 'read_frozen'),
    'job_formal.py': ('run_config',),
    'job_rb.py': ('KIB', 'TEXT_CAP', 'proc_stat_ppid', 'proc_tree', 'proc_kib'),
    'job_wk.py': ('KIB', 'TEXT_CAP', 'Refused', 'check_components', 'guard', 'read_to_end', 'meminfo'),
}


class Stop(Exception):
    def __init__(self, state, **detail):
        Exception.__init__(self, state)
        self.state, self.detail = state, detail


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(obj):
    return (json.dumps(obj, sort_keys=True, indent=1, ensure_ascii=False, default=repr) + '\n').encode('utf-8')


def write_new(path, data):
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o444)
    try:
        done = 0
        while done < len(data):
            done += os.write(fd, data[done:])
        os.fsync(fd)
    finally:
        os.close(fd)
    return sha_bytes(data)


def read_bytes(path):
    with open(path, 'rb') as fh:
        return fh.read()


def extract(path, names, ns):
    """Only the named top-level definitions of a bound file, in file order, run in `ns`; every name must be found once."""
    tree = ast.parse(read_bytes(path).decode('utf-8'))
    nodes, found = [], []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in names:
            nodes.append(node)
            found.append(node.name)
        elif isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) and node.targets[0].id in names:
            nodes.append(node)
            found.append(node.targets[0].id)
    if sorted(found) != sorted(names):
        raise RuntimeError('%s: found %s, wanted %s' % (path, sorted(found), sorted(names)))
    exec(compile(ast.Module(nodes, []), path, 'exec'), ns)
    return ns


# ------------------------------------------------------------------------------------------------ pure rules (tested locally)


def identity_compare(cmi, old_path, old_sha, new_bytes):
    """compare_manifest_identity.main() on the old manifest file and the new manifest bytes.  Its load() reads a file; the new
    manifest is handed over in memory instead, under the same checks load() makes (SHA, one JSON object per line, the four keys)."""
    original = cmi.load

    def load(path, want):
        if path != NEW_MARK:
            return original(path, want)
        if sha_bytes(new_bytes) != want:
            raise SystemExit('new manifest: SHA-256 differs from %s' % want)
        rows = [json.loads(line) for line in new_bytes.decode('utf-8').splitlines()]
        for n, row in enumerate(rows, 1):
            if set(row) != set(cmi.ROW_KEYS):
                raise SystemExit('new manifest line %d: fields %s' % (n, sorted(row)))
        return rows

    out = io.StringIO()
    cmi.load = load
    try:
        with contextlib.redirect_stdout(out):
            rc = cmi.main([old_path, old_sha, NEW_MARK, sha_bytes(new_bytes)])
        error = None
    except SystemExit as exc:
        rc, error = None, str(exc)
    finally:
        cmi.load = original
    lines = out.getvalue().strip().splitlines()
    result = json.loads(lines[-1]) if lines else None
    state = 'identity_passed' if rc == 0 and result and result.get('passed') is True else 'identity_mismatch'
    return {'state': state, 'returncode': rc, 'error': error, 'result': result, 'old_sha256': old_sha, 'new_sha256': sha_bytes(new_bytes),
            'new_rows': new_bytes.count(b'\n')}


def workers_verdict(p2, p4, resident_limit):
    """The CL107 C.3 rule, with the r5 PSS validity gate (review P3).  Either pass not valid (resident at the timing start >= the
    limit, or not the exact count in request order) -> inconclusive.  Either pass's PSS record not valid (pss['valid'] is not True:
    a sampler exception, the thread not running up to stop(), incomplete > 0, or fewer samples than expected_min_samples =
    max(3, floor(wall_s / interval) - 1)) -> inconclusive, with the reason.  Only with both passes and both PSS records valid:
    samples/s(4) >= samples/s(2) and the workers-4 peak tree PSS <= M -> workers4_confirmed;
    otherwise workers4_not_confirmed (no fall back to 2: the user rules).  M = min(MemTotal, MemAvailable before the pass) / 2,
    compared as WK r2 does: over M is 2 x peak > min(...), in whole KiB.  A peak not read whole is not <= M."""
    reasons = []
    for label, p in (('2', p2), ('4', p4)):
        frac = (p.get('resident_at_start') or {}).get('fraction')
        if frac is None or frac >= resident_limit:
            reasons.append('workers %s: %r of the file resident when the timing started (limit %s)' % (label, frac, resident_limit))
        if p.get('samples') != p.get('requested') or p.get('in_request_order') is not True:
            reasons.append('workers %s: %r of %r samples, in request order %r' % (label, p.get('samples'), p.get('requested'), p.get('in_request_order')))
        pss = p.get('pss') or {}
        if pss.get('valid') is not True:
            reasons.append('workers %s: PSS sampling not valid (error %r, alive at stop %r, incomplete %r, samples %r of at least %r)' % (
                label, pss.get('error'), pss.get('alive_at_stop'), pss.get('incomplete'), pss.get('samples'), pss.get('expected_min_samples')))
    base = {'resident_limit': resident_limit, 'order': 'workers 2 first, then 4: cache and order effects are not separated (WK r2 saw them strong)',
            'samples_per_s': {'2': p2.get('samples_per_s'), '4': p4.get('samples_per_s')},
            'peak_pss_kib': {'2': (p2.get('pss') or {}).get('peak_pss_kib'), '4': (p4.get('pss') or {}).get('peak_pss_kib')},
            'm_twice_kib': {'2': (p2.get('meminfo') or {}).get('m_twice_kib'), '4': (p4.get('meminfo') or {}).get('m_twice_kib')}}
    if reasons:
        return dict(base, state='inconclusive', reasons=reasons)
    s2, s4 = p2.get('samples_per_s'), p4.get('samples_per_s')
    peak, m_twice = base['peak_pss_kib']['4'], base['m_twice_kib']['4']
    faster = s2 is not None and s4 is not None and s4 >= s2
    fits = peak is not None and m_twice is not None and 2 * peak <= m_twice
    why = [] if faster else ['samples/s with 4 workers %r is below 2 workers %r' % (s4, s2)]
    why += [] if fits else ['workers 4 peak PSS %r KiB is over M (or not read whole); min(MemTotal, MemAvailable) %r KiB' % (peak, m_twice)]
    return dict(base, state='workers4_confirmed' if faster and fits else 'workers4_not_confirmed', faster=faster, peak_within_m=fits, reasons=why,
                m_kib={'4': None if m_twice is None else str(Fraction(m_twice, 2))})


# ------------------------------------------------------------------------------------------------ the job


class Job:
    def __init__(self, cfg):
        self.cfg, self.jd, self.t0 = cfg, cfg['job_dir'], time.monotonic()
        self.out = os.path.join(cfg['write_domain'], 'prerun')
        self.lock_fd = None

    def log(self, kind, **row):
        row = dict(row, kind=kind, t_unix=time.time(), elapsed_s=round(time.monotonic() - self.t0, 3), pid=os.getpid())
        with open(os.path.join(self.jd, 'rows.jsonl'), 'ab') as fh:
            fh.write((json.dumps(row, sort_keys=True, default=repr) + '\n').encode('utf-8'))
            fh.flush()
            os.fsync(fh.fileno())
        return row

    def path(self, name):
        return os.path.join(self.cfg['deploy_dir'], name)

    def end(self, state, **detail):
        record = {'state': state, 'detail': detail, 't_unix': time.time(), 'elapsed_s': round(time.monotonic() - self.t0, 3),
                  'note': 'a prerun result; it starts nothing, reserves nothing and accepts no data'}
        write_new(os.path.join(self.jd, 'terminal.json'), json_bytes(record))
        try:
            self.log('terminal', state=state)
        except Exception:
            pass

    # --- checks before anything is read ----------------------------------------------------------------------
    def check_env(self):
        want = self.cfg['env']
        got = {k: os.environ.get(k) for k in want}
        if got != want:
            raise Stop('stopped_env', want=want, got=got)
        return got

    def check_files(self):
        bad = {}
        for name, want in sorted(self.cfg['files'].items()):
            got = sha_bytes(read_bytes(self.path(name)))
            if got != want:
                bad[name] = got
        if bad:
            raise Stop('stopped_files', differ=bad)
        return dict(self.cfg['files'])

    def precondition(self):
        c = self.cfg['precondition']
        try:
            data = read_bytes(c['rest_terminal'])
            state = json.loads(data.decode('utf-8')).get('state')
        except (OSError, ValueError) as exc:
            raise Stop('stopped_precondition', reason='rest terminal unreadable: %r' % exc, path=c['rest_terminal'])
        if state != c['rest_state']:
            raise Stop('stopped_precondition', reason='rest terminal state %r, needed %r' % (state, c['rest_state']), path=c['rest_terminal'])
        return {'rest_terminal': c['rest_terminal'], 'sha256': sha_bytes(data), 'state': state}

    def take_lock(self):
        import fcntl
        path = self.cfg['precondition']['process_lock']
        try:
            fd = os.open(path, os.O_RDWR)  # never created here: the repack job made it
        except OSError as exc:
            raise Stop('stopped_locked', reason='cannot open %s: %r' % (path, exc))
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            os.close(fd)
            raise Stop('stopped_locked', reason='held by another process: %r' % exc, lock=path)
        self.lock_fd = fd
        return {'lock': path, 'pid': os.getpid()}

    # --- parent ----------------------------------------------------------------------------------------------
    def run(self):
        try:
            self.log('env', **self.check_env())
            self.log('files', files=self.check_files())
            self.log('precondition', **self.precondition())
            self.log('process_lock', **self.take_lock())
            os.mkdir(self.out, 0o755)
            identity = self.identity_child()
            if identity.get('state') != 'identity_passed':
                raise Stop(identity.get('state') or 'error', identity=identity)
            verdict = self.throughput(identity)
            self.end(verdict['state'], verdict=verdict)
            return 0
        except Stop as stop:
            self.end(stop.state, **stop.detail)
            return 0
        except Exception as exc:
            self.end('error', error='%s: %s' % (type(exc).__name__, exc))
            raise
        finally:
            if self.lock_fd is not None:
                os.close(self.lock_fd)

    def identity_child(self):
        argv = [sys.executable, '-B', '-I', self.path('job_prerun.py'), self.jd, 'identity']
        out_fd = os.open(os.path.join(self.jd, 'identity.stdout'), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
        err_fd = os.open(os.path.join(self.jd, 'identity.stderr'), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
        try:
            rc = subprocess.run(argv, stdin=subprocess.DEVNULL, stdout=out_fd, stderr=err_fd, close_fds=True).returncode
        finally:
            os.close(out_fd)
            os.close(err_fd)
        path = os.path.join(self.out, 'identity.json')
        if not os.path.isfile(path):
            raise Stop('error', reason='the identity step ended with %r and wrote no identity.json' % rc)
        doc = json.loads(read_bytes(path).decode('utf-8'))
        self.log('identity_child', returncode=rc, state=doc.get('state'), identity_sha256=sha_bytes(read_bytes(path)))
        return doc

    # --- child: frozen files, config, identity ---------------------------------------------------------------------
    def identity_step(self):
        c = self.cfg
        rows_emitted = []
        frozen_ns = {'os': os, 'stat': stat, 're': __import__('re'), 'io': io, 'pickle': __import__('pickle'), 'json': json, 'hashlib': hashlib,
                     'PAYLOAD': {'samples': c['samples']}, 'ROOTS': c['roots'], 'CAPS': c['caps'], 'EXTRA_READ': set(),
                     'emit': lambda section, row=None, **kw: rows_emitted.append(dict(kw, section=section))}
        extract(self.path('remote_formal_start.py'), EXTRACT['remote_formal_start.py'], frozen_ns)
        problems, manifest, record = frozen_ns['read_frozen']()
        summary = {'problems': problems, 'frozen_h_manifest_sha256': sha_bytes(manifest), 'frozen_h_manifest_bytes': len(manifest),
                   'frozen_roots_sha256': sha_bytes(record), 'frozen_roots': json.loads(record.decode('utf-8')), 'rows': rows_emitted,
                   'note': 'made by read_frozen of the formal start over the v3 roots; kept in memory; the formal start makes its own'}
        write_new(os.path.join(self.out, 'frozen_summary.json'), json_bytes(summary))
        self.log('frozen', problems=problems, manifest_sha256=summary['frozen_h_manifest_sha256'], record_sha256=summary['frozen_roots_sha256'])
        if problems:
            return self.identity_out({'state': 'stopped_frozen', 'problems': problems})
        app = base64.b64decode(c['application']['b64'])
        if sha_bytes(app) != c['application']['sha256']:
            return self.identity_out({'state': 'stopped_config', 'reason': 'formal_application.json bytes differ from their SHA'})
        rule_ns = {'PAYLOAD': c['rule_payload'], 'DDIR': c['formal_ddir'], 'WD': c['formal_wd'], 'ROOTS': c['roots'], 'json': json}
        extract(self.path('job_formal.py'), EXTRACT['job_formal.py'], rule_ns)
        frozen_sha = {'formal_application.json': sha_bytes(app), 'frozen_h_manifest.jsonl': summary['frozen_h_manifest_sha256'],
                      'frozen_roots.json': summary['frozen_roots_sha256']}
        doc = rule_ns['run_config'](dict(c['run']), {'frozen_sha': frozen_sha})
        compare = json.loads(json.dumps(doc))
        for name in FROZEN_SHA_FIELDS:
            compare['fields'][name]['value']['sha256'] = c['frozen_mark']
        if compare != c['expected_doc']:
            differ = sorted(k for k in set(compare['fields']) | set(c['expected_doc']['fields']) if compare['fields'].get(k) != c['expected_doc']['fields'].get(k))
            return self.identity_out({'state': 'stopped_config', 'reason': 'the config made here differs from the local v3 draft', 'fields': differ})
        doc_bytes = json_bytes(doc)
        config_path = os.path.join(self.out, 'config_v3.json')
        config_sha = write_new(config_path, doc_bytes)
        self.log('config', path=config_path, sha256=config_sha, frozen_sha=frozen_sha)
        new_manifest, build = self.build_manifest(config_path, config_sha, manifest)
        self.log('dataset_built', **{k: v for k, v in build.items() if k != 'membership_problems'})
        if build['membership_problems']:
            return self.identity_out(dict(build, state='stopped_membership', config_path=config_path, config_sha256=config_sha))
        sys.path.insert(0, c['deploy_dir'])
        import compare_manifest_identity as cmi
        result = identity_compare(cmi, c['manifest'], c['manifest_sha256'], new_manifest)
        return self.identity_out(dict(result, build=build, config_path=config_path, config_sha256=config_sha, frozen_sha=frozen_sha))

    def identity_out(self, doc):
        write_new(os.path.join(self.out, 'identity.json'), json_bytes(doc))
        return 0

    def build_manifest(self, config_path, config_sha, frozen_manifest):
        """As train_entry.py:663-677 and build_data (530-541), without the model: resolve, code check, runtime, bound sources,
        layout, strict determinism, seed, model config, shuffle trace around build_dataset, build_manifest, manifest_bytes,
        then check_membership against the frozen manifest read_frozen made."""
        src = self.cfg['entry_src']
        if src not in sys.path:
            sys.path.insert(0, src)
        import entry_config
        import entry_determinism
        import entry_launcher
        import entry_samples
        import train_entry
        if train_entry.sha256_file(config_path) != config_sha:
            raise RuntimeError('config changed after it was written')
        values = entry_config.resolve(json.loads(read_bytes(config_path).decode('utf-8')), 'train')
        entry_launcher.check_code(src, values['entry_code_sha256'])
        os.environ.update(values['required_process_env'])
        os.environ.update({'CUDA_VISIBLE_DEVICES': ''})  # no GPU is read
        rt = train_entry.load_runtime(values)
        train_entry.check_bound_sources(values)
        train_entry.check_read_layout(values)
        entry_determinism.enable_strict_determinism(rt.torch)
        rt.torch.set_float32_matmul_precision(values['float32_matmul_precision'])
        seeded = entry_determinism.seed_all(values['seed'], rt.torch, rt.np, rt.pl)
        cfg = train_entry.resolve_model_config(rt, values)
        numpy_before = entry_determinism.numpy_state_sha(rt.np)
        t0 = time.perf_counter()
        with entry_determinism.ShuffleTrace(rt.np) as trace:
            dataset = rt.build_dataset(cfg, val=False)
        build_s = time.perf_counter() - t0
        shuffle_problems = entry_determinism.verify_shuffle_trace(trace.calls, [r['h_count'] for r in values['train_roots']])
        rows = entry_samples.build_manifest(dataset, values['train_roots'])
        manifest = entry_samples.manifest_bytes(rows)
        membership = entry_samples.check_membership(rows, entry_samples.parse_manifest(frozen_manifest), values['train_roots'])
        loader_record = self.loader_record(rt, values, dataset, entry_samples, train_entry)
        getattr(dataset, 'close_files', lambda: None)()
        build = {'samples': len(rows), 'manifest_sha256': sha_bytes(manifest), 'build_dataset_s': build_s, 'seeded': seeded,
                 'numpy_state_before_build': numpy_before, 'shuffle_calls': len(trace.calls), 'shuffle_problems': shuffle_problems,
                 'membership_problems': (list(membership) + list(shuffle_problems))[:50], 'load_num_workers_in_config': values['load_num_workers'],
                 'loader_record': loader_record,
                 'note': 'no model was built (train_entry builds one before build_data: torch RNG only, not the numpy RNG the shuffle trace binds)'}
        return manifest, build

    @staticmethod
    def loader_record(rt, values, dataset, entry_samples, train_entry):
        """r5 (review C1, P1(1)): what the formal loader would be, recorded only, no judgement.  Built as train_entry.py:687-693
        builds it for a train run (seeded generator, IdentityTrackingDataset, build_loader with sample_indices None); never iterated,
        so no worker starts and no record is read."""
        def qual(cls):
            return '%s.%s' % (cls.__module__, cls.__qualname__)
        generator = rt.torch.Generator()
        generator.manual_seed(values['seed'])
        tracking = entry_samples.IdentityTrackingDataset(dataset)
        loader = train_entry.build_loader(rt, values, tracking, None, generator)
        cf = loader.collate_fn
        collate = (qual(type(cf.__self__)) + '.' + cf.__name__) if hasattr(cf, '__self__') else getattr(cf, '__qualname__', repr(cf))
        record = {'train_shuffle': values['train_shuffle'], 'sampler': qual(type(loader.sampler)), 'batch_sampler': qual(type(loader.batch_sampler)),
                  'in_order': getattr(loader, 'in_order', None), 'torch_version': rt.torch.__version__, 'num_workers': loader.num_workers,
                  'batch_size': loader.batch_size, 'dataset_mro': [qual(c) for c in type(dataset).__mro__],
                  'tracking_mro': [qual(c) for c in type(tracking).__mro__], 'collate_fn': collate,
                  'note': 'recorded only; no judgement is made from these values'}
        del loader
        return record

    # --- parent: the two passes ------------------------------------------------------------------------------------
    def throughput(self, identity):
        c, p = self.cfg, self.cfg['pilot']
        sys.path.insert(0, c['deploy_dir'])
        import job_repack
        rb_ns = extract(self.path('job_rb.py'), EXTRACT['job_rb.py'], {'os': os, 'PAYLOAD': {'host_proc': '/proc'}})
        wk_ns = extract(self.path('job_wk.py'), EXTRACT['job_wk.py'], {'os': os, 'stat': stat, 'Fraction': Fraction, 'EXTRA_READ': set(),
                                                                      'PAYLOAD': {'meminfo_path': '/proc/meminfo'}})
        rid = p['root']
        root = next(r for r in c['roots'] if r['root_id'] == rid)
        h5 = os.path.join(root['h5_dir'], '0.h5')
        others = [r for r in c['roots'] if r['root_id'] != rid]
        passes = {}
        for workers in p['workers_order']:
            stub = _Stub({'manifest': c['manifest'], 'pilot': dict(p, workers=workers, config=identity['config_path'], config_sha256=identity['config_sha256'])})
            keys = job_repack.Job.manifest_keys(stub, rid, p['samples'])
            evicted = self.log('evict', workers=workers, **job_repack.Job.evict(stub, others))
            after = self.log('resident', workers=workers, **job_repack.resident_fraction(h5))
            sampler = _PssSampler(rb_ns['proc_tree'], rb_ns['proc_kib'], p['pss_interval_s'])
            got = {}

            def just_before(path=h5, sampler=sampler, got=got):
                got['meminfo'] = wk_ns['meminfo']()
                resident = job_repack.resident_fraction(path)
                sampler.start()
                return resident

            try:
                run = job_repack.Job.loader_pass(stub, rid, {}, h5, keys, just_before)
            finally:
                sampler.stop()
            result = dict(run, workers=workers, pss=sampler.record(run.get('wall_s')), meminfo=got.get('meminfo'), evict=evicted, resident_after_evict=after,
                          requested=len(keys))
            write_new(os.path.join(self.out, 'throughput_w%d.json' % workers), json_bytes(result))
            self.log('loader_pass', **{k: result[k] for k in ('workers', 'samples', 'samples_per_s', 'wall_s', 'getitem_p50_s', 'getitem_p90_s', 'pss', 'meminfo')})
            passes[workers] = result
            gc.collect()
        verdict = workers_verdict(passes[2], passes[4], p['resident_limit'])
        verdict['mapping'] = (identity.get('result') or {}).get('mapping')
        write_new(os.path.join(self.out, 'workers_verdict.json'), json_bytes(verdict))
        return verdict


class _Stub:
    """What job_repack.Job.loader_pass / evict / manifest_keys read: self.cfg only."""

    def __init__(self, cfg):
        self.cfg = cfg


class _PssSampler:
    """Peak PSS of this process tree (the job and its loader workers) every interval during the timed loop, by WK r2's
    proc_tree / proc_kib; a sample with any member unreadable is counted as incomplete and not used for the peak.
    CL107 r5 (review P3): any exception in the loop is recorded and ends the sampling (the thread never dies silently);
    record(wall_s) states validity: no exception, the thread still running when stop() is called, incomplete == 0 and
    samples >= expected_min_samples = max(3, floor(wall_s / interval) - 1).  An invalid record makes the verdict inconclusive."""

    def __init__(self, proc_tree, proc_kib, interval):
        self.proc_tree, self.proc_kib, self.interval = proc_tree, proc_kib, interval
        self.samples, self.incomplete, self.peak, self.peak_tree = 0, 0, None, None
        self.halt, self.thread = threading.Event(), None
        self.error, self.alive_at_stop = None, None

    def sample(self):
        tree = self.proc_tree(os.getpid())
        total, whole = 0, True
        for pid in tree:
            try:
                got = self.proc_kib(pid, 'smaps_rollup', 'Pss')
            except (OSError, ValueError):
                got = None
            if got is None:
                whole = False
            else:
                total += got
        self.samples += 1
        if whole:
            if self.peak is None or total > self.peak:
                self.peak, self.peak_tree = total, len(tree)
        else:
            self.incomplete += 1

    def loop(self):
        try:
            while not self.halt.is_set():
                self.sample()
                self.halt.wait(self.interval)
        except BaseException as exc:  # recorded and the sampling ends; never a silent death
            self.error = '%s: %s' % (type(exc).__name__, exc)

    def start(self):
        self.thread = threading.Thread(target=self.loop, daemon=True)
        self.thread.start()

    def stop(self):
        self.alive_at_stop = self.thread is not None and self.thread.is_alive()
        self.halt.set()
        if self.thread is not None:
            self.thread.join()

    def record(self, wall_s=None):
        expected = None if wall_s is None else max(3, int(math.floor(wall_s / self.interval)) - 1)
        valid = (self.error is None and self.alive_at_stop is True and self.incomplete == 0 and expected is not None and self.samples >= expected)
        return {'peak_pss_kib': self.peak, 'peak_tree_size': self.peak_tree, 'samples': self.samples, 'incomplete': self.incomplete,
                'interval_s': self.interval, 'error': self.error, 'alive_at_stop': self.alive_at_stop, 'wall_s': wall_s,
                'expected_min_samples': expected, 'valid': valid,
                'scope': 'process tree of the job during the timed loop, at the samples only'}


def main(argv=None):
    argv = sys.argv if argv is None else argv
    job_dir = argv[1]
    cfg = json.loads(read_bytes(os.path.join(job_dir, 'job.json')).decode('utf-8'))
    if os.path.realpath(cfg['job_dir']) != os.path.realpath(job_dir):
        raise SystemExit('job.json names job_dir %s, argv %s' % (cfg['job_dir'], job_dir))
    job = Job(cfg)
    if argv[2:3] == ['identity']:
        return job.identity_step()
    return job.run()


if __name__ == '__main__':
    sys.exit(main())
```

### 3.2. `cl107_formal_v3/make_addendum.py` (full text, SHA-256 21986f28ab41d1a1a548d31607a53e096619dc5b98a214406f62ed84e46f0ed2)

```python
# -*- coding: utf-8 -*-
"""CL107 part A: the freeze equivalence table, built only from the repack status evidence already on this machine.

Reads, for each evidence directory (.../read_NN/attempt_NN/files), its FILE_NAME_MAP.json, and through it the done records,
the verify outputs and rows.jsonl the status reads saved; every saved file is checked against the SHA-256 and size the map
gives before it is used.  The old 0.h5 SHA of every root must equal train_roots[*].artifact_sha256 of the formal application
v2, or the script stops and writes nothing.  Each row also carries the root's original basis (原依据) from the v2 roots table
T8_ROOTS_FINAL.json (SHA-checked): basis path and SHA, and for a CLOSED_RESIDUAL root accepted by ruling the fixed note.  A root with no done record is written as 待填 with the reason; nothing is guessed.
Rerun after the rest phase ends to fill the rest.  Local only: no server, no H5 read.

usage: python -B make_addendum.py [--evidence DIR ...] [--application PATH --application-sha SHA] [--roots-table PATH --roots-sha SHA] [--out DIR]
exit: 0 table written; 3 stopped (a binding or a check failed; nothing written)."""
import argparse
import glob
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(HERE)
APPLICATION_REL = 'cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md'
APPLICATION_SHA = '943b222c44dcd980ab211456584a2e6970cb4f155de421428c3e92f317cea9a3'
ROOTS_TABLE_REL = 'cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json'  # read for each root's original basis (原依据)
ROOTS_TABLE_SHA = '8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67'  # T8_ROOTS_FINAL.json, what each done record binds
OLD_MANIFEST_SHA = 'a5a28b884f8a0f97400a5a8ba7b73926266db347093617377c12929bf2772430'  # formal-s20261006-main sample_manifest.jsonl
ORDER_ONLY_SHA = '5aa2b4b54a6b621d361b33bfddfae3cd2f29927fca5a45cd671376b444413543'  # the one shared precheck --order-only output (r5, review E3)
ORDER_ONLY_ROWS = 705832
EVIDENCE_GLOBS = ('cl104_repack/evidence/repack_status_pilot/read_*/attempt_*/files',
                  'cl104_repack/evidence/repack_status_rest/read_*/attempt_*/files')
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
NEW_BASE = P + '/data/h5_trainorder/'
PENDING = '待填'
CLOSED_RESIDUAL_NOTE = '原为 CLOSED_RESIDUAL 经裁定接收，重排只改物理布局，不改变内容与接收条件'
SCHEMA = 'cl107-equivalence-table-v0'


class Stop(Exception):
    pass


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def read_json_lines(path):
    with open(path, 'rb') as fh:
        return [json.loads(line) for line in fh.read().decode('utf-8').splitlines() if line.strip()]


def application_roots(path, want_sha):
    """train_roots[i].{root_id,artifact_sha256,h_count} from the a3 table of the application text, in its order."""
    got = sha_file(path)
    if got != want_sha:
        raise Stop('application %s SHA %s, bound %s' % (path, got, want_sha))
    cells = {}
    pat = re.compile(r'^\| `\[(\d+)\]\.(root_id|artifact_sha256|h_count)` \| `(.*)` \|\s*$')
    with open(path, 'rb') as fh:
        for line in fh.read().decode('utf-8').splitlines():
            m = pat.match(line)
            if m:
                key = (int(m.group(1)), m.group(2))
                if key in cells:
                    raise Stop('application: %s[%d] written twice' % (m.group(2), key[0]))
                cells[key] = json.loads(m.group(3))
    n = 1 + max([i for i, _ in cells] or [-1])
    roots = []
    for i in range(n):
        try:
            roots.append({'index': i, 'root_id': cells[(i, 'root_id')], 'artifact_sha256': cells[(i, 'artifact_sha256')], 'h_count': cells[(i, 'h_count')]})
        except KeyError as exc:
            raise Stop('application: train_roots[%d] lacks %s' % (i, exc.args[0][1]))
    if not roots:
        raise Stop('application: no train_roots rows found')
    return roots


def original_bases(path, want_sha):
    """root_id -> the v2 roots table's basis for that root (原依据), with the states it was taken under."""
    got = sha_file(path)
    if got != want_sha:
        raise Stop('roots table %s SHA %s, bound %s' % (path, got, want_sha))
    with open(path, 'rb') as fh:
        doc = json.loads(fh.read().decode('utf-8'))
    out = {}
    for r in doc['roots']:
        basis = r.get('basis') or {}
        row = {'path': basis.get('path'), 'sha256': basis.get('sha256'), 'basis_kind': r.get('basis_kind'), 'ledger_state': r.get('ledger_state'),
               'acceptance_state': r.get('acceptance_state')}
        if (r.get('ledger_state'), r.get('acceptance_state')) == ('CLOSED_RESIDUAL', 'ACCEPTED'):
            row['note'] = CLOSED_RESIDUAL_NOTE
        out[r['root_id']] = row
    return out


def default_evidence():
    found = []
    for pattern in EVIDENCE_GLOBS:
        found += sorted(glob.glob(os.path.join(T5, pattern)))
    return found


class Evidence:
    """One files/ directory: every map entry is checked before use."""

    def __init__(self, files_dir):
        self.dir = os.path.abspath(files_dir)
        self.map_path = os.path.join(self.dir, 'FILE_NAME_MAP.json')
        with open(self.map_path, 'rb') as fh:
            self.map = json.loads(fh.read().decode('utf-8'))
        self.map_sha = sha_file(self.map_path)
        self.checked = {}
        for remote, spec in sorted(self.map.items()):
            local = os.path.join(self.dir, spec['saved_name'])
            if os.path.basename(spec['saved_name']) != spec['saved_name']:
                raise Stop('%s: saved name %r is not a plain file name' % (self.map_path, spec['saved_name']))
            if not os.path.isfile(local):
                raise Stop('%s: %s is listed but missing' % (self.map_path, spec['saved_name']))
            got, size = sha_file(local), os.path.getsize(local)
            if got != spec['sha256'] or size != spec['size']:
                raise Stop('%s: %s has SHA %s size %d, the map says %s size %d' % (self.map_path, spec['saved_name'], got, size, spec['sha256'], spec['size']))
            self.checked[remote] = {'local': local, 'sha256': got, 'size': size}

    def by_suffix(self, suffix):
        return [(remote, v) for remote, v in self.checked.items() if remote.endswith(suffix)]


def rel(path):
    try:
        return os.path.relpath(path, T5).replace(os.sep, '/')
    except ValueError:
        return path


def collect(evidences):
    done, verify_by_sha, committed, reserved = {}, {}, {}, {}
    for ev in evidences:
        for remote, v in ev.by_suffix('.json'):
            if '/done/' not in remote:
                continue
            rid = os.path.basename(remote)[:-len('.json')]
            prev = done.get(rid)
            if prev and prev['sha256'] != v['sha256']:
                raise Stop('%s: two different done records (%s, %s)' % (rid, prev['local'], v['local']))
            if not prev:
                done[rid] = dict(v, remote=remote)
        for remote, v in ev.by_suffix('.jsonl'):
            if '/verify/' in remote:
                verify_by_sha.setdefault(v['sha256'], dict(v, remote=remote))
            elif remote.endswith('/rows.jsonl'):
                for row in read_json_lines(v['local']):
                    rid = row.get('root_id')
                    if row.get('kind') == 'committed':
                        item = {'row': row, 'file': dict(v, remote=remote)}
                        prev = committed.get(rid)
                        if prev and prev['row'] != row:
                            raise Stop('%s: two different committed rows' % rid)
                        committed.setdefault(rid, item)
                    elif row.get('kind') == 'reserved':
                        reserved.setdefault(rid, row)
    return done, verify_by_sha, committed, reserved


def shared_order_only(evidences, want_sha):
    """r5 (review E3): the one shared precheck --order-only output, checked once here (not twenty times): the latest evidence
    directory holding job/order_only.jsonl, its SHA (already matched against FILE_NAME_MAP), the replay row (passed, 705,832 rows
    each way, 0 mismatched) and the verdict row (order-only, passed).  Any failure stops the table."""
    found = None
    for ev in reversed(evidences):
        hits = ev.by_suffix('/job/order_only.jsonl')
        if hits:
            found = dict(hits[0][1], remote=hits[0][0])
            break
    if found is None:
        raise Stop('no job/order_only.jsonl in the evidence')
    if found['sha256'] != want_sha:
        raise Stop('order_only.jsonl %s SHA %s, bound %s' % (found['local'], found['sha256'], want_sha))
    rows = read_json_lines(found['local'])
    replay = [r for r in rows if r.get('kind') == 'order_replay']
    verdict = [r for r in rows if r.get('kind') == 'verdict']
    if len(replay) != 1 or len(verdict) != 1:
        raise Stop('order_only.jsonl: %d replay rows and %d verdict rows' % (len(replay), len(verdict)))
    rp, vd = replay[0], verdict[0]
    if not (rp.get('passed') is True and rp.get('mismatched_rows') == 0
            and rp.get('expected_rows') == rp.get('manifest_rows') == rp.get('replay_rows') == ORDER_ONLY_ROWS
            and vd.get('passed') is True and vd.get('mode') == 'order-only'):
        raise Stop('order_only.jsonl does not show a passed %d-row replay with 0 mismatches: %r %r' % (ORDER_ONLY_ROWS, rp, vd))
    return {'path': rel(found['local']), 'sha256': found['sha256'], 'server_path': found['remote'], 'replay_rows': rp.get('replay_rows'),
            'mismatched_rows': rp.get('mismatched_rows'), 'seed': rp.get('seed'), 'passed': True,
            'note': '一次共享结果：剩余阶段预检时运行一次 --order-only，只读原始 file_list；各根 done 的 order_only_same_inputs 都是它的副本（0007 来自 pilot 预检，字节相同）'}


def root_row(app_root, done, verify_by_sha, committed, reserved, original, shared_sha):
    rid = app_root['root_id']
    base = {'root_id': rid, 'h_count': app_root['h_count'], 'old_h5_sha256_application_v2': app_root['artifact_sha256'], 'original_basis': original}
    if rid not in done:
        if rid in committed:
            why = '已 committed（token %s），证据中尚无 done 记录与 verify 输出' % committed[rid]['row'].get('token')
        elif rid in reserved:
            why = '已 reserved（token %s），证据中尚无 committed、done 与 verify' % reserved[rid].get('token')
        else:
            why = '证据中没有该根的任何记录（剩余阶段尚未处理到或尚未读取）'
        return dict(base, status=PENDING, pending_reason=why)
    d_file = done[rid]
    with open(d_file['local'], 'rb') as fh:
        d = json.loads(fh.read().decode('utf-8'))
    problems = []
    if d.get('root_id') != rid:
        problems.append('done root_id %r' % d.get('root_id'))
    if d.get('roots_table_sha256') != ROOTS_TABLE_SHA or d.get('manifest_sha256') != OLD_MANIFEST_SHA:
        problems.append('done binds roots table %s / manifest %s' % (d.get('roots_table_sha256'), d.get('manifest_sha256')))
    v_file = verify_by_sha.get((d.get('verify') or {}).get('output_sha256'))
    if v_file is None:
        problems.append('the verify output bound by the done record (%s) is not in the evidence' % (d.get('verify') or {}).get('output_sha256'))
    if problems:
        raise Stop('%s: %s' % (rid, '; '.join(problems)))
    vrows = read_json_lines(v_file['local'])
    summary = [r for r in vrows if r.get('root_id') == rid and 'old_h5_sha256' in r]
    verdict = [r for r in vrows if r.get('kind') == 'verdict']
    if len(summary) != 1 or len(verdict) != 1:
        raise Stop('%s: verify output has %d summary rows and %d verdict rows' % (rid, len(summary), len(verdict)))
    s, vd = summary[0], verdict[0]
    bad = []  # r5 (review E3): evidence_valid, required of every filled root; any failure stops the table
    if s.get('passed') is not True or vd.get('passed') is not True:
        bad.append('summary passed %r, verdict passed %r' % (s.get('passed'), vd.get('passed')))
    if s.get('problem_count') != 0:
        bad.append('problem_count %r' % (s.get('problem_count'),))
    if vd.get('root') != rid or vd.get('mode') != 'root':
        bad.append('verdict root %r mode %r' % (vd.get('root'), vd.get('mode')))
    oo_sha = (d.get('order_only_same_inputs') or {}).get('output_sha256')
    if oo_sha != shared_sha:
        bad.append('order_only_same_inputs output %r is not the shared order-only result %s' % (oo_sha, shared_sha))
    if bad:
        raise Stop('%s: evidence not valid: %s' % (rid, '; '.join(bad)))
    if s['old_h5_sha256'] != app_root['artifact_sha256']:
        raise Stop('%s: old 0.h5 SHA %s differs from application v2 artifact_sha256 %s' % (rid, s['old_h5_sha256'], app_root['artifact_sha256']))
    if s.get('samples') != app_root['h_count']:
        raise Stop('%s: verify read %r samples, application h_count %d' % (rid, s.get('samples'), app_root['h_count']))
    if s.get('new_h5_sha256') != (d.get('repack') or {}).get('new_h5_sha256'):
        raise Stop('%s: new 0.h5 SHA differs between verify (%s) and the done record (%s)' % (rid, s.get('new_h5_sha256'), (d.get('repack') or {}).get('new_h5_sha256')))
    c = committed.get(rid)
    if c is None or c['row'].get('token') != d.get('token') or (c['row'].get('result') or {}).get('token') != d.get('token'):
        raise Stop('%s: no committed row with the done record token %s' % (rid, d.get('token')))
    new_dir = (c['row'].get('result') or {}).get('path')
    if new_dir != NEW_BASE + rid:
        raise Stop('%s: committed path %r is not %s' % (rid, new_dir, NEW_BASE + rid))
    oo = d.get('order_only_same_inputs') or {}
    occ = d.get('occupancy_close') or {}
    drift = s.get('small_data_drift') or {}
    return dict(base, status='filled', evidence_valid=True,
                old_h5_sha256=s['old_h5_sha256'], new_h5_sha256=s['new_h5_sha256'],
                old_file_list_sha256=s.get('old_file_list_sha256'), new_file_list_sha256=s.get('new_file_list_sha256'),
                new_h5_dir=new_dir, new_train_data_path='data/%s/h5_trainorder' % rid,
                verify_passed=s.get('passed'), verify_verdict_passed=vd.get('passed'), verify_problem_count=s.get('problem_count'),
                order_only_same_inputs_passed=oo.get('passed'), order_only_returncode=oo.get('returncode'), order_only_output_sha256=oo.get('output_sha256'),
                small_data_drift_mib={'count': drift.get('count'), 'max': drift.get('max_mib'), 'p99': drift.get('p99_mib'), 'median': drift.get('median_mib')},
                u_before_close=occ.get('u_before_close'), u_after_close=occ.get('u_after_close'),
                committed_bytes=(c['row'].get('result') or {}).get('committed_bytes'), done_actual_bytes=d.get('actual_bytes'),
                ledger_artifact_id=(c['row'].get('result') or {}).get('artifact_id'), ledger_token=d.get('token'), ledger_note=d.get('ledger'),
                hdf5_version_server=s.get('hdf5_version'),
                evidence={'done': {'path': rel(d_file['local']), 'sha256': d_file['sha256'], 'server_path': d_file['remote']},
                          'verify': {'path': rel(v_file['local']), 'sha256': v_file['sha256'], 'server_path': v_file['remote']},
                          'rows': {'path': rel(c['file']['local']), 'sha256': c['file']['sha256'], 'server_path': c['file']['remote']}})


def fmt(v):
    if v is None:
        return '—'
    if isinstance(v, float):
        return '%.4g' % v
    return str(v)


def markdown(doc):
    out = ['# 冻结等价表（由 make_addendum.py 生成，草稿，不是验收）', '',
           '生成依据：application v2 `%s`（%s）；证据目录 %d 个，见 EQUIVALENCE_TABLE.json 的 `sources`。已填 %d 根，待填 %d 根。' % (
               doc['application']['path'], doc['application']['sha256'], len(doc['sources']), doc['counts']['filled'], doc['counts']['pending']), '',
           '`evidence_complete` = %s：只表示证据齐全；每根都通过了 evidence_valid（不通过就不生成表）。签字与预跑是否就绪另计。' % doc['evidence_complete'], '',
           '共享 order-only（只核一次）：`%s`（`%s`），重放 %s 行，%s 处不一致。%s' % (
               doc['shared_order_only']['path'], doc['shared_order_only']['sha256'], doc['shared_order_only']['replay_rows'],
               doc['shared_order_only']['mismatched_rows'], doc['shared_order_only']['note']), '',
           '| # | root_id | h_count | 旧 0.h5 SHA | 新 0.h5 SHA | 旧 file_list SHA | 新 file_list SHA | verify passed / problems | 同输入 order-only（一次共享结果的副本） | small drift count / max / p99 / median (MiB) | u_before / u_after close | committed 字节 | 账本 artifact_id / token | 原依据（v2 根表 basis） |',
           '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for i, r in enumerate(doc['roots']):
        o = r['original_basis']
        orig = '`%s` (`%s`)%s' % (o['path'], o['sha256'], '；' + o['note'] if o.get('note') else '')
        if r['status'] != 'filled':
            out.append('| %d | `%s` | %d | `%s` | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
                i, r['root_id'], r['h_count'], r['old_h5_sha256_application_v2'], *([PENDING] * 9), orig))
            continue
        d = r['small_data_drift_mib']
        out.append('| %d | `%s` | %d | `%s` | `%s` | `%s` | `%s` | %s / %s | %s | %s / %s / %s / %s | %s / %s | %s | `%s` / `%s` | %s |' % (
            i, r['root_id'], r['h_count'], r['old_h5_sha256'], r['new_h5_sha256'], r['old_file_list_sha256'], r['new_file_list_sha256'],
            fmt(r['verify_passed']), fmt(r['verify_problem_count']), fmt(r['order_only_same_inputs_passed']),
            fmt(d['count']), fmt(d['max']), fmt(d['p99']), fmt(d['median']), fmt(r['u_before_close']), fmt(r['u_after_close']),
            fmt(r['committed_bytes']), r['ledger_artifact_id'], r['ledger_token'], orig))
    out += ['', '## 证据文件', '', '| root_id | done | verify | rows |', '|---|---|---|---|']
    for r in doc['roots']:
        if r['status'] == 'filled':
            e = r['evidence']
            out.append('| `%s` | `%s` (`%s`) | `%s` (`%s`) | `%s` (`%s`) |' % (r['root_id'], e['done']['path'], e['done']['sha256'], e['verify']['path'], e['verify']['sha256'], e['rows']['path'], e['rows']['sha256']))
    out += ['', '## 待填', '']
    pend = [r for r in doc['roots'] if r['status'] != 'filled']
    out += ['- `%s`：%s' % (r['root_id'], r['pending_reason']) for r in pend] or ['（无）']
    out += ['', '账本 COMMITTED 只代表空间，不代表数据验收。small_data_drift 是小数据集存放位置的偏移，只报告。', '']
    return '\n'.join(out).encode('utf-8')


def build(evidence_dirs, application, application_sha, roots_table, roots_sha, order_only_sha=ORDER_ONLY_SHA):
    app_roots = application_roots(application, application_sha)
    originals = original_bases(roots_table, roots_sha)
    missing = [r['root_id'] for r in app_roots if r['root_id'] not in originals]
    if missing:
        raise Stop('roots missing from the v2 roots table: %s' % missing)
    evidences = [Evidence(d) for d in evidence_dirs]
    done, verify_by_sha, committed, reserved = collect(evidences)
    known = {r['root_id'] for r in app_roots}
    extra = sorted(set(done) - known)
    if extra:
        raise Stop('done records for roots outside application v2: %s' % extra)
    shared = shared_order_only(evidences, order_only_sha)
    rows = [root_row(r, done, verify_by_sha, committed, reserved, originals[r['root_id']], shared['sha256']) for r in app_roots]
    filled = sum(r['status'] == 'filled' for r in rows)
    return {'schema': SCHEMA, 'notice': '草稿：只汇总证据，不是验收；待填项不猜', 'pending_marker': PENDING,
            'application': {'path': rel(application), 'sha256': application_sha},
            'binds': {'roots_table_sha256': ROOTS_TABLE_SHA, 'old_manifest_sha256': OLD_MANIFEST_SHA},
            'original_basis_source': {'path': rel(roots_table), 'sha256': roots_sha},
            'sources': [{'files_dir': rel(e.dir), 'file_name_map_sha256': e.map_sha, 'entries': len(e.map)} for e in evidences],
            'counts': {'roots': len(rows), 'filled': filled, 'pending': len(rows) - filled},
            'evidence_complete': filled == len(rows),
            'evidence_complete_meaning': 'only that every root has its evidence; each filled root passed evidence_valid or no table is written; signature and prerun readiness are separate',
            'shared_order_only': shared,
            'roots': rows}


def write_new_or_replace(path, data):
    tmp = path + '.tmp'
    with open(tmp, 'wb') as fh:
        fh.write(data)
    os.replace(tmp, path)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--evidence', nargs='*', default=None)
    ap.add_argument('--application', default=os.path.join(T5, APPLICATION_REL))
    ap.add_argument('--application-sha', default=APPLICATION_SHA)
    ap.add_argument('--roots-table', default=os.path.join(T5, ROOTS_TABLE_REL))
    ap.add_argument('--roots-sha', default=ROOTS_TABLE_SHA)
    ap.add_argument('--order-only-sha', default=ORDER_ONLY_SHA)
    ap.add_argument('--out', default=HERE)
    a = ap.parse_args(argv)
    dirs = a.evidence if a.evidence is not None else default_evidence()
    try:
        doc = build(dirs, a.application, a.application_sha, a.roots_table, a.roots_sha, a.order_only_sha)
    except Stop as exc:
        print(json.dumps({'kind': 'stopped', 'reason': str(exc)}, ensure_ascii=False))
        return 3
    data = (json.dumps(doc, ensure_ascii=False, indent=1, sort_keys=True) + '\n').encode('utf-8')
    write_new_or_replace(os.path.join(a.out, 'EQUIVALENCE_TABLE.json'), data)
    write_new_or_replace(os.path.join(a.out, 'EQUIVALENCE_TABLE.md'), markdown(doc))
    print(json.dumps({'kind': 'written', 'filled': doc['counts']['filled'], 'pending': doc['counts']['pending'], 'evidence_complete': doc['evidence_complete'],
                      'table_sha256': hashlib.sha256(data).hexdigest()}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
```

### 3.3. `cl107_formal_v3/check_launch_vs_prerun.py` (full text, SHA-256 1de4295cdeee22866ba55da24ff98ac9eadcd0b4e63de9f7fd66672072b74afa)

```python
# -*- coding: utf-8 -*-
"""CL107 r5 item 4 (review P2): the pre-launch check that ties a formal v3 launch to the prerun that was actually run.
Local only; reads files, writes one result file; changes nothing in run_formal_v3.py or rev10.

Inputs, each a path with its SHA-256 (a file whose bytes differ from the given SHA stops the check):
  prerun   identity.json, workers_verdict.json, config_v3.json, job.json (as a prerun status read saved them)
  launch   the roots table the start will bind (T8_ROOTS_V3.json, signed version) and the formal v3 config the start rule makes
           (FORMAL_CONFIG_v3_DRAFT.json from make_config_diff_v3.py, frozen SHAs as the MADE_AT_START mark)
Pass needs all of:
  1. identity.json state identity_passed, and its config_sha256 is the SHA of the given config_v3.json;
  2. workers_verdict.json state workers4_confirmed;
  3. the launch roots equal the roots the prerun job read, root for root and in order, except each root's basis.sha256
     (the signed addendum's SHA), which in the launch table must be a full SHA-256;
  4. the launch config equals the config the prerun resolved, field for field, except frozen_h_manifest.sha256 and
     frozen_root_record.sha256 (made at the start by the a4 rule; the launch side carries the MADE_AT_START mark).
Any other difference (a root, an artifact or file_list SHA, order-relevant config, source bindings, workers, ...) fails.
usage: python -B check_launch_vs_prerun.py --identity P SHA --verdict P SHA --prerun-config P SHA --prerun-job P SHA
                                           --launch-roots P SHA --launch-config P SHA [--out FILE]
exit: 0 passed; 1 failed (differences listed); 3 an input could not be used."""
import argparse
import hashlib
import json
import re
import sys

SHA_RE = re.compile(r'^[0-9a-f]{64}$')
FROZEN_MARK = 'MADE_AT_START_FROM_THE_FILE_LISTS'
ALLOWED_CONFIG_PATHS = ('fields.frozen_h_manifest.value.sha256', 'fields.frozen_root_record.value.sha256')
ALLOWED_ROOT_FIELD = 'basis.sha256'


class InputError(Exception):
    pass


def load(path, want):
    with open(path, 'rb') as fh:
        data = fh.read()
    got = hashlib.sha256(data).hexdigest()
    if got != want:
        raise InputError('%s: SHA-256 %s, given %s' % (path, got, want))
    return json.loads(data.decode('utf-8')), got


def flatten(value, prefix, out):
    if isinstance(value, dict):
        if not value:
            out[prefix] = {}
        for k in sorted(value):
            flatten(value[k], '%s.%s' % (prefix, k) if prefix else k, out)
    elif isinstance(value, list):
        if not value:
            out[prefix] = []
        for i, x in enumerate(value):
            flatten(x, '%s[%d]' % (prefix, i), out)
    else:
        out[prefix] = value
    return out


def diff_paths(a, b):
    fa, fb = flatten(a, '', {}), flatten(b, '', {})
    return [k for k in sorted(set(fa) | set(fb)) if fa.get(k, '<absent>') != fb.get(k, '<absent>')]


def check(identity, verdict, prerun_config, prerun_config_sha, prerun_job, launch_roots, launch_config):
    """Pure rule; returns (problems, allowed differences seen)."""
    problems, allowed = [], []
    if identity.get('state') != 'identity_passed':
        problems.append('prerun identity state %r, needed identity_passed' % (identity.get('state'),))
    if identity.get('config_sha256') != prerun_config_sha:
        problems.append('identity.json names config %r, the given config_v3.json is %s' % (identity.get('config_sha256'), prerun_config_sha))
    if verdict.get('state') != 'workers4_confirmed':
        problems.append('prerun workers verdict %r, needed workers4_confirmed' % (verdict.get('state'),))
    tested, launch = prerun_job.get('roots') or [], launch_roots.get('roots') or []
    if [r.get('root_id') for r in tested] != [r.get('root_id') for r in launch]:
        problems.append('roots differ in membership or order: tested %s, launch %s' % ([r.get('root_id') for r in tested], [r.get('root_id') for r in launch]))
    else:
        for t, l in zip(tested, launch):
            for path in diff_paths(t, l):
                if path == ALLOWED_ROOT_FIELD:
                    allowed.append('%s: %s' % (t['root_id'], path))
                else:
                    problems.append('%s: root field %s differs between the prerun and the launch' % (t['root_id'], path))
            if not SHA_RE.match(str((l.get('basis') or {}).get('sha256'))):
                problems.append('%s: the launch basis SHA %r is not a signed full SHA-256' % (l.get('root_id'), (l.get('basis') or {}).get('sha256')))
    for path in diff_paths(prerun_config, launch_config):
        if path in ALLOWED_CONFIG_PATHS:
            got = flatten(launch_config, '', {}).get(path)
            if got != FROZEN_MARK:
                problems.append('config %s: the launch side is %r, not the start-made mark' % (path, got))
            else:
                allowed.append('config %s' % path)
        else:
            problems.append('config %s differs between the prerun and the launch' % path)
    return problems, allowed


def main(argv=None):
    ap = argparse.ArgumentParser()
    for name in ('identity', 'verdict', 'prerun-config', 'prerun-job', 'launch-roots', 'launch-config'):
        ap.add_argument('--' + name, nargs=2, metavar=('PATH', 'SHA256'), required=True)
    ap.add_argument('--out', default=None)
    a = ap.parse_args(argv)
    try:
        docs = {k: load(*getattr(a, k.replace('-', '_'))) for k in ('identity', 'verdict', 'prerun-config', 'prerun-job', 'launch-roots', 'launch-config')}
    except (OSError, ValueError, InputError) as exc:
        print(json.dumps({'kind': 'input_error', 'reason': str(exc)}, ensure_ascii=False))
        return 3
    problems, allowed = check(docs['identity'][0], docs['verdict'][0], docs['prerun-config'][0], docs['prerun-config'][1], docs['prerun-job'][0],
                              docs['launch-roots'][0], docs['launch-config'][0])
    result = {'schema': 'cl107-launch-vs-prerun-v1', 'passed': not problems, 'problems': problems, 'allowed_differences': allowed,
              'inputs': {k: {'path': getattr(a, k.replace('-', '_'))[0], 'sha256': v[1]} for k, v in docs.items()},
              'note': 'attach this result to the formal v3 approval material; a failure needs renewed assessment or a rerun of the affected test'}
    data = (json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + '\n').encode('utf-8')
    if a.out:
        with open(a.out, 'xb') as fh:
            fh.write(data)
    sys.stdout.write(data.decode('utf-8'))
    return 0 if not problems else 1


if __name__ == '__main__':
    sys.exit(main())
```

### 3.4. `cl107_formal_v3/SOURCE_AUDIT_C1_P1.md` (full text, SHA-256 3e11af2ac547c0dfc5fc24e579d88529c946b57d61e0ef36d11c8e9c65a58980)

```markdown
# SOURCE_AUDIT_C1_P1（CL107 r5，2026-11-08，只做静态审计，未改代码）

本文件回应跨家族复审 v6（`cl108_cross_review/cross_review_06/response.md`，`1360a2c7…`）的 C1 和 P1(1)。依据是 `PROMPT_CL107r5_review_fixes_local.md`（`5e0de902…`）第 3 条。

**结论先行：第 (i) 项触发了 PROMPT 的停止条件——模型构建早于数据集打乱。** 第一次交回时在这里停下。用户已于 2026-11-08 放行，放行推理写在 (i) 的末尾；随后第 4–6 条已完成。第 (ii)、(iii) 项照常完成。

## 核对的文件

本地副本的 SHA 都与 application v2 的 `bound_source_sha256` / `entry_code_sha256` 逐一相同。

| 文件 | 本地副本 | SHA-256 |
|---|---|---|
| `train_entry.py`（rev10） | `cl98_server_test_d0_tools/cl99_formal/rev10/src/train_entry.py` | `4cb72ba63f6a0a5ef1d23b6c959936ef2eb5afe96509bb0301d9d20330ed3329` |
| `entry_samples.py`（rev10） | 同目录 | `24295974a598970de1109a2dc9f94d517c6b73841a5a55cc64399cee468f5452` |
| `entry_determinism.py`（rev10） | 同目录 | `62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e` |
| `unitraj/datasets/base_dataset.py` | `readonly_consumer_binding_20261026/originals/project/unitraj/datasets/base_dataset.py` | `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3` |
| `unitraj/datasets/autobot_dataset.py` | 同上目录 | `620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41` |
| `unitraj/datasets/common_utils.py` | 同上目录 | `f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a` |
| `unitraj/models/autobot/autobot.py` | `…/unitraj/models/autobot/autobot.py` | `ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431` |
| `unitraj/models/base_model/base_model.py` | `…/unitraj/models/base_model/base_model.py` | `86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65` |

## (i) `seed_all`、`build_dataset`（含 base_dataset 第 528 行打乱）与模型构建的先后顺序 —— **停止条件**

`train_entry.py`（`4cb72ba6…`）的训练流程按下面的顺序执行：

| 顺序 | 行号 | 代码 |
|---|---|---|
| 1 | 663 | `entry_determinism.enable_strict_determinism(rt.torch)` |
| 2 | 665 | `seeded = entry_determinism.seed_all(values['seed'], rt.torch, rt.np, rt.pl)` |
| 3 | 669 | `cfg = resolve_model_config(rt, values)` |
| 4 | **673** | **`model = rt.build_model(cfg)`**：模型构建 |
| 5 | 674 | `dataset, rows = build_data(rt, values, cfg, events)` |
| 5a | 532–534 | `build_data` 内部：先记 `numpy_state_sha`（532），再在 `ShuffleTrace` 中调用 `rt.build_dataset(cfg, val=False)`（533–534） |
| 5b | base_dataset 39–53、528 | `build_dataset` → `AutoBotDataset.__init__` → `BaseDataset.load_data`；`use_cache` 为真时走第 53 行的 `get_data_list`，在第 **528** 行执行 `np.random.shuffle(data_list)` |

`rt.build_model` 就是 `train_entry.py:186–188` 的 `model_class(config=config)`，即 `AutoBotEgo(config=config)`。

**模型构建（第 673 行）早于数据集打乱（第 528 行，在第 674 行的调用之内）。** 所以不能写「模型构建不可能影响数据顺序」。按 PROMPT 第 3 条 (i) 和文末的规定，在此停下报告。

供裁定参考的静态事实如下。它们只是对源码的阅读，不改变上面的结论。

1. **`AutoBotEgo.__init__` 和 `BaseModel.__init__` 里没有找到调用 NumPy 随机数的地方。**
   - `autobot.py` 中 NumPy 只出现在 `np.sqrt(2)`（第 24、62、142、174 行），用作初始化增益，不是随机调用。
   - 参数初始化用的是 `nn.init.xavier_normal_` / `xavier_uniform_`（第 24、62、142、174、213、230 行），它们消耗 torch 的随机数。
   - `base_model.py` 的 `__init__`（第 14–21 行）只在 `config['eval_nuscenes']` 为真时加载 NuScenes。`configs/config.yaml:29` 中它是 `False`。
   - `base_model.py:341–363` 的 `torch.rand` 在 `convert_to_fmae_format` 里，不在构造路径上，而且是 torch 随机数。
2. **无法判断：** `pytorch_lightning.LightningModule` 和 `torch.nn.Module` 构造器内部是否会触碰 NumPy 的全局随机数状态。这两部分本地没有绑定 SHA 的副本，没有审计。
3. **方向：** 预跑不构建模型。如果模型构建实际上消耗了 NumPy 随机数，预跑在第 528 行的打乱结果就会和旧运行（构建了模型）不同，身份比较会得到 `identity_mismatch`，不会出现误判通过。反过来，正式 v3 运行和旧运行一样会构建模型，所以不受预跑这一省略的影响。
4. **可用的旁证：**
   - 入口在打乱之前记录 `numpy_state_before_build`（`train_entry.py:532`、`537`），写进旧运行的 `run_events.jsonl`；
   - 预跑的 `identity.json` 也会记录同一个值（`job_prerun.py` 的 `build_manifest`）；
   - 两者相等，就说明在这台服务器上模型构建没有改变 NumPy 状态。
   - 旧运行的事件文件在服务器上，本地没有，本轮没有读取。

可能的处理方向（由用户裁定，本轮未做）：
- 接受上面的静态阅读和预跑结果（不一致时会失败）；
- 或者让预跑比对 `numpy_state_before_build` 与旧运行事件；
- 或者让预跑在打乱之前构建模型、但不使用它。

后两种都要改 `job_prerun.py`，不涉及 rev10。

**用户裁定（2026-11-08，放行停止条件 3(i)）及推理：**

1. **对预跑：** 模型构建早于打乱，最多只会让预跑出现 `identity_mismatch`，也就是误判失败，不会误判通过。原因是预跑不构建模型。如果模型构建消耗了 NumPy 随机数，预跑在 `base_dataset.py:528` 的打乱就会与旧运行不同，身份比较因此失败；如果没有消耗，两者相同，身份比较通过。不存在模型构建让一个错误序列看起来正确的路径。
2. **对正式 v3：** 正式 v3 与旧运行（`formal-s20261006-main`）走的是同一条 rev10 路径：同一个 `train_entry.py`（`4cb72ba6…`）、同一个 `autobot.py`（`ab3e1f1e…`），并且都按第 673 → 674 行的顺序先构建模型、再装配数据。所以模型构建对 NumPy 状态的影响在两边完全相同，不会造成正式 v3 与旧运行之间的序列差异。
3. **出现 mismatch 时的对照：** 预跑在打乱之前已记录 `numpy_state_before_build`，见 `job_prerun.py` 的 `build_manifest`，写在 `identity.json` 的 `build.numpy_state_before_build` 中，与 `train_entry.py:532、537` 是同一个函数。若预跑出现 `identity_mismatch`，就先把这个值与旧运行 `run_events.jsonl` 中 `shuffle_trace` 事件的同名值 `numpy_state_before_build` 对比：
   - 两者不同，说明差异来自省略的模型构建；
   - 两者相同，说明差异另有来源，须另查。

   旧运行事件文件在服务器上（`…/runtime/task_CL99_formal/formal-s20261006-main/runs/bdd7bd7001924031be56297455f9bca2/`），读取它需要另批一次状态读取。

## (ii) 实际 dataset 类与 collate 路径中的随机调用

实际路径：
- dataset 是 `AutoBotDataset`（`autobot_dataset.py:4–7`，只调用 `super().__init__`），父类是 `BaseDataset`（`base_dataset.py:26`）；
- 外层包装是 `IdentityTrackingDataset`（`entry_samples.py:137–152`）；
- 读取走 `BaseDataset.__getitem__`（`base_dataset.py:502–513`）；
- collate 走 `IdentityTrackingDataset.collate`（`entry_samples.py:149–152`），它再调用 `BaseDataset.collate_fn`（`base_dataset.py:472–493`）；
- DataLoader 由 `train_entry.py:332–337` 的 `build_loader` 构建，没有传 `worker_init_fn`。

在上述文件中搜索 `random`、`np.random`、`torch.rand*`、`torch.randperm`、`shuffle`、`seed`、`worker_init`，命中如下：

| 位置 | 调用 | 是否在训练读取路径上 |
|---|---|---|
| `base_dataset.py:528` | `np.random.shuffle(data_list)`（`get_data_list`） | **在**。属于数据集装配阶段（`__init__` → `load_data`，第 53 行），不在 `__getitem__` 或 collate 中，就是第 (i) 项里的那次打乱 |
| `base_dataset.py:92` | `np.random.shuffle(data_list)`（`load_data` 的建缓存分支） | 不在。只有 `use_cache` 为假且没有缓存时才走这一分支；v3 的 `use_cache` 为 `true`，走第 53 行 |
| `base_dataset.py:979` | `np.random.choice`（`sample_from_distribution`，第 951 行） | 不在。`datasets/` 下找不到调用方 |
| `base_dataset.py:1043、1048、1090、1102` | `set_seed`、`DataLoader(shuffle=True)`（模块级函数 `draw_figures`、`split_data`） | 不在。这是调试或拆分用的独立函数，训练路径不调用 |
| `common_utils.py:250–253` | `set_random_seed`（`random.seed`、`np.random.seed`、`torch.manual_seed`） | 不在。`datasets/` 下找不到调用方 |
| `common_utils.py:528` | `np.random.choice`（`DynamicSampler`，第 494 行起） | 不在。`build_loader` 没有传 sampler，`DynamicSampler` 没有被使用 |
| `entry_samples.py:211–217` | `torch.randperm`（`distributed_order`） | 不在。这是曝光记录核对用的重放函数，不在 dataset 或 collate 中 |
| `BaseDataset.__getitem__`（502–513） | 无 | 只按键读取 H5 记录 |
| `BaseDataset.collate_fn`（472–493） | 无 | 只做 `np.stack` / `torch.from_numpy` |
| `IdentityTrackingDataset`（137–152） | 无 | 只附带索引 |
| worker_init | 无 | `build_loader` 不传 `worker_init_fn` |

结论：在 dataset 的 `__getitem__` 和 collate 路径上，没有找到任何随机调用。唯一处于训练读取流程中的随机调用是装配阶段第 528 行的打乱，即第 (i) 项。

还有两项无法静态判断，它们会由预跑新增的记录（`loader_record`）实际记下：
- torch DataLoader 的 worker 会用 generator 生成的 base seed 给每个 worker 设置 torch 和 Python 的 `random` 种子（torch 的内部行为）。上面的数据路径不调用这些随机数，所以按源码不影响读出的值；但服务器上 torch 2.11 的内部实现没有绑定副本，无法静态确认。
- 实际 dataset 的类继承链以及 collate 的限定名。

## (iii) 申请 v3 中 `train_shuffle` 的值及其对 sampler 类型的决定

- **取值：** application v2 a2 表（`FORMAL_RUN_APPLICATION_v2.md:132`）中 `train_shuffle` 为 `false`；v3 没有改这个字段（`CONFIG_DIFF_v2_TO_v3.json` 中它属于相同字段）。`FORMAL_CONFIG_v3_DRAFT.json` 中的值也是 `false`。
- **传递：** `train_entry.py:335–336` 的 `build_loader` 把它作为 `shuffle=values['train_shuffle']` 传给 `rt.DataLoader`，训练流程中 `sample_indices` 为 `None`（`train_entry.py:684`，传入的是完整数据集），同时传 `generator` 和 `persistent_workers=False`，不传 `sampler`、`batch_sampler`、`worker_init_fn` 和 `in_order`。
- **对 sampler 的决定：** torch DataLoader 的规则是 `shuffle` 为假时用 `SequentialSampler(dataset)`，再包一层 `BatchSampler(sampler, batch_size, drop_last)`。在本地 torch 2.8.0（`dataloader.py`，`6161c128…`）中是第 388、390、394 行；`in_order` 默认是 `True`（第 261 行）。
- **局限：** 服务器上的 torch 是 2.11.0，它的 `dataloader.py` 没有绑定副本，`bound_import_sha256` 只绑定了 `torch/utils/data/sampler.py`（`817f818a…`）。所以服务器上的实际类名和 `in_order` 的值，由预跑的 `loader_record` 记录，不在这里推定。
```

### 3.5. `cl107_formal_v3/FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md` (full text, SHA-256 d1d52c131c8215bd960c1f9b34c0513cb586494975898a1e42039ff7bc77561c)

```markdown
# 冻结等价补充 v0（草稿，2026-11-07，未签字）

本补充附于 `plan_2026-10-31_first_training/freeze_candidate/TRAINING_DATA_FREEZE_RECORD_v1_SIGNED.md`（`ea217f1d…`），说明重排后的 20 个训练根与原冻结根之间的对应关系。它只汇总已有证据，不改变原冻结记录，也不构成对新根的任何认可。本稿是草稿，签字栏空着。

依据：裁定 `plan_2026-10-31_first_training/RULINGS_2026-11-06_1157_repack.md`（`cca4c203…`）；正式申请 v2 `cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md`（`943b222c…`）；重排工具 `cl104_repack/FINAL_SHA_CL104r2.txt`（`9834d109…`）与 `cl104_repack/FINAL_SHA_CL106r2.txt`（`479f4f14…`）；旧运行 `sample_manifest.jsonl`（`a5a28b88…`，只用其 SHA）。

按用户 2026-11-07 对 B.2 的裁定，本补充签字后的版本 `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md` 将成为 `T8_ROOTS_V3.json` 中每根的验收依据（`basis`）。它由正式 v3 启动以只读方式部署到 `P/code/task_CL107_formal_v3/frozen/`，路径和 SHA 都受绑定。签字之前，根表中的 `basis` SHA 是占位值，不得冻结。这是本稿和 v3 根表中唯一的占位。

## 1. 等价的定义

一个新根与对应的旧根「等价」，指下面四条同时成立：

1. HDF5 组的集合与组名（键）相同。
2. 每个数据集的 dtype、shape 和数据字节都相同。这里比较的是数据集的逻辑值字节：定长类型比较数组的值，变长字符串比较带长度前缀的元素内容。比较对象不是 HDF5 的原始存储字节（堆或块的布局）。
3. 根组的 attrs 相同。
4. `file_list.pkl` 的键和键顺序相同。每行的 `h5_path` 为绝对路径，并解析（realpath）到对应的新 `0.h5`，即 `P/data/h5_trainorder/<root_id>/0.h5`；其他字段不变。

这四条由 `verify_repack.py`（`9a38222f…`）逐根检查，结果写在 verify 输出的 `passed` 和 `problem_count` 中。`repack_h5.py`（`36560d15…`）只改写 `h5_path`，保留 `file_list.pkl` 的键、键顺序和其他字段。verify 核对的是 `h5_path` 解析后的目标，不核对路径字面写法。

## 2. 不等价之处（披露）

1. **物理布局和整文件 SHA 不同。** 新 `0.h5` 按训练读取顺序重排，整文件字节和 SHA-256 都与旧文件不同。所以 `artifact_sha256` 需要一张新旧映射表（第 4 节）；旧值仍是 application v2 中 `train_roots[*].artifact_sha256` 的值。`file_list.pkl` 也因为 `h5_path` 改变而有新的 SHA。
2. **小数据集的存放位置有偏移。** 小于 2,048 B 的数据集由 HDF5 的小数据聚合器放置，可能离本样本的大数据有一段距离。这里只报告偏移量（count、max、p99、median，单位 MiB），不作判定。它只是存放位置不同，数值没有差别。20 根中最大的 max 是 52.64 MiB（根 0006-r2）。
3. **HDF5 版本不同。** 服务器上重排和 verify 用的是 HDF5 2.0.0（verify 输出的 `hdf5_version` 字段）。本机测试用的是 HDF5 1.10.7（WSL，h5py 3.6.0，numpy 1.21.5）。本机测试只覆盖逻辑，不能代替服务器上的结果。

## 3. 账本口径

账本中的 COMMITTED 只表示这块空间已结算，不表示数据已被认可。每根的 done 记录也写着 `"ledger": "COMMITTED (space only, not data acceptance)"`。

## 4. 等价表

逐根的表由 `make_addendum.py`（`21986f28…`）生成，只读取 `cl104_repack/evidence/` 下的状态读取证据。每个文件都先按 `FILE_NAME_MAP.json` 核对 SHA 和大小；旧 SHA 必须与 application v2 逐一相等，否则脚本停下，什么也不写。

- `EQUIVALENCE_TABLE.json`（本轮生成：`2e57cd44ec5094f799434932118caf3f5a0feb8787a7b61d69ee51df87986587`）
- `EQUIVALENCE_TABLE.md`（本轮生成：`b59616164d80bb85595788af531e7231df46fcf418de0a014bc174a42e4372a9`）

本轮状态：20 根全部已填（0007 来自 pilot，其余来自剩余阶段），没有待填。依据截至剩余阶段 read_05。20 根都满足：verify `passed=true`、`problem_count=0`、同输入 order-only `passed=true`、`u_before_close = u_after_close`。服务器 HDF5 都是 2.0.0，committed 合计 481,355,632,640 B。

每根的原依据（v2 根表 `T8_ROOTS_FINAL.json`，`8b6c1a8a…`，中该根的 basis）也写在等价表里：18 根是 BATCH_RECEIPT 或 D_PARENT_RECEIPT，0001 和 0008 是 ACCEPTANCE_*.json。

| 根 | 原依据路径 | 原依据 SHA-256 | 注 |
|---|---|---|---|
| train-s02-batch-0001-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_675f6a5dba724b13a7c382cb01884083.json` | `2a3c203d4ab23724fc4dcadccf5672763925502b696f2726e660005de256cf85` | 原为 CLOSED_RESIDUAL 经裁定接收，重排只改物理布局，不改变内容与接收条件 |
| train-s02-batch-0002-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0002/run-1793324090858532204/BATCH_RECEIPT.json` | `c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2` |  |
| train-s02-batch-0003-autobot-full-r2 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0003/run-1793357096154027779/BATCH_RECEIPT.json` | `1e9216e1487c7551180ddb7539a71a32d7e611b6ed4f504059b697e8c41ef725` |  |
| train-s02-batch-0004-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0004/run-1793357096154027779/BATCH_RECEIPT.json` | `6d53a70354c7d832ebf5d20e4b34c64fd96fdd3d490af7b0335b6b2e7c7249b8` |  |
| train-s02-batch-0005-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0005/run-1793357096154027779/BATCH_RECEIPT.json` | `1a7f76860482878b60eefd652e9c1b277e958869be30199df7e3c4d6e41fd2f4` |  |
| train-s02-batch-0006-autobot-full-r2 | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL65_h5_batch0006_r2/D_PARENT_RECEIPT.json` | `a4e760c57cc72e6af5a6453a2051ac8078cb50e94ee48b09f82d646d2dbf9172` |  |
| train-s02-batch-0007-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL72_h5_serial/train-s02-batch-0007/run-1793119436212479036/BATCH_RECEIPT.json` | `2cf74cfa5c1817c03f1a778eb3205f3d60ec285cba1d7779bed1a75b7674b899` |  |
| train-s02-batch-0008-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/acceptance/ACCEPTANCE_b7e7505aaaf54087aa1aa77c625496bf.json` | `e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d` | 原为 CLOSED_RESIDUAL 经裁定接收，重排只改物理布局，不改变内容与接收条件 |
| train-s02-batch-0009-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0009/run-1793170699599229445/BATCH_RECEIPT.json` | `d06936419f02b036425f5b593be646bfa22d967c2bced8b40c43b8475de7eaba` |  |
| train-s02-batch-0010-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0010/run-1793170699599229445/BATCH_RECEIPT.json` | `acf035d72d1a056bd99e461b0a2d144232fff7a22801e215bd5c80f926e8bcc4` |  |
| train-s02-batch-0011-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0011/run-1793170699599229445/BATCH_RECEIPT.json` | `c76028dd05e65aa7e3a9a63853ffe590c95d78855b99f7e9728b3b5c8923ef7b` |  |
| train-s02-batch-0012-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0012/run-1793170699599229445/BATCH_RECEIPT.json` | `2635996c6e18e96a0287d3141521807818591c744d144cce119e3d706fcdd6c7` |  |
| train-s02-batch-0013-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0013/run-1793170699599229445/BATCH_RECEIPT.json` | `f64ef8eac9d9936da0912a29561ee4a99989bca94d2df2ccbfb8834bd0c623d5` |  |
| train-s02-batch-0014-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0014/run-1793170699599229445/BATCH_RECEIPT.json` | `970a11900cb93182fb4c1b4df33f2c1fd4231d63f86b526112d265540c83a3db` |  |
| train-s02-batch-0015-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0015/run-1793170699599229445/BATCH_RECEIPT.json` | `c5ee5ee1e7efbc65d1acdb3a0b5517f5f3a55b161cb32394a54a2108a111b280` |  |
| train-s02-batch-0016-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0016/run-1793170699599229445/BATCH_RECEIPT.json` | `c3490a6ac071fb8ae534e62c6023f539b8c5e20d1905824176d6d35fd064637f` |  |
| train-s02-batch-0017-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0017/run-1793170699599229445/BATCH_RECEIPT.json` | `122842c4bbe3882ced1d4d667e1a889f53f2c0e7024ca0d7d500f7e76e7ad064` |  |
| train-s02-batch-0018-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0018/run-1793170699599229445/BATCH_RECEIPT.json` | `06f9b62a5d4cc1a84f13f77a04e7d172164c37ef47a528a3d061aa62ffe57ee6` |  |
| train-s02-batch-0019-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0019/run-1793170699599229445/BATCH_RECEIPT.json` | `15e76a2a026e3c8859feb0f60b59f9885d26ca5cf4c1adad3978d84aee229d78` |  |
| train-s02-batch-0020-autobot-full | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0020/run-1793170699599229445/BATCH_RECEIPT.json` | `f0a440361bd6189f555a31d575d22b4b43d5090c4ba38e9543aa0edc9c480ee7` |  |

## 5. 剩余阶段终态与顺序证据

**剩余阶段终态：** `completed_verified`。
- 服务器路径：`P/code/task_CL106_repack_rest_s01/job/terminal.json`
- 本地证据：`cl104_repack/evidence/repack_status_rest/read_05/attempt_01/files/ee974d2665995e3d_terminal.json`，SHA-256 `28cf6e1207a0d6c1c7da2f4484a41e31ce117b00b821061887b7cad99751c99a`
- 服务器时间：2026-11-07 21:14:59 CST
- 读取这份证据的是 rest 状态读取 read_05，其 `rows.jsonl` 的 SHA 为 `4a960c391fa0ae16c02b464c80974c6583bf1aa52f2ef194f9050ae7464a152d`。

**顺序证据分三环，各自的范围如下。每一环只证明它那一栏写的范围；第 ③ 环要等预跑。**

| 环 | 内容 | 证据 | 范围 |
|---|---|---|---|
| ① 预检 `--order-only` | 2026-11-06 23:14:22 CST，剩余阶段预检时运行一次。只读原始的 `file_list`，按 seed 20261006 重放 705,832 行，与旧 manifest（`a5a28b88…`）对比，0 处不一致 | `order_only.jsonl` `5aa2b4b54a6b621d361b33bfddfae3cd2f29927fca5a45cd671376b444413543` | 只覆盖原始输入，不读任何新文件。各根 done 记录中的 `order_only_same_inputs` 都是这一次结果的副本（20 根的 `output_sha256` 都是 `5aa2b4b5…`），不是逐根重新核对 |
| ② 各根 `verify --root` | 核对新 `file_list.pkl` 的键和键顺序与原来相同（`verify_repack.py` 第 160–161 行：`list(new_list) != list(old_list)` 就记一处问题）。20 根都是 `passed=true`、`problem_count=0` | 各根的 verify 输出，见第 4 节和等价表 | 只核对 `file_list` 的键与键顺序，以及数据内容的等价，不经过正式训练的读取路径 |
| ③ 正式读取路径上的序列身份 | 用 v3 配置和 rev10 读取路径构建 705,832 行，与旧 manifest 逐行比较 `(root_id, h5_name, record_key)` | 待预跑（`job_prerun.py`，见 `PRERUN_REQUEST_DRAFT.md`） | 待预跑 |

## 6. 签字

**签字段落（草稿，签字版定稿时写入）：**

> 签字人在本补充第 1 节所定义的「内容等价」范围内，接收第 4 节等价表所列的 20 个新文件（新 `0.h5` 及其 `file_list.pkl`，以表中的新 SHA-256 为准），作为对应原冻结根的训练输入。
>
> 原有的接收条件全部保留：各根的原依据见第 4 节；其中 0001、0008 原为 CLOSED_RESIDUAL 经裁定接收（残余接收），重排只改物理布局，不改变内容与接收条件。
>
> 本签字不证明第 5 节第 ③ 环（正式读取路径上的序列身份，待预跑），也不授权训练；正式训练另需单独批准。

| 角色 | 签字 | 日期 |
|---|---|---|
| 用户 | | |
| 审查方 | | |
```

### 3.6. `cl107_formal_v3/EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md` (full text, SHA-256 b27ba361dce24d04375ddc6dac1f629b1d5e730bdffd9b6d5cd1d66ec7b4985c)

```markdown
# 评估侧登记补充 v0（草稿，2026-11-08）

**依据该裁定；措辞待定稿后写定 SHA，须在正式训练启动前冻结。**

- 裁定：`plan_2026-10-31_first_training/RULINGS_2026-11-08_0030_eval_side.md`，SHA-256 `bba0e6359c84243d2f8267942c06f31d729b06ce9da30040d4532d8588449f1d`。用户原文：「我决定(a) 加、(b) 不加、(c) 加。」
- 措辞来源：跨家族复审 v6 `cl108_cross_review/cross_review_06/response.md`（`1360a2c7840f119b01e0b6bb833b61376f1a802e0c7ae9c11703bd6c01ed20ef`）Q5 节。下面的 Minimal wording 原样收录，未改动。
- 效力按裁定：(a) 和 (c) 以本补充的定稿措辞为准，按 F2 须在正式训练启动前冻结（写定 SHA），并且不得在看到 D2/dev 结果之后修改；(b) 不加入。
- 本稿尚未定稿，也未冻结，因此还不是登记记录。

## (a) 最坏可得损失及其与 headroom 的相关 —— 加入（用户裁定）

**定位：** 只作描述性的敏感性诊断，不作为「headroom 只是对称敏感性」的证据，不进入任何门槛（复审 V1）。

Minimal wording（复审 V1 原文）：

> For each window, define worst loss as
> \(L_w=\max_{a\in\mathcal A_w\cup\{\mathrm{abstain}\}}[\ell_w(a)-\ell_w(S_0)]\),
> using the same admissible actions and loss metric as oracle headroom. Aggregate to \(L_d\) using the same window weighting as \(H_d\). Retain structural-zero windows/days. Report paired day-level \(H_d,L_d\), missingness and action-set coverage, and a prespecified Spearman correlation using average ranks for ties; report undefined correlation when either variable is constant. Failed/missing evaluations are not converted to zero. This analysis is descriptive only, with no gate, threshold or confirmatory use.

附加说明（复审 V1 原文）：

> If actions are searched incompletely, label the extrema as **observed over the evaluated action set**, not globally achievable oracle extrema.

## (b) G_direct 在 20/30/40 个 vehicle-day 上的学习曲线 —— 不加入

不加入（用户裁定，理由见复审 V2）。

## (c) G_direct 的 dev OOF 分组单位定为 vehicle-day —— 加入（用户裁定）

**定位：** vehicle-day 是相关 OOF 计算中明确的最小分组单位（复审 V3）。

Minimal wording（复审 V3 原文）：

> The OOF grouping unit is vehicle-day. All windows and all action rows from one vehicle-day belong to one fold; no action-level or window-level random split is permitted. Every required inner/outer split respects this grouping. OOF predictions for a day come from models and fitted preprocessing that excluded that day. Threshold selection, precision screening and positive-control calculations use the prespecified day-weighted OOF procedure and frozen fold assignment. Before use, validation must assert group disjointness and absence of held-out-day leakage.

附加说明（复审 V3）：保留协议原有的限定。vehicle-day 分组不能消除跨天共享的车辆和日期依赖。复审原文：

> Also preserve the protocol’s existing qualification: vehicle-day grouping does **not** remove shared vehicle/date dependence across days. Any coarser grouping must follow the predeclared dependence-handling procedure, not a post-result preference.

## 定稿与冻结

| 项 | 状态 |
|---|---|
| 定稿措辞 | 待定稿 |
| 定稿版 SHA-256 | 待定稿后写定 |
| 冻结时点 | 须在正式训练启动前 |
```

### 3.7. `cl107_formal_v3/PRERUN_REQUEST_DRAFT.md` (full text, SHA-256 466eedc4e03597dfc460a693633e0861cac8af03a0dc0fd4839685fef55b0704)

```markdown
# 重排后预跑作业申请草稿（CL107 C，2026-11-07，未申请，未授权）

本草稿只供审查，不申请启动。20 根都已补齐，剩余阶段终态为 `completed_verified`（2026-11-07 21:14:59 CST），启动 stdin 已经能够生成，见第 2 节。

## 1. 作用

正式 v3 启动之前，用 v3 配置和同一条 rev10 读取路径做两件事：

1. 确认训练样本序列与旧运行完全相同；
2. 测量 workers 2 和 workers 4。

预跑全程不建模型、不建优化器，`CUDA_VISIBLE_DEVICES=''`，不调用账本，不预占空间。

## 2. 批准行与 stdin

| 步骤 | 批准行 | stdin SHA-256 |
|---|---|---|
| 启动（一次 SSH，不重试） | `批准 CL107：重排后预跑作业脱离启动` | `19ccb000d106574ea36c96ccb05bae7b69ddc17aa04c0077f33147155e957ca6`（由 `set_prerun_sha.py` 生成，绑定 `T8_ROOTS_V3.json` `2167f64a…`） |
| 状态读取（每次一 SSH，每次另批，各占一个 `read_NN` 组） | `批准 CL107：重排后预跑作业状态读取` | `05b3ba9ffa36fac4fd75f670e31e12d802cbb913af45f1c908c60645f97d97d3` |

- **启动 SSH：** 限时 300 s，只用一次。退出码、超时或结果不明时都不重试，也不第二次启动。SSH 结束不能证明远端作业已经结束。
- **状态读取：** 远端文件是 `tpack_t7r1/remote_t7_status.py`（`4d016635…`），与 CL106 状态读取逐字节相同，只读不写。

## 3. 服务器上做什么

**启动 SSH（远端脚本嵌在 `run_prerun_start.py` 的 `REMOTE_SRC` 中，token 扫描与编译都已通过）：**

1. 核对账号和主机。
2. 确认部署目录 `P/code/task_CL107_prerun_s01` 和写入域 `P/runtime/task_CL107_prerun` 都不存在，且路径中没有符号链接。
3. 确认 `P/code/task_CL106_repack_rest_s01/job/terminal.json` 存在，且 `state` 为 `completed_verified`。不满足就不启动。
4. 写入部署文件（`0444`）和 `job/job.json`，创建写入域。
5. 以 `start_new_session` 脱离启动 `job_prerun.py`。环境变量为 `PYTHONHASHSEED=20261006`、`CUDA_DEVICE_ORDER`、`CUBLAS_WORKSPACE_CONFIG`、`CUDA_VISIBLE_DEVICES=''`。

**部署文件（都按 SHA 绑定）：**

| 文件 | SHA |
|---|---|
| `job_prerun.py` | 本目录版本 |
| `job_repack.py` | `2b177d61…` |
| `compare_manifest_identity.py` | `93cae7ff…` |
| `tpack_wk_r2/job_rb.py` | `ea4bc7a3…` |
| `tpack_wk_r2/job_wk.py` | `81e96b2c…` |
| `cl99_formal/remote_formal_start.py` | `7d12b0f4…` |
| `cl99_formal/job_formal.py` | `de7f8d0d…` |

后四个文件只用 ast 取出指定的定义来执行，文件的其余部分不运行。

**作业（`job_prerun.py`）的步骤：**

1. 核对环境变量和部署文件的 SHA，再核一次剩余阶段的终态。
2. 对 `P/runtime/task_CL106_repack/repack.process.lock` 加 `flock(LOCK_EX|LOCK_NB)`，持有到作业结束。拿不到就以 `stopped_locked` 结束。这个文件不由预跑创建。
3. **身份步骤（单独的子进程）：**
   - 用正式启动的 `read_frozen()` 读 20 根新的 `file_list.pkl`，核对 count、键格式、h5 路径和新 `file_list_sha256`。不符就以 `stopped_frozen` 结束。
   - 用 `job_formal.py` 的 `run_config()` 生成 v3 配置，并核对它与本地 `FORMAL_CONFIG_v3_DRAFT.json` 逐字段相同，只有两项冻结 SHA 例外。不同就以 `stopped_config` 结束。
   - 按 `train_entry.py:663–677` 和 `build_data` 的顺序生成 705,832 行，不建模型：resolve、代码核对、`load_runtime`、`check_bound_sources`、`check_read_layout`、严格确定性、`seed_all`、`resolve_model_config`、`ShuffleTrace` 包住 `build_dataset`、`build_manifest`、`manifest_bytes`、`check_membership`。
   - 用 `compare_manifest_identity.main()` 与旧 manifest（`a5a28b88…`）比较 `(root_id, h5_name, record_key)` 序列，并输出旧→新 artifact 映射。不一致就以 `identity_mismatch` 结束。
4. **吞吐步骤（主进程，先 workers 2，后 workers 4），每次依次做：**
   - 驱逐：按表序读其他根的新 `0.h5`，读够 90 GiB 为止；
   - 读一次驻留比例；
   - 调用 `job_repack.Job.loader_pass`：根 0002 的新文件，按旧 manifest 的请求顺序读 20,000 个样本，batch 128，SequentialSampler。
   - 计时开始前那一刻，读 `/proc/meminfo`（用 WK r2 的 `meminfo()`，M = min(MemTotal, MemAvailable) / 2），读驻留比例（mincore），并开始每 1 s 采样一次进程树 PSS（用 WK r2 的 `proc_tree` / `proc_kib`）。
5. 判定（`workers_verdict`），先核两道有效性门，再比较：
   - 任一次计时开始时驻留比例 ≥ 10%，或样本数、顺序不符 → `inconclusive`。
   - **PSS 采样有效性（r5，复审 P3）：** workers 2 和 4 两次中，任一次 PSS 记录的 `valid` 不为真 → `inconclusive`，并写明原因。`valid` 为真要同时满足四条：
     - 采样线程没有出现异常（异常会被记下，采样随即停止，线程不会静默死掉）；
     - 线程一直运行到 `stop()`；
     - `incomplete == 0`；
     - 样本数 ≥ `expected_min_samples` = max(3, floor(wall_s / 间隔) − 1)。
   - 只有两次测量和两次 PSS 记录都有效，才比较：samples/s(4) ≥ samples/s(2)，且 workers 4 的峰值 PSS ≤ M → `workers4_confirmed`；
   - 否则 → `workers4_not_confirmed`，停下等用户裁定，不自动退回 2。

**写入：** 都以独占方式创建，合计不到 1 MB。

- `job/{rows.jsonl, terminal.json, stdout.txt, stderr.txt, job_started.json, identity.stdout, identity.stderr}`
- `P/runtime/task_CL107_prerun/prerun/{config_v3.json, frozen_summary.json, identity.json, throughput_w2.json, throughput_w4.json, workers_verdict.json}`

两份各约 100 MB 的 manifest 只放在内存中，不写入磁盘。

**不做的事：** 不删除，不发信号，不碰 GPU，不碰账本；不修改旧运行目录、不加载其 checkpoint，只读取已绑定的旧 manifest（`a5a28b88…`）；也不碰 v3 正式运行的部署目录和写入域。

**证明范围（复审 P1(2)）：** 预跑只证明数据集索引序列的身份，即 `(root_id, h5_name, record_key)` 逐行相同。它不重新哈希 H5：manifest 行中的 `artifact_sha256` 取自所配置的根，不是对文件字节的独立核对。文件字节由正式入口核对，即 `entry_samples.check_read_binding` 会实际哈希每个 `0.h5` 和 `file_list.pkl`。所以预跑通过不能当作文件内容未变或接收已完成的证明。

## 4. 账本

本预跑没有找到要求预占的现有规则：它只写上面几个小文件，与以往的部署目录和状态读取做法相同。所以不预占，也不调用账本。

## 5. 估计耗时（推断）

依据是 CL106 pilot 的 read_03 证据：

- 驱逐：每次约 601 s（读 108 GB，约 180 MB/s）；
- workers 2 读新文件：计时 136 s，整个 `loader_pass` 调用约 166 s。

| 阶段 | 估计 | 依据 |
|---|---|---|
| 前置检查、加锁 | < 1 min | |
| `read_frozen`（20 × 约 19 MB 的 `file_list.pkl`） | 1–3 min | |
| 全量 `build_dataset`、manifest、比较 | 约 10–30 min | 单根装配约 30 s × 20 根，加上两份 705,832 行的解析。这一项没有直接测量 |
| 2 次 ×（驱逐约 10 min + 一次读取约 3 min） | 约 26 min | |
| **合计** | **约 40 min–1 h** | |

剩余阶段终态已在 2026-11-07 21:14:59 CST 写出（`completed_verified`），所以启动前置条件中的这一项已经满足。另一项前置条件，即能否拿到 `repack.process.lock`，要到启动时由作业自己判断。

## 6. 补齐后的生成顺序（都在本地）

1. 剩余阶段终态的状态读取（另批）。
2. `python -B make_addendum.py`
3. `python -B make_roots_v3.py`
4. `python -B make_run_formal_v3.py`
5. `python -B make_config_diff_v3.py`
6. `python -B set_prerun_sha.py`，然后交审查。

## 7. 披露

- **顺序效应风险：** 测量顺序固定为先 2 后 4，每次之前都驱逐 90 GiB，并核驻留比例 < 10%。即便如此，缓存和顺序效应也不能完全排除。WK r2 当时看到的正反向差异很大。所以本测量只按第 3 节的规则判定，不推出 2 和 4 之间的确定快慢。
- **PSS 的范围：** PSS 只在计时循环期间采样，每秒一次，是采样点上的值，不是连续的峰值。采样器类是本次新写的，读数函数用 WK r2 的原函数。WK r2 的整类 `Sampler` 没有复用，因为它还会查询 GPU。
- **身份比较的方式：** 新 manifest 在内存中交给 `compare_manifest_identity.main()`。为此替换了它的 `load()`，替换后的函数仍做原函数的那三项检查（SHA、逐行 JSON、四个键）。旧 manifest 仍由原函数从文件读取。
- **不建模型：** `train_entry` 在 `build_data` 之前会建模型，那一步只消耗 torch 的随机数。shuffle trace 绑定的是 numpy 的随机数，本预跑会记录并核对这次调用。
- **冻结 SHA：** 预跑生成的两项冻结 SHA 只是预跑时刻的值。正式启动会按同一规则重新生成，签字后 `basis` 改变，`frozen_root_record` 的 SHA 也会随之改变。
```

### 3.8. `cl107_formal_v3/FORMAL_RUN_APPLICATION_v3_DRAFT.md` (full text, SHA-256 e32635873a8135d86d1b4dd9c72b7d8ac42e24170f2b255242f95ebb857cd752)

```markdown
# 正式运行申请 v3 草稿（2026-11-07，不可冻结，启动未授权）

本草稿申请一次 `formal-s20261006-v3` 首种子主运行：rev10 入口，`--mode train`，`run_phase=formal`，目标 100 epoch。

**这次是从头运行：**
- `RUN_MODE="train"`，`PARENT=null`，不设 parent，不做 F8② 续跑；
- 旧运行 `formal-s20261006-main` 的 checkpoint、运行目录和输出都不用于这次运行，也不触碰。

**本草稿目前不可冻结，只剩一个原因：** 冻结等价补充还没有签字，20 根的 `basis` SHA 是占位值。这是唯一的占位。

20 根都已有证据：剩余阶段终态为 `completed_verified`，服务器时间 2026-11-07 21:14:59 CST。账本状态配对已于 2026-11-07 裁定，见第 (c) 节。在签字之前，`run_formal_v3.py` 在本地检查这一步就会拒绝，做不出 stdin，所以也没有可批准的 stdin SHA。

本草稿沿用 v2（`cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md`，`943b222c…`）的结构。下面只列与 v2 不同的地方；没有列出的字段，值都与 v2 相同。依据是 `CONFIG_DIFF_v2_TO_v3.json`：共 96 处不同，458 处相同，`outside_allowed` 为空。

依据：
- 裁定 `RULINGS_2026-11-06_1157_repack.md`（`cca4c203…`）；
- 用户 11-07 10:16 的同意：workers 2 → 4，以预跑测量确认；
- 用户本日对 B.2 的裁定：选 a；新根表、`run_formal.py` 的根表绑定、`exp_name`；运行名、部署目录、写入域全部新建。

## (a) 配置：与 v2 不同的全部字段

### a1. 启动作业与已裁定值

| 字段 | v2 | v3 | 理由 |
|---|---|---|---|
| `run_identity` | `"formal-s20261006-main"` | `"formal-s20261006-v3"` | 新运行，不与旧运行冲突 |
| `decisions.load_num_workers` | `2` | `4` | 用户 11-07 10:16 同意；以预跑判定 `workers4_confirmed` 为前提 |
| `paths.deploy_dir` | `…/code/task_CL99_formal` | `…/code/task_CL107_formal_v3` | 新建 |
| `paths.write_domain` | `…/runtime/task_CL99_formal` | `…/runtime/task_CL107_formal_v3` | 新建 |
| 批准行 | `批准 CL v0.99：正式运行等卡脱离启动` | `批准 CL107：正式运行 v3 等卡脱离启动` | v2 的批准行不能启动 v3 |
| 根表绑定 | `tpack_t8r2/T8_ROOTS_FINAL.json` `8b6c1a8a…` | `cl107_formal_v3/T8_ROOTS_V3.json` `2167f64a…`（本稿版本，签字后会变） | 裁定 B.2 a |
| stdin SHA | `91fcfb1f…` | 暂无（`PENDING`） | 见上 |

其余 a1 值都与 v2 相同：`target_epochs`、`samples`、`batch`、`expected_steps_per_epoch`、`expected_tail_samples`、`SSH_TIMEOUT_S`、`stage`、`reservation_bytes`、`deploy_ceiling_bytes`、`floor_bytes`、`account`、`hostname`、`rng_sources`、`decisions` 的其余 5 项、`paths` 的其余项、`wait.*`、`caps.*`、`gpu_target.*`、`logind.*`。

### a2. 入口配置：63 个字段中不同的字段

| 字段 | v2 | v3 | 理由 |
|---|---|---|---|
| `exp_name` | `"cl99-formal-s20261006"` | `"cl107-formal-v3-s20261006"` | 裁定 B.2 |
| `load_num_workers` | `2` | `4` | 同上 |
| `run_identity` | `"formal-s20261006-main"` | `"formal-s20261006-v3"` | 新运行 |
| `output_dir` | `…/runtime/task_CL99_formal/formal-s20261006-main` | `…/runtime/task_CL107_formal_v3/formal-s20261006-v3` | 新写入域 |
| `write_domain` | `…/runtime/task_CL99_formal` | `…/runtime/task_CL107_formal_v3` | 新写入域 |
| `controlled_stop.control_path` | `…/task_CL99_formal/control/formal-s20261006-main.stop_request.json` | `…/task_CL107_formal_v3/control/formal-s20261006-v3.stop_request.json` | 本运行专用，在写入域之外 |
| `formal_run_application.path` | `…/task_CL99_formal/frozen/formal_application.json` | `…/task_CL107_formal_v3/frozen/formal_application.json` | 由部署目录派生 |
| `formal_run_application.sha256` | `4e3e74bf…6971` | `739f46815d9b103d9957c7176c96667e7c5e588a757b8aa0453338fbb7f18246` | 机器申请改了运行身份、路径和 workers，SHA 随之改变 |
| `frozen_h_manifest.path`、`frozen_root_record.path` | `…/task_CL99_formal/frozen/…` | `…/task_CL107_formal_v3/frozen/…` | 由部署目录派生 |
| `frozen_h_manifest.sha256`、`frozen_root_record.sha256` | 启动时生成 | 启动时生成 | 规则不变（a4）。v3 的内容会与 v2 不同：manifest 行带新 `artifact_sha256`，根记录带新 `file_list_sha256` 和新 `basis` |
| `train_roots[i].h5_dir` | `P/data/h5/<root_id>` | `P/data/h5_trainorder/<root_id>` | 新根（20 根已填） |
| `train_roots[i].train_data_path` | `data/<root_id>/h5` | `data/<root_id>/h5_trainorder` | 经 `train_entry.py:277–291` 解析，正好得到新 `h5_dir` |
| `train_roots[i].artifact_sha256` | 旧 `0.h5` SHA | 新 `0.h5` SHA | 来自等价表（20 根已填） |

其余字段都与 v2 相同，包括：
- `entry_code_sha256`（rev10 的 13 个文件一个都没改）；
- `train_roots[i]` 的 `root_id`、`h_count`、`max_data_num`、`starting_frame` 和根的顺序；
- seed、batch、学习率、精度；
- 全部 bound SHA 和环境例外；
- 预算子预留。

本草稿的完整 v3 配置是 `FORMAL_CONFIG_v3_DRAFT.json`（`b0822be1…`）。其中两项冻结 SHA 写的是标记 `MADE_AT_START_FROM_THE_FILE_LISTS`：这两个值按 a4 的规则在启动时生成，v2 申请同样没有预先填写，所以不是占位。

### a3. 根表（新文件 `T8_ROOTS_V3.json`，旧表不动）

每根写入以下内容：

| 字段 | v3 的值 |
|---|---|
| `h5_dir`、`train_data_path` | 新值 |
| `artifact_sha256` | 新 `0.h5` 的 SHA |
| `file_list_sha256` | 新 `file_list.pkl` 的 SHA |
| `ledger_state` / `acceptance_state` | `COMMITTED` / `COMMITTED`，20 根一律如此（v2 普通根的约定；0001、0008 在 v2 中是 (CLOSED_RESIDUAL, ACCEPTED)，在 v3 中也改为这一组合） |
| `basis` | `{path: P/code/task_CL107_formal_v3/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md, sha256: <签字后的 SHA>}`。签字前写占位值 `__CL107_PENDING_USER_SIGNATURE__` |
| `v2` | v2 的原值，原样保留 |
| `repack` | 账本 `artifact_id` 和证据 |

签字版的部署方式：由 v3 启动作为 static 文件写入 `frozen/`，权限 `0444`，与 `formal_application.json` 走同一机制（`remote_formal_start.py` 的 `write_read_back`）。`run_formal_v3.py` 的 `signed_addendum()` 还要求每根的 `basis` 都等于这个部署路径加上签字版的实际 SHA，否则不生成载荷。

`token` 与 `ledger_state` 写的是新根在证据中的实际值：重排 token，状态 COMMITTED。启动的账本检查（`remote_formal_start.py:238–241`）会用新 `h5_dir` 去核对实时账本。这一写法已获用户确认。

### a4. 冻结文件与 stdin 绑定

| 项 | 状态 |
|---|---|
| 冻结清单的生成规则 | 不变，仍是 `remote_formal_start.py:493–529` 和 `637–639`，文件未改，0 行改动 |
| 启动作业 `job_formal.py` | 不变，`de7f8d0d…` |
| `formal_application.json` | SHA `739f4681…` |
| stdin | 暂无 |

## (b) 披露：沿用 v2 的 1–9 条，以下几处补充或改变

1. **数据：** 训练读取重排后的新根。等价的定义与不等价之处，见 `FREEZE_EQUIVALENCE_ADDENDUM_v0_DRAFT.md`：
   - 组、键、dtype、shape、字节、根 attrs 和 `file_list.pkl` 的键顺序都相同；
   - 物理布局和整文件 SHA 不同；
   - 小数据集的存放位置有偏移，只报告。

   服务器的 HDF5 是 2.0.0，本机测试用的是 1.10.7。
2. **workers：** v2 第 7 条（2、4、8 档之间分不出高下）仍然成立。改为 4 是用户的同意，并以预跑判定为前提。预跑的判定规则如下：
   - 任一次测量开始计时时驻留比例 ≥ 10%，或样本数、顺序不符，判 `inconclusive`；
   - 任一次的 PSS 采样记录无效，判 `inconclusive`。有效要同时满足：采样线程无异常、运行到 `stop()`、`incomplete == 0`、样本数 ≥ max(3, floor(wall_s / 间隔) − 1)（r5，复审 P3）；
   - 两次测量都有效时，samples/s(4) ≥ samples/s(2)，且 workers 4 的峰值进程树 PSS ≤ M，判 `workers4_confirmed`；
   - 否则判 `workers4_not_confirmed`，停下等用户裁定，不自动退回 2。

   测量顺序固定为先 2 后 4，所以存在顺序效应风险，见 `PRERUN_REQUEST_DRAFT.md`。
3. **身份：** 启动前，预跑要确认 v3 配置读出的 705,832 行 `(root_id, h5_name, record_key)` 序列与旧 manifest `a5a28b88…` 逐行相同。
   - **证明范围（复审 P1(2)）：** 预跑只证明数据集索引序列的身份，不重新哈希 H5。文件字节由正式入口核对，即 `entry_samples.check_read_binding` 实际哈希每个 `0.h5` 和 `file_list.pkl`。
   - **loader 行为（复审 C1）：** 预跑还会记录 loader 的 sampler 类、`in_order`、torch 版本、dataset 类继承链和 collate 名，只做记录，不作判定。这些记录不能当作优化器顺序等价或完整可复现性的证明。静态审计见 `SOURCE_AUDIT_C1_P1.md`。
4. **COMMITTED 只代表空间。** 新根在账本中是 COMMITTED。数据层面以签字后的等价补充为依据。
5. **从头运行：** 不使用旧运行的任何 checkpoint，不设 parent，不做 F8② 续跑。

## (c) 已裁定与仍待补齐

1. **账本状态与验收状态的配对（2026-11-07 已裁定）。** 20 个新根一律写 (ledger COMMITTED, acceptance COMMITTED)，`basis` 仍指向签字版冻结等价补充。`run_formal_v3.py` 的配对检查（`tpack_t8r2/run_t8.py:191`）不改。上一轮写 ACCEPTED，是审查方没有核对 v2 约定造成的：v2 中普通根是 (COMMITTED, COMMITTED)，ACCEPTED 只用于 CLOSED_RESIDUAL 经裁定接收的根。0001 和 0008 的原依据和说明写在冻结等价补充里：两根原为 CLOSED_RESIDUAL 经裁定接收，重排只改物理布局，不改变内容与接收条件。
2. **`token` 和 `ledger_state` 写新根证据中的实际值（已确认）。**
3. **仍待补齐：** 等价补充的签字。另外，正式读取路径上的序列身份（顺序证据第 ③ 环）要等预跑。

## (d) 启动前必做步骤：核对启动材料与预跑（复审 P2）

申请正式 v3 启动之前，必须在本地运行 `check_launch_vs_prerun.py`，并把它的输出结果文件附在批准材料里。`run_formal_v3.py` 的检查逻辑不改，这一步在批准环节完成。

- **输入：** 都是路径加 SHA。
  - 预跑结果：`identity.json`、`workers_verdict.json`、`config_v3.json`、`job.json`，取自预跑的状态读取；
  - 启动材料：签字版 `T8_ROOTS_V3.json`，以及由 `make_config_diff_v3.py` 生成的 `FORMAL_CONFIG_v3_DRAFT.json`。
- **通过条件：**
  1. 身份核对通过：`identity_passed`，且它引用的配置 SHA 就是所给的 `config_v3.json`；
  2. 预跑判定为 `workers4_confirmed`；
  3. 启动根表与预跑实际读取的根表逐根相同，只允许每根 `basis.sha256` 不同，且启动一侧必须是签字后的完整 SHA；
  4. 启动配置与预跑解析的配置逐字段相同，只允许 `frozen_h_manifest.sha256` 和 `frozen_root_record.sha256` 不同，且启动一侧必须是 `MADE_AT_START` 标记（按 a4 在启动时生成）。
- **其余任何差异都判失败，** 包括根、artifact 或 file_list 的 SHA、与顺序相关的配置、源码绑定、workers。失败时须重新评估，或重跑受影响的测试。

门 3 待用户签定。服务器启动授权未授予。本草稿不申请启动。
```

### 3.9. `cl107_formal_v3/tests/test_cl107.py` (full text, SHA-256 68cb0ae58ad0f9481d690d176f493bc9fe5d83989aebb92fe2fd2345897edd07)

```python
# -*- coding: utf-8 -*-
"""CL107 test list items 1-4 (item 5 reruns the CL104/CL106 suites).  Item 2's allowed fields follow the B.2 ruling.
Run: python3 -B -m unittest -v tests/test_cl107.py"""
import hashlib
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.dont_write_bytecode = True
import make_addendum as M  # noqa: E402

P = '/mnt/disk1/thsxw/unitraj_av2_v1'
ROOTS = [('train-s02-batch-0001-autobot-full', 3), ('train-s02-batch-0002-autobot-full', 2)]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def old_sha(rid):
    return sha(('old-h5-' + rid).encode())


ORDER_ONLY_BYTES = (json.dumps({'expected_rows': M.ORDER_ONLY_ROWS, 'first_mismatches': [], 'kind': 'order_replay', 'manifest_rows': M.ORDER_ONLY_ROWS,
                                'mismatched_rows': 0, 'passed': True, 'replay_rows': M.ORDER_ONLY_ROWS, 'seed': 20261006}) + '\n'
                    + json.dumps({'kind': 'verdict', 'mode': 'order-only', 'root': None, 'passed': True}) + '\n').encode()


class Fixture:
    def __init__(self, base, with_evidence=('train-s02-batch-0001-autobot-full', 'train-s02-batch-0002-autobot-full'), app_override=None,
                 verify_fail=None, order_only_sha=None):
        self.base = base
        self.oo_sha = order_only_sha or sha(ORDER_ONLY_BYTES)
        lines = ['# fixture application', '', '| 子字段 | 最终值 |', '|---|---|']
        for i, (rid, n) in enumerate(ROOTS):
            a = (app_override or {}).get(rid, old_sha(rid))
            lines += ['| `[%d].artifact_sha256` | `"%s"` |' % (i, a), '| `[%d].h_count` | `%d` |' % (i, n), '| `[%d].root_id` | `"%s"` |' % (i, rid)]
        self.app = os.path.join(base, 'app.md')
        with open(self.app, 'wb') as fh:
            fh.write(('\n'.join(lines) + '\n').encode('utf-8'))
        self.app_sha = M.sha_file(self.app)
        table = {'roots': [{'root_id': rid, 'ledger_state': 'CLOSED_RESIDUAL' if i == 0 else 'COMMITTED', 'acceptance_state': 'ACCEPTED' if i == 0 else 'COMMITTED',
                            'basis_kind': 'fixture', 'basis': {'path': '/fixture/%s/BASIS.json' % rid, 'sha256': sha(rid.encode())}} for i, (rid, _n) in enumerate(ROOTS)]}
        self.roots_table = os.path.join(base, 'roots.json')
        with open(self.roots_table, 'wb') as fh:
            fh.write(json.dumps(table).encode())
        self.roots_sha = M.sha_file(self.roots_table)
        self.files = os.path.join(base, 'read_01', 'attempt_01', 'files')
        os.makedirs(self.files)
        fmap, rows = {}, []
        for k, (rid, n) in enumerate(ROOTS):
            if rid not in with_evidence:
                continue
            token, new = 'tok%d' % k, sha(('new-h5-' + rid).encode())
            verify = [{'root_id': rid, 'old_h5_sha256': old_sha(rid), 'new_h5_sha256': new, 'old_file_list_sha256': sha(b'ofl' + rid.encode()),
                       'new_file_list_sha256': sha(b'nfl' + rid.encode()), 'passed': rid != verify_fail, 'problem_count': 0 if rid != verify_fail else 1,
                       'problems': [], 'samples': n, 'hdf5_version': '2.0.0', 'small_data_drift': {'count': 10, 'max_mib': 2.5, 'p99_mib': 1.25, 'median_mib': 0.0}},
                      {'kind': 'verdict', 'mode': 'root', 'root': rid, 'passed': rid != verify_fail}]
            vb = ''.join(json.dumps(r) + '\n' for r in verify).encode()
            done = {'root_id': rid, 'token': token, 'actual_bytes': 1000 + k, 'ledger': 'COMMITTED (space only, not data acceptance)',
                    'roots_table_sha256': M.ROOTS_TABLE_SHA, 'manifest_sha256': M.OLD_MANIFEST_SHA, 'repack': {'new_h5_sha256': new},
                    'occupancy_close': {'u_before_close': 900, 'u_after_close': 900}, 'verify': {'output_sha256': sha(vb), 'passed': True},
                    'order_only_same_inputs': {'passed': True, 'returncode': 0, 'output_sha256': sha(ORDER_ONLY_BYTES)}}
            db = json.dumps(done).encode()
            self.put(fmap, P + '/runtime/task_CL106_repack/done/%s.json' % rid, 'd%d_%s.json' % (k, rid), db)
            self.put(fmap, P + '/runtime/task_CL106_repack/verify/%s.jsonl' % rid, 'v%d_%s.jsonl' % (k, rid), vb)
            rows.append({'kind': 'committed', 'root_id': rid, 'token': token,
                         'result': {'artifact_id': 'art%d' % k, 'committed_bytes': 1000 + k, 'path': P + '/data/h5_trainorder/' + rid, 'token': token}})
        self.put(fmap, P + '/code/job/rows.jsonl', 'rows.jsonl', ''.join(json.dumps(r) + '\n' for r in rows).encode())
        self.put(fmap, P + '/code/job/order_only.jsonl', 'order_only.jsonl', ORDER_ONLY_BYTES)
        with open(os.path.join(self.files, 'FILE_NAME_MAP.json'), 'wb') as fh:
            fh.write(json.dumps(fmap).encode())

    def put(self, fmap, remote, name, data):
        with open(os.path.join(self.files, name), 'wb') as fh:
            fh.write(data)
        fmap[remote] = {'saved_name': name, 'sha256': sha(data), 'size': len(data)}

    def run(self):
        out = io.StringIO()
        with redirect_stdout(out):
            rc = M.main(['--evidence', self.files, '--application', self.app, '--application-sha', self.app_sha,
                         '--roots-table', self.roots_table, '--roots-sha', self.roots_sha, '--order-only-sha', self.oo_sha, '--out', self.base])
        return rc, out.getvalue()

    def table(self):
        with open(os.path.join(self.base, 'EQUIVALENCE_TABLE.json'), 'rb') as fh:
            return json.loads(fh.read().decode('utf-8'))


class TestMakeAddendum(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def test_fixture_evidence_makes_table(self):
        f = Fixture(self.tmp.name)
        rc, out = f.run()
        self.assertEqual(rc, 0, out)
        doc = f.table()
        self.assertEqual(doc['counts'], {'roots': 2, 'filled': 2, 'pending': 0})
        self.assertTrue(doc['evidence_complete'])
        self.assertEqual(doc['shared_order_only']['sha256'], sha(ORDER_ONLY_BYTES))
        r = doc['roots'][1]
        self.assertEqual((r['root_id'], r['h_count'], r['old_h5_sha256'], r['ledger_artifact_id'], r['ledger_token']), (ROOTS[1][0], 2, old_sha(ROOTS[1][0]), 'art1', 'tok1'))
        self.assertEqual((r['verify_passed'], r['verify_problem_count'], r['order_only_same_inputs_passed']), (True, 0, True))
        self.assertEqual(r['small_data_drift_mib'], {'count': 10, 'max': 2.5, 'p99': 1.25, 'median': 0.0})
        self.assertEqual((r['u_before_close'], r['u_after_close'], r['committed_bytes']), (900, 900, 1001))
        self.assertEqual(r['new_h5_dir'], P + '/data/h5_trainorder/' + ROOTS[1][0])
        self.assertTrue(os.path.exists(os.path.join(self.tmp.name, 'EQUIVALENCE_TABLE.md')))
        o0, o1 = doc['roots'][0]['original_basis'], r['original_basis']
        self.assertEqual((o1['path'], o1['sha256']), ('/fixture/%s/BASIS.json' % ROOTS[1][0], sha(ROOTS[1][0].encode())))
        self.assertNotIn('note', o1)
        self.assertEqual(o0['note'], M.CLOSED_RESIDUAL_NOTE)

    def test_old_sha_differs_from_v2_stops(self):
        f = Fixture(self.tmp.name, app_override={ROOTS[0][0]: 'ee' * 32})
        rc, out = f.run()
        self.assertEqual(rc, 3, out)
        self.assertIn('differs from application v2', out)
        self.assertFalse(os.path.exists(os.path.join(self.tmp.name, 'EQUIVALENCE_TABLE.json')))

    def test_root_without_evidence_is_pending(self):
        f = Fixture(self.tmp.name, with_evidence=(ROOTS[0][0],))
        rc, out = f.run()
        self.assertEqual(rc, 0, out)
        doc = f.table()
        self.assertEqual(doc['counts'], {'roots': 2, 'filled': 1, 'pending': 1})
        self.assertFalse(doc['evidence_complete'])
        r = doc['roots'][1]
        self.assertEqual(r['status'], '待填')
        self.assertNotIn('new_h5_sha256', r)
        self.assertTrue(r['pending_reason'])
        self.assertEqual(r['original_basis']['path'], '/fixture/%s/BASIS.json' % ROOTS[1][0])  # 原依据 is written for a 待填 root too


class TestAddendumE3(unittest.TestCase):
    """r5 E3: complete evidence with one failed verify stops; the shared order-only SHA not the bound one stops."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def test_complete_evidence_with_failed_verify_stops(self):
        f = Fixture(self.tmp.name, verify_fail=ROOTS[1][0])
        rc, out = f.run()
        self.assertEqual(rc, 3, out)
        self.assertIn('evidence not valid', out)
        self.assertFalse(os.path.exists(os.path.join(self.tmp.name, 'EQUIVALENCE_TABLE.json')))

    def test_order_only_sha_mismatch_stops(self):
        f = Fixture(self.tmp.name, order_only_sha='cd' * 32)
        rc, out = f.run()
        self.assertEqual(rc, 3, out)
        self.assertIn('order_only.jsonl', out)
        self.assertFalse(os.path.exists(os.path.join(self.tmp.name, 'EQUIVALENCE_TABLE.json')))


import copy  # noqa: E402
import importlib.util  # noqa: E402

import job_prerun as J  # noqa: E402
import make_config_diff_v3 as D  # noqa: E402


class TestConfigV3Diff(unittest.TestCase):
    """Item 2: the v2 -> v3 diff holds only the fields the CL107 ruling allows; any other change fails."""

    @classmethod
    def setUpClass(cls):
        mcd, F, V = D.load_both()
        cls.v2, cls.v3 = D.version(F, mcd.run_config_of), D.version(V, mcd.run_config_of)

    def test_v3_diff_only_allowed_fields(self):
        rows, _same = D.diff(self.v2, self.v3)
        paths = {r['path'] for r in rows}
        self.assertEqual(D.outside_allowed(rows), [])
        self.assertTrue({'config.load_num_workers', 'config.exp_name', 'config.run_identity', 'config.train_roots[1].h5_dir'} <= paths)

    def test_other_config_field_fails(self):
        v3 = copy.deepcopy(self.v3)
        v3['doc']['fields']['learning_rate']['value'] = 0.001
        self.assertIn('config.learning_rate', D.outside_allowed(D.diff(self.v2, v3)[0]))

    def test_root_count_or_launch_field_fails(self):
        v3 = copy.deepcopy(self.v3)
        v3['doc']['fields']['train_roots']['value'][0]['h_count'] += 1
        v3['payload']['caps']['other'] += 1
        bad = D.outside_allowed(D.diff(self.v2, v3)[0])
        self.assertIn('config.train_roots[0].h_count', bad)
        self.assertIn('payload.caps.other', bad)


def load_cmi():
    path = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'cl104_repack', 'compare_manifest_identity.py')
    spec = importlib.util.spec_from_file_location('cmi_under_test', path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class TestPrerunIdentity(unittest.TestCase):
    """Item 3: same sequence passes; two rows swapped or one row missing -> identity_mismatch."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.cmi = load_cmi()
        rows = [{'root_id': 'r%d' % (i // 3), 'artifact_sha256': 'old%d' % (i // 3), 'h5_name': '0.h5', 'record_key': 'k%d' % i} for i in range(6)]
        data = ''.join(json.dumps(r, sort_keys=True) + '\n' for r in rows).encode()
        self.old = os.path.join(self.tmp.name, 'old.jsonl')
        with open(self.old, 'wb') as fh:
            fh.write(data)
        self.old_sha = sha(data)
        self.new_rows = [dict(r, artifact_sha256='new' + r['artifact_sha256'][3:]) for r in rows]

    def new(self, rows):
        return ''.join(json.dumps(r, sort_keys=True) + '\n' for r in rows).encode()

    def test_same_sequence_passes(self):
        out = J.identity_compare(self.cmi, self.old, self.old_sha, self.new(self.new_rows))
        self.assertEqual(out['state'], 'identity_passed', out)
        self.assertEqual(out['result']['mapping'], {'r0': [['old0', 'new0']], 'r1': [['old1', 'new1']]})

    def test_swapped_rows_mismatch(self):
        rows = list(self.new_rows)
        rows[1], rows[2] = rows[2], rows[1]
        out = J.identity_compare(self.cmi, self.old, self.old_sha, self.new(rows))
        self.assertEqual(out['state'], 'identity_mismatch')
        self.assertEqual(out['result']['mismatched_rows'], 2)

    def test_missing_row_mismatch(self):
        out = J.identity_compare(self.cmi, self.old, self.old_sha, self.new(self.new_rows[:-1]))
        self.assertEqual(out['state'], 'identity_mismatch')
        self.assertEqual(out['result']['new_rows'], 5)


def one_pass(sps, peak_kib=1000, m_twice_kib=10000, resident=0.0, samples=20000, pss=None):
    return {'samples_per_s': sps, 'samples': samples, 'requested': 20000, 'in_request_order': True, 'resident_at_start': {'fraction': resident},
            'pss': pss if pss is not None else {'peak_pss_kib': peak_kib, 'valid': True}, 'meminfo': {'m_twice_kib': m_twice_kib}}


def sampled(proc_tree, proc_kib, run_s=0.4, wall_s=0.1, interval=0.02):
    """A real _PssSampler run for run_s seconds; its record for a timed loop of wall_s seconds."""
    import time as _t
    s = J._PssSampler(proc_tree, proc_kib, interval)
    s.start()
    _t.sleep(run_s)
    s.stop()
    return s.record(wall_s)


GOOD_TREE, GOOD_KIB = (lambda pid: [pid]), (lambda pid, path, name: 1000)


class TestPssValidity(unittest.TestCase):
    """r5 P3: a sampler exception, incomplete > 0, or too few samples -> inconclusive; both valid -> the old rule decides."""

    def test_sampler_exception_inconclusive(self):
        def broken(pid):
            raise RuntimeError('proc gone')
        bad = sampled(broken, GOOD_KIB)
        self.assertFalse(bad['valid'])
        self.assertIn('proc gone', bad['error'])
        v = J.workers_verdict(one_pass(150.0, pss=sampled(GOOD_TREE, GOOD_KIB)), one_pass(200.0, pss=bad), 0.10)
        self.assertEqual(v['state'], 'inconclusive')
        self.assertTrue(any('PSS sampling not valid' in r for r in v['reasons']))

    def test_incomplete_inconclusive(self):
        calls = []

        def flaky(pid, path, name):
            calls.append(1)
            return None if len(calls) % 3 == 0 else 1000
        bad = sampled(GOOD_TREE, flaky)
        self.assertGreater(bad['incomplete'], 0)
        self.assertEqual(J.workers_verdict(one_pass(150.0, pss=bad), one_pass(200.0, pss=sampled(GOOD_TREE, GOOD_KIB)), 0.10)['state'], 'inconclusive')

    def test_too_few_samples_inconclusive(self):
        bad = sampled(GOOD_TREE, GOOD_KIB, run_s=0.1, wall_s=10.0)
        self.assertLess(bad['samples'], bad['expected_min_samples'])
        self.assertFalse(bad['valid'])
        self.assertEqual(J.workers_verdict(one_pass(150.0, pss=sampled(GOOD_TREE, GOOD_KIB)), one_pass(200.0, pss=bad), 0.10)['state'], 'inconclusive')

    def test_both_valid_rule_met_confirmed(self):
        p2, p4 = sampled(GOOD_TREE, GOOD_KIB), sampled(GOOD_TREE, GOOD_KIB)
        self.assertTrue(p2['valid'] and p4['valid'], (p2, p4))
        self.assertEqual(J.workers_verdict(one_pass(150.0, pss=p2), one_pass(160.0, pss=p4), 0.10)['state'], 'workers4_confirmed')

    def test_both_valid_four_slower_not_confirmed(self):
        p2, p4 = sampled(GOOD_TREE, GOOD_KIB), sampled(GOOD_TREE, GOOD_KIB)
        self.assertTrue(p2['valid'] and p4['valid'], (p2, p4))
        self.assertEqual(J.workers_verdict(one_pass(150.0, pss=p2), one_pass(140.0, pss=p4), 0.10)['state'], 'workers4_not_confirmed')


class TestWorkersVerdict(unittest.TestCase):
    """Item 4: 4 equal to 2 -> confirmed; 4 faster but over M -> not_confirmed; 4 slower -> not_confirmed; resident >= 10% -> inconclusive."""

    def test_equal_is_confirmed(self):
        self.assertEqual(J.workers_verdict(one_pass(150.0), one_pass(150.0), 0.10)['state'], 'workers4_confirmed')

    def test_faster_but_over_m_not_confirmed(self):
        v = J.workers_verdict(one_pass(150.0), one_pass(200.0, peak_kib=5001, m_twice_kib=10000), 0.10)
        self.assertEqual(v['state'], 'workers4_not_confirmed')
        self.assertFalse(v['peak_within_m'])

    def test_slower_not_confirmed(self):
        v = J.workers_verdict(one_pass(150.0), one_pass(149.9), 0.10)
        self.assertEqual(v['state'], 'workers4_not_confirmed')
        self.assertFalse(v['faster'])

    def test_resident_at_limit_inconclusive(self):
        self.assertEqual(J.workers_verdict(one_pass(150.0), one_pass(200.0, resident=0.10), 0.10)['state'], 'inconclusive')


import check_launch_vs_prerun as L  # noqa: E402


class TestLaunchVsPrerun(unittest.TestCase):
    """r5 P4: only the allowed differences -> pass; an artifact SHA differs, workers differ, or the prerun verdict is inconclusive -> fail."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        roots = [{'root_id': rid, 'artifact_sha256': sha(b'new' + rid.encode()), 'file_list_sha256': sha(b'fl' + rid.encode()), 'h_count': n,
                  'basis': {'path': '/frozen/ADDENDUM_SIGNED.md', 'sha256': '__CL107_PENDING_USER_SIGNATURE__'}} for rid, n in ROOTS]
        self.job = {'roots': roots}
        self.launch_roots = {'roots': [dict(r, basis={'path': '/frozen/ADDENDUM_SIGNED.md', 'sha256': 'ab' * 32}) for r in copy.deepcopy(roots)]}
        fields = {'load_num_workers': 4, 'train_shuffle': False, 'seed': 20261006,
                  'train_roots': [{'root_id': r['root_id'], 'artifact_sha256': r['artifact_sha256']} for r in roots],
                  'frozen_h_manifest': {'path': '/f/m.jsonl', 'sha256': '11' * 32}, 'frozen_root_record': {'path': '/f/r.json', 'sha256': '22' * 32}}
        self.prerun_config = {'schema': 'x', 'fields': {k: {'value': v} for k, v in fields.items()}}
        self.launch_config = copy.deepcopy(self.prerun_config)
        for name in ('frozen_h_manifest', 'frozen_root_record'):
            self.launch_config['fields'][name]['value']['sha256'] = L.FROZEN_MARK
        self.config_sha = '33' * 32
        self.identity = {'state': 'identity_passed', 'config_sha256': self.config_sha}
        self.verdict = {'state': 'workers4_confirmed'}

    def run_check(self):
        return L.check(self.identity, self.verdict, self.prerun_config, self.config_sha, self.job, self.launch_roots, self.launch_config)

    def test_only_allowed_differences_pass(self):
        problems, allowed = self.run_check()
        self.assertEqual(problems, [])
        self.assertEqual(len(allowed), len(ROOTS) + 2)
        files = {}  # the same through main(): every input by path and SHA
        for name, doc in (('identity', self.identity), ('verdict', self.verdict), ('prerun-config', self.prerun_config), ('prerun-job', self.job),
                          ('launch-roots', self.launch_roots), ('launch-config', self.launch_config)):
            p = os.path.join(self.tmp.name, name + '.json')
            data = json.dumps(doc).encode()
            with open(p, 'wb') as fh:
                fh.write(data)
            files[name] = (p, sha(data))
        identity = dict(self.identity, config_sha256=files['prerun-config'][1])
        with open(files['identity'][0], 'wb') as fh:
            fh.write(json.dumps(identity).encode())
        files['identity'] = (files['identity'][0], M.sha_file(files['identity'][0]))
        argv = sum((['--' + k, p, s] for k, (p, s) in files.items()), [])
        out = io.StringIO()
        with redirect_stdout(out):
            rc = L.main(argv)
        self.assertEqual(rc, 0, out.getvalue())

    def test_artifact_sha_differs_fails(self):
        self.launch_roots['roots'][1]['artifact_sha256'] = 'ee' * 32
        problems, _ = self.run_check()
        self.assertTrue(any('artifact_sha256' in p for p in problems), problems)

    def test_workers_differ_fails(self):
        self.launch_config['fields']['load_num_workers']['value'] = 2
        problems, _ = self.run_check()
        self.assertTrue(any('load_num_workers' in p for p in problems), problems)

    def test_prerun_inconclusive_fails(self):
        self.verdict = {'state': 'inconclusive'}
        problems, _ = self.run_check()
        self.assertTrue(any('workers4_confirmed' in p for p in problems), problems)


if __name__ == '__main__':
    unittest.main()
```

## 4. The user's ruling (full text)

### 4. `plan_2026-10-31_first_training/RULINGS_2026-11-08_0030_eval_side.md` (full text, SHA-256 bba0e6359c84243d2f8267942c06f31d729b06ce9da30040d4532d8588449f1d)

```markdown
# 用户裁定原文：2026-11-08 00:30（UTC+08:00），评估侧三项

- 背景：跨家族复审 v6（`cl108_cross_review\cross_review_06\response.md`，`1360a2c7…`）Q5 的建议为 (a) ADD、(b) DO NOT ADD、(c) ADD；审查方建议相同。
  - (a) 按复审 V1 的措辞，逐 vehicle-day 报告最坏可得损失 L_d，与 oracle headroom H_d 并列，并报告二者的 Spearman 相关；只作描述，不进入任何门槛。
  - (b) G_direct 的学习曲线（20/30/40 个 vehicle-day）。
  - (c) 按复审 V3 的措辞，把 G_direct 的 dev OOF 分组单位定为 vehicle-day。
- 用户原文（逐字）：

我决定(a) 加、(b) 不加、(c) 加。

- 效力：(a) 和 (c) 以 `EVAL_SIDE_REGISTRATION_ADDENDUM` 的定稿措辞为准，按 F2 须在正式训练启动前冻结（写定 SHA），且不得在看到 D2/dev 结果后修改；(b) 不加入。
```

## 5. Evaluation-side reference excerpts

#### 5.1. `cl70_stage2_protocol/STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md` lines 15-30, 55-80 (file SHA-256 63919e86d353643e068c37bd4b0a5892890331a50936ed382feedd30cdedd283)

```markdown
   15| **反对 H0\* 的证据形态**（必须预先写明，防止两人同向的确认偏误）：
   16| - F_swap（替换策略在其自选 o 上，补入相对空槽的零扩展增量）的同时区间下界 > 0，且 F_excess 的下界 > 0 → 补入本身有益且选择有信息，H0\* 错；只有 F_excess 下界 > 0 而 F_swap 区间不排除 0，只说明选择优于随机补入，不说明补入有益；
   17| - U_del 的区间上界 < Δ 且 Del_sel − Del_rand 的区间包含 0 → 删除也不可兑现，H0\* 的"删除可兑现"部分错，论文按 §10 降级；
   18| - 不变量测试失败 → 观察可能来自工程或表示混杂，不进入任何科学判断。
   19| 
   20| ## 1. 总体、权重与分层 [已登记]
   21| - 窗口总体：dev = `development_v2_full` 的 2,915 个登记锚点中、dev H5 内 `center_objects_id == sdc_id` 的 ego 记录（未通过原生过滤器的 ego 按 §12.4 处理）；confirmation = 243 个 vehicle-day 各一条 recording 的 ego 窗口（7b 放行后才生成）。
   22| - 零扩展：所有登记窗口都在总体内；N_w ≤ K 的窗口合法动作只有弃权，收益记 0，并报告其份额。
   23| - 权重：vehicle-day 等权；同日多 recording 不提高该日权重；城市分层只用于 bootstrap 分层与描述，不作分城市推断。
   24| - 依赖：日级配对 studentized bootstrap 把 vehicle-day 当作可交换单位，**不处理**跨 vehicle-day 的车辆/日期共享（confirmation 243 天只有 27 个 veh-ID token、86 个日期，车辆–日期图连通块 150/92/1；token 不证明同一物理车辆，27 不作为有效样本数）。交叉依赖由三道程序处置：元数据审计（已完成，发现共享结构）→ 合成压力情景 vehicle_date_dependence（待跑，只给出失效程度，不证明方法仍有效）→ 开发侧依赖诊断（7b 前，§12.5）；若诊断提示依赖，改为更粗分组（按连通块或日期）重做区间，并登记有效单位数的下降。
   25| 
   26| ## 2. 输入、模型与候选池
   27| - 输入 [已决定]：CL v0.61 合同产出的 AutoBot H5 + provenance（各批 SHA 在回执中）；S0 = provenance 记录的实际槽位（槽 0 为目标，槽 1–14 为原生 Top-K 非目标对象），不重算排序。
   28| - 候选池 [已登记+登记稿 v0.68 A3]：该场景中历史窗（21 帧）内至少一帧有效的非目标对象；截断外候选 E_w = 候选池 \ S0，从场景文件按同一规则恢复（绑定场景 SHA）；当前帧无效的候选沿用原生距离处理并单独计数。
   29| - 模型 [已登记]：AutoBot（K=14）先；Wayformer（K=31）按同一已冻结协议在其自身 H5 上重做一遍（不改问题）；冻结 checkpoint 与三个锁定种子按训练配置冻结规格 v0.68 执行。
   30| 
  ...
   55| ## 6. 策略族 [待定；候选来自 V1.2 第 196 行与 10/23–24 草案]
   56| - S0（不动）；R_swap（随机 swap，自带 gate；U=R 只作逐窗条件期望）；
   57| - H_cv：常速度 3 秒最小接近距离启发式（V1.2 第 194 行已具体化）；
   58| - G_direct：直接标量收益回归（G_direct-MSE），弃权阈值从预固定网格按 dev 日等权分组 OOF 的 U 最大者选取，单轮、全部试验记录；
   59| - SR-error：30 步误差响应回归（10/23 新操作化，不声称预登记）；
   60| - P_del：与 P_swap 信息对称的学习删除策略（Q2 的定义）；
   61| - 强制动作诊断：G_direct-MSE 的强制版，gate 关闭，独立封存。
   62| **待定 1**：确认性比较用的策略集合是否取 {S0, R_swap, H_cv, G_direct, P_del}，SR-error 是否只作开发侧探索。
   63| 
   64| ## 7. 确认性假设族 [待定；替换 STAT 登记的 4 参数]
   65| 每模型 4 个参数（AutoBot 先行即 4 个），98.75% Bonferroni 同时区间，城市分层日级 studentized bootstrap 10,000 次、PCG64 seed 20261021（沿用 [已登记]）：
   66| - θ1 = U_{P_del}（删除策略相对 S0）——"删除可兑现"；
   67| - θ2 = Del_sel − Del_rand（P_del 选中的删除对 gate 匹配的均匀随机删除）——"选谁删有信息"；
   68| - θ3 = F_excess_{G_direct}（替换策略自选 o 下，补入选择相对均匀随机补入）——"补谁有信息"，用等价界判读；
   69| - θ4 = F_{G_direct}（替换策略自选 o 下，补入相对空槽的零扩展增量）——"补入本身是否有益"。
   70| 两个完整策略的差 U_{G_direct} − U_{P_del} 混合了 o 的选择、gate 与补入三者，只回答"替换策略作为整体是否优于删除策略"，降为描述性部署比较，不作补入本身的证据。
   71| 判读：θ1 下界 > Δ 为支持；θ3、θ4 以"区间排除 ±Δ 之外"为等价，"区间包含 0 且不排除 Δ"为不确定，绝不写"≈0"；"补入有价值"须 θ4 下界 > 0 **且** θ3 下界 > 0；θ4 上界 < 0 为"所选补入平均不如留空"。
   72| **待定 2**：是否接受这 4 个参数替换原 STAT 登记的"signed-response 对 S0 与对 B*"；B* 保留为 dev matched 预选、只作描述性比较。
   73| 
   74| ## 8. 精度驱动的筛选方法与 Δ [待定]
   75| - 原则 [已决定 10/24 18:34]：科学优先级预先写死（§7 顺序即优先级）；不按 dev 上的方向或显著性筛。
   76| - 逻辑：一个参数进确认族的前提是 confirmation 的区间有可能给出结论——等价型主张要能排除 ±Δ，优势型主张要能在效应为 Δ 量级时排除 0；预期半宽远大于 Δ 的参数两边都做不到，留在族里只会通过 Bonferroni 拖宽其余区间。筛选只用噪声量（方差、动作率、依赖），不用点估计与方向，所以不引入效应方向的选择偏倚；顺序取 §7 的预先优先级，使被筛掉的参数不是临时挑的。
   77| - 方法（候选）：用 dev OOF 结果对每个 θ 做日级 bootstrap 估计半宽，按日数比例 sqrt(40/243) 外推到 confirmation，并乘保守因子 c ≥ 1（依赖使 sqrt 缩放偏乐观；c 由元数据审计的连通结构给出，待定）；得到预期 98.75% 半宽 h；h ≤ Δ 者保留，h > Δ 者降为描述性并仍报告区间与预期半宽；族大小 = 保留数，Bonferroni 按保留数分配；不替换、不补位。
   78| - 冻结时点：阈值、顺序、c 在 dev 结果解盲前写入登记；dev 的半宽估计本身只有 40 天，不精确，这是本方法的已知弱点。
   79| - Δ（候选）：沿用 V1.2 第 273 行的 1% 相对实用幅度（相对 B* 仍用 S0 分母），同时登记对应的 mm 绝对值（1% × dev 日等权 S0 均值）；10/24 的"退出 1%"不执行，改为保留并在 mm 上复述。[借鉴] Δ 来自使用情境，噪声只决定能否检出。
   80| - 阳性对照 [已决定 10/17 止损规则]：dev OOF 上至少一个登记策略 U > Δ，否则按 §10 降级。
```

#### 5.2. `plan_2026-10-31_first_training/RULINGS_2026-11-01_1614_F2_T7_values.md` lines 13-19 (file SHA-256 af49d1722ae7fcf22476dd148ab222709df189205bd6cb1d99a819a75b65d3df)

This is section 一、F2 的有效措辞 ("the effective wording of F2").

```markdown
   13| 一、F2 的有效措辞
   14| 
   15| “结果”包括 D2／D-dev 诊断结果，不仅包括 confirmation 结果。不得看完 D2 再选择能让门通过的方法。
   16| 
   17| 同时，不能把此前要求放宽成“只要 D2 之前就行”：本轮开门路线、方法规格及验证计划仍须在训练前冻结；应用 D2 前须完成相应验证，数值阈值还须完成既定校准和独立验证。 未完成就保持默认关闭。保留修订可能，不等于允许越过这些截止点。
   18| 
   19| 另外，medium 的更正不要再写成“只有 high 能启用 TF32、medium 不能”。官方说明包含 medium 的低精度实现及回退路径，不能这样二分；登记设置与实际环境即可，不继续展开精度支线。
```

#### 5.3. `plan_2026-10-31_first_training/RESEARCH_CLAIM_FRAMEWORK_v1.md` lines 78-89 (file SHA-256 71277e0a0df0a2e14c66b65f3e20d2b5a0f73bfc39f2eb6080899b90cb979150)

```markdown
   78| ## 5. 次要分析：headroom 与收益的日级排序关系（预登记，描述性）
   79| - 候选来源：`HEADROOM_ORDINAL_VALIDITY_MINIMAL_AMENDMENT_V0_1`（未冻结），ρ(H_d, U_{m,p,d})，{WF, AutoBot} × {signed-response, H_cv, G_direct}。
   80| - 分析前必须一次定清：
   81|   - 组合；
   82|   - 日级单位的定义；
   83|   - 缺失日和零动作日的处理（结构零保留与否）；
   84|   - ties 的处理；
   85|   - 依赖与精度的报告方式。
   86| - 禁止事项：
   87|   - 没有运行的模型，不能为了凑齐 6 项临时加实验；
   88|   - 不能看完结果再挑相关系数报告；
   89|   - 不能把 ρ 写成确认性证据。
```

#### 5.4 Search for a headroom definition (H_d / oracle headroom)

`plan_2026-10-31_first_training/PRETRAINING_DECISION_PACK_v6.md` and `plan_2026-10-31_first_training/RESEARCH_CLAIM_FRAMEWORK_v1.md` were searched for `headroom`, `H_d` and `oracle`.

**Result: not found.** Neither file has a paragraph that defines H_d or oracle headroom.

- `PRETRAINING_DECISION_PACK_v6.md` has no match.
- `RESEARCH_CLAIM_FRAMEWORK_v1.md` mentions headroom or oracle at lines 16, 20, 21, 33, 79 and 99–101. None of these lines defines H_d (action set, loss, population or weighting).

The forwarding agent has not supplied a definition.

## 6. Model construction and data assembly order

#### 6.1. `cl98_server_test_d0_tools/cl99_formal/rev10/src/train_entry.py` lines 655-690 (file SHA-256 4cb72ba63f6a0a5ef1d23b6c959936ef2eb5afe96509bb0301d9d20330ed3329)

```python
  655|     lineage_path = os.path.join(output, lineage_check.LINEAGE_FILE)
  656|     events = EventBuffer()
  657| 
  658|     view, origin = None, None
  659|     if flow == 'resume':
  660|         view, origin = load_parents(values, args, backend)
  661|     binding_sha = entry_checkpoint.binding_config_sha256(values)
  662| 
  663|     entry_determinism.enable_strict_determinism(rt.torch)
  664|     rt.torch.set_float32_matmul_precision(values['float32_matmul_precision'])
  665|     seeded = entry_determinism.seed_all(values['seed'], rt.torch, rt.np, rt.pl)
  666|     events(dict(seeded, kind='seeded'))
  667|     apply_gpu_allocator_limit(rt, values, events)
  668| 
  669|     cfg = resolve_model_config(rt, values)
  670|     model = dataset = None
  671|     rows = []
  672|     if args.stop_after != 'trainer':  # T2 comes before the first data read of the test group
  673|         model = rt.build_model(cfg)
  674|         dataset, rows = build_data(rt, values, cfg, events)
  675|     else:
  676|         events(optimizer_construction_check(rt, rt.build_model(cfg), cfg))
  677|     manifest = entry_samples.manifest_bytes(rows)
  678|     manifest_sha = hashlib.sha256(manifest).hexdigest()
  679|     events({'kind': 'dataset_built', 'manifest_sha256': manifest_sha, 'samples': len(rows)})
  680|     binding = {'binding_config_sha256': binding_sha, 'manifest_sha256': manifest_sha,
  681|                'source_sha256': hashlib.sha256(json.dumps(source_shas, sort_keys=True).encode()).hexdigest(), 'seed': values['seed']}
  682| 
  683|     short_flow = entry_config.is_short_test_flow(values, flow)
  684|     sample_indices = load_segment_indices(values) if short_flow and args.stop_after != 'trainer' else None
  685|     if sample_indices is not None and max(sample_indices) >= len(rows):
  686|         raise Refused(EXIT_CONFIG, 'segment index beyond the dataset')
  687|     records = entry_verification.load_records(values['verification_roots']) if flow == 'resume' else []
  688|     generator = rt.torch.Generator()
  689|     generator.manual_seed(values['seed'])
  690|     loader = None
```

## 7. Questions

> You are re-checking your own v6 review. Cite file + line for every statement; label new findings [BLOCKER]/[MAJOR]/[MINOR].
> R1. For each v6 finding (E1, E2, E3, A1, C1, P1, P2, P3, P4, V1, V2, V3): FIXED / PARTLY FIXED / NOT FIXED / NOT APPLICABLE, one sentence each with evidence.
> R2. P3 specifically: can workers4_confirmed now be produced when PSS sampling raised, stopped early, had any incomplete sample, or covered too little of the timed interval? Is expected_min_samples = max(3, floor(wall_s/interval) − 1) reasonable?
> R3. P1(1): the model is built before the dataset shuffle (train_entry.py:673→674). The authors argue the prerun (which skips model construction) can then only fail falsely (identity_mismatch), never pass falsely, and that formal v3 and the old run share the same rev10 path so model construction affects both identically. Is this reasoning correct? Any path where the prerun passes yet formal v3's optimizer-facing order differs from the old run?
> R4. check_launch_vs_prerun.py: does it bind the launch to what the prerun actually tested, allowing only the signed basis SHA and the start-made frozen fields? Any way a stale or different config/root/source binding passes?
> R5. EVAL_SIDE_REGISTRATION_ADDENDUM: is the (a) L_d definition consistent with how H_d / oracle headroom is defined in the supplied protocol excerpts (same action set, loss, population, weighting)? If H_d's definition is not in the excerpts, say exactly what must be pinned before freezing. Is (c) consistent with protocol §1 dependence handling and F2?
> R6. Equivalence addendum: after E1/E2/A1, is the signed-version wording now appropriately scoped?
> End with: BLOCKERs for (i) starting the prerun, (ii) signing the equivalence addendum, (iii) freezing the eval-side registration — each "none" or a list.
