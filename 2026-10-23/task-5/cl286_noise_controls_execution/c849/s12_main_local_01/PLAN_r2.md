# S12 local closeout and original acceptance plan r2

Supersedes PLAN.md before integrated execution. The first focused preflight exited 0 and is preserved. Static review subsequently required explicit sender-closed/known-terminal evidence before receive, strict receipt-field types/presence, reliable preflight completion status and first-timeout preservation. These repair related review findings under S12 section 3; no integrated case has been attempted. Revised diagnostics retain all prior comparisons and add missing-epsilon, boolean-count, unresolved-sender and unknown-exit controls. They are not an acceptance retry.

Tier 1; local synthetic provenance tooling only. Governing S12 r2 digest f32e4043b7dc105eb9a3f674973927b2499d479ec18290a6537e4d80d1dce595. No server, API, production access, dataset, remote authority or prior-window extension.

## Construction and boundaries
All executable copies and newly generated fixtures remain under s12_main_local_01. S11 and earlier evidence, candidate executable/dependency bytes and the original check_main.py stay unchanged. Six S10 cases are credited without replay. S11 failure stays a failure. Existing sitecustomize parent-only hook and Windows Job lifetime containment are retained; no candidate functions are patched. CL286_S11_* environment variable names and S11 negative-error literals remain unchanged intentionally, so the expected refusal reasons are not rewritten.

## Preflight, before candidate execution
Run preflight_r2.py (aec124ce5bbfc07710a9dee2753e71a84eb027b52fd5b703e40f1ecf970a21fe) with Python39 -B once; it imports actual closeout_logic.py (3aaf281331ca5bbcc2f6e6668c48ab4362b017e7ff19259ca99e3ebd6194d5b7), no candidate. Output records/PREFLIGHT_r2.stdout.txt, stderr, exit and PREFLIGHT_r2.json. A printed comparison is observed/expected/match.

| Property and governing origin | Required positive | Single-condition violation and expected refusal |
|---|---|---|
| S12 section 4 closed empty transport | Real local pipe sender closed; receive_terminal returns empty; positive contract also needs exit 0 and witness | Remove witness or change child exit: ValueError positive ownership/witness/transport |
| S12 strict negative cause | Native-shaped planned receipt for each of helper_failure, forbidden_access, publication | Change error, remove error, or omit receipt: wrong-cause or negative transport refusal |
| S12 malformed is not empty | Receipt tuple parsed independently after recv_bytes | Wrong tuple shape / zero-byte pickle: fatal receipt error, ownership retained |
| S12 controlled stall is not arbitrary failure | Owned Process stand-in alive at join then terminated, stage stalled_child | Change stage: stall stage/ownership/transport refusal |
| S12 primary and secondary errors survive cleanup | Same close_owned function receives synthetic join error plus evidence writer error; terminate is called, later evidence retained | Unresolved fake child remains a fatal ownership error; no receipt receive; kill attempted |

Preflight ownership stand-ins exercise the actual function's branches without a candidate or false full witness. Actual OS child lifetime is tested by integrated positive, failure and stall cases. A malformed transport error is not accepted as a planned candidate negative.

## Integrated acceptance, once after review and preflight
Final hashes of all six harness files, preflight, PLAN and CODE_REVIEW_S12.md/coverage table are recorded in records/PRE_RUN_PINS.json by the saved pinning script before the integrated run. Driver path f4_main_driver.py. Run using C:/Users/12254/AppData/Local/Programs/Python/Python39/python.exe -B. Save complete raw stdout/stderr/exit. Sequential exclusive cases: positive, named_import, forbidden_access, helper_failure, publication, stalled_child.

| Original property | Check/expected source | Positive and required counterexample |
|---|---|---|
| S6/S11 genuine main and spawn | Actual native CLI file; original checker verify and negative; helper frame/function/global/file assertions | Parent __main__, child __mp_main__, distinct PID/PPID; original single child main_path mutation rejects; named_import fails before child start |
| Native authentication/pre-Access | Unmodified authenticated return inside run_role, scope events, child_trace, actual hashes | One return, Access None, parent hook count 1, child hook count 0 and unarmed; .h5 open after authentication is blocked |
| Error identity/containment | require_outcome plus original native receipt error and guard events | Helper and publication original RuntimeErrors preserved, forbidden_access exact PermissionError; all status stopped, role A1, seed 20261006, epsilon None, opens/closes/gets 0, exit40; no generic failure accepted |
| Positive transport | Empty pipe is allowed only with exit0, identity witness and original checker | Missing witness or child failure rejects in preflight; actual MAIN_MODULE_PASS required |
| Owned child terminal | Process handle join10, terminate/join5, kill/join5; Windows kill-on-close Job | Positive exit0 no timeout; controlled sleep60 exceeds join10 and must be stopped; no receipt required for this predeclared stall; child_trace must identify stalled stage |
| Final artifacts and preservation | STEP0 six old-tree inventories, per-case BEFORE/AFTER, source mapping and loaded hashes | Initial bytes unchanged; all new files inside witness, no .h5/.hdf5/draft/opened/actual/interrupted/tmp; guard observes attempted publication and outside-root write |

Inherited timeout bounds unchanged: join10 seconds, cleanup5+5, outer parent communicate45 plus kill/readback5. They originate in S11 PLAN, exceeding the planned local stall cutoff while retaining bounded cleanup. Unexpected timeout stops; outer parent kill closes the Windows Job and is not proof of child exit. No retry after an unexpected integrated acceptance failure. Preserve any first error and report unresolved ownership explicitly.

## Review and delivery
Review every active S7-to-S11 addition and S11-to-S12 block, including fixtures, hook, guard, original checker and actual candidate failure persistence. Save block-level machine-readable coverage, file digests, rationale, source traces and disposition before integrated run. Resolve execution-relevant issues before pinning.
After local success prepare only inactive target entry and dependency/identity/authority table, retaining old target evidence and requiring separately approved current-state checks, destination and authority. No automatic remote root selection. Tool provenance covers main and any participating agents with cutoff and closure tail. English report ends with claims and passes the bound v5 gate; a document PASS is not a target F4 PASS.
