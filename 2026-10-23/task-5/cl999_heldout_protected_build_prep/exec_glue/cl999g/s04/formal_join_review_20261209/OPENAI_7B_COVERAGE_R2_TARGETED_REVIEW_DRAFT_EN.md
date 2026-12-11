# Targeted independent review: 7b protected join coverage adapter and one-shot boundary

Role: independent reproducibility and protected-data reviewer. Review the supplied change and authorization boundary, not the paper's scientific merits. No execution, network access, or holdout labels are being requested. Do not invent unseen evidence.

## Scientific and operational context

7b applies three already-frozen AutoBot nuPlan systems to one registered population of 4,817 aligned windows. Their predictions, calibration inputs, mask rules, source/holdout selection, outcomes, and analysis order were frozen upstream. All three systems' prediction and handoff identities are checked before protected labels can be opened. The single registered pass evaluates that population, seals registered outputs before supplementary work, and reports only authorized aggregates. It is not training, new model selection, a different denominator, or a license to iterate after opening labels. There is exactly one opportunity to access holdout outcomes without compromising the confirmatory protocol.

The PC-side dispatcher reserves the exact action once, then relays a begin request. The original audit log must be the designated file, pristine and empty. The PC writes and fsyncs the begin audit record; only then does it return ACK. The frozen reader calls the begin/ACK path before it even hashes the sealed H5; opening and extracting arrays then occur later. The old dispatcher receipt is a separate object: a run can consume its dispatcher authorization while still leaving zero protected accesses. After an ambiguous or actual label access, there is no retry. Exact release, data config, code and command identities are bound at launch. The prior engineering review response was truncated and is not treated as approval.

## What failed in the first real invocation

The first invocation was explicitly approved for that version; its reservation was spent before starting. The three pre-label system checks ran successfully. The process exited with code 2 before the pre-label completion event and before any audit request. In the frozen a1 eligibility object, protected_coverage is a 64-character SHA-256 **identity** for a coverage receipt. The implementation indexed it as a mapping using protected_coverage['qualified'], which raised a type error. decision_coverage independently carried expected_rows = observed_rows = 4,817, and the prescribed key list had 4,817 rows. The error was a receipt-interface mismatch, not a population or model failure. The original receipt and output are retained, the designated PC log still has exactly its original empty 44-byte header, and there was no H5 hashing, opening, or label extraction. The old approval is not being reused.

## Exact semantic change, with storage paths elided

Before the unchanged population assertion, and only in real mode, resolve the protected producer's previously bound build receipt. The following is the complete scientific-interface change, in pseudocode matching the implementation vocabulary:

    e = common['eligibility']
    receipt_raw = read_bound_protected_build_receipt()
    require(sha256(receipt_raw) == e['coverage_digest'])
    receipt = parse_json(receipt_raw)
    require(receipt['coverage_receipt_sha256'] == e['protected_coverage']
            and receipt['safe_keys_sha256'] == e['safe_keys_sha256'])
    counts = {expected: receipt['safe_keys_rows'],
              observed: receipt['safe_keys_rows'],
              partial_excluded: receipt['partial_excluded'],
              qualified: receipt['qualified']}
    common['eligibility'] = e = in_memory_copy_with_protected_coverage(e, counts)
    require(pop.n == int(e['decision_coverage']['observed_rows'])
            == int(e['decision_coverage']['expected_rows'])
            == int(e['protected_coverage']['qualified']) == len(e['keys']))

The prior producer completed its exact expected/observed coverage comparison before materializing the safe-key list and receipt; both assigned fields express that same published safe-key scope, not two independent new measurements. The normalized value is used by the existing downstream coverage table too. The underlying sealed object is not rewritten. Post-coverage sequencing, label reader, audit relay, metrics, frozen scientific inputs and downstream code are unchanged. The new delivery would use a separate, private output root and a **new version-specific reservation**. The first receipt is pinned; it is not edited, deleted, or reset. The original empty audit file remains the sole audit file. A fresh explicit approval is necessary for the changed executable and dispatch bytes.

## Verification and what it does not establish

- New entry hash: 41673659348855d8de38ca2d8163356d43a6151aca23df337224f87b753bec70. On the real non-label dependencies, all three pre-label checks completed and the observed event was prelabel_done, windows 4817. Exactly one begin request was emitted. The isolated run had no audit bridge and stdin was closed; it exited 2 with “PC audit acknowledgement absent,” and the public aggregate recorded 0 windows read. The original PC log and spent receipt remained byte-identical.
- The prior stand-in confirmed a stand-in hash happened only after durable PC ACK. It did not measure any production outcome. For the current version, a local no-SSH check confirmed the unsigned dispatch is refused, the proposed authorization bytes reconstruct the exact command digest, and the old receipt and pristine audit are checked before a mock intercept at the separate receipt boundary. No new receipt was created, SSH disabled, no labels read.
- The final replacement release/config are still not staged, have not received owner authorization, and require byte-level staging readback before execution. No re-evaluation, production success, or access approval is inferred from this review.

## Requested review

Give PASS / CONDITIONAL / BLOCK for each: (1) interface and denominator integrity; (2) pre-label access safety and interpretation of zero read; (3) version-specific one-shot and prior attempt disposition; (4) evidence sufficiency for signoff readiness. For each blocker identify the precise failing input, state transition or unchecked equation and the smallest necessary correction or readback. In particular consider whether the two safe-key count fields are scientifically justified and whether preserving one original audit log plus separate version receipts prevents an unintended second access under this protocol. Separate verified behavior, assumptions, and untested facts. Prioritize risks that could lose the single protected opportunity; do not add unrelated tests, watchdogs, or hardening. Finish with an overall recommendation and the minimal steps required before an owner decision. No approval to execute is being requested from the reviewer.
