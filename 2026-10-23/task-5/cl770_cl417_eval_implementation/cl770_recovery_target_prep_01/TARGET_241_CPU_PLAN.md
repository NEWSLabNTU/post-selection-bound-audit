# CL770 generated recovery target plan

Tier 1 - generated engineering acceptance.
Action: none

A separate receipt must first authorize the exact source manifest and CPU-only shipment, then bind the two generated campaign approval files after input creation. Source, fixture construction and local diagnostics are the deliverables. [N01]

## Site preflight and stop conditions

- On 241, record the hostname, UID, canonical interpreter and environment root, available scratch bytes, and versions and exact origins of NumPy, h5py, Torch and OmegaConf. Torch import may be checked on CPU with CUDA hidden. No kernel, GPU job or real model is part of this rehearsal. Bind binaries and package origins again from inside the namespace using the generated `ENVIRONMENT.json`.
- Review that `bwrap` can start an unprivileged private PID and mount namespace with the stated named projections, `--die-with-parent`, isolated network and default private device view. Verify the approved environment fits the launcher’s canonical prefix and usr-merge layout. Verify the absence of physical CUDA nodes and credential mounts. Verify `ST_RDONLY` for the interpreter, packages, operation controls and generated inputs. Stop if a specified mount fails. [C04][N01]
- Have at least 512 MiB of free writable scratch. Use one worker at a time and one BLAS thread. Local generation was about 17.2 MB per case. Budget 128 MiB per case including receipts and operation streams, 512 MiB for the two cases and handoff margin. Each branch has one generation capped at 180 s and one initialization at 120 s. Each bind caps at 60 s, public writers at 180 s, and each foreground wrapper at 240 s. Reserve 15–30 minutes for sequential CPU runs and readback. This is a budget, not a measured 241 runtime.
- Capture outer rc and stdout/stderr through the approved local transport. After a stop or uncertain return, read the named `work/operations/<step>` and `observations/<step>.json` before deciding anything. Stop on missing close, scope drift, timeout, nonunique writer, differing reason, altered evidence, or a public status without the claimed private witness. Preserve both case roots, streams and spent marker. If the supervisor lost its final receipt, keep the status unknown pending read-only inspection. [N01]

## Files, authority and exact entry points

The production lock `PRODUCTION_SOURCE_LOCK_r3.json` and its 66 members are byte-identical to R1. [C01][C05] Land the 72 files in `TARGET_PACKAGE.sha256`, separately in each of the two private 0700 roots shown below, at `<case>/package`. Verify the package with `sha256sum -c TARGET_PACKAGE.sha256` from each package root. Keep `local_evidence` on the PC. [C05][C06][N01]

```bash
BASE=/tmp/cl770_production_recovery_acceptance_01
SESSION='<reviewed unique identifier>'
HEALTHY="$BASE/$SESSION-healthy"
FAULT="$BASE/$SESSION-fault"
ENV_ROOT='<reviewed canonical interpreter root>'
PYTHON='<reviewed canonical interpreter path>'

bash "$HEALTHY/package/run_generated_target.sh" "$HEALTHY" "$ENV_ROOT" "$PYTHON" generate generated-only
bash "$FAULT/package/run_generated_target.sh" "$FAULT" "$ENV_ROOT" "$PYTHON" generate generated-only
```

Run generation once in each new root. Review `staging/GENERATION.json`, its complete member list and `staging/ENVIRONMENT.json` in each root. Check that the two `staging/comparison_recipe.json` digests match. The generated record supplies the sources, roles, files, both 40-window F3 inputs, label-free adapter evidence and three native B3 comparisons. [C03][C07] Bind the generated H5 path and Linux stat token. Using `APPROVED_GENERATED_CAMPAIGN.template.json`, save one reviewed `<case>/staging/APPROVED_GENERATED_CAMPAIGN.json` per root. The JSON binds the production source lock, driver, generator, fixture site, generation and environment. Supply the ordered `steps` for the branch below. [C03][N01]

```bash
bash "$HEALTHY/package/run_generated_target.sh" "$HEALTHY" "$ENV_ROOT" "$PYTHON" initialize "$HEALTHY_AUTH_SHA"
bash "$FAULT/package/run_generated_target.sh" "$FAULT" "$ENV_ROOT" "$PYTHON" initialize "$FAULT_AUTH_SHA"

# One call per approved step. Set CASE_ROOT, STEP and SITE_SHA from that branch.
bash "$CASE_ROOT/package/run_generated_target.sh" "$CASE_ROOT" "$ENV_ROOT" "$PYTHON" bind "$STEP"
# Read and pin the output and those exact generated controls before accepting the one invocation.
bash "$CASE_ROOT/package/run_generated_target.sh" "$CASE_ROOT" "$ENV_ROOT" "$PYTHON" run "$STEP:$SITE_SHA:$OP_SHA"
```

The outer launcher runs the driver in `python -I -B -X utf8` with explicit operation and site hashes. Scoring hides generated scenes. Recovery and other non-spending cases hide the generated H5, scenes and raw B3 payload. The worker has a private device view and isolated network. [C04] Validate the site and operation pins, writer identity and close, raw streams and P6 readback in `observations/<step>.json` before binding the next step. [C02][N01]

