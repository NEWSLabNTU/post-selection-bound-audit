# 133 preparation for the first completed WOMD seed

Tier 1 - Incorrect input bytes or host bindings invalidate subsequent predictions. Recover through the accepted archive, registered index and r4 adapter before any model evaluation [C01][C02][C03].
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\shared_actions.py

The owner assigns two parallel foreground preparation workstreams on 133. Start both on receipt. Give DenseTNT priority within environment preparation and finish the NDPNet entry as well. A checkpoint is not a prerequisite for this delivery. Both hosts remain under the inference hold. This dispatch authorizes input staging, environment setup and imports, including the bound shared action module; it authorizes zero model forwards, including sample/rehearsal, and zero training or queue changes. Keep the previous first-seed production instruction pending a separate release [C01][C02][C05][C07][N01].

### A. Stage the accepted history and map inputs once

Use W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203 on the 133 local NVMe. From the existing thsxw NAS mount copy /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/native_history_complete_v1.tar into W. Reuse a correctly bound existing copy if present. Compare the local archive size and full SHA-256 to the NAS readback in the placement report (C08 of that report). Extract the verified archive under W with the final input root W/native_v1. Preserve relative paths. This is placement of the accepted inputs; no raw Scenario reconstruction or new physical roster generation [C01][C02][N01].

Verify the extracted windows.jsonl digest against placement r2 (C09 there), count 5,858 distinct registered windows and resolve their indexed payloads locally. Compare the locally extracted payload contents to the registered per-payload digest using the same decompressed-byte convention as the r4 reader, in one pass. Reuse r5's native-field and action acceptance. Record actual archive and index digests, window/payload reconciliation, extracted size, backing filesystem and free bytes after staging. Do not infer account quota from filesystem free space [C01][C02][C03]. Use the same W/native_v1 for both models. Reserve the name W/ledger_MODEL_SEED for later production; leave the output directory itself absent because r4 creates it. Its estimated active SQLite file is 40.54 GB per seed. Later publication of a closed ledger goes to the project NAS [C01][C03][C07].

### B. Prepare the real 133 entry, DenseTNT first

Reuse the accepted r4 Python reader and model sources from the scoped PC project or, for exact deployed dependencies, the two named read-only project roots on 118. Bind the actual deployed source/descriptor and compiled dependency identities. Limit edits to 133 path, interpreter, device and runtime/cache bindings; show the actual diff or equivalent launch mapping. Point input, working DB, future checkpoint paths and private caches inside W. Resolve the adapter's internal NROOT/DROOT as well as the 118 wrapper's interpreter, input and output defaults. Preserve the r4 checkpoint checks, native score/trajectory semantics, shared physical actions, SQL layout and window commits [C01][C02][C03][C04][C05][C07]. Place necessary sources, compiled modules and dependency packages in the task-owned 133 area; use the existing compatible environment where possible. Changes to shared environments are outside scope [N01].

Confirm on 133 using the chosen interpreter, paths and environment: import the adapted entry as a module, shared_actions, registered_pool and its womd_roster dependency; verify the descriptor is readable. Resolve/import the real model-branch dependencies that main imports lazily. DenseTNT includes womd_dense, scenario_to_m2i, its native Cython extension and protobuf; NDPNet includes the native graph/feature and training-entry imports plus torch_geometric. Record interpreter, PyTorch/CUDA versions, visible RTX 5090, capability and relevant extension/import results. Use actual imports and CLI argument inspection/help. Do not call main with data, build a prediction, load rehearsal or terminal weights, start a watcher, or create a benchmark/test suite. GPU forward compatibility remains unmeasured until the separately authorized terminal example [C02][C03][C04][C05][N01].

### Handoff to the eventual checkpoint owner

Deliver A and B independently in a concise English note and receipt, with exact 133 workdir, interpreter, environment, two model-specific **future** invocations, source hashes and target paths. Validate path resolution now for all present dependencies. List terminal-weight inputs explicitly: DenseTNT last.pt plus successful epoch-30 supervisor receipt and expected run/order, or NDPNet epoch32.ckpt plus sibling training_config.json and successful epoch-32 verification [C03][C07]. Document where each will come from on 118, where it will land under W/checkpoints/MODEL/SEED, and how its digest will be matched. The command for production must use the normal branch and a fresh local output path [C01][C03][C07][N01]. Hand back once all checkpoint-independent work is complete, even if a seed finishes during preparation. Identify any genuine unresolved dependency with its observed error. No final-weight transfer, prediction, scoring, or NAS publication under this dispatch [N01].

Apply the [CL635 check discipline](../../../cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md) after its separator and research-core/CL801 reviewer tools v5. Limit PC edits to the preparation handback area and task-specific adapter/entry files. Preserve source copies and both training queues [C06][N01].

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
READ | pc | T5\cl635_skills_release_active
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133
READ | 118 | /home/thsxw/ndpnet_densetnt_evalprep_20261203
READ | 118 | /home/thsxw/ndpnet_womd_prep_20261202
READ | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03
READ | 118 | /home/thsxw/cl820/cl823/venv
READ | 133 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/native_history_complete_v1.tar
READ | 133 | /mnt/p5plus/thsxw
WRITE | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
READ | 133 | /usr
READ | 133 | /opt
READ | 133 | /home/thsxw # existing interpreter and dependency discovery
RUN | 133 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\shared_actions.py
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\PLACEMENT_133_SURVEY_r2.md | 09be2b791e11555918c42e7a923fa22255cfd503d171c2ba2992e9e1c72ff765
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\REVIEW_WOMD_AB_R5.md | a8c80c6c2d72dae98a9bf2f739890415f07b7c596ac6cf11d314a68e997a90a6
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py | 0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\registered_pool.py | 220140f68e0d6c9dc9618ba8f63e5de3ba405df27945fce26118634e37b6a04a
C05 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\shared_actions.py | 36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a
C06 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DISPATCH_FIRST_COMPLETED_SEED_LABEL_FREE_LEDGER.md | 5866428788adc007811b4e583db688d3b4789ace6d8c90151ef951c26f81b05f
N01 | nocode | Owner scope, preparation properties and future handoff.
```
