# Task E v0.5 — scene cost table correction

## Corrected arithmetic

The earlier 256,190,584,192-byte figure already contained the complete development tree. Adding development again produced the reported discrepancy. The corrected decomposition is:

- New 81-frame training layer point estimate: **243,404,488,192 bytes**.
- Complete D development tree actual: **11,130,953,728 bytes** for 2,915 scenarios, including its index.
- New train+development total: **254,535,441,920 bytes**. Development is counted once.
- Retained old-label tree actual: **169,375,997,952 bytes**.

The old-label value comes from the C production ledger entry and reconciles to the clean boundary receipt: **120 of 710 planned recordings**, no writer staging entries, 169,375,997,952 allocated bytes. It does not cover the two engineering-trial trees, accepted smoke, complete development tree, or Task E pilot scenarios; those remain separate rows in `SCENE_COST_TABLE.csv`.

Including every locally documented retained scene tree, the persistent coexistence estimate is **424,289,271,296 bytes**. Adding the pilot-observed active staging once gives a diagnostic peak of **424,290,029,056 bytes**. The registered 4 GiB fixed overhead is a ledger reservation rather than measured occupancy; substituting it for the observed staging gives **428,584,238,592 bytes** for conditional admission arithmetic.

Indexes are included exactly once: the training index is estimated from the 32-scene pilot, while the complete development and retained-tree actuals already contain their own indexes. No index is added again at the coexistence rows.

## Per-stratum scene cost

It cannot be reconstructed from the local delivery. The A pilot manifest has 8 anchors in each Q1-Q4 stratum and supplies the identity binding, but D retained only aggregate scene payload/index/staging bytes locally. Its ledger evidence is one aggregate commit, `task-e-shared-scenes32-v1`, for all 32 scenes; there are no per-scene committed-byte rows. No local file contains the 32 individual scenario file sizes.

The minimum read-only evidence is the existing server `dataset_mapping.pkl` and `dataset_summary.pkl` under `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_E_native_h5_cost_pilot_v0_1/scenarios`, plus `stat` metadata (`relative path`, `st_size`, `st_blocks`) for the 32 `sd_nuplan_v1.1_<actual_anchor_token>.pkl` files. Join `actual_anchor_token` to the local A pilot manifest, calculate allocated bytes as `st_blocks*512`, compute Q1-Q4 means, and weight by the A full quartile counts. No new conversion is needed. This query was not run because server access was excluded.

Until those rows are retrieved, the training figure is a balanced-pilot aggregate point estimate, not a hard bound or a registered stratum-resolved estimate.

## §2.5 prior scope

The local archive ties the approximately 0.779 TB prior lineage to the legacy recording-level full conversion, planned over 710 recordings. The later clean boundary stopped that object at 120 recordings and 169,375,997,952 bytes. The approved budget-semantics erratum applies only to its 15-recording pilot and explicitly does not cover full conversion or HDF5.

Therefore the 0.779 TB prior must not be used directly as evidence that the new 81-frame anchor layer fails. The minimum protocol correction is to bind the prior to the legacy recording-level object, define the new anchor-layer estimate from its own stratified per-scene pilot plus complete dev actual, and keep the 0.90 TB cap, 4 TB floor, and separate charging of the retained 120-recording tree unchanged.
