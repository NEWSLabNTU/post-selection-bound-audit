# CL829 clustering execution plan

After the full physical membership join succeeds, derive one bound cluster spec from the seed-20261006 ordered manifest and its MTR training H5 roots. The extraction stage calls the already saved `vehicle_endpoints` implementation: verify every physical ID in that order, retain vehicle centers, select each center's last valid future XY position, and retain its stored numeric dtype. No development, held-out or evaluation input is used.

Store the exact endpoint array once in a new task-owned NumPy file, alongside its file hash, raw-array hash, dtype, shape, full member count, order digest and input-spec digest. Two independent CPU fitting processes then read and verify these same endpoint bytes. This avoids a second full H5 scan while keeping the two KMeans runs independent and their scientific input identical.

Both fits use 64 clusters, NumPy seed 20261201, the captured sklearn version and its original `KMeans(n_clusters=64)` defaults. Both use nice 19, idle I/O, CUDA hidden and one OMP/BLAS thread. Compare the two pickle arrays by exact dtype, shape and bytes using `compare_cluster_outputs.py`. Expected: identical, from CL829 section 2.5. If the first pair is not identical, the original dispatch permits one pair with explicit `random_state=20261201`; do not silently align or sort cluster labels. A single changed array element is the negative comparison case.

Check the captured hashes of both original 6s and 8s files before and after extraction and each fit. Write new files only. Report fitted/native mean-nearest-distance ratio, both distance summaries and each anchor count selected by at least one per thousand of the vehicle endpoints. These quantities have no acceptance threshold.

The downstream entry draft will bind the new anchor file and the corresponding seed-specific member order. Data-specific acceptance and formal launch remain subject to their original gates. Source, spec, endpoint and output digests are recorded before consumption; preserve every first failure and use fresh output names for an authorized repair.
