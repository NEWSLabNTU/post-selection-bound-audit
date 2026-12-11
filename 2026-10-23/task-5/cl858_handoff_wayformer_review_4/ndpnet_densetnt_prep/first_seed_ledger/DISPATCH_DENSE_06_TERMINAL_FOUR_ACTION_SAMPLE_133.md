# DenseTNT 20261006 — terminal-weight four-action sample on 133

Tier 1 - A wrong seed, input or actor would invalidate the handoff. The cost authorized here is four foreground forwards and one small local readback [C01][C02][C03][N01].
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py

The owner releases transfer of the DenseTNT 20261006 terminal weight and its original training completion receipt, followed by one label-free window on the 133 RTX 5090. This is the entire compute release. Stop at handback for coordinator review. The full ledger remains paused on both hosts. Use existing tools, data and code [C01][C02][C03][N01].

## Transfer and identity

On 118 read the two files under /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007: formal_20261006/last.pt and formal_20261006.complete.json. Record the byte length and SHA-256 of each on 118. Use the established PC SSH connections as a binary relay through the named local handback folder; place both original files together under W/checkpoints/densetnt/20261006 on 133 (W below). Preserve the receipt filename. Compare both destination hashes to the source before model loading. Reuse an identical pre-existing file. Preserve and report a conflicting destination [C01][C02][N01].

Require the weight digest recorded as sha256 and receipt.checkpoint_sha256 in C01 and its 5,907,303 bytes. Bind the transferred receipt to exit 0, seed 20261006, epoch 30, the seed-specific order digest in C01, 387,903 members, batch 16, 24,244 updates per epoch and 727,320 Adam updates. Record terminal training peaks allocated/reserved from this receipt. The sample flag bypasses the adapter's formal terminal-identity assertions, so do this source/target verification before the sample. Strict state-dict loading and sample-mode row checks still apply [C01][C03].

## One foreground invocation on 133

Confirm the deployed adapter and its shared action module against the accepted preparation manifest and byte-identical PC reference [C04][C08], the accepted local native_v1 index, the assigned GPU UUID and current availability for the four forwards [C02][C04][C05][C06]. Record the command, exit and observed device. Use this exact existing sample mode; the normal wrapper selects the full menu and is outside this release. Use a fresh sample-only destination; an existing result requires inspection before any further forward. Do not rerun the sample to perform the handback [C02][C03][N01].

```bash
set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
export CUDA_VISIBLE_DEVICES=GPU-d009f623-6933-aef3-659f-46d609b322b8
export TMPDIR="$W/runtime" XDG_CACHE_HOME="$W/runtime" XDG_CONFIG_HOME="$W/runtime"
export MPLCONFIGDIR="$W/runtime" TORCH_HOME="$W/runtime" CUDA_CACHE_PATH="$W/runtime"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$W/entry"
"$W/venv/bin/python" -B predict_ledger_133.py --rehearsal --model densetnt --seed 20261006 --device cuda:0 --checkpoint "$W/checkpoints/densetnt/20261006/last.pt" --inputs "$W/native_v1" --output "$W/sample_densetnt_20261006_terminal"
```

The existing selector takes the first registered window with an outsider and more than two roster members. In the accepted index this is 637f20cafde22ff8, SDC 2406, anchor raw20. The four rows are S0, D:1, R:1:0 and O:1. D removes actor 1584; R removes 1584 and appends 1691; O moves 1584 to the tail. Derive each complete ordered roster from that same index, including the unchanged S0, and compare to the stored consumed_ids. Keep the native six scores and six 60-step world-xy trajectories in emitted order [C03][C05][C06].

## Handback

Use the writer's built-in readback and read the committed rows from predictions.sqlite: confirm exactly those four keys on one window, model/seed/terminal hash, SDC/anchor, outgoing/incoming and ordered consumed identities against the registered actions [C03][C05][C06]. Confirm finite paths (6 × 60 × 2), finite scores (6), first-maximum Top-1 and equality of stored path/score bytes to the sample evidence [C03][C05][C06]. Return the source/target digest pairs, transfer receipt, invocation/exit, four-row summary with Top-1 and outgoing and incoming IDs, SQLite digest/size matched to receipt.json, and the locations of the independent sample directory, rehearsal.json and receipt.json. Preserve the original checkpoint hash and rehearsal=true metadata: the latter identifies sample selection, while the former identifies the actual terminal weights [C01][C03][N01].

If a transfer or invocation fails, preserve the evidence and indicate whether any rows were committed. Hand back the observed failure without broadening compute. No full ledger, extra window, tie rehearsal, evaluation truth, ADE, benchmarking, daemon, new test project, training change or publication. A successful sample establishes one window's native path and storage behavior on the assigned GPU; the coordinator retains the full-run decision [C03][N01]. Apply research-core, CL801 reviewer tools v5 and the [CL635 check discipline](../../../cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md) after its separator [C07].

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work
READ | pc | T5\cl635_skills_release_active
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample
READ | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_20261006/last.pt
READ | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_20261006.complete.json
READ | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
WRITE | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/checkpoints/densetnt/20261006
WRITE | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/runtime
WRITE | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/sample_densetnt_20261006_terminal
NOWRITE | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/sources
RUN | 133 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py
RUN | 133 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\shared_actions.py
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\dense_terminal_readonly.txt | 1bb3cdf8b326848377de769ac1b9454de884c00733f929f522287a25f2661d3e
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\DELIVERY_133_PREPARATION.md | f47066a9413f4e2577899cf89e0eb5f9bffb0cc2616ce02a19b313dfa0332b60
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\predict_ledger_r4.py | 0142140e6022829f5380ae07eb05b68a8ed59d0b1685902bd6cab186d9c270b8
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\manifest.txt | 97e80450a608019272582e77ea439ef6cb84b89f83df6c4f144612293bb8a435
C05 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\shared_actions.py | 36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work\final_evidence_r4\native\windows.jsonl | 7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90
C07 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C08 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109
N01 | nocode | Owner's sample-only release, transfer route and handback scope.
```
