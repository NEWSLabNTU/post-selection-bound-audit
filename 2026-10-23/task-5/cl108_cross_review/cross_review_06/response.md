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