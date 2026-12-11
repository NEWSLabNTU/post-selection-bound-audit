# Minimal server check package

Run this in the already authenticated shell. It is read-only, needs no sudo, does
not open DB files, and does not enumerate sealed data:

```sh
printf '%s\n' '=== identity ==='; hostname; id -u; \
printf '%s\n' '=== mount ==='; findmnt -T /mnt/disk1 -n -o TARGET,SOURCE,FSTYPE,OPTIONS; \
printf '%s\n' '=== free bytes ==='; df -B1 --output=target,avail /mnt/disk1; \
printf '%s\n' '=== known task root ==='; \
stat -c 'path=%n type=%F dev=%d owner=%u:%g mode=%a' /mnt/disk1/thsxw/unitraj_av2_v1
```

Stop if the known task root is absent, unexpectedly owned, or on a different
filesystem from `/mnt/disk1`.

The separately authorized filesystem semantics test may write only one new
directory: `/mnt/disk1/thsxw/unitraj_av2_v1/.gate_f_fs_test_<UTC timestamp>`.
It uses synthetic bytes only and has a 16 MiB plus metadata live-allocation cap.
It covers same-device staging/publication, `renameat2(RENAME_NOREPLACE)`, fsync,
no-clobber, `st_blocks`, allocation quantum, symlink rejection and synthetic HDF5
flush/close. Cleanup may target only the exact printed test directory, after its
result is saved. On failure, retain it for diagnosis; do not broaden paths or alter
mount/authentication settings.

The original writer-audit authorization covers this narrow task-owned scratch
test. It does not cover DB reads, conversion, pilot, GPU, training, sealed data, or
changes to frozen protocol text.
