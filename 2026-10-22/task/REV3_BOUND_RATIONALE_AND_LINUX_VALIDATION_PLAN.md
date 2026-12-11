# Rev3 physical bound rationale and evidence boundary

This note supplements, but does not modify, the read-only rev3 review snapshot.

## Why 122 GB

- The 120,000,000,000-byte value is the existing logical Gate S envelope:
  15 recordings × 8,000,000,000 bytes.
- The additional 2,000,000,000 bytes is a **new candidate engineering margin**
  for filesystem allocation rounding, directories, coordinator state, atomic
  replacement and retained failure residue under the writer root.
- It is not a frozen research parameter, not mechanically derived from scenario
  count, and not an empirical prediction of real conversion overhead.
- Its defensible property is enforcement: if the full writer-root physical
  allocation reaches 122,000,000,000 bytes, execution stops without dropping or
  silently changing samples. Whether 2 GB is operationally sufficient still
  requires review and a bounded Linux validation; the cap can be revised only as
  an explicit reviewed candidate configuration change.

## How the cap covers mutations

The rev3 coordinator measures the allocation of every file and directory below
the exact writer root. Before a persistent mutation it reserves:

`4 TB reserve + max(0, 122 GB - current writer-root allocation)`.

This preflight is performed before writer-root bootstrap, `.staging`/`published`
creation, coordinator temp-state creation, recording staging creation, every
artifact and final commit. Artifact and state mutations are followed by a
whole-root allocation assertion. Newly created nested directory entries and the
direct artifact parent are fsynced. Therefore directory growth consumes the same
122 GB cap rather than a guessed directory count.

Atomic state replacement uses one fixed `budget_state.next.tmp`. Its simultaneous
old/new allocation is inside the root cap. If replacement fails, that one temp file
remains counted and blocks later writes/startup pending explicit review; repeated
attempts cannot create unbounded UUID temp files. Recording crash residue stays
inside `.staging`, remains counted by the root walk and retains its reservation.
The runtime never deletes either class automatically.

The bound is deliberately fail-closed. It does not prove that arbitrary code which
writes outside the reviewed root is bounded. The reviewed ScenarioNet entry avoids
an output path, subprocesses and multiprocessing, so the zero non-writer remainder
claim is limited to that exact hash-bound single-process entry.

## Current evidence boundary

Rev3 itself has run only in Windows synthetic tests. Those tests cover complete
physical-cap preflight arithmetic, many-small-file counterexamples, fixed-temp
replace failure, unknown-root recovery stops, nested-parent fsync call ordering,
the patched ScenarioNet public entry and real loader path construction.

The archived Linux evidence predates rev3 and proves only the relevant platform
primitives on `/mnt/disk1`: ext4 allocation observation, symlink rejection,
same-filesystem no-clobber rename, fsync availability and HDF5 flush/close. It does
not prove the rev3 coordinator, fixed-temp recovery or complete preflight mechanism
on the real server. No claim should conflate those old primitive checks with an
end-to-end rev3 Linux pass.

## Prepared bounded Linux validation (not yet executed)

After independent review confirms the mechanism and exact hashes, the existing
Windows SSH route can run a synthetic-only validation in a fresh dedicated
`.gate_f_fs_test_<UTC>` directory on `/mnt/disk1`, subject to the existing formal
approval path. Maximum payload remains 16 MiB plus small metadata. The validation
would:

1. verify the deployed candidate hashes before import;
2. exercise writer-root bootstrap and exact free-space threshold rejection;
3. publish many small synthetic files through the rev3 transaction;
4. inject a state replace failure and verify exactly one fixed residue and blocked
   restart;
5. verify nested directory/file fsync and no-clobber publication behavior;
6. verify actual `st_blocks` root allocation never exceeds the configured small
   test cap;
7. retain evidence on failure; otherwise remove only the exact named test directory
   under the previously authorized cleanup scope.

It will not import or open a real DB, read confirmation/sealed data, convert a
recording, run a pilot, use GPU resources, train, install dependencies, modify the
server repository or change security configuration.

## Remaining acceptance items

Formal acceptance requires more than approving “122 GB”:

1. independent confirmation that the rev3 execution mechanism has no uncovered
   persistent write path;
2. agreement on the 122 GB candidate cap and its stop/recovery semantics;
3. bounded Linux rev3 validation of the exact reviewed hashes;
4. reviewed deployment/binding of those hashes into the formal environment;
5. a separate explicit pilot authorization, which Gate F acceptance does not grant.
