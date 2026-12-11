# Task E v0.2 — two-model native H5 cost result

Status: **pilot cost complete; s* pending Task A full counts**.

## Target reconciliation

All 32 registered anchors were written by both native writers. AutoBot and Wayformer each produced 334 target groups; every per-anchor actual count equals Task A's prediction (0 mismatches for each model).

## Native H5 cost

| Model | targets | H5 logical bytes | H5 allocated bytes | allocated bytes/target | padded uncompressed bytes/target (mean) | HDF5 overhead |
|---|---:|---:|---:|---:|---:|---:|
| autobot | 334 | 228,662,778 | 228,663,296 | 684620.647 | 675448.871 | 3,062,855 |
| wayformer | 334 | 505,284,534 | 505,286,656 | 1512834.299 | 1503661.871 | 3,061,469 |

Both files use the native h5py contiguous, uncompressed layout (`chunks=null`, `compression=null`, `shuffle=false`, `fletcher32=false`). AutoBot pads agents/map to 15 and 256×20; Wayformer pads to 32 and 384×30. The detailed field shapes and dtypes are in `COST_ANALYSIS.json`.

The AutoBot pilot is 0.1494% below the 914,648,715-byte / 1,334-target baseline on logical bytes per target. This is a comparison, not a hard upper bound.

## Registered cost strata

| Stratum | anchors | actual targets/model | AutoBot exact dataset bytes | Wayformer exact dataset bytes |
|---|---:|---:|---:|---:|
| Q1 | 8 | 18 | 12,157,996 | 27,065,830 |
| Q2 | 8 | 47 | 31,746,046 | 70,672,057 |
| Q3 | 8 | 87 | 58,764,085 | 130,818,616 |
| Q4 | 8 | 182 | 122,931,796 | 273,666,562 |

These stratum bytes are exact HDF5 dataset storage reconstructed from each anchor's actual target identities and padded dtypes. File-level HDF5 metadata is reported only at whole-file level rather than distributed by an overall mean.

## Shared layer and lifecycle peaks

Shared retained layer: 113,405,952 actual allocated bytes = 112,459,776 scenario payload + 180,224 index + 757,760 runtime staging + 8,192 manifest/directory bytes. The ledger committed 113,414,144 bytes, 8,192 bytes above the post-run tree measurement.

Actual pilot AutoBot post-commit coexistence: 342,245,376 bytes. Actual final pilot coexistence, with both undeletable H5 caches retained: 847,708,160 bytes.

Under the registered V1.2 sequential lifecycle, the model-cache stages are charged separately: AutoBot 342,245,376 bytes and Wayformer 618,868,736 bytes; the larger artifact-layer peak is 618,868,736 bytes. The two model caches are not summed for that production lifecycle peak.

Writer process peak RSS was 1,266,331,648 bytes (AutoBot) and 1,289,433,088 bytes (Wayformer). Each writer retained 12,288 bytes of `.work` staging. D recorded before/after writer endpoints rather than continuous disk samples; no separate transient full-cache duplicate was present in the writer implementation.

## Registered-step budget table and s*

`BUDGET_TABLE_PENDING.csv` contains all eight registered steps. Every budget decision remains pending because Task A's full per-step counts and stratum composition are not complete. The pilot-wide mean bytes/target is deliberately not substituted for the registered stratified algorithm.

**s* cannot yet be determined.** Budget feasibility and conversion-manifest readiness therefore remain unset for every candidate step.

No read-speed result is used as training throughput or a training-duration estimate. Both pilot H5 files remain on the server.
