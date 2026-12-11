VERDICT: BLOCK
REVIEWED_INPUT_SHA256: 0e3fd6075d69d0b9b08e6dfff12f9b8d1f9f93ab03e1abaac757fa6c54af8a2f

BLOCKING

B1. Generated E-det solo/pair requests cannot pass the determinism report's same-configuration check.

In [prepare_step2_v2.py](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/P2B/prepare_step2_v2.py:363), each batch gets its own task root and bundle. The generator puts q_lock.path under that task root (line 372) and rebases model_sources paths into that batch's bundle (line 381). The mandatory solo batch and pair batch therefore have different q_lock.path and model_sources paths, even when their lock bytes, model bytes and scientific configuration are identical.

However, [edet_report_v3.py](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/P2B/edet_report_v3.py:251) removes only attempt_id, e_run_id and output_dir before comparing whole request dictionaries. Both batch-local differences remain, so line 258 rejects these requests with "the requests differ outside the per-run keys". The subsequent provenance comparison also requires identical model_sources dictionaries; the training producer copies those dictionaries, including their paths, into provenance. Fixing only the request comparison would leave that second rejection.

This is an ordinary generated execution path, not a malicious-input scenario. I reproduced the rejection using the exact comparison function extracted from the reviewed file, separately varying only q_lock.path and only model_sources paths according to the generator's layout. No training or server operation was used.

The consequence is more than withholding two-lane release: determinism_report returns reproducibility=not_established, and edet_triple_state_v1 classifies the triple as INCOMPLETE. Q2 is then refused at both one and two lanes despite otherwise valid E-det evidence.

Required correction: make the producer and report agree on configuration equivalence across the separately named solo and pair batches. Preserve checks of the actual lock, model/code, data, training configuration and accepted evidence; distinguish relocation of the same verified inputs from a real configuration change. Address both request and provenance comparisons. Do not merely omit the entire model_sources or q_lock objects from validation.

Required regression: generate the solo and pair controls through the real generator under distinct batch entries, feed matching accepted evidence through the unpatched determinism_report and triple-state path, and demonstrate valid progression. Include negative cases for changed model content, lock identity and training configuration, plus valid evidence that receives release 1 and permits only one-lane Q2. Synthetic accepted evidence is sufficient; a GPU training run is not required to expose this interface defect.

The existing positive Q2 test does not establish this path: [test_p2b_prepare_v1.py](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261113_STEP2_V1/P2B/test_p2b_prepare_v1.py:272) replaces the determinism report with a release-2 dictionary. The disclosed limitation therefore conceals an actual incompatibility.

NON-BLOCKING

1. C10 scope reduction is acceptable for reviewing the batch-E training chain, but C10 is not complete. The counting core visits the full supplied record set, counts any non-finite coordinate per record, avoids ADE arithmetic, and keeps unevaluable targets outside pooled denominators. Stage v20 does not expose a V0-only evaluation action. The server authorization gate, worker, checkpoint/data validation and their tests still need a separate review before E-nf execution or any claim that package 2b's full design is delivered.

2. The separate LEDGER_OWNER.json is an acceptable implementation of ownership without changing the shared transition schema. Ledger v2 checks ownership on reads and writes and refuses calibration identities. The Q1 freeze and incomplete-registration refusal preserve the first-lock rule.

3. The Q1c roster addition, separation from Q-lock inputs, W/H handling, broad wait-for-all-six interpretation, common-Q-b ruling restrictions, and E-det pair-versus-solo recovery rules are consistent with design V3 in the inspected implementation. In particular, a trained failed pair member cannot use ordinary row retry eligibility to regenerate the pair; evidence closeout remains distinct from retraining. The Q1c progression gate and the joint-decision requirement are retained.

4. Version separation is preserved. All 13 frozen 2a files match their frozen manifest. All eight derivation scripts reproduce their 16 outputs byte-for-byte when their writes are captured in memory. Keeping roster/schema v1 beside v2 for the unchanged U consumer is justified. No additional blocking discrepancy was identified in the declared derivations or the reviewed readback/ledger integration.

5. Validation limits: the input digest, all 20 request-record file digests and all additional manifest digests match. The listed Python files parse. I read the supplied test logs and walk record; they report passing suites with the disclosed patches and synthetic inputs. I did not rerun those suites or execute SSH, server, training, VPN or network commands. The local checks performed here were read-only. This review grants no server-action authorization; per-action review and user approval remain required.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
