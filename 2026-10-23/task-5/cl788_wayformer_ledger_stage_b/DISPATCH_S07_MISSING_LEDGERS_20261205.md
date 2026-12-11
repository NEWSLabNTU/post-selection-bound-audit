# CL788 | Next formal ledger and certificate on GPU0
Tier 2 - Duplicating a full forward spends GPU time and could mix attempts. Recover from the owning seed's committed windows.
Action: launch [cl788_wayformer_ledger_stage_b/code/run_stage_b_r6.py]

Original CL788 executor, CL635 / reviewer tools v5. First reconcile the latest 07 and 08 delivery and terminal or active receipts from the existing full02 root with the per-seed checkpoint bindings. For each seed identify the formal INDEX, certificate INDEX, packing comparison and disposition, or the precise missing stage. The earlier inventory is dated. Use the current owning receipts. [C02][C03][C04][N01]

Give 20261007 priority on 142 GPU0's registered MIG. Use the existing release and its supplements, bound checkpoint and frozen cache. Reuse an accepted formal ledger or certificate and resume committed windows by the approved route. If a matching job is active, take it over at its existing identity. If a stage is missing, execute the remaining registered sequence from that stage through comparison and access_check. Keep formal and certificate on the same registered device. Return a usable formal index as soon as available in the normal execution record. GPU1 belongs to the MTR schedule. [C01][C02][C03][C05][N01]

If 07 is already complete, deliver its existing bindings and report the next missing 08 stage for scheduling. This assignment inventories 08; its production scope is the missing 07 work [N01]. Use existing acceptance and disposition rules, including any required owner investigation. Deliver the two-seed inventory, effective run/seed/checkpoint/device, index paths and digests, certificate comparison and disposition, or the outstanding blocker. The downstream CL807 gate and CL812 pair must consume the same seed's identities. No labels, noise production or extra benchmarks. [C02][C03][C04][N01]

```access
READ | pc | T5\cl788_wayformer_ledger_stage_b
READ | pc | T5\cl858_handoff_wayformer_review_4\wayformer_posttraining
READ | 142 | /tmp3/thsxw_wf/cl788
READ | 142 | /tmp3/thsxw_wf/train
WRITE | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007
WRITE | pc | T5\cl788_wayformer_ledger_stage_b
RUN | 142 | T5\cl788_wayformer_ledger_stage_b\code\run_stage_b_r6.py
RUN | 142 | T5\cl788_wayformer_ledger_stage_b\code\certificate_parallel_r7.py
```

```claims
C01 | exec | cl788_wayformer_ledger_stage_b/code/run_stage_b_r6.py | 0f8bad32627c135db93ebe506845e7314b4e10238e5aace9673aa305cdf4ecd4
C02 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
C03 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_08_CL788_GPU1_RELEASED_TO_MTR.md | 6599480d0cf9cb57d3336569cde1068130e496dfca9cac655035773ff089d685
C04 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/PAIR_INPUT_BINDINGS.json | c0d18ea83d2421f579cf30f270bf1137475fe74cdc74a61592b22d7d6170bdcb
C05 | exec | cl788_wayformer_ledger_stage_b/code/certificate_parallel_r7.py | ae78e7bc41929c2e9d74621e889c2694f2cfa5d6d02c14ab6323f601f9f336d0
N01 | nocode | Owner's scope, delivery sequence and access boundary.
```
