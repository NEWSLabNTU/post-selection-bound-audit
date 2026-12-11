## Review conclusion

**The current operational artifacts agree on the launch-critical values and SHA references. I found no demonstrated execution blocker for the exact delivered runner.** The packet does, however, contain documentary inconsistencies, an incomplete regeneration procedure, and acceptance-check limitations that should be recorded rather than treated as already-proved guarantees.

This is a static review of the supplied text. I rely on Section A’s reported file-hash verification; I have not independently executed `prepare`, the checker, or the training entry.

## L1. Cross-document consistency

### Operational bindings agree

The following references agree wherever reproduced in the application, gate record, runner, config/diff, and launch-check output:

| Item | Consistent value |
|---|---|
| Runner SHA | `4699149a…176d2db` |
| Launch stdin SHA | `726d2f36…6bafcbf` |
| Roots-table SHA | `243a50ae…f9ebd25` |
| Entry-config SHA | `b0822be1…50e2f4d` |
| Machine application SHA | `739f4681…7f18246` |
| Signed addendum SHA | `d847c1c5…17eee6` |
| Workers binding SHA | `5d81128b…e4dd7b8` |
| Workers ruling SHA | `281c3d77…dbfe6f1` |
| Final launch-check SHA | `a9ca005b…451cac9` |

Locations: `FORMAL_RUN_APPLICATION_v3.md:29–57,70–94,124–138`; `GATE3_SIGNOFF_RECORD_v3_DRAFT.md:8–16`; `run_formal_v3.py:18–19,44–45`; `LAUNCH_CHECK_VS_PRERUN_S02.json:25–62`.

I also found no discrepancy in:

- First-seed identity, new deployment/output/control paths, `train` mode and `PARENT=None`.
- Workers 4, batch 128, 100 epochs, GPU selection and the displayed budget values.
- The 20 root identities/order, counts, new H5 paths and artifact SHAs between roots and entry config.
- The uniform new-root `(COMMITTED, COMMITTED)` pairing and signed-addendum basis.

The root counts sum to **705,832**, giving **5,514 full batches plus one batch of 40**, hence **5,515 steps**. The six-sample difference from 705,826 is explicitly explained rather than silently conflated.  
Locations: `run_formal_v3.py:23–45,66–86`; `T8_ROOTS_V3.json:22–1283`; `FORMAL_CONFIG_v3_DRAFT.json:955–1151`; `DEVIATION_TRAINING_ORDER_A.md:30`.

### Findings

**[MINOR] “没有占位值” is too broad.**  
The delivered config still contains literal `__PENDING_DECISION__` values—for example, the resume-only verification-rule field. The runner itself documents that `test_application` and `segment` remain pending. This is not evidence that this fresh formal-training run has an unresolved required decision, but the application’s blanket statement is literally inaccurate.

**Fix:** Say “本次 formal/train 所需取值已齐；其他模式/分支的模板占位保留,” with the formal/nonformal exception for `test_application` explicitly identified. Do not populate unrelated resume fields merely to remove the token.  
Locations: `FORMAL_RUN_APPLICATION_v3.md:9`; `FORMAL_CONFIG_v3_DRAFT.json:85–96,925–939`; `run_formal_v3.py:159–160`.

**[MINOR] Gate 3’s prerequisite heading is circular.**  
It says all five conditions must hold before *applying* to launch, while condition 5 is that the application has already been approved. The body otherwise correctly distinguishes gate signoff from launch authorization.

**Fix:** Change the heading to prerequisites for **executing the launch**, not submitting its application.  
Location: `GATE3_SIGNOFF_RECORD_v3_DRAFT.md:69–75`.

The stale source diff and signed-copy transformation statement are additional documentary mismatches, addressed under L3 and L5.

## L2. Launch-check behavior

### With the exact approved workers binding, the exception is appropriately narrow

For the delivered `WORKERS4_RULING_BINDING.json`, the checker requires:

- The exact covered verdict and identity file SHAs.
- Their common, nonempty `run_id`.
- The covered verdict state.
- The ruling file’s actual on-disk SHA.
- Independently, provenance agreement among identity, verdict, config, job and prerun-code SHA.
- Root membership/order and root-field agreement, except `basis.sha256`.
- Config agreement except the two designated frozen-SHA fields, whose launch-side markers are checked independently.

Thus a different prerun, a substituted verdict, changed ruling bytes, or ordinary changes to config/root/source-binding values do **not** obtain a pass through this exception. A different filename containing identical evidence bytes is not a stale-evidence bypass; this mechanism deliberately identifies evidence by content.

Locations: `check_launch_vs_prerun.py:48–54,78–92,105–125,128–169`; `WORKERS4_RULING_BINDING.json:38–90`.

