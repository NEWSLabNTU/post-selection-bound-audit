# Batch6 scene-hash and key-order evidence

Read-only collection completed. Local time 2026-10-24 21:18:48.0554335 to 21:20:23.3583294 +08:00. Server header date 2026-10-24 21:14:57.294584445 +08:00. SSH exit 0. No continuous monitoring and no server files or production mutations.

- 3532 scene records in 14 local JSONL chunk files. Each row has ordinal, canonical identity, source path, expected and freshly read SHA256, logical/allocated bytes, and read-before/read-after stat stability. All 3532 hashes match; all observations stable during their individual reads; ordinals exactly 0–3531.
- 24 original recording reservations are COMMITTED. Original per-recording artifact/commit, frozen sublist and manifest bindings are captured in metadata.jsonl. Total original recording committed bytes: 13,609,668,608. This is source evidence, not a new charge.
- Complete summary and mapping key orders equal the frozen batch_rows export-name order (3532). Every mapping resolves to the original recording scene. Ordered export-name digest: 41432e86d18b306d61568f2fe4551d59c52f6103a187f762b06cc25db4e60611.
- Canonical per-scene evidence digest computed during the real content read: 3614c54f97811b37a24f2d6c19e0edc95bb35579c2d3668a2b87617b77d4bae7. Per-chunk file hashes will be in the version manifest. The local receiver retained full rows rather than returning one oversized JSON through the tool.
- Bound original production plan: 29da9469d2c5a2eeb44a07ae7df4442cb6b20f6d25a7bb65455f6f736a5f2c47.

| Existing partial index file | Logical B | Allocated B |
|---|---:|---:|
| dataset_summary.pkl | 28,859,313 | 28,860,416 |
| dataset_mapping.pkl | 250,821 | 253,952 |
| scene_manifest.json | 1,723,675 | 1,724,416 |
| conversion_binding.json | 5,934,544 | 5,935,104 |
| production_manifest.json | absent | absent |

The index directory itself is 4096 allocated bytes; these four files are its complete observed child list. The total is 36,777,984 allocated bytes. This read-only proof supersedes the prior truncated hash capture as recovery evidence. It only describes the observation times and does not claim future immutability.

The original live disk formula was checked in frozen source: current_free_bytes minus inflight_unwritten_bytes minus next_reservation_bytes must be at least 4,000,000,000,000 B. Inflight is the sum of max(reserved-actual,0) across ACTIVE/HELD; already written data is in df and is not subtracted again. This definition is unchanged. The draft separately presents final-occupancy forecast, in-flight unwritten reservation, and the disk-buffer comparison.

The other three original hard rejection gates also remain mandatory: completion available minus unwritten minus all remaining future >=4 TB; stage committed+reserved+fixed+future <=cap; and stage committed+reserved+fixed+next <=cap. Separate presentation never downgrades them to advisory information. Index-only retains sole exact-old-HELD quiescence; an extra HELD must reject in the isolated negative test. Numerical revised capacity bindings are still pending C, and no test is claimed for them yet.

C's new code/contract and numerical capacities have not yet been received. Both real isolated paths, the three capacity-boundary cases, the new-accepted-path consumer check and the final executable draft remain NOT RUN / NOT COMPLETE. No isolated server test namespace or scheduler has yet been started for this version. Recording initial and maximum will both be raised and remain equal; no extension-chain activation.
