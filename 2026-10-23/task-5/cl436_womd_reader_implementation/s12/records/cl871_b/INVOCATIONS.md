# CL436 item B invocations

## Authorized local fixture exercise

From `D:/Codex/2026-10-23/task-5`:

```powershell
& 'C:/Users/12254/AppData/Local/Programs/Python/Python39/python.exe' -B 'cl436_womd_reader_implementation/s12/records/cl871_b/exercise_fixtures.py'
```

The harness calls the same per-seed pipeline with separately constructed synthetic manifests. The three live-run pins and the production CLI are never used by the fixture harness.

## Proposed 241 invocations for separate review

The script install path and output base below are proposed. This local delivery supplies no authority to connect, create the host directories, install the script or execute these commands. Host occupancy and interpreter availability have no current observation. The second mkdir is exclusive. Run the three interpreter commands serially, proceeding to the next seed after rc 0. Save any failure receipt and stop on an error.

```bash
nvidia-smi &&
mkdir -p /home/thsxw/cl436_womd_reader/cl871_b &&
mkdir /home/thsxw/cl436_womd_reader/cl871_b/attempt_01 &&
CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl436_womd_reader/cl871_b/count_tie_exposure.py --seed 20261006 &&
CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl436_womd_reader/cl871_b/count_tie_exposure.py --seed 20261007 &&
CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl436_womd_reader/cl871_b/count_tie_exposure.py --seed 20261008
```

Return the three aggregate JSON objects and administrative receipts for review if execution is later authorized. The per-window tables stay on 241. If any exposure is positive, the owner disposition precedes rehearsal A.
