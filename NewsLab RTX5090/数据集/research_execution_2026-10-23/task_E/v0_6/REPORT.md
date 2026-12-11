# Task E v0.6 — final stratified scene/H5 budget estimate

Status: **local estimate complete; dynamic launch gate pending; s* not frozen**.

## Three conclusions

1. **H5 budget: PASS for all eight candidates.** Existing native H5 baseline and retained Task E pilot H5 trees are charged once. The first H5-feasible value remains 2 seconds.
2. **Shared scene estimate: PASS for all eight as point estimates.** The 2-second scene admission estimate is 428,559,217,408 bytes against the 900,000,000,000-byte cap. This uses the pilot's 113,414,144-byte ledger commit; the physical retained tree is 113,405,952 bytes and the 8,192-byte difference is the recorded post-exit cleanup delta. This is not a hard upper bound.
3. **Dynamic run gate: PENDING.** A fresh `df` and live ledger/reservation check is still required immediately before any launch. No current server check was performed.

The registered first-feasible algorithm therefore yields a **2-second budget candidate**, conditional on the future dynamic gate. It is not frozen and no conversion or training is authorized by this report.

## Registered stratification and scene costs

The join uses A's `actual_anchor_token`; D retains the distinct `start_token` used in physical filenames. All 32 identities match. The registered rank rule orders by eligible target count, `recording_id` UTF-8 bytes, and actual timestamp, then uses `lo=q*n//4`, `hi=(q+1)*n//4`.

| stratum | pilot anchors | allocated bytes total | mean/anchor | min/anchor | max/anchor |
|---|---:|---:|---:|---:|---:|
| Q1 | 8 | 18,632,704 | 2,329,088 | 544,768 | 4,337,664 |
| Q2 | 8 | 30,081,024 | 3,760,128 | 712,704 | 5,324,800 |
| Q3 | 8 | 29,597,696 | 3,699,712 | 2,445,312 | 4,624,384 |
| Q4 | 8 | 34,144,256 | 4,268,032 | 2,838,528 | 4,816,896 |


For 2 seconds, the full weighted scenario-file estimate is 243,006,935,552 bytes. Estimated anchor-growing index/manifest cost is 371,745,024 bytes. One-time auxiliary cost is 778,240 bytes: three file allocation floors, seven directories, and one 737,280-byte font cache. The font cache is not multiplied by anchor count.

The complete 2,915-scene development tree is charged once at 11,130,953,728 actual bytes. The retained 120-recording old-label tree is charged once at 169,375,997,952 bytes. Engineering trials, smoke, and the retained 32-scene Task E pilot are separate actual components and are not folded into either value.

## Temporary lifecycle

D's metadata is post-exit. The retained font cache and directory allocations are already inside the fixed auxiliary term. No separate measured transient high-water mark exists, so none is invented. The 4,294,967,296-byte fixed overhead is added once for active-stage admission as the approved engineering control; it is not described as measured occupancy or a hard physical bound.

Sequential H5 peaks use the demonstrated AutoBot-then-Wayformer lifecycle, retain the small existing H5 artifacts once, and retain only the estimated AutoBot development H5 when the full Wayformer H5 is active. The two full train H5s are never added together.

## Pilot coverage limits

The pilot has only 32 anchors, eight per rank quartile, across ten recordings. Its Q4 target counts end at 29, while full-candidate Q4 maxima range from 68 to 74. Scene size also depends on map/object content rather than target count alone. Therefore the stratified estimates are planning point estimates; neither per-stratum nor global pilot maxima are hard bounds.

## §2.5 scope correction

The approximately 0.779 TB prior belongs to the legacy recording-level conversion lineage and is not used as the new 81-frame anchor-layer estimate. The minimum scope erratum remains necessary: bind that prior to the legacy object, register the new rank-stratified estimator, and keep the 0.90 TB cap, 4 TB floor, and separate retained-old-tree charge unchanged.
