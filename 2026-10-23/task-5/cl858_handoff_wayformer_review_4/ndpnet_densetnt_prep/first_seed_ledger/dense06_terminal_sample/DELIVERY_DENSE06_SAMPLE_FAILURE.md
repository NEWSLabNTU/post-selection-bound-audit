# DenseTNT terminal sample — transfer complete, invocation failed

Tier 1 - Preserve the failed terminal example before any recovery or expanded compute [N01].
Action: none

## Disposition

The two original files were relayed through the named PC folder to 133 and independently matched by SHA-256 and byte length at source and destination [C01]. The single authorized sample invocation exited 1 during CPU checkpoint deserialization, before model construction, GPU forward or database creation [C03]. No retry, dependency change or broader inference was performed [N01]. Full inference remains paused on both hosts [C06].

## Transfer

Destination: `/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/checkpoints/densetnt/20261006` [C01]. The original receipt retains its filename formal_20261006.complete.json [C01]. The transfer record contains both exact 118 source paths and both source/destination digest pairs [C01].

| File | Bytes | Source / destination verification |
|---|---:|---|
| last.pt | 5,907,303 | SHA-256 matches both ends and the original completion receipt [C01][C06] |
| formal_20261006.complete.json | 403 | Original bytes and SHA-256 match both ends [C01] |

Verified receipt identity: exit 0, seed 20261006, epoch 30, 387,903 members, batch 16, 24,244 updates per epoch, 727,320 Adam updates and the registered seed order [C06][N01]. Final training peaks remain allocated 7,323,637,248 bytes (6.820669 GiB), reserved 13,123,977,216 bytes (12.222656 GiB), not inference measurements [C06]. The local relay script initially failed to import its transport helper before any SSH or transfer; fixing that local path allowed the transfer, without altering either original file [N01].

## Invocation and preserved failure

The exact dispatched command is preserved in sample.sh, using --rehearsal, model densetnt, seed 20261006, device cuda:0 and the dedicated terminal sample output [C05]. The actual deployed adapter, shared action code and accepted index passed their expected hashes, and the selector resolved window 637f20cafde22ff8, SDC 2406, outgoing 1584 and first outsider 1691 [C02]. The intended keys were S0, D:1, R:1:0 and O:1 [C06]. The assigned RTX 5090 UUID was present, with another process occupying 26,204 MiB at preflight; no other process was changed [C02][N01].

Observed error: `ModuleNotFoundError: No module named 'numpy._core'` from torch.load while deserializing the checkpoint on CPU [C03]. This establishes a missing deserialization module in the prepared environment, not a measured GPU compatibility or numerical failure [N01]. Environment import preparation did not exercise checkpoint loading, so its earlier import success did not cover this condition [N01].

Read-only inspection after exit found the independent directory `/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/sample_densetnt_20261006_terminal` empty, with no SQLite database and zero committed rows [C04]. Consequently no four-row identity/path/score/Top-1 results, SQLite digest, rehearsal artifact or writer receipt can be delivered [C04]. The empty directory and failed invocation log are preserved; do not blindly reuse the fresh-directory command [N01].

This is a failure handback for coordinator review as required by the dispatch, not a successful terminal example [C06][N01]. A separately authorized recovery would need to resolve the checkpoint deserialization dependency and dispose of the existing empty sample destination before another invocation [N01]. No environment change or replacement destination has been selected here [N01].

```claims
C01 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/dense06_terminal_sample/transfer_r2.txt | e9ac26b2960fcc276dca15865be87921611eeac82abb8adf3ddd4e742bab59f6
C02 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/dense06_terminal_sample/preflight.txt | f444a4cf8fa25d8b8c36d45ab4e8f8603e807490155e29ad549a6ffa759c3965
C03 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/dense06_terminal_sample/sample.txt | 3810bc59f1ff24e93255df875a3317c55ee45a389e8e85839fa687f56c0540ac
C04 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/dense06_terminal_sample/failure_readback.txt | 1cad40c0423cb9c85df1ed75cd3f75c4f550a84c20247f725a131c99beb2a15b
C05 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/dense06_terminal_sample/sample.sh | cea5df7522cd95939c61d3b1283910fc38ea8c6bba57f2556c0c1f0f157e6fc1
C06 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/DISPATCH_DENSE_06_TERMINAL_FOUR_ACTION_SAMPLE_133.md | bc94fe682b2a445c36ac8f8c8fdb92fd3a11b43aeebbe496ecca2481c0cf8998
N01 | nocode | Scope, failure interpretation and recovery boundary, not a new invocation authorization.
```
