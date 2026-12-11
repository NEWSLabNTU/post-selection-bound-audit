# Gate F rev4 — repaired pre-write checks and remaining physical-bound decision

## Completed repair

Rev4 fixes the rev3 critical counterexample. Before an ordinary artifact is
created, the adapter uses the actual already-serialized byte length, rounds it to
the configured allocation quantum, includes the configured directory-entry delta,
and requires `current_root_allocation + mutation_delta <= cap`. The free-space
check uses the same snapshot and requires free space for the reserve plus the
complete remaining cap. State serialization uses the same interface before
`budget_state.next.tmp`; a rejected artifact/state temp does not exist afterward.

The independent over-cap-file counterexample, a state-temp boundary and a directory
mutation boundary are regression tests. The current rev4 suite ran 28 tests: 27 passed,
0 failed and one Windows symlink test skipped. The adapter suite ran 19 tests:
18 passed, 0 failed and one symlink skip. Fixed state residue, startup rejection,
nested fsync, the patched nuPlan entry and real loader path remain passing.

## What is not proved

A fixed per-directory-entry constant is not a strict ext4 whole-tree proof. The
complete bound depends on the deployed kernel and filesystem features, directory
HTree behavior, extent metadata, bigalloc, ACL/xattr inheritance and transient
allocation. Recursive `st_blocks` also does not account for global journal/inode
table costs. Therefore the formal candidate config now sets
`directory_entry_allocation_upper_bound_bytes` to null and fails closed. The test
value 8192 is synthetic-only and is not proposed as a frozen bound.

The target mount was rechecked read-only: `newslab-server243`, uid 1000090,
`/mnt/disk1` ext4 `rw,relatime`, free 8,646,445,367,296 bytes. The observed mount
options do not show project quota. Uploading the nonpublic rev4 candidate for the
authorized 16 MiB synthetic test was denied by policy before transfer. After the
user's shared-server clarification, a read-only load check found load averages
5.75/6.08/6.10 on 32 CPUs and about 27.7 GB available memory. The single
authorization-based transfer retry was still denied because exporting nonpublic
candidate code required explicit approval. The user subsequently supplied that
approval with an exact project-root boundary. The bounded Linux test then passed:
uploaded hashes matched, exit code was 0, the over-cap artifact was absent, 256
small files allocated 1,085,440 bytes, total live allocation was 1,130,496 bytes,
and state failure left one fixed temp. The result was retrieved and hashed locally;
the exact remote test directory was then deleted and confirmed absent. These are
implementation observations, not a worst-case ext4 metadata proof.

After adding manifest-derived count and path-layout enforcement, the updated exact
hashes were revalidated on Linux. An obsolete three-component test fixture failed
safely; its scene was preserved while a corrected two-component real-layout run
passed separately. Current-hash result SHA-256 is
`34b6b561b962ef3b0a79da76bebb90ae9932bfc7e2c117dc82f2c1960e9b147a`.

## Two finite choices

### A. Preserve a strict whole-tree physical hard cap

Use an administrator-configured task-exclusive ext4 project quota (or equivalent
filesystem-enforced block quota) on the writer root, with the hard charged-block
limit matching the approved physical cap. Application prechecks remain useful for
clear failure messages, but the filesystem quota supplies the race-safe final
enforcement for directory/extent metadata. This requires confirming target kernel
and quota support, enabling/mounting the feature if absent, assigning a project ID,
and obtaining narrowly scoped administrator action. It is not authorized now and
must not be installed or enabled by this task.

Cost: operational/admin work and possible mount-level change. Benefit: retains the
strong physical-cap semantics without reconstructing every ext4 allocation path.

### B. Approve a narrower budget semantic

Keep a strict logical writer limit (120 GB), exact per-artifact serialized-byte
prechecks, bounded state/logical metadata, synchronous post-write `st_blocks`
measurement, per-step live free-space guard and 4 TB reserve. Stop on any observed
allocation anomaly or insufficient live free space. Treat 122 GB only as a
conservative planning reserve, not a filesystem-enforced whole-tree hard cap.

Cost: this is a weaker guarantee; another user can consume shared free space between
checks, and directory/extent allocation is detected after mutation rather than
strictly prevented by a proven worst-case. Benefit: it matches what the current
unprivileged shared filesystem can actually enforce and avoids a new OS-security
mechanism. Source review confirms this is **not equivalent to the currently frozen
WRITER_HARD_LIMIT clauses**: those clauses require a pre-write allocation-aware
gate including flush/close, index, metadata and allocation-quantum effects. Option
B is therefore a substantive protocol downgrade requiring explicit amendment; it
cannot produce a PASS under the current protocol.

## Verdict

Rev4 ordinary-file/state pre-write enforcement is synthetically repaired. Gate F
is **BLOCKED**, not passed. The non-downgrade paths are either A (filesystem quota)
or a reviewed finite-layout proof profile for the exact target ext4/kernel. B is
available only as an explicitly approved protocol amendment, not as an equivalent
interpretation. Rev4 Linux synthetic execution is now complete, but it does not
close the directory/extent worst-case proof gap. Neither choice grants pilot
authorization.
