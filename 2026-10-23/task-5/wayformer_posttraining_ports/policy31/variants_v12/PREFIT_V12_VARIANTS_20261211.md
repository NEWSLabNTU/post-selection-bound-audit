# Wayformer nuPlan: CL224 v1.2 variant prefit bindings

Tier 1 - Mechanically portable diagnostic code can be revised before inputs are opened; the frozen code on record is unchanged.
Action: none
Candidate preparation only. This note does not place, release, fit, or read protected data.

## Scope and exact changes

- The variant source is the CL224 v1.2 frozen deployment used by CL231, not the earlier CL162 v1.1 alone. Its final Addendum 04 on record has SHA-256 68e134b9880cf4da4bcd5ef12dd8fd5c95231022673e5e39feb64009de5493bc, text-identical to the approved candidate referenced inside the frozen native report metadata (Freeze Record v1.2). The frozen Wayformer plan lines 136, 306–307, 327–328 apply the same variant semantics on the Wayformer action identity/31 slots and only as dev diagnostics. [C01][C02]
- Keep the actual CL224 v1.2 core and CLI as a separate candidate. The exact diff imports the shared 31-slot constant, removes 14-specific names/messages/documentation, and reuses the existing Wayformer-compatible v1.1 label reader/unchanged reporter as the v1.2 freeze record does. No training or selection formula changes. A single synthetic 31×2 array verified action index binding, V-add against its hand-computed additive projection, V-loso against the mean of the other two corresponding action rows, and unchanged original label bytes. This was **not** a strategy fit or report replay. [C01][C03][C04][N01]
- V-add training uses the within-window additive projection, exactly copies L=1. V-loso substitutes the original Top-1 gains of the other two seed slices by action index, excluding the target slice. Both affect training targets only; unchanged folds, original target-system gain used by threshold selection/evaluation, and day-paired U matched to main G_direct. No variant result is used for final fitting, B*, theta, forced actions, E-sel, or migration. [C01][C02][C03]

## Necessary prefit bindings, not authorization

1. Same immutable three-system native dev history/folds/features (seed IDs 20261006/07/08, 31-slot feature and index manifest), exact original score receipts and dev-only projected slice arrays, including as-built three-system D slice SHAs, table header, columns and ledger identity, in the identical ordered action support and unit.
2. Freeze the actual executable package, shared reader/reporter, original stat_inference binding, environment and scoped label unlock, and lock native delta as a full-precision **numeric** parameter before a gain or diagnostic is viewed. New exact owner authorization must describe data binding and outputs; the prior CL231 authorization and Wayformer synthetic test transfer neither.
3. Use the same *candidate v1.2 entry* for the reference own run and both variants, same scientific configuration/device/runtime/threads. Exact historical mode routing: own uses the default or own explicitly; each variant uses additive or loso_mean, policies G_direct and a distinct new diagnostic directory, separate from the main base used for its check. Do not send commands or calculate outputs until a release binds eligible inputs.
4. After authorized execution, compare all three main G_direct action files and all three selection files from each variant's reconstructed base with the reference own run byte-for-byte. Stop on discrepancy; no new fit permission is implied. Take the scientific diagnostic only from its separate report and paired days output, not its reconstructed main output. [C01]

No loaded production values, real labels, new folds, candidate outcomes, GPU allocation, or deployment. The prior v1.1 CPU one-window fit/threshold smoke is separate; this test covers variant targets/binding but not a five-fold run or formal proof. [N01]

```claims
C01 | sha | cl224_policy_label_variants/FREEZE_RECORD_v1_2.md | 3d809ffc4090c783d286313cb9997bf626821af1ddd820c1936dc73ce95c0577
C02 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C03 | sha | wayformer_posttraining_ports/policy31/variants_v12/DIFF_CL224_V12_TO_WAYFORMER31.patch | 99cce92c2069168121f756db2caaf54c4aa87e1bb49f0b6d62ce034d125e5446
C04 | sha | wayformer_posttraining_ports/policy31/variants_v12/SOURCE_MANIFEST_V12_VARIANTS.json | be1ea6150deda22d4640849f8239d03e04f07ee9a537a9e01512ce4eefd73ddd
N01 | nocode | Scope attestation and direct result of the synthetic target-only check.
```
