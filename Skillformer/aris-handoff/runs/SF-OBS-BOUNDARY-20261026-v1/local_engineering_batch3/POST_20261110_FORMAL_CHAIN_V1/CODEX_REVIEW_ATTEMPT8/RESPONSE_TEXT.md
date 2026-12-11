VERDICT: BLOCK
REVIEWED_INPUT_SHA256: ceff964a526d2fa73ddb7ff06c508b23245294749c49f3f692369ae58160ea0a

BLOCKING

1. Round-1 finding 5 is not fully closed: the explicitly requested real-worker regression is missing.

The implementation addresses the original dependency on nonexistent provenance: run v17 captures the returned result immediately, writes a self-sufficient worker_outputs record, and artifacts v8 can validate that record without provenance. However, the submitted evidence does not demonstrate that the actual worker produces those acceptable bytes when finalization fails.

In test_entry2_run17_v1.py, test_failure_fields_and_record_keys constructs a record from a synthetic result and checks its keys; parent_case constructs an already-published candidate before calling record_parent_failure; test_supervise_and_accept replaces bounded_call and the acceptance function. None executes training_worker through the failure that motivated finding 5. test_artifacts8_v1.py explicitly describes its producer as synthetic and leaves the real-producer section outstanding. The archived suite results do not include the planned run17fin integration test.

References: [worker and publication path](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/formal_training_run_v17.py:312), [current worker-record test](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/test_entry2_run17_v1.py:316), [synthetic artifact fixtures](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261110_FORMAL_CHAIN_V1/test_artifacts8_v1.py:5).

Required closure: supply a bounded CPU regression through the real run-v17 worker and parent supervision, using small synthetic data, real recorder/prefix serialization, and controlled finalization faults. At minimum cover the original post-training budget failure before provenance, recorder-close failure, and failure after product publication. Feed the resulting on-disk artifacts through failed_run_evidence and stage classify_failure; assert the expected OTHER classification, publication state, absence of a successful completion receipt, and preservation of an existing failure record. Include the planned shortened-reserve test proving that the soft-budget failure can finish writing before the hard deadline. Use the supported stage route where applicable; do not restore the disabled standalone E route.

This is a missing required regression, not a claim that I reproduced a new worker malfunction. The package-2 C7/SSH-boundary walk can remain deferred; this package-1 producer regression cannot be replaced by synthetic acceptance fixtures.

NON-BLOCKING

1. Round-1 closure assessment.

- Finding 1: addressed within package 1. U approval retains the selected candidate; the full branch roster is checked; Q1 classes are recomputed from explicit histories; the Q lock binds the plan, approval and stage-2 rosters. The authoritative local lock registry remains a package-2 dependency.
- Finding 2: the reported defects are addressed. E-det requires distinct runs, derives solo/pair roles from batches, rejects overlapping solo/pair batch windows, compares finite loss/LR values by bits, and checks recorder values against accepted histories. Product-checkpoint equality remains the release condition; rolling snapshots are disclosure only.
- Finding 3: addressed. Low-end obligations and references are derived from the roster; missing references cannot produce a pass; the comparison handles zero without division.
- Finding 4: addressed. The exact recorder block is checked before data/GPU work and repeated in the worker.
- Finding 5: the code-level record design is improved, but closure remains blocked by item 1 above.
- Finding 6: addressed in the reviewed numeric-observation path. V0 stops at the first failing batch, records examined-count evidence, and preserves a latched numerical observation across later reporting failures. Incomplete tensor evidence is refused rather than silently relabelled.
- Finding 7: addressed. Producers share the failure-kind mapping; consumers reverify it; histories are explicit; tier-B labels alone grant no retry.
- The two earlier integration notes are addressed locally: NOT_STARTED_PAUSED is represented, and the standalone E CLI refuses execution.

2. Correct the reserve justification and avoid promising guaranteed persistence.

WORKER_RESERVE_DERIVATION_V1.md says average time per update bounds individual unchecked intervals. It does not. The reported 134-second startup-to-post-load interval also does not establish that it is the longest interval between checks across training, FLOPs measurement and serialization. Moreover, run v17 does check within its post-load wait, contrary to that document's description.

Treat 600 seconds as an engineering allowance unless actual observations or defensible bounds support the stated derivation. Correct the document, self-check and run-v17 explanatory claims together. Subtracting the reserve from the worker's deadline correctly avoids extending authorization, but a finite reserve does not guarantee durable evidence under arbitrary stalls or I/O failures. I am not asserting that 600 seconds is empirically insufficient; the supplied calculation does not prove its stronger claims.

3. User decisions and engineering choices.

The reviewed implementation preserves the three stated decisions: admission is based on available VRAM and our reservations rather than excluding other users; the six-run 38,400-update calibration has a separate purpose and does not require a preexisting U; tier-A and explicitly ruled tier-B OOM share the registered retry limit and do not trigger Q-b.

Engineering decisions 1, 4, 6, 10–12 and 15–17 are acceptable within the stated scope. Decision 2 needs the qualification above. Decisions 3, 5, 7, 8, 13 and 14 are acceptable interfaces or workflow choices, but their package-2 ledger, continuation, outcome-consumer and storage enforcement is not certified here. Decision 9 concerns the separately reviewed predecessor U tool, not a new implementation reviewed in this package.

The disclosed status/cause mapping, schema changes, output-directory convention, supplied supervisor deadlines and evidence-based E-det interface are reasonable. Pending joint identity, parallelism and Q-b protection remain explicit gates or disabled hooks. The compute_u_v4 placeholder correctly refuses E approval; freezing it and updating dependent files requires subsequent verification. This review does not authorize deployment or execution.

4. Verification scope.

I read the complete supplied INPUT, verified its SHA-256 and all 19 source-file hashes against REQUEST_RECORD.json, inspected relevant tests/designs, and checked the archived t241s2d/e/g/h/i results. The earlier trainer8eg failure in t241s2d is disclosed and followed by the passing t241s2i run; the rules2 preregistration-file check remains skipped. Those results support the covered cases, not the missing real-worker finalization regression.

I ran no tests, SSH, server, training, GPU, VPN or network commands. No existing file was changed.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
