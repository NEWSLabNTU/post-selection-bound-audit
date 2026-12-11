## Verdict

**Do not deploy this version yet.** The core initialization and clipping rules largely match the proposal, but there are **two concrete implementation bugs**: prefix persistence is not transactionally atomic, and initialization unexpectedly reseeds CUDA RNGs. The acknowledged deployment integration and required failure logging also remain incomplete.

This is a static review of the supplied files; I have not independently rerun the reported tests.

## What is correct

- **Initialization:** The supplied `init_weights` matches the captured original function. The application order gives head-independent backbone, decoder, and query initialization, while excluding the frozen codec.
- **Clipping:** For the intended FP32 parameters, the fallback correctly computes norms in FP64 **before reduction**, scales in FP64, and preserves direction. Nonfinite gradient elements are rejected before clipping. The clipping set follows optimizer membership, with a codec-gradient assertion.
- **Training hyperparameters:** AdamW weight decay `1e-4`, epsilon `1e-4`, batch size `32`, clipping threshold `5`, registered learning-rate grids, and the existing OneCycle update schedule are reflected correctly.
- **Losses and evaluation:** Raw/output-only use the intended SmoothL1 loss. Joint uses unnormalized latent MSE plus twice trajectory loss, consistent with the disclosed limitation. V0 ADE is computed against **`v0_targets`, not another model’s predictions**, and is correctly record-weighted across partial batches.
- **Selection:** Validation occurs every `updates/20`; strict `<` preserves the earliest checkpoint on ties.
- The shown loop trains on D0 and evaluates on V0; it contains no B access. Actual dataset membership enforcement remains outside these files.

# BLOCKING issues

## 1. Prefix checkpoint and curve are not committed atomically together

**Location:** `formal_prefix_artifacts_v1.py`, `PrefixWriter.record`

The checkpoint is overwritten at a fixed filename before the new curve is committed. This can destroy the previous valid prefix:

1. Curve C1 references checkpoint P1.
2. An improved evaluation replaces `prefix_best_checkpoint.pt` with P2.
3. The process stops, or writing the new curve fails.
4. C1 remains, but P1 is gone.
5. `read_prefix()` rejects the pair because the checkpoint no longer matches C1.

Thus, a failure during persistence can make the **last previously committed prefix unreadable**. Individual atomic file replacements do not provide an atomic two-file transaction.

The existing test raises during training, outside persistence. It does not exercise this failure window.

**Suggested patch:**
- Write each new best checkpoint under an update-specific filename, without overwriting the checkpoint referenced by the committed curve.
- Atomically replace the curve only after the new checkpoint is durable.
- Make `read_prefix()` read the filename recorded in `curve["checkpoint"]["name"]`, rather than the fixed `CHECKPOINT`.
- Update the writer’s committed in-memory metadata after the curve commit succeeds.
- Clean up obsolete/orphan checkpoints separately, without invalidating committed prefixes.

No new verification scheme is needed; this is a commit-order/storage-layout correction.

## 2. The “independent initialization stream” changes CUDA RNG state

**Location:** `formal_native_model_v3.py`, `apply_original_init`

```python
with torch.random.fork_rng(devices=[]):
    torch.manual_seed(init_seed)
```

`fork_rng(devices=[])` saves and restores the CPU RNG only. However, `torch.manual_seed()` also seeds CUDA generators.

Consequently, the CUDA seed established by `paired_seed()` is replaced by `init_seed` and is not restored. This changes subsequent CUDA dropout/randomness despite the documented guarantee that the outer RNG stream is restored.

This affects the intended GPU training path; CPU-only tests cannot detect it.

**Suggested patch:** Since the scene modules are constructed and initialized on CPU before `.to(device)`, seed only the CPU default generator:

```python
with torch.random.fork_rng(devices=[]):
    torch.default_generator.manual_seed(init_seed)
    # existing initialization calls
```

Test CPU-state restoration and, when GPU testing is authorized, verify that `apply_original_init()` leaves CUDA RNG states unchanged.

## 3. Complete-prefix certification and deployment enforcement are still absent

**Locations:** `read_prefix`, `train_s6`, and the acknowledged unmodified deployment chain

This is an acknowledged unfinished component, rather than an undisclosed defect. Nevertheless, it blocks deployment.

`read_prefix()` verifies checkpoint consistency and the listed minimum. It does **not** establish that the artifact is a complete A4 calibration prefix. It does not check:

