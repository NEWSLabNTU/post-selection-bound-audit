# Native UniTraj HDF5 small baseline — execution plan

Status: **READY_FOR_REVIEW / NOT EXECUTED / ENGINEERING PILOT ONLY**. This does not alter research sampling, train a model, use a GPU, or authorize server execution.

## Why a bounded harness is required

Vendored `BaseDataset.load_data()` (`base_dataset.py:46-94`) reads the complete ScenarioNet summary before writing, fixes writer concurrency to `os.cpu_count()//2` at lines 65-79, writes relative `tmp/*.pkl`, and only applies `max_data_num` after cache creation. Direct native initialization could therefore scan all 3,089 pilot scenarios or a larger published root and use many processes. The harness instead resolves exactly 1,024 source scenario identities from four already validated pilot recordings and calls the unchanged native `process_data_chunk()` with one worker. It then uses unchanged native `__getitem__()` and `collate_fn()` through a real PyTorch `DataLoader`.

This preserves native record content and layout (HDF5 group per output sample; one dataset per record field) but is explicitly a **one-writer constrained configuration**, not UniTraj's default throughput configuration. AutoBot and Wayformer share the same vendored `BaseDataset` writer; run AutoBot first. A later Wayformer label is only meaningful if its merged preprocessing config differs and is separately frozen.

## Fixed engineering identity and output boundary

- Input candidate-pool identity: `engineering_input_manifest.json`, comprising pilot ordinals 10 (969 scenarios), 2 (22), 7 (7), and the lexicographically first 26 of ordinal 1: exactly 1,024 ScenarioNet source scenarios. This is an upper-bounded candidate reservoir, not a claim that all 1,024 are written.
- `resolve` reads only those four recording summaries, validates their known counts, and writes every selected scenario identity before cache creation. It does not enumerate the complete 120/710 recording population.
- Native preprocessing can emit more than one target sample per source scenario (`BaseDataset.process():451-458`). The harness therefore writes the fixed candidate reservoir in deterministic 32-scenario chunks and stops after a completed chunk makes at least 1,024 native target samples available; if the full reservoir yields fewer, it keeps all. It never truncates a scenario midway. After writing, the fixed read manifest selects the lexicographically first 1,024 native output sample keys, or all if fewer. That post-write read fixture is fixed before any timing run.
- All outputs, `TMPDIR/TMP/TEMP`, source-spec pickles, caches, partial failures, and reports must be below the project-owned `runtime/native_h5_baseline_2026-10-23`. The script rejects home and system `/tmp` runtime roots.

## Resource and stop controls

- CPU only; `CUDA_VISIBLE_DEVICES` empty; OMP/MKL/OpenBLAS/NumExpr/vecLib threads are 1; writer process count is 1; DataLoader worker count is 1.
- Before each recording write: require at least 4,000,000,000,000 bytes free on the runtime filesystem, matching the existing 4 TB decimal reserve convention.
- Engineering observation stops: 8 GiB total cache and 7.5 GiB for any single file, checked every second; one-hour per-stage timeout. These are polling controls, not a filesystem quota, so a final write may overshoot between observations. On breach the worker is terminated and evidence is retained, never auto-deleted.
- No package installation. Required imports are the already deployed vendored UniTraj environment: Python, numpy, torch, h5py, ScenarioNet, MetaDrive and their existing dependencies. Missing imports stop the run.

The four selected published recording trees total at most 5,967,129,399 logical bytes using the already validated complete-recording output sizes (conservative because only 26/92 scenarios are selected from ordinal 1). Native-cache writes are observation-stopped at 8,589,934,592 bytes plus possible one-second polling overshoot. Six timed passes over a cache at that cap imply at most 51,539,607,552 bytes of requested HDF5 content before accounting for page/HDF5 caching; this is not a prediction of physical device I/O.

## Read measurement

With the fixed read manifest, run three ordered pairs. Each child uses a new process, DataLoader, worker, and HDF5 handle lifecycle. Before each `cold_request`, close prior handles and request `POSIX_FADV_DONTNEED` only on this new dedicated cache; `repeat` makes no eviction request. No `drop_caches`, sudo, files larger than RAM, or shared inode advice is used. DONTNEED remains advisory, so reports say cold state is unproven.

Each run records initialization, first batch, remaining and total iterator time; samples/s; batch wait median/P95; parent/worker `read_bytes`, `rchar`, and observed peak RSS; versions and complete loader settings. Device-wide I/O is deliberately not attributed because it includes other users. Concentrated pilot files and short seeks are likely optimistic and are not a strict upper bound; the first larger-scale run must repeat the measurement.

## Proposed server commands

The reviewed project locations imply the dedicated runtime `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/native_h5_baseline_2026-10-23`, the validated published source root `/mnt/disk1/thsxw/unitraj_av2_v1/data/cache/gate_s_pilot_v0_1/published`, UniTraj root `/mnt/disk1/thsxw/unitraj_av2_v1/repos/UniTraj`, and Python `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python`. The server owner should deploy these four reviewed files beneath the dedicated runtime's `harness/` directory and verify their hashes before use; no file is placed in home, system `/tmp`, or an older cache.

1. Run `resolve` with that exact published root and project runtime root.
2. Inspect and hash `resolved_source_manifest.json`; ensure no concurrent anchor trial is doing heavy I/O.
3. Run `run-writer`; inspect `writer_complete.json`, HDF5/file-list metadata, total and allocated bytes, and fixed read manifest.
4. Run `benchmark`; preserve all six per-run reports and `benchmark_complete.json`.

Do not turn CPU read throughput into a 60-epoch ETA. It establishes only the small native writer/cache/DataLoader bottleneck scale and its stated cache/layout boundary.

## Reviewed source identities

- vendored `unitraj/datasets/base_dataset.py`: SHA256 `baddda02d5e6082d139b5b40b1a9fd67a9dc01f61f828febfcfc84c1e4c69b24`
- vendored `unitraj/train.py`: SHA256 `1e1cdb74b5c1899f4534b113a01a9f8538ef563579797a8db0d550de66fe96a8`
- vendored `unitraj/configs/config.yaml`: SHA256 `78211573b3ecc847cb02903a9e2f7aea014361e484e3aefaa534656c66feb7fc`
- vendored `unitraj/configs/method/autobot.yaml`: SHA256 `86c649df5070b65aa7ad94f574cf79858c92d6c2d6d8a2e09ddfae33dea6771e`
- completed-pilot validation source: SHA256 `fa141a45c36ded8be7f3191b35010d5d2cdfde9c3a10712d89d8716b0e9f5a7b`