| Branch | Invoke in order | Evidence |
|---|---|---|
| Healthy | `f3_x`, `f3_y`, `score_y`, `healthy_score`, `healthy_decision`, `healthy_terminal` | Original A1, CL149 F3, H5 score/store, T6, CL173 and both seals. The native decision produces one Boolean. Terminal can produce a generated report or a provisional result if a second pair would be triggered. [C02][C03] |
| Native fault | `f3_x`, `f3_y`, `score_y`, `seed_failure` | Same generated recipe in a fresh registry. The named scoring child raises at the converter call after real scoring, original CL169 persistence, read close and T6. [C02] Preserve original failed process, spent state and absent reconcile/seal. |
| Offline review | `recover` | Real offline CL173/reconciliation using the same original persisted score/store and native locks. Require an unchanged registry and original arm tree. Require J/H/Hdel coverage of 40 windows each and a separate offline review directory. [C02][C04] |
| Negative guards | `bad_identity`, `bad_persisted`, `bad_consumption`, `bad_failed_process`, `decision_after_recovery`, `terminal_after_recovery` | First four use the successfully recovered operation as the positive baseline. The named premise and independent operation ID are the permitted changes. Formal consumers compare to the healthy branch with matching fixture recipe. [C02][C03] |

| Negative | Single changed premise | Required original refusal |
|---|---|---|
| `bad_identity` | Operation run ID | `formal_phases.run_arm`, different run |
| `bad_persisted` | Persisted store pin digest | `formal_recovery.check_persisted` → exact persisted files → pinned bytes differ |
| `bad_consumption` | Existing spent marker pin digest | `formal_recovery.check_persisted` → exact original registry files → pinned bytes differ |
| `bad_failed_process` | Failed conversion process pin digest | `formal_recovery.check_failed_conversion` → exact failed process files → pinned bytes differ |
| `decision_after_recovery` | Original reconcile receipt absent despite a recovered review artifact | `formal_phases.complete_pair` → strict receipt collector → stage artifact escaped the restricted root |
| `terminal_after_recovery` | Same absent formal receipt at the terminal consumer | Same strict collector on the separately identified terminal operation |

Synthetic controls use production schemas with generated-only provenance and a private fixture registry. The forward uses a deterministic fixture adapter. The generated identity prefix uses CL131 label-free checks and the real receipt writer. B3 uses three original numerical comparisons on generated controls. P6 uses generated witness documents. The scope is the generated rehearsal. [C03][C07][N01]

## Review-only and formal boundaries

The healthy path is a positive comparator for the strict consumers. Verify that the fault path still lacks the original `reconcile/receipt.json`, seal, trigger, terminal report and `P6_FINAL_CLOSED.json` after offline reconciliation. [C02] Identify the original scoring attempt and spent marker. Formal adoption would require a separate implementation and approval to admit recovered records and re-evaluate the strict prerequisites. P6 final signing and formal release are separately governed. [N01]

Read back exact hashes for the source lock, generated campaign file, two generation manifests, two comparison recipes, site and each operation JSON, parent/worker/P6 and stream receipts, each negative result, and the two raw seed-failure traces. Record the healthy receipts and the review-only package’s output hashes and counts. Keep all artifact contents restricted to generated material. For the complete generated chain, report local preflight separately from live writer identity, admission and numerical evidence.

```claims
C01 | sha | cl770_cl417_eval_implementation/cl770_recovery_target_prep_01/PRODUCTION_SOURCE_LOCK_r3.json | 85c0558283dfd47e3bd98547db2963030ac35d980478693d94e18aac145ef13a
C02 | sha | cl770_cl417_eval_implementation/cl770_recovery_target_prep_01/target_recovery_cases.py | 2b9d5479c84395a52e1de2284dbd32f42946bd4ca711a00b0b3b09d0a744a228
C03 | sha | cl770_cl417_eval_implementation/cl770_recovery_target_prep_01/generate_recovery_fixture.py | de6ea8eec9d4c5934c433472785aa81cfe9280b2d708d48e74ed37fb8daef22a
C04 | sha | cl770_cl417_eval_implementation/cl770_recovery_target_prep_01/run_generated_target.sh | 17cf24b8512f53c5733b05ce4c8cdf6ceec087f9904d796de50637c9fa983306
C05 | sha | cl770_cl417_eval_implementation/cl770_recovery_target_prep_01/local_evidence/final_readback.json | 803212e84fab25cd8225a38373e5b2cdd3412342d578fb29b3033569230cb0ad
C06 | sha | cl770_cl417_eval_implementation/cl770_recovery_target_prep_01/TARGET_PACKAGE.sha256 | 1ba8b93c0da00256d79c5a287e2a311758d62c7f8ee4bb9ff72ed74f1618ab31
C07 | sha | cl770_cl417_eval_implementation/cl770_recovery_target_prep_01/local_evidence/generation_05/staging/GENERATION.json | 64aba861cca505859c9240dcae9cafd47107987f93587d69ae5c29ccff022a7b
N01 | nocode | Future preflight, boundaries and approval instructions. This plan grants no target authorization.
```
