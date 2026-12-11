# CL812 | Seed 20261006 full paired rehearsal
Tier 1 - A mixed seed or a partial pair invalidates the rehearsal. Repeat only the affected synthetic step [C05].
Action: run [cl812_wayformer_s06_dev_scoring_prelaunch/exec/scoring_entries.py]

Original CL812 executor, CL635 / reviewer tools v5. Run both accepted scoring entries on 241 over the full real formal and certificate ledgers using synthetic targets only. Use CPU and a fresh private rehearsal run directory. All label inputs, unlocks and access records for this exercise belong to that synthetic fixture. The development H5, production access log and registered accesses are outside scope. [C01][C02][C05][N01]

Use FULL_PAIR_ASSEMBLY for the formal ledger, cache, groups, A1 reference and fixture contract. Resolve its historical pending fields from the 06 row of PAIR_INPUT_BINDINGS and the later FINAL_EVIDENCE entries production_RANK and production_B10. Use the actual receipt bytes from the CL807 r4_scopefix_a03 production gates, checking each against its own sha256 field. Bind the same checkpoint, formal index and window set. The noise prediction manifest is a separate product. [C02][C03][C04]

On 241 reuse the verified formal copy. Check the certificate INDEX against the 06 binding, and use the paired packing and settled/include disposition from the same attempt. If missing on 241, transfer the missing material through the accepted CL812 relay with supplement 09 payload-log practice [N01]. Derive certificate radii by the accepted path. Keep the complete production ledgers as inputs and the synthetic outputs separate. [C02][C03][C05][N01]

Run the accepted F3 and scoring sequence on the private full fixture. Preserve formal output before certificate comparison; apply the existing F3, radius, disposition and exception rules. Deliver one handoff with actual seed and input digests, full window coverage for both ledgers, exit receipts for both entries, comparison/disposition and any exceptions. Report what remains for WALK/EVIDENCE and independent review before real access. Four-window evidence and synthetic scores do not establish production effects. [C01][C02][C05][N01]

```access
READ | pc | T5\cl812_wayformer_s06_dev_scoring_prelaunch
READ | pc | T5\cl858_handoff_wayformer_review_4\wayformer_posttraining
READ | pc | T5\cl807_wayformer_noise_production
READ | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261006
READ | 142 | /tmp3/thsxw_wf/cl807/r4_scopefix_a03
READ | 241 | /home/thsxw/cl812_s06_rehearsal_01
READ | 241 | /home/thsxw/cl812_s06_production_01
READ | 241 | /home/thsxw/cl788/full01_20261130_s05/full/cache
WRITE | 241 | /home/thsxw/cl812_s06_rehearsal_01
WRITE | pc | T5\cl812_wayformer_s06_dev_scoring_prelaunch
RUN | 241 | T5\cl812_wayformer_s06_dev_scoring_prelaunch\exec\scoring_entries.py
```

```claims
C01 | exec | cl812_wayformer_s06_dev_scoring_prelaunch/exec/scoring_entries.py | 595839d1b46373b0f402af439befdbb0f1d8bb227ab4276b57304784fd8fbe5d
C02 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/FULL_PAIR_ASSEMBLY.json | 2c6c287594d2151ca709402731a085d3dd8d90add1cd6baf4873dd60250972fc
C03 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/PAIR_INPUT_BINDINGS.json | c0d18ea83d2421f579cf30f270bf1137475fe74cdc74a61592b22d7d6170bdcb
C04 | sha | cl807_wayformer_noise_production/final_delivery_20261203/FINAL_EVIDENCE.json | 1895ae799d500c75665d586f5293ec09aa5ae27a381d367c9f13f95977e210c1
C05 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/GATE_CL812_DELIVERY_S06.md | 87adfb5248a3fbcb3d2121db9c08cb1c2ddfac1aa2586c2f7679f183afd568fd
N01 | nocode | Owner's scope, delivery sequence and access boundary.
```
