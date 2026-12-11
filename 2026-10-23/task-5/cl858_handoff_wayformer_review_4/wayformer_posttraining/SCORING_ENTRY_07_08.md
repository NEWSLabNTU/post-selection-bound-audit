# Wayformer 07 and 08 scoring entry candidate
Tier 1 - A seed mix-up would misattribute development scores. Recover the candidate before release by rebinding it to the accepted ledger indices.
Action: none

Prepared under CL635 research-core. The candidate is a four-file overlay for a private copy of the S08 runtime bundle. Its CLI remains scoring_entries.py MODE REQUEST SHA256 with modes a1, f3 and score. Place the four sibling modules together at the bundle root so the CLI imports the adapted access and precondition modules. Keep the accepted seed 06 bundle separate. [C01][C02][C03][C04][C05]

Supply an integer seed in each pinned request and in each purpose-specific unlock, including synthetic unlocks. Use separate fresh run directories per seed under the candidate rehearsal root. For each seed, provide its own formal ledger, cache, A1, RANK and B10 receipts. The matched F3 receipt binds the formal digest, split and evaluation identities. The score request also needs the paired certificate, packing comparison and settled inclusion. The formal result commits before certificate scoring as in the original entry. The old seed 06 rehearsal fixture does not generate these requests. [C01][C02][C03][C04][C05]

The checkpoint identities come from the three-run worksheet. Both production index maps are intentionally empty. At release populate each seed's formal and certificate digests from the accepted ledger delivery and bind the resulting candidate bytes in the release. For the full synthetic rehearsal use the corresponding real ledger pair and a private synthetic label file. The existing shared scoring and metric modules are dependencies of this overlay. [C01][C02][C03][C04][C05][C06]

Local scope: compiled the candidate modules and exercised bind_formal with lightweight ledger metadata for each seed, observing acceptance of its checkpoint on the synthetic path, rejection of the other checkpoint and rejection of an unbound development index. Verification covered seed selection only. Target integration, complete paired rehearsal, per-seed production A1 and scoring release remain open. No server action or label access. [N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/seed_entries/scoring_entries.py | fdee9c1c5f860ca3160e2d37a2578dcb1861fb0a1d7b1caa78f6117169c28027
C02 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/seed_entries/access_io.py | 94aa9599c6647f3a86878cf25249e8c7dddfe6f8c890ef388a9d6a79340ad69a
C03 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/seed_entries/preconditions.py | 5ee5097a4e34e174d98c6fd53ca139e8279a1c8f6404ef8b3f3d4297c99392dc
C04 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/seed_entries/seed_bindings.py | 808c4098d270fdfc222310d4ee8a6dd82dea409995111d0254b3dc772e631974
C05 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/GATE_S08_AND_SCORING_PATH.md | 10be3eb96b708d9b68d02127c81063c9f24c0dc615f8bb95bcedadd5a13e50b3
C06 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/FULL_PAIR_ASSEMBLY.json | 2c6c287594d2151ca709402731a085d3dd8d90add1cd6baf4873dd60250972fc
N01 | nocode | Scope of local verification and outstanding target evidence.
```