**Important boundary:** The checker does not interpret the ruling’s prose or independently authenticate arbitrary replacement binding documents. Its authority depends on the approval packet fixing **this binding SHA**. That is satisfied here; it should not be generalized into “any caller-supplied binding that hashes correctly is authorized.”  
Locations: `check_launch_vs_prerun.py:105–125,177–199`; `FORMAL_RUN_APPLICATION_v3.md:129,134`.

### Findings

**[MINOR] The generic comparison is not fully type-exact.**  
`diff_paths()` uses Python equality. Consequently, a launch value such as `load_num_workers=4.0` compares equal to prerun `4`, and `train_shuffle=0` compares equal to `False`. With matching supplied hashes for the modified launch file, those changes can escape this comparison. This does **not** affect the supplied config, whose types are correct, but it makes “any other difference fails” slightly stronger than the implementation.

**Fix:** Add type-sensitive leaf comparison and regression cases. This is hardening, not a reason to rerun the GPU prerun.  
Locations: `check_launch_vs_prerun.py:57–75,164–168`; `run_formal_v3.py:137–138`.

### The superseded `"d"` output is fully explained

The old assignment was:

```python
binding, docs['workers-ruling'] = load(...)
```

Since `load()` returns `(document, sha_string)`, this stored the SHA **string** in `docs`. The output comprehension then used `v[1]`, obtaining the second character of `5d811…`: **`"d"`**.

The parsed `binding` still reached the decision logic correctly, and `load()` had already checked its bytes against the supplied SHA. The new code stores the tuple consistently and extracts its document separately. The observed one-field output difference is exactly what this correction predicts.

Locations: `check_launch_vs_prerun.py:48–54,185–203`; `DIFF_CL107_r8_part2.diff`, hunk for `check_launch_vs_prerun.py:186–190`; both launch-check JSON files:52–54.

**[MINOR] Add a CLI-output regression test.**  
The report explicitly says the existing tests did not cover this recording path. Test the serialized `inputs` hashes, not only the pure decision function. Retaining the original output as superseded is appropriate; it should never be the approval attachment.  
Location: `REPORT_CL107.md:41–44`, reproduced in B12’s report hunk.

## L3. Reproducibility of the launch material

**The current runner–stdin binding remains verifiable without the missing helper.** The helper is not a cryptographic dependency: an independent local call to the delivered preparation machinery can recompute the stdin. There is no circular hash problem because the stdin does not contain the runner’s own bytes. The runner file itself is separately identified by its SHA.

Locations: `FORMAL_RUN_APPLICATION_v3.md:93–94`; `run_formal_v3.py:18–19,188–209,267`.

**[MAJOR] The regeneration procedure is incomplete, and the delivered source diff is not a diff to the final runner.**  
Rerunning `make_run_formal_v3.py` restores `PENDING`; the finalization helper is outside the delivery; and `DIFF_run_formal_v2_to_v3.diff` still shows `PENDING`. Therefore, the existing snapshot can be verified, but “run the delivered generators” does not reproduce the final sealed runner.

Locations: `REPORT_CL107.md:30–35`, reproduced in B12; contrast `run_formal_v3.py:19`.

### Minimal repair

Deliver either a small **local-only verification/finalization script** or an exact, reproducible command recipe that:

1. Calls `runner_common_cl98.prepare(run_formal_v3.GATE)` without invoking `run_gate` or SSH.
2. Requires no preparation problems.
3. Verifies **916,933 bytes** and the approved stdin SHA.
4. Verifies equality with `EXPECTED_STDIN_SHA`.
5. Records the runner SHA and preparation result.
6. Regenerates the source diff against the **final sealed runner**, or explicitly labels the existing diff “pre-sealing.”

A clean regeneration should then reproduce the config/diff and launch-check result using the same inputs.

**No runtime-code change or new stdin approval is necessary if this reproduces the existing bytes.** If it does not, stop and reconcile the difference; do not silently replace the approved digest. This is a material reproducibility defect, but not a blocker to launching the already-verified, unchanged snapshot.

## L4. Risks of retrospective invalidation

### Order diagnostics and end-of-run acceptance

**[MAJOR] End-of-run acceptance does not independently certify the preregistered exact within-root order.**  
`identity_problems()` compares sorted manifest lines, uniqueness, root blocks and counts. `exposure_problems()` verifies sequential **indices**. Together these establish membership and sequential traversal of the run’s dataset, but they do not themselves compare that dataset’s row order with the preregistered `3ffda6be…` manifest.

Locations: `job_formal.py:572–617`; `DEVIATION_TRAINING_ORDER_A.md:40–43`.

The existing first-/second-epoch diagnostic therefore remains a real obligation, not something already discharged by a future successful job verdict. Its execution must:

- Bind the **actual run’s index-to-identity manifest** to the preregistered sequence.
- Check both epochs’ exposure rows against that mapping.
- Record the actual Trainer sampler.

Checking only that both epochs contain indices `0…N−1` would be insufficient.

There is also an explicit retrospective rejection condition: the job requires the NumPy state after seeding to equal the state before dataset construction and before the first shuffle. The signed addendum acknowledges that the prerun omitted model construction. That omission is not evidence of an actual mismatch, but the prerun alone cannot discharge this condition.

Locations: `job_formal.py:630–636,761–780`; `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md:76–79`.

**Recommendation:** Inspect the existing seed/shuffle events and perform the promised order audit at the specified early epochs, rather than first discovering a discrepancy after epoch 100. No change to order A is needed.

### Checkpoint, lineage and primary-checkpoint rules

The supplied acceptance code supports the stated rules:

- Finished runs must reach exactly the target epoch count.
- Saved epochs must cover every completed epoch.
- Lineage must contain one completion per epoch at the expected global step.
- Every retained checkpoint is read and hashed against its completion record.
- The reported last checkpoint must agree with the lineage.

Locations: `job_formal.py:640–642,656–679,765–767`.

The primary remains epoch 100. The 10/50/100 diagnostic panel requires all three results, not selection of the best. D-b and P-a are selected, and diagnostics 2–3 are deferred until evaluation-method freeze and first dev inspection. I found no implementation inconsistency in those definitions or timing.

Location: `DEVIATION_TRAINING_ORDER_A.md:44–53`.

### Budget scope

The budget checks are protective, but they are **not a capacity proof for retaining 100 checkpoints**. The runner checks reserve arithmetic; the job checks actual recorded use and settlement. The 128 MiB single-save hard limit must not be mistaken for either an observed checkpoint size or evidence that 100 saves fit inside 4 GiB.

Locations: `run_formal_v3.py:80–81,218–221`; `job_formal.py:682–697`.

I cannot independently confirm full-run storage headroom from these excerpts. The inherited capacity/retention evidence remains relevant under the earlier ruling. Conversely, multiplying 100 by the per-save ceiling is **not** proof of an actual overflow. I found no demonstrated budget contradiction.

### Controlled stop and resume

**[MINOR] The unconditional “nonzero exit means failure” wording conflicts with the implemented accepted-stop exception.**  
Both the gate record and runner’s recorded memory-policy string say nonzero exits are failures. The job explicitly accepts exit **12**, subject to matching status, completed epochs, stop event, checkpoints, lineage and budget checks.

Locations: `GATE3_SIGNOFF_RECORD_v3_DRAFT.md:48`; `run_formal_v3.py:29`; `job_formal.py:643–645,758–790,905–915`.

**Fix:** Clarify in the signoff that an accepted controlled stop is the documented exception. It is **not completion of the 100-epoch training objective**, does not supply the primary checkpoint, and does not authorize resume. The historical recorded string need not be silently rewritten.

Fresh-run and resume separation is otherwise consistent: this runner has no parent; resume requires separate approval and explicit parent/config/run-record/checkpoint/lineage bindings. A wait-limit expiry leaves the process alone and forbids a second start.

Locations: `run_formal_v3.py:31–32,180–182,226–227`; `job_formal.py:815–860,907–910`.

## L5. Signed-addendum record

**The signature record is adequate on the supplied facts.** The user’s original words are preserved, including `HH:MM`; the separately recorded timestamp is explicitly attributed to the message’s send time rather than falsely represented as user-entered text. The signature identifies the original v1.1 document by full SHA and limits its effect. There is no reason to require re-signing merely because of this transparently recorded timestamp.

Location: `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md:85–99`.

**[MINOR] The “only filled the signature table; all other bytes unchanged” statement is inaccurate.**  
The report acknowledges an additional explanatory paragraph outside the table, although still within section 6. That contradicts the literal transformation claim in line 99 and the application’s shorthand description.

Locations: `FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md:99`; `FORMAL_RUN_APPLICATION_v3.md:10`; `REPORT_CL107.md:21–23`, reproduced in B12.

**Fix:** Add a sidecar provenance clarification describing the exact section-6 changes. Do not casually rewrite the already-bound signed artifact and trigger a new roots/stdin hash chain. This documentary error does not, by itself, invalidate the user’s signature on the identified v1.1 content.

---

## BLOCKERs: none demonstrated in the supplied snapshot

**The user may sign gate 3 and separately approve launch of the exact delivered, SHA-bound runner—not an unsealed regeneration.** The signoff should acknowledge the exit-12 exception and retain the early order/sampler audit as an explicit execution obligation; the small reproducibility repair is strongly recommended. Approval must bind stdin `726d2f36098886057a1e00ebf5ac12184fecda36d802c8c9128a1860d6bafcbf`. This review supports material-consistency signoff, not a guarantee of storage headroom, successful completion, model usability, or authorization for any later resume or evaluation.