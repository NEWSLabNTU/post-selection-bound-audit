# Wayformer 06 — acceptance and execution plan for T3 and independent changed-batch
Tier 3 - These label-free receipts support a later one-use decision; no development opening is authorized.
Action: none

The owner-authorized consolidated dispatch r2 and adjacent PASS have been matched. Preserve the historical field “11 月无绑定记录” and date the new binding and execution at their actual occurrence. [C01][C02]

Revision r4 places the same injection tags before the sentence terminator to satisfy the inherited v5 parser; the r3 refusal remains preserved.

Revision r3 additionally corrects citation punctuation and sentence/header tag placement; no methods, checks or expectations change. The r2 REFUSE is preserved.

Revision r2 corrects the budget-source line locator from 25 to 22; all methods, properties, scripts and expectations remain unchanged. The original plan and first mechanics output are retained. [C12]

## Bound method and execution

Use the exact final 06 checkpoint and existing full history-only cache, preflight and locked speed list from the accepted CL788 bindings. The existing model loader verifies training configuration, source, imported dependencies and package RECORD identities when it constructs the model. These designed dependency reads are part of the unchanged loader. [C02][C03][C04]

The new controls_s06.py ports CL143's two groups and CL131's independent batch_flip layouts; it retains the original Wayformer adapter and packing comparator. Arm A uses native cache window-ID string order and batches of 128, including the last partial batch. Arm B uses the stored speed-list row order, then ascending occupied slot, with the 31 deletion inputs of each window in one batch. RNG indices are A's zero-based ordinal and B's zero-based ordinal plus 100000. [C03][C05][C06][C07]

Prepare the ordered input metadata, all batch positions and the positive selection on 142 without any model forward; bind their actual digests in BINDING.json. Positive selection starts at A ordinal 0 and takes the first eligible window and lowest native non-target slot with at least one valid history frame; the record names the window, ordinal, object, slot and P1 constant 7. The positive control uses the same editor and forward provider as padding, with the original masks, maps, batch and position. If no eligible slot exists, stop before forwards; if that fixed case is unchanged, preserve it and stop without substitution. [C01][C02][C03]

Original repeat comparisons are bitwise over all five trajectory parameters, probabilities and Top-1. P1/P2/P3 target all 39 obj_trajs channels at all history frames of every fully invalid slot, preserving masks, valid slots and other tensors [C03][C05]. P2 with no occupied non-target slot is recorded as skipped with an original placeholder. An irreproducible original repeat stops attribution; reproducible padding changes are reported under the registered rule without changing scoring or padding. [C03][C05]

The independent test uses each locked-list native S0 alone, then first, last and middle in the reversed companion layout, using the first seven other listed windows in list order. Compare identical target inputs with the existing Amendment 03 coordinate and reachable-flip implementation, separately from fixed permutation and full paired packing. [C06][C07][C08]

## Acceptance properties fixed before the first mechanics run

| Property and source | Check and expected observation [C03][C09] | Positive / single-violation negative |
|---|---|---|
| Full-channel editing and untouched masks/valid rows [C01][C05] | check_port_mechanics.py verifies every channel and input immutability [C09] | All invalid channels edited / an omitted edited channel fails the full-array assertion. [C09] |
| P3 stream and input index [C05] | Independent fixture uses the registered PCG64 SeedSequence and C-order shape [C09] | Registered stream / one changed index fails byte comparison. [C09] |
| P2 undefined branch [C05] | The no-object fixture is skipped [C09] | No non-target history / one valid non-target changes the skip disposition. [C09] |
| Positive sample selection and fixed-case stop [C01] | The first eligible ordinal and lowest native slot are fixed; no eligible case refuses [C09] | Earlier ineligible ordinal is skipped / removing the remaining eligible slot refuses before forwarding. [C09] |
| Positive result rule [C01] | A changed trajectory with unchanged Top-1 passes; the unchanged fake-adapter case refuses after that same pair [C09] | Changed trajectory / unchanged output, without selecting another case. [C09] |
| Independent batch layouts [C06] | Every target uses the registered ordered companions and three target positions [C09] | Original layouts / one companion-order change fails exact comparison. [C09] |
| Real model/support identity [C02][C04] | controls_s06.py verifies package, cache/list, input/batch records and the original formal model identity before control forwards [C03] | Exact identities / one digest or identity change is refused by the bound verifier. [C03] |
| T3 attribution and changed-batch disposition [C05][C07] | Actual receipts contain original-repeat status, per-input effects/skips, independent coordinate/flip results and errors [C03] | Reproducible originals / a differing original repeat stops further attribution; an unreachable flip refuses. [C03][C07] |

The CPU mechanics fixtures use a fake model and no server or checkpoint. They do not substitute for real model results. [C09]

## Execution and evidence locations

Local package, controls, plan and records are in cl788_wayformer_ledger_stage_b/s06_controls_20261205. Target work is the fresh /tmp3/thsxw_wf/cl788/controls_s06_20261205_01; preserve all existing CL788 and CL807 outputs. Use the existing cl471 remote SSH wrapper and its numbered raw logs. No H5, development targets, F3, reservation or signature is part of this execution. [C01][C02][C10]

The first default-sandbox SSH attempt was denied locally; the same saved read-only preflight subsequently succeeded under the approved network permission, recorded as wrapper call 2144. It verified source input identities and observed constrained free MIG memory. CPU preparation can proceed; GPU execution keeps the registered batch sizes and waits for sufficient capacity, without touching peer jobs. Reuse the existing 28 GiB capacity budget, derived from the measured same-model formal workload. No new watcher or resource-policy modification is introduced. [C11][C12][N01]

Outputs: pre-forward BINDING and POSITIVE_SELECTION; LOADED adapter/editor/provider identities with code lines; positive comparison; full per-input and raw T3 outputs; an independent changed-batch receipt and raw target outputs; actual terminal/error records. Return separate English T3 and changed-batch findings for CL812. [C01][C03]

SUPERSEDED-OK model.py Existing production dependency resolver, reused without edits.
SUPERSEDED-OK adapter.py Exact native assembly named by the approved r2 dispatch.
SUPERSEDED-OK invariants.py Historical source of the independent batch-flip layouts.
SUPERSEDED-OK cl143_t3.py Historical registered stream, packing and perturbation source.

```claims
C01 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/DISPATCH_WAYFORMER_PORTS_AND_T3_RECEIPT_20261205_r2.md | 38e50de994c46d650b259af2a0b0d2a436926baa664c876ba291c4e964b4f47d
C02 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/HANDOFF_CL462_S06_LABEL_FREE_CONTROLS.md | f151a62f0f634c3392c591b8493e52b9547cbd0fa3a99d047ae9564bc796a8e7
C03 | sha | cl788_wayformer_ledger_stage_b/s06_controls_20261205/controls_s06.py | 025d306ee671a2381b6ddb9dda11aabad1ab0629d82ccf7cc63896dd23fe73dd
C04 | sha | cl788_wayformer_ledger_stage_b/code/model.py | 1cb19a6ab1dd9751afba41fe1bb0b462a1ffe84c9dfca4458b0a1e2967dc2ab7
C05 | sha | cl143_t3_supplement/cl143_t3.py | ed438257bdbadf01a1c926c0e1e4b6041cffa6b7026c3129db0205782025bb85
C06 | sha | cl131_post_seed2_tools/tools/cl131/invariants.py | d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0
C07 | sha | cl471_wayformer_training/cl787_stage_a/wfledger/packing.py | 6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457
C08 | sha | cl141_timestamp_repo/repo/push_cl786_2026-11-30/wayformer_amendment03/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C09 | sha | cl788_wayformer_ledger_stage_b/s06_controls_20261205/check_port_mechanics.py | 1df470b00b56d9f5d2854615822dcb09b38ca5bf653effe7fe23801559f10846
C10 | sha | cl788_wayformer_ledger_stage_b/s06_controls_20261205/build_package.py | 3efd5f5732aa4fe0eef4e1196b43df70979c0a41bf7c746be7982270b2f0ca8d
C11 | output | cl788_wayformer_ledger_stage_b/s06_controls_20261205/PREFLIGHT_APPROVED_RAW.txt | regex S06_CONTROL_PREFLIGHT | exactly 1
C12 | line | cl788_wayformer_ledger_stage_b/records/build_s08_segmented_package_20261205.py | 22 | contains "minimum_free_bytes=28*1024**3"
N01 | nocode | This plan keeps the earlier observed capacity budget and separates CPU preparation from GPU admission; no peer process is changed.
```