- Expected run identity and calibration configuration.
- `H = 19,200` and validation cadence `960`.
- Strictly increasing, duplicate-free updates with no missing scheduled evaluations.
- The required paired-arm evidence for selecting U.

For example, the generic trainer can legitimately run with `updates=9600`, producing a different OneCycle trajectory and validation cadence. Its output is still accepted by this reader. Reader success alone therefore cannot mean “certified A4 prefix.”

Likewise, `on_validation=None` remains the default, so replacing the trainer without wiring the callback provides no persistence.

**Required before deployment:**
- Wire mandatory prefix persistence into the relevant approved run paths.
- Record and check the expected calibration configuration and complete scheduled update sequence.
- Implement/review the exact candidate-U rule using both arms, with no interpolation or failure-step substitution.
- Ensure failed prefixes cannot enter formal checkpoint selection or B scoring.
- Update the acknowledged boundary/run/stage/supervisor/readback paths for the new rule and artifact status.

These checks belong in the calibration reader/consumer and deployment path—not by restricting the generic trainer to calibration-only settings.

## 4. Required disclosure and failed-run accounting are not fully produced

**Location:** `formal_s6_train_v5.py`

The successful return contains LR history and rescaling events, but:

- **β1 history is not recorded.**
- **Ordinary clipping counts are not recorded**—only overflow-rescaling counts.
- On an exception, the accumulated losses, actual completed-update count, timing, and event list are not returned.
- The persisted prefix contains only information through the last validation, not a final failure/cost record.
- `record_rescaled` can preserve events, but is optional and does not cover the other missing evidence.

This falls short of the amendment’s stated disclosure requirements, especially for failed trials.

**Suggested patch/checks:**
- Capture `optimizer.param_groups[0]["betas"][0]` alongside `learning_rate_used`, before the optimizer/scheduler steps.
- Record the actual numerical scheduler horizon, distinguishing calibration H from formal U.
- Count ordinary clipping using the already-computed finite preclip norm.
- Persist failure progress/accounting separately from the calibration prefix. For abrupt termination, report the last known progress rather than treating the last validation update as the failure update.
- Require the rescaling-event sink in the deployment path.

# NON-BLOCKING issues

## 1. “Batch order unchanged from v4” is too strong

The new `torch.randint(...)` draw before `SceneModelV2.__init__` advances the outer CPU RNG. Since `batches()` uses that global RNG, native v3 batch ordering is not generally identical to v4.

The `TinyModel` comparison bypasses this initialization change, so it proves equivalence of the loop under the substitute model—not native-model batch-order or trajectory equivalence.

The extra seed draw is explicitly part of the proposed initialization recipe. **Correct the documentation rather than silently changing that recipe.**

## 2. `cap_bytes` is only a checkpoint-size limit

The current check limits one serialized checkpoint. It does not bound the curve, temporary files, or the simultaneous old/new checkpoint footprint during replacement.

Document that narrower meaning and include temporary/retained artifacts in the existing storage accounting, particularly when fixing the transactional write bug.

## 3. Evidence has appropriately limited scope

The initialization reference test establishes “v2 plus the specified original initialization rules and new ordering,” not bitwise reproduction of the full original Lightning entry. That distinction is already mostly disclosed and should remain explicit.

Retaining full rescaling-event lists is an overhead issue, not a numerical correctness defect. GPU numerical behavior and overhead also remain unverified, as the delivery notes acknowledge.

# Suggested minimum checks before reconsidering deployment

1. **Persistence fault injection:** Fail between checkpoint publication and curve publication, and during each write stage. A previously committed prefix must remain readable.
2. **Prefix behavior:** Test no-improvement evaluations, exact ties, missing/duplicate validation updates, and an otherwise valid run with the wrong calibration horizon.
3. **RNG isolation:** Verify CPU restoration and no CUDA reseeding by the initialization helper.
4. **Target-device clipping:** Once authorized, repeat finite-path comparison and overflow-direction/norm tests on the deployment GPU.
5. **End-to-end failure test:** Force a failed calibration run and confirm that its prefix remains usable only for permitted calibration decisions, while failure status, completed-update evidence, rescaling statistics, and cost remain available.

**Bottom line:** The FP64 clipping arithmetic and metric computation look correct. Fix the prefix transaction and CUDA RNG leakage first, then review the completed integration and evidence path. Keep the current deployment hold.