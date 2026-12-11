## 4. After S9 (continued)

Tags as before: **F** = fact from a cited source, **I** = inference, **P** = proposal. Nothing here is an authorization.

**P1 (continued) — gate S9 narrowly.** Check the continuation entry against what S16 and S15 will do on the occupied F4a state:

- **Record creation.** `case_main` calls `rec.mkdir()` and `save()` opens with mode `x`, so every existing record name collides (F: S16).
- **Loop state.** `exercise` starts at generation 1 with empty `previous`, `requests` and `base_id` (F: S15). The entry must seed these from the saved witness, including the generation-1 request nonce.
- **Baseline.** `initial` must be the pre-run value from `initial_copy.json`, not the appended log length (F: S08, S16).
- **Session count.** The final check asserts that the number of `controller_sessions` directories equals `len(stages)` (F: S15). A separate attach or reconcile session added by the new entry would fail it at the very end (I).

**P2 — settle authority before any send (user and coordinator).**
- At packet time 282 minutes of the window remained (F: S25). The schedule still needs roughly 15 generations plus the S9 gate and a new dispatch (I, counted from `EXPECTED` in S15).
- I expect the window cannot cover it. The decision should be explicit, not found by an expiry rejection.
- Renewal is a new authority record. It is never an edit to `APPROVAL.json` (F: S08 item 4) and requires amendment.

**P3 — one local full-chain rehearsal (amendment; S9 authorizes no new candidate execution).**
- Run the pinned driver, guard, checker and continuation entry through every case and generation against a local synthetic stand-in.
- Exit criterion: every predicate label and every `controls()` branch has executed on natively produced rows.
- The dispatch should classify this as tooling development, so that E applies. The final pinned run remains the pre-send check.

**P4 — one remote round (new authorization).** `nvidia-smi` first, then the fresh readback, then the cases in the original order.

| Readback item | Required state |
|---|---|
| F4a | Generation 1 `capacity_refused`; A1 and A2 acknowledged; no A3 evidence; no owned process; no incomplete open |
| F4b–F4e, F4old, F4main | Identity matched and never started; they keep their initial-run semantics |
| F4a's first invocation | `--continue` only |

Stopping conditions:
- Readback mismatch.
- Any A1 or A2 reopen evidence.
- Any identity mismatch.
- Window expiry: attend the running generation to its terminal state and start nothing new.
- An ambiguous SSH return: poll only, never relaunch.
- Any candidate-behaviour surprise.

**Conditional on S9's outcome**

| S9 outcome | Next step |
|---|---|
| Local PASS | P2, then P3, then P4 |
| A second checker/producer mismatch on saved generation 1 | Stay offline; no remote work. The likeliest site is the data-hash line, which has never run on native output (I). |
| Governing text requires run identity in the durable record | This becomes a candidate question for the user's ruling, not engineering. All remote work halts. |
| Continuation entry cannot be validated locally | Use option B below |

**Options compared**

| Option | For | Against | Status |
|---|---|---|---|
| A. Continue the existing state | Preserves the first-run evidence; no re-preparation; exercises true continuation | The entry is new code that has never run; the window | Next authorization (S08 already points here) |
| B. Fresh synthetic attempt in a new remote root, old roots untouched | Clean authority and a single driver; synthetic opens spend no real access | Re-preparation; F4a generation 1 becomes supporting evidence only | Amendment. Justified only if the remote enforces expiry on fixed approval bytes, the entry fails local validation, or the readback is ambiguous. |
| C. Local rehearsal first, then A | Removes the one-defect-per-round pattern | Feasibility of a local stand-in for the SSH and payload chain is unverified | Amendment; my recommendation |

Preservation in every option: keep `c849F4a`, `c849F4aS8`, remote `cases/F4a/truth_run_01` and all REFUSE receipts. New work uses new record names.

## 5. Minimal process changes

| Change | Owner | Replaces | Authority |
|---|---|---|---|
| Full-chain rehearsal coverage table as the sending evidence | Executor runs it; coordinator states it as one property | The per-boundary property lists (S10 item 3, S11 rows) and the compile and manifest counts as readiness evidence | New dispatch. No rule change; S12 §2 already requires that the rehearsal follow the real order. |
| Pre-declared branch table in the remote dispatch | Coordinator | The blanket "first unexpected result: stop and deliver" sentences | Fits discipline A (dispatch-authorized actions). Classes 1, 5 and 6 still override. A checker repair is validated offline and delivered, not self-adopted. |
| Explicit window with stated origin and duration basis | User and coordinator | The 8-hour value that appears in S25 but not in S10 | Amendment |
| Fast-turnaround pattern while a window is live | Coordinator | The full-audit-first sequence | Fits current rules for local-only dispatches |
| Narrow the gate's `PROTECTED` pattern, or allowlist a source file by path and SHA | Reviewer-tools owner | Repeated REFUSE cycles | Tools-release amendment. Executors must not bypass it meanwhile (F: S08 item 5). |

Notes on the table:
- **Fast turnaround.** S8 report to S9 dispatch took 13 minutes with a locate-the-error review (F: S07, S19, S08). S7 report to S8 dispatch took 146 minutes with a full audit (F: S18).
- **Gate cost.** `PROTECTED` refuses `cl286_truth.py` itself (F: S29, S20). The S8 dispatch needed four drafts and S9 three (F: S26–S28, S11, S08).
- **Not recommended now.** Deferring the per-delivery scope inventories would need a discipline amendment, because C requires them in every delivery.

**Derived scripts.** S6 to S8 authorized `run` with exec claims on templates (F: S09 C08–C10). The driver that actually ran remotely still carries the docstring "DRAFT… No launch until a separate exact approval is supplied" (F: S16).
- The scripts that ran were bound only by the executor's own pins. The plans checked the listed properties, and no listed property covered the lines that failed (I).
- Reading every derived script would cost more than it saves, and S12 §8–9 limits engineering to one review of the final diff.
- P: audit the rehearsal's raw coverage plus one final-diff review, as S08's closing paragraph already requires for the next remote step.

## 6. Missing or potentially misleading

**Cannot be settled from this packet**
- Whether CL849 r2/S1 requires run identity in the durable acknowledgement. Those documents are absent, and "checker defect" rests on S19 and S08, the reviewer's own records.
- Whether the remote enforces expiry. `p14_common.py` and `p14_entry.py` are absent.
- How witness rows are built and whether `canonical_hash` matches the bytes `atomic_record` writes. `f4_witness.py`, `atomic_record`, `document_bytes` and `validate_ack` are absent.
- Per-generation duration, the content of the S2 dispatch's stop rule, and whether a local full-chain stand-in is feasible.

**Potentially misleading**
- A gate PASS shows digest and lexical binding only (F: S29 docstring). S23 documents a PASS over mispaired permission evidence.
- S08's "the original window remains applicable" and its reading-basis paragraph are assertions.
- S19 carries the preservation counts on the executor's word.
- "Generation 1 reached the intended refusal" is an executor-saved witness, not a current server observation.
- The S5 evidence ran under WSL. The native Windows controller path has run exactly once.

**Facts that would reverse my recommendation**
- A governing requirement for run identity in the durable record. The work then becomes candidate repair and local re-verification.
- Expiry enforced only locally together with short generations. Option A without a rehearsal becomes defensible.
- An infeasible local rehearsal. Fall back to option B with a bounded number of fresh roots for harness-only faults.

**Smallest evidence request**
1. The CL849 r2/S1 clauses on acknowledgement records.
2. The approval-check functions in `p14_common.py` and `p14_entry.py`.
3. The role-row builder in `f4_witness.py`, plus `atomic_record` and `document_bytes`.
4. The `native_calls.json` timestamps from `c849F4aS8`.
5. S9's property table when it is delivered.
6. The generator that set the 8-hour window.

## Ranked recommendations

Ranked by expected avoided delay, then risk. The round counts are my inference.

1. **Local full-chain rehearsal before any remote send.** Avoids an estimated two to five rounds. No scientific risk. Needs amendment.
2. **Decide window and authority now.** Avoids a round that ends in expiry. No scientific risk. Needs a user decision.
3. **Branch table in the next remote dispatch.** Avoids about one round per harness fault. The risk is bounded by the retained class 1, 5 and 6 stops. Fits the current discipline.
4. **Narrow S9 gate, with the rehearsal authorization issued in the same dispatch.** Fits current authority.
5. **Fix the gate's `PROTECTED` pattern.** Saves draft cycles. Low risk if the allowlist is by path and SHA. Needs a tools amendment.
6. **Fallback: bounded fresh-root attempt (option B).** Needs amendment.

## Recommendations to reject

- **Racing the remaining window** with the S8 runner or an unrehearsed continuation entry. It would likely produce another single-defect stop and a worse resumption state.
- **Editing `APPROVAL.json` or suppressing `validate_time`.** This destroys the authority chain (S11, S08).
- **Adding `run_id`/`mode` to the candidate's durable record, or backfilling saved evidence.** Candidate bytes are fixed, and only a user ruling on the governing text could justify it.
- **Dropping line 58 or treating the `KeyError` as a rejection.** That leaves a check that cannot fail.
- **Cleaning remote F4a to replay its initial run, or using `--continue` to evade occupied directories for an initial run.** Either would be an evidence-destroying bypass (class 6).
- **Reordering or skipping cases** (F4old, F4main) without amendment.
- **Loosening discipline E globally** to cover pre-send checks. Dispatch-level classification achieves the same without a rule change.
- **Line-by-line reviewer approval of every derived script, or new review layers.** The cost exceeds the benefit, and S12 §9 excludes it.
- **Disabling the commit gate or copying source under an innocuous name** (S08 item 5).
- **Crediting S8 generation 1 as F4a acceptance, or S4/S5 as remote F4 evidence.**
- **Re-running the full local regression or the full-scale N rehearsal.** No stop implicated them.
- **Any step touching protected data, formal logs or completed scientific access.** It is out of scope and unnecessary.