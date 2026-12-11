VERDICT: PASS
REVIEWED_INPUT_SHA256: 4383b7d21034ad60bcdd3a1623b6ffe395c4746dec6855b43a98c04fee090db1

BLOCKING

None identified in the revised design. B1, B2 and B3 are closed at design level. This permits proceeding to implementation review; it is not approval of unimplemented code, a calibration batch, deployment, or any server action.

NON-BLOCKING

1. B1: the revised history lifecycle is consistent with the approved attempt schema.

Sections 3.1, 3.5 and 3.7 now distinguish a pending launch from an attempt-evidence record, initialize explicit empty histories, and preserve the plan/row identity across continuation batches. Stage-1 transport failure produces an OPEN record; subsequent authenticated stage-1 evidence replaces that same record. Stage-2 readback and reread likewise replace the last attempt's projection rather than appending another attempt_id or request_sha256. Immutable action evidence is retained separately from the versioned projection.

The allowed stage pairs, transport restrictions, reread counts and exhaustion agree with e_attempt_schema_v1.validate_attempt and _disposition. NEVER_STARTED remains requeue-eligible without consuming an infrastructure retry. The OOM continuation retains prior attempts and applies the existing registered retry limit and tier-B rulings. UNKNOWN, pending stage 2, unresolved transport and an unevidenced pending launch cannot authorize another training attempt.

The continuation design also agrees with stage v19 check_continuation: same plan SHA and segment, histories confined to the rows in the new batch, requeue eligibility, and fresh attempt IDs. Read section 3.5's "a row with any attempt must be listed" as applying to rows included in that continuation batch, not as requiring completed rows elsewhere in the plan to be scheduled again. The specified local ledger check supplies the authority that the server-side consistency check intentionally does not provide.

Retain tests 1-7 in implementation review, including the pending-launch path before C7 exists and the no-SSH withdrawal path. When determining current state, the corresponding transition record and its pending_launch value are part of the state; unchanged history bytes during register_launch must not be interpreted as an empty, launchable row.

2. B2: the C7-to-U interface and checkpoint observation gap are closed.

Sections 3.2, 3.3 and 3.8 assign each required input to a producer: retained request bytes from prepare, completion receipt and checkpoint observation from stage 1, verified returned evidence from C7, and current histories plus registered rulings from the ledger. This supplies compute_u_v4 with its existing input bundle rather than asking it to consume histories alone.

The COMPLETE path binds the accepted receipt, request, checkpoint observation and provenance before using artifacts v8's verified gate inputs. The FAILED path supplies completion=null and passes an actual checkpoint observation, including explicit absence, to failed_run_evidence. C7 additionally passes the observed prefix listing. RETURNED_PATHS excludes checkpoint files, snapshots and completion.json; retaining those references or the separately returned completion receipt does not enlarge C7's file-return scope. D7's separate approval for snapshot reads remains intact.

The approved U verifier independently rechecks accepted COMPLETE and FAILED evidence and rejects supplied run evidence for operational rows. Test 8 now exercises the real producer-to-bundle interface, including absent and present checkpoints and reread provenance, without hand-filling the missing fields. Keep this as an implementation acceptance test.

Two self-check statements should be corrected for precision:

- Section 2 says a FAILED row needs "checkpoint None (meaning absent)". That is only the absent-checkpoint case. The interface accepts an observed SHA when present and None when observed absent; UNOBSERVED is not equivalent to absence. The addendum and adversarial case 14 already state the correct rule.
- Adversarial case 18 says a pending row makes compute_u_v4 refuse with no output. This is true for the pending-only outcome, but not universally: calibration_arm returns STOP before its pending-row refusal when verified stop conditions also exist. A mixed stop/pending bundle can yield STOPPED_REPORT with U=null. It cannot select U. Preserve that approved precedence rather than changing the tool to match the shorthand.

3. B3: serial calibration is explicitly enforced.

Sections 3.1 and 3.5 require max_parallel=1 in both prepare_step2_v1 and the common v25 spec check and reject the E-det parallel authorization for calibration. This correctly supplies the method-specific restriction that the general-purpose stage v19, which permits 1 or 2, does not impose itself. Test 9 covers the necessary negative path. E and E-det decisions remain separate in package 2b.

4. Self-check section 4: both open points are acceptable as written.

Transport failures need not consume the single evidence reread allowance. The schema distinguishes failed transport from a stage-2 evidence result, and retaining EVIDENCE_INCOMPLETE unchanged during a failed reread transport avoids the prohibited combination of transport_failed=true with a stage-2 record. Each further transport attempt still requires a separately approved action; there is no automatic retry loop. An actually returned second incomplete evidence result consumes the allowance and closes the attempt.

Leaving UNKNOWN and an unevidenced pending launch unresolved in package 2a is also acceptable. It limits recovery capability rather than weakening admission. These states must remain blocked and be reported; this design grants no permission to clear them, register a replacement identity, or retry training merely to escape the unresolved state. Any later recovery procedure would require its own review and authorization.

5. Scope and verification.

I read the complete 124,639-character INPUT.txt, REQUEST_RECORD.json and BUILD_NOTE.txt; verified the requested input SHA-256 and all eight source-file hashes; and inspected the relevant approved stage v19 continuation and artifacts v8 interfaces, as well as the referenced V10.1 profile-separation boundary. The added profile preserves the stated separation from diagnostic rerun classification, roster, time cap and reservation policy. The scanner exemption is limited to the documented literal false positive and supplies no execution authority.

This was a local, read-only design review. No reviewed project code or tests were executed; no SSH, server, training, VPN or network command was run. No existing file was changed. The only created file is the requested RESPONSE_TEXT.md. Implementation correctness and the proposed end-to-end tests remain to be reviewed after code exists.

REVIEWER_MODEL: GPT-6 (Codex); reasoning effort not exposed
