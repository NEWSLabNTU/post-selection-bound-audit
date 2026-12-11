# CL197 run state

Input generation: shared CPU process; no GPU allocation.
Deployment time: 2026-11-14T23:58:35.843471+08:00

Input PID: 1581847; launch time: 2026-11-14T23:58:35+08:00

Supplement03: resume from original window index 484; exact empty-mask IndexError exclusion only; maximum59.
Disk preflight: stage1 allocated370839552B, cache/484765833.520661157B, projected cache4559772782.016529B, two full ledgers36644796892B, projected remaining149165836725.98346B. Retain original full format.

Supplement03 input PID: 197645; launch time: 2026-11-15T00:32:02+08:00

Input generation complete. Counts and historical speed estimates (not measurements of this run):
```json
{
  "checks": {
    "windows": 5949,
    "native_bitwise": 5949,
    "slot_identity": 5949,
    "writebacks": 78996
  },
  "history_valid_tertiles": [
    20.0,
    21.0
  ],
  "actions": {
    "native": 5949,
    "deletion": 78996,
    "replacement": 2323622,
    "order": 78996,
    "per_seed_total": 2487563,
    "two_seed_total": 4975126
  },
  "timing_estimate": {
    "cl165_actions": 1688922,
    "cl165_forward_seconds": 1515.6,
    "cl167_score_seconds": 295.25,
    "forward_seconds_per_seed": 2232.2821792835903,
    "score_seconds_per_seed": 434.8649468418317
  },
  "original_windows": 5954,
  "excluded_windows": 5,
  "final_windows": 5949,
  "annotated_windows": 5927,
  "deserialized_this_process": 5470,
  "prior_process_deserialized": 485,
  "source_window_indices_preserved": true,
  "included_indices_sha256": "5ec390f7c65f2063adc6f95901b6c50144ac6c76c43b06ef9bef83f3f80efd3e",
  "elapsed_s": 573.5620168503374,
  "cache_index_sha256": "e1d759759a60ed83740712d26dd1118d6741927bd21003964d4ff26cd03342e7"
}
```

2026-11-15T00:53:31.971541+08:00 Output storage policy: full; projected free bytes 227465663806

2026-11-15T00:53:31.974412+08:00 Controller PID 1497947; no future truth access before both complete ledgers.

2026-11-15T00:53:31.976808+08:00 User scheduling update before any forward: GPU 0 only; serial seeds 20261007 then 20261008 within each stage.

2026-11-15T00:53:32.158433+08:00 Seed 20261007 stage gate PID 1498179 GPU 0 free 19286 MiB; same GPU processes: ['GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 128276, 7382', 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 1030186, 5434']

2026-11-15T00:57:53.511155+08:00 Seed 20261008 stage gate PID 1669153 GPU 0 free 19420 MiB; same GPU processes: ['GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 128276, 7382', 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 1030186, 5300']

2026-11-15T01:02:14.834326+08:00 Both seeds completed gate

2026-11-15T01:02:15.125221+08:00 Seed 20261007 stage ledger PID 2334221 GPU 0 free 19474 MiB; same GPU processes: ['GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 128276, 7382', 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 1030186, 5214']

2026-11-15T01:53:21.649069+08:00 Seed 20261008 stage ledger PID 2063667 GPU 0 free 22618 MiB; same GPU processes: ['GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 128276, 7382', 'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 1472269, 2070']

2026-11-15T02:32:02.909974+08:00 Both seeds completed ledger

2026-11-15T02:32:03.025578+08:00 Seed 20261007 stage score PID 3929778 GPU None free None MiB; same GPU processes: []
