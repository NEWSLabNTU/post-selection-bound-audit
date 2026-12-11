# D final-controller preparation v0.20

This is a local preparation package, not a passing integration result or an enabled production runner.

`code/run_continuation.py:advance_once` is the single continuation-boundary orchestration function. It verifies the new plan and all declared per-batch sample/A/identity hashes, invokes the corrected checker as a real bounded subprocess, validates its full target identity count table and independent scene-sdc evidence, then calls C gate/admission, the shared reservation function, C reserve and the injected outer dispatcher in order. There is no retry loop. Only explicit isolation modes are accepted; all production authorization flags must remain false.

`corrected_target_gate.py` derives counts from the supplied A identities, without first-batch count constants. It retains the canonical sdc track/object/nuplan/type/state-length checks. Native H5 opens read-only. An explicitly labelled synthetic JSON target table is available only in synthetic mode so fixture data can be used without claiming it is a frozen A sample or a real H5 preprocessing run.

`HardStopDispatcher.dispatch` is executable and records an in-memory call count and an exclusive on-disk receipt. The receipt includes the immediate calling function/file/hash, batch ID, plan hash and the isolated reserve token, then raises `DispatchBoundaryReached`. The acceptance assertions require exactly one call from `advance_once` for the positive case and zero calls/no receipt for negative cases. No dictionary is inserted by the test to claim a dispatch.

The test matrix includes plan-hash mismatch, next-batch sample-hash mismatch, actual C stage-budget rejection, semantic target failure at batch k, and independent sdc failure at k. All enter through `advance_once`; no negative case may dispatch k+1 or retry.

Current completion: five Python files and two JSON files pass syntax/parsing checks. No test fixtures were generated, no helper or controller was executed, and no server was contacted in this preparation step.

Pending dependencies:

- C's new gate contract/version is not yet in the official delivery root. The runtime service adapter must be bound to its actual fields and hashes; it has not been implemented against guessed fields.
- The ordinary-batch sampling rule remains undecided. No official batch 2-20 samples were selected or generated.
- The faithful pre/post production-snapshot rehearsal still requires an isolated server namespace and the actual hash-bound evidence files. Local Windows Python has no AF_UNIX or h5py; no packages were installed and no alternative production endpoint was used.

The v0.18 scope correction remains applicable: its result was registry/admission integration, not full final-controller acceptance. This preparation does not supersede that limitation or authorize continuation.
