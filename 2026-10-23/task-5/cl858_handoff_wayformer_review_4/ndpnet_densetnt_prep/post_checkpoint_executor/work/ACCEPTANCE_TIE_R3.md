# Registered invalid-anchor ties: acceptance addendum

Tier 1 - Wrong physical identity changes the intervention; recover by preserving registration and rejecting non-permitted discrepancies.
Action: none

Before full target execution: reader r3 retains r2 population, payload digest, SDC/pose, map and history-only checks. It binds target window and public index bytes, compares baseline and outside slices separately, validates unique native eligible membership and public validity/history counts, and records target recomputation. Only displaced pairs that are raw20-invalid with key 1e10 in both native and public rows are accepted. Full proof includes recomputed IDs, distance keys, validity, differing slots and boundary crossings [C01][C02].

Positive case: the previously diagnosed window's registered order remains authoritative. Negative cases: changing an ID, duplicating a member, moving a valid actor, or altering a baseline/outside slot must fail the corresponding assertions. No distance tolerance is introduced. NDPNet r4 validates native eligible membership while retaining ordered graph consumption checks; DenseTNT encoder checks remain. The scoped rehearsal selects the ruled window/action and asserts outgoing 302, incoming 3213 and one prediction per model [C01][C02][C03].

The task-private shell deploys new revisions and runs the full reader using the existing archive. No source-shard access is included [C04].

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\registered_pool.py | 220140f68e0d6c9dc9618ba8f63e5de3ba405df27945fce26118634e37b6a04a
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\readback_118_r3.py | 724fe7449e9e7c3eb524835f463c09d0b92483b58882b776be2e897c70b9652d
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py | 0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\run_tie_readback_118.sh | 08f077b0759e87cff12bf9b0b5e7d1b9b5f217c141661b218711192b92c15f58
```
