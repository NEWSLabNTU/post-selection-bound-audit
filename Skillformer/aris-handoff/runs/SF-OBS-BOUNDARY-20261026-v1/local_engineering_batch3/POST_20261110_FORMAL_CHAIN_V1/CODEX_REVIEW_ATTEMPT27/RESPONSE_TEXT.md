VERDICT: BLOCK
REVIEWED_INPUT_SHA256: 5ad81cf8a8d767d1a382908c59dea9ac9fd2c287e5e1631faede6246ce84f056

BLOCKING

B1. Release the prediction callback's model reference before moving to the next target.

Location: D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261113_STEP2_V1\P2C\formal_enf_eval_v1.py, evaluate_targets(), lines 265-279.

The callback is defined as predict(batch, model=model). Its default argument retains the model even after the finally block assigns model = None. Consequently, torch.cuda.empty_cache() runs while the completed target's model is still live. On the next iteration, build_model constructs and transfers the next model and loads its checkpoint before the old callback is replaced. The previous model therefore overlaps the new model and its checkpoint tensors in GPU memory.

This also persists across a failed build: if the next build raises before the new predict function is defined, the old callback remains bound. Subsequent targets can repeatedly fail under the same avoidable memory pressure and be reported as UNEVALUABLE_ERROR. The report can still be accepted for the remaining evaluated subset. This violates the intended independent, sequential evaluation of targets under the per-process memory cap.

I confirmed the reference lifetime using the submitted evaluate_targets function extracted through AST, with in-memory module stubs and weak references; no project module was executed for training and no files were written. At the three successive build calls, the counts of previously live models were 0, 1, 1. A builder that refused overlapping live models produced EVALUATED, UNEVALUABLE_ERROR, UNEVALUABLE_ERROR. This demonstrates the retention and failure propagation; it is not a claim that a real GPU OOM was observed.

Required fix: ensure both the callback and model references are released on every target exit, before cache cleanup and before the next model construction. Initializing both references per iteration and clearing both in finally, or keeping the complete single-target evaluation in a helper with a bounded lifetime, is sufficient. Preserve EnfDeadline propagation and the existing outcome semantics.

Required regression: drive the real target loop with at least three targets and assert that no previous model remains live when each next build begins. Cover a successful target, a prediction/counting failure after callback creation, and a model-build failure followed by a valid target. The valid successor must still evaluate. A CPU weak-reference test can establish this without a GPU launch. Regenerate the affected derived closure after the fix.

NON-BLOCKING

1. Preparation and authorization are consistent with design V3. The twelve-class handling table covers eng_gates_v3.CLASSES, distinguishes unsettled evidence from exhausted rereads, and preserves outstanding obligations. Required EVALUATE_AS_IS records bind the individual row's current history and class. Category selection uses the latest started attempt rather than converting a failure class into a product claim. The codec scope view supplies producer identity to the frozen loader while actual data loading remains V0-only.

2. The disclosed structural deviations are acceptable. Supervisor v18 needs its E-nf-specific classifier because the predecessor requires training fields and artifacts. A separate ENF_RESULT entry appropriately distinguishes report acceptance, ALL_UNEVALUABLE and FAILED_ACTION without advancing the E training ledger. Releasing occupancy after a verified terminal readback does not imply accepting an invalid report. A failure before the output directory exists remains UNKNOWN/FAILED_ACTION rather than being misrepresented as completion.

3. The widened ordinary-error list does not catch EnfDeadline, which derives directly from BaseException. Checks between targets, before prediction batches, after evaluation and during parent publication preserve the action-wide deadline boundary. The frozen counting core keeps unevaluable rows outside denominators and distinguishes product and prefix categories. The model-lifetime defect in B1 must nevertheless be fixed before using the worker.

4. Validation evidence is appropriately limited. I verified the complete input hash, all eight REQUEST_RECORD file hashes and all 26 P2C_REVIEW_FILES entries. Both derive scripts were reproduced with writes intercepted in memory: stage v21 and all nine chain outputs match byte for byte. All 13 package-2a and 37 package-2b frozen-list files match, including the unchanged batch-E stage v20 and chain s2e.

5. I read the tests, fixtures, worker stub, walk and supplied t241nf6 record; I did not rerun the server suites. That record reports the three 2c suites and five retained 2b suites passing. The walk establishes fail-closed handling of injected transport failures, not a successful production readback. The disclosed route tests use synthetic scheduler outputs and bypass the full runner wire-validation path. Extending a local fixture through that path would strengthen regression coverage; these results must not be described as a real GPU or complete scheduler execution.

This is a code review only and grants no server-action authorization.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
