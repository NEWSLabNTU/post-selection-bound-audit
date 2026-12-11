# DenseTNT 20261006 — NumPy 1.26.4 recovery and one four-action retry

Tier 1 - Reusing the failed directory or loading different weights would invalidate the handback. The retained failure, terminal digest and closed sample readback distinguish this retry [C01][C02][C03].
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py

On 133 the owner authorizes one CPU checkpoint load and, after that succeeds and GPU capacity is available, one foreground invocation of the accepted sample adapter. The previous invocation stopped in CPU deserialization with zero rows. Preserve its directory, logs and receipt, and reuse the transferred original last.pt and completion receipt. No transfer from 118 is needed. Scope ends after this window or the first failed step. Full-ledger production on both hosts remains paused pending coordinator review [C01][C02][N01].

### 1. Isolate the dependency and confirm CPU loading

Set W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203. Use the accepted W/venv/bin/python interpreter and its existing Torch and DenseTNT extension. Install the compatible binary wheel for numpy==1.26.4 with pip --target "$W/runtime/dense06_np1264" --no-deps --only-binary=:all: --no-cache-dir, or reuse the same verified target [N01]. A local compatible wheel or the configured package index is sufficient. Keep temporary files under W/runtime. Scope PYTHONPATH to this CPU command and sample process via a private shell/subshell; prepend that target. Keep the shared venv, system packages, model, checkpoint and adapter bytes unchanged. Do not add an alias for numpy._core, patch pickle, or rebuild other dependencies [C01][C02][C04][N01].

With CUDA_VISIBLE_DEVICES empty for the CPU process, record the resolved numpy.__version__ and numpy.__file__ (1.26.4 under the private target). Resolve numpy._core.multiarray._reconstruct and import the existing DenseTNT branch and its compiled extension using the entry and source paths from the accepted preparation. Recheck the terminal file SHA against C03 and the original completion receipt. Load that same file using torch.load with map_location='cpu' and weights_only=False as in the accepted loader. Confirm that the model state is present and epoch 30 and the run identity (seed, order, members, batch and updates per epoch) agree with the terminal receipt. Record success or the actual error, then exit the CPU process. This phase performs no model forward [C01][C02][C03][C04][N01].

### 2. Check the assigned 5090, then run the existing sample once

After CPU success inspect the assigned UUID with nvidia-smi. Record time, total/free/used device memory and current compute processes; use the new reading. The prior failure occurred before GPU use. A measured peak for this terminal sample is unavailable. If another workload leaves uncertain headroom, defer the invocation and report the reading; an on-demand recheck when the card becomes available may release the same single retry. Do not evict jobs, create a watcher, estimate sample memory from training peaks or probe capacity by launching a forward [C02][N01].

Run the following as a private foreground shell on 133 after confirming capacity. Use the accepted deployed adapter matching C04. The original failed sample directory remains intact. If the new destination already exists, preserve it and report its state before consuming a forward [C01][C02][C04][N01].

```bash
(
  set -eu
  W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
  export PYTHONPATH="$W/runtime/dense06_np1264${PYTHONPATH:+:$PYTHONPATH}"
  export CUDA_VISIBLE_DEVICES=GPU-d009f623-6933-aef3-659f-46d609b322b8
  export TMPDIR="$W/runtime" XDG_CACHE_HOME="$W/runtime" XDG_CONFIG_HOME="$W/runtime"
  export MPLCONFIGDIR="$W/runtime" TORCH_HOME="$W/runtime" CUDA_CACHE_PATH="$W/runtime"
  export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
  cd "$W/entry"
  "$W/venv/bin/python" -B predict_ledger_133.py --rehearsal --model densetnt --seed 20261006 --device cuda:0 --checkpoint "$W/checkpoints/densetnt/20261006/last.pt" --inputs "$W/native_v1" --output "$W/sample_densetnt_20261006_terminal_r2"
)
```

### 3. Return the four-row readback

Use the existing writer and its readback, then inspect the closed SQLite file. On window 637f20cafde22ff8, raw20 SDC 2406, reconcile S0, D:1, R:1:0 and O:1 against the same registered rosters. Slot 1 is actor 1584 and outside index 0 is actor 1691. Confirm model, seed, terminal SHA, ordered consumed IDs, outgoing/incoming IDs, six finite 60-step world-xy paths, six native scores and first-maximum Top-1 per action; compare stored outputs to the existing sample evidence. Return the CPU-load result, GPU observation, exact invocation/exit, four-row summary, SQLite byte count and SHA matched to receipt.json, and paths to rehearsal.json and receipt.json. If the retry fails, preserve its error and actual committed-row count and return immediately. No second invocation, extra test/window, evaluation truth, metric computation or production wrapper [C01][C04][N01].

Use research-core and the [CL635 check discipline](../../../cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md) after its separator [C05]. No server changes or computation on 118 [N01].

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
READ | pc | T5\cl635_skills_release_active
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\retry_r2
READ | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
NOWRITE | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/sources
WRITE | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/runtime
WRITE | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/sample_densetnt_20261006_terminal_r2
RUN | 133 | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\DISPATCH_DENSE_06_TERMINAL_FOUR_ACTION_SAMPLE_133.md | bc94fe682b2a445c36ac8f8c8fdb92fd3a11b43aeebbe496ecca2481c0cf8998
C02 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\DELIVERY_DENSE06_SAMPLE_FAILURE.md | 97e878acd834d34f7bd94cddf6b7cf28547810c507bda7dbe34dee4fd90471ac
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\dense06_terminal_sample\last.pt | 3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce
C04 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | Owner-approved process-local dependency, sequencing, single-window retry and handback.
```
