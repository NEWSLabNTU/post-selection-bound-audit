# CL992 T1 — seed 06 data-only readcheck
142 receipt #2493: all 100 frozen roots reported 486484 loaded samples in total. The entry exited 0 at stopped_after_data (run ce636a5a6fc44401ae6b8df8d1b169ab), before training. No formal configuration was deployed or launched.
The wrapper returned 1 at the ordered-manifest assertion; its subsequent checkpoint inventory was not executed. Preserve the first receipt.
Observed seed 06 ordered hash: 700102f2dd8fd385544a1b945398669c46f2ff341cdc06d50d64bcab46e19f75.
Expected P10 ordered hash: 42fe77736aea879734f6238023543867e37f73ed43fbd10b1a8f83eddfb9063a.
The P10 producer receipt records seed and data_order_seed 20261008, and the retained seed 06 configuration uses 20261006 for both. The ordered identity-manifest digest is sensitive to the seeded sample order. The matching totals do not establish that order is the only difference.
Disposition: the dispatched equality check did not pass. The narrow follow-up, if authorized, is a read-only exact row-multiset comparison of the two already-written manifests. Do not rerun, change the expected hash, modify the entry, or start formal training.
