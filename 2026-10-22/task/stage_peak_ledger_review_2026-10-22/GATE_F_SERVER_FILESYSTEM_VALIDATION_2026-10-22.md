# Gate F server filesystem validation

Date: 2026-10-22 UTC

## Bound identity and snapshot

- Host: `newslab-server243`; uid `1000090`.
- Mount: `/mnt/disk1` -> `/dev/sda1`, ext4, `rw,relatime`.
- Available bytes at preflight: `8,647,771,299,840`.
- Task root: `/mnt/disk1/thsxw/unitraj_av2_v1`, device `2049`, owner
  `1000090:1000001`, mode `755`.
- Interpreter:
  `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`.
- Runtime: Python 3.10.22, h5py 3.16.0, HDF5 2.0.0.

No DB, sealed input, conversion, pilot, GPU or training operation was used.

## Synthetic task-owned test

Only `/mnt/disk1/thsxw/unitraj_av2_v1/.gate_f_fs_test_20261022T110858Z`
was created. The live-allocation cap was 16 MiB plus metadata.

Recorded result:

```json
{"allocated_bytes":1048576,"file_bytes":1048576,"fsync":true,"hdf5_image_bytes":10240,"hdf5_readable":true,"max_live_bytes":16777216,"no_clobber":true,"no_clobber_errno":17,"passed":true,"renameat2_noreplace":true,"same_device":true,"statvfs_frsize":4096,"symlink_rejected":true}
```

- Same-device staging/publication: PASS.
- `renameat2(RENAME_NOREPLACE)`: PASS.
- Existing-target no-clobber: PASS (`errno=17`, `EEXIST`).
- File and directory fsync: PASS.
- `st_blocks` allocation accounting: PASS; 1,048,576 logical and allocated bytes.
- Allocation fragment size: 4096 bytes.
- `O_NOFOLLOW` symlink rejection: PASS; target unchanged.
- In-memory HDF5 flush/image, bounded write, close and reopen: PASS; image 10,240 bytes.

The exact test directory was removed after all checks passed; post-cleanup existence
was false.

## Updated Gate F conclusion

`SERVER_FILESYSTEM_VALIDATION_PENDING` is closed. The adapter's filesystem and
HDF5 hard-limit mechanism has direct evidence on the target mount and runtime.

Gate F as a whole remains **NOT PASSED** solely because
`STAGE_LEDGER_VALUE_PENDING` remains open. No value may be inserted until the exact
stage lifecycle/co-residency and upper bounds for non-writer temporary H5 data,
checkpoints, action labels and logs are supplied and bound to the same filesystem
snapshot. Existing ZIP/DB bytes may be classified `current_df` only if confirmed
present at that snapshot and not rebuilt or copied later.
