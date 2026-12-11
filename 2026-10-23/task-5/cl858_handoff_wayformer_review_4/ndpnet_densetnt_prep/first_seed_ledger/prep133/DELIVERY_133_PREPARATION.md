# 133 native input and inference entry preparation

Tier 1 - Wrong host bindings invalidate later predictions; recover before the separately authorized terminal example [N01].
Action: none

## Disposition

A: input placement and full payload reconciliation complete [C01]. B: both real model branches import successfully, DenseTNT first, with CLI and shell syntax inspection [C02]. No checkpoint, model construction, sample forward, production inference, training, watcher or benchmark was executed [N01]. Both hosts remain under the owner's inference hold [C05].

**Production storage is insufficient:** latest available space is 26,966,884,352 bytes versus the 40,540,000,000-byte single-ledger estimate, a shortfall of 13,573,115,648 bytes before journal and future checkpoint overhead [C03][N01]. Preparation is complete independently of weights, but this is not production release [N01].

## A — local accepted inputs

W is `/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203` on 133, backed by `/dev/nvme1n1p1`, ext4 [C03]. Both model commands consume W/native_v1 [C04]. The accepted NAS archive was copied to W/native_history_complete_v1.tar, full size 2,661,324,800 bytes and accepted SHA checked before extraction [C01]. The complete index SHA matched, with 5,858 distinct window IDs and all 5,858 indexed decompressed payload hashes reconciled in one pass [C01]. Relative paths remain native_v1/payloads/*.pb.gz [C01]. Extracted files total 2,656,825,634 bytes [C01]. Native-field/action acceptance is reused from r5; no raw reconstruction or roster regeneration was done [N01]. Actual archive and index hash expectations are preserved in the executed staging script and archive result, while the accepted originals remain unchanged [C01][C06].

## B — deployed entry and environment

Interpreter: W/venv/bin/python, Python 3.10.12, PyTorch 2.8.0+cu128 / CUDA 12.8, torchvision 0.23.0+cu128 [C02][C03]. Graph dependencies: torch-geometric 2.8.1, torch-cluster 1.6.3+pt28cu128, torch-scatter 2.1.2+pt28cu128, Lightning 2.6.6; protobuf 5.29.6, NumPy 1.21.5 and Cython 0.29.28 [C03]. The task-private venv reuses system packages where compatible; shared packages were not changed [N01]. Initial unpinned installation was stopped during download and superseded by the compatible version installation, and private pip download cache was purged [N01].

The visible card is RTX 5090, capability 12.0, and PyTorch advertises sm_120 [C03]. Imports and metadata establish no GPU forward/kernel numerical compatibility; that remains for the separately authorized final-weight example [N01].

| Entry check | Actual result |
|---|---|
| Common entry | Adapted module, shared_actions, registered_pool, womd_roster imported; descriptor opened and hashed [C02] |
| DenseTNT | womd_dense, scenario_to_m2i and native utils_cython imported; native Cython extension built in project source tree, extension identity recorded [C02][C03] |
| NDPNet | womd_data and train_womd, native graph/feature imports, build_model/center_prediction symbols and torch_geometric Batch imported without invoking them [C02] |
| Command handling | Adapted CLI --help and wrapper bash syntax check completed; no data-mode main invoked [C02] |

W/entry/predict_ledger_r4.py preserves original bytes [C03]. W/entry/predict_ledger_133.py changes only NROOT and DROOT to W/sources [C04]; exact two-line diff is in adapt.txt [C04]. The sources retain their native ndpnet/formal, ndpnet/executor/native, densetnt/formal/native and shared layouts [C03]. No change to checkpoint conditions, native scores, world paths, shared actions, SQL layout or per-window commits is included in the adapter diff [C04]. The new W/entry/run_ledger_133.sh maps interpreter, input, future checkpoint and fresh output to W [C04]. Runtime/cache variables TMPDIR, XDG_CACHE_HOME, XDG_CONFIG_HOME, MPLCONFIGDIR, TORCH_HOME and CUDA_CACHE_PATH point to W/runtime; OMP/OPENBLAS/MKL threads are one and bytecode writes disabled [C04].

Exact deployed source/entry/descriptor hashes, built DenseTNT extension hash, installed graph-extension hashes and versions are in W/preparation_manifest.json and the local manifest.txt receipt [C03]. This binds actual installed artifacts rather than assuming the original 118 compiled modules were reused [N01].

## Future invocations — not executed, not a release

After separate release, verified terminal identity, adequate space and assignment of the GPU, run one selected model/seed; explicitly bind the physical GPU because SSH transports may clear CUDA_VISIBLE_DEVICES [N01].

```bash
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
export CUDA_VISIBLE_DEVICES=GPU-d009f623-6933-aef3-659f-46d609b322b8
bash "$W/entry/run_ledger_133.sh" densetnt 20261006 cuda:0
# Alternative selected model, not a second concurrent launch:
# bash "$W/entry/run_ledger_133.sh" ndpnet 20261006 cuda:0
```

The seed argument must match the eventual supervised first success; supported seeds are 20261006 and 20261007 [C04][N01]. These use the normal branch, not rehearsal, and create W/ledger_MODEL_SEED/predictions.sqlite; all ledger_* output paths were absent at final inspection [C03][C04]. Durable publication later targets `/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/ledger_MODEL_SEED` only after closed-ledger verification and separate authority [C05][N01].

## Terminal checkpoint handoff still required

| Model | 118 source and evidence | 133 target |
|---|---|---|
| DenseTNT | `/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_SEED/last.pt`, matching formal_SEED.complete.json, successful supervisor/child exit, epoch 30, 387,903 members, seed-specific order, 727,320 Adam updates and final allocated/reserved peaks [C07] | W/checkpoints/densetnt/SEED/last.pt plus completion receipt and seed provenance sidecars [N01] |
| NDPNet | `/home/thsxw/ndpnet_womd_prep_20261202/formal_06_07/SEED/epoch32.ckpt`, sibling training_config.json, supervisor SEED_COMPLETE/normal child exit, fit_end memory record, completed epoch 32 and 387,904 updates for the registered batch/accumulation [C07][N01] | W/checkpoints/ndpnet/SEED/epoch32.ckpt with sibling training_config.json and completion/fit_end evidence [N01] |

The later checkpoint owner must measure SHA-256 on the successful terminal source and compare the complete destination bytes, retain the supervisor identity and measured training peaks, and preserve the second-seed training queues [C07][N01]. No final weights were transferred here [N01]. The only current blocker to the planned full ledger apparent from this preparation is inadequate observed working free space [C03]; quotas remain unmeasured, and GPU forward behavior remains intentionally untested [C03][N01]. Do not free unrelated data or silently redirect the active database onto NAS [N01].

```claims
C01 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/prep133/stage.txt | 2ff90d27d743f202d6168f094df96ebf9d76395ddd7657e9052702e2edd5efbc
C02 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/prep133/imports_final.txt | d1be60d3c5ea2ab66b8a413a25392a2b3a3b761263b8bc3132138ec28a33188c
C03 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/prep133/manifest.txt | 97e80450a608019272582e77ea439ef6cb84b89f83df6c4f144612293bb8a435
C04 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/prep133/adapt.txt | 1a80fa71dc829fdf4cb90941ae706d9ab726c97988c45d75be9052cc227a66ce
C05 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/DISPATCH_133_NATIVE_INPUT_AND_INFERENCE_ENTRY_PREP.md | b2ecc9026801fa31dab6b26f683447b47085ad769303094a3e8e0579054d2423
C06 | line | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/prep133/stage.txt | 1 | contains "83db559aaeb17960ea9e345d8c14c1fd52449a1a7119bb7d71e3578bd71aa794"
C07 | sha | cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/DISPATCH_FIRST_COMPLETED_SEED_LABEL_FREE_LEDGER.md | 5866428788adc007811b4e583db688d3b4789ace6d8c90151ef951c26f81b05f
N01 | nocode | Preparation scope, future handoff requirements and arithmetic, not inference authorization or forward evidence.
```
