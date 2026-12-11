# Rev4 finite-layout proof profile — minimum review inputs

Status: `INPUT_PROFILE_ONLY_NOT_A_PROOF`. This document does not change the frozen
protocol and does not authorize execution.

## Already mechanically bounded

| Item | Existing bound/evidence | Use |
|---|---|---|
| Recordings | 15 in the bound Gate S manifest | Maximum recording publications/reservations |
| Logical bytes | 8,000,000,000 per recording; 120,000,000,000 stage | Frozen logical writer envelope |
| Manifest | 8 MiB total reservation, split into 4 MiB payload/final halves | Minimum canonical artifact row is 261 bytes; enforced ceiling is `floor((4,194,304-2)/(261+1)) = 16,008` artifact records |
| Scenario file bytes | Actual pickle bytes exist in memory before write; per-file cap 512 MiB | Ordinary data length is known pre-write |
| Summary/mapping/audit/state | Actual serialized bytes exist in memory before write; component caps exist | Ordinary file length is known pre-write |
| Concurrent transactions | One | No inter-transaction writer race in the candidate |
| Mutable state temp | One fixed `budget_state.next.tmp` | No unbounded UUID residue count |
| Top-level layout | writer root, `.staging`, `published`, state and lock | Fixed base categories |
| ScenarioNet output layout | one recording directory, `scenarios/`, two metadata pickles, two manifests, bounded audit path | Directory depth can be made finite after exact path rules are frozen |

The current implementation constructs the minimum legal canonical `ArtifactRecord`
shape and asserts its 261-byte length. It ignores the positive fixed-manifest base
to remain conservative, charges one comma per row, and hard-stops before artifact
16,009. Audit, summary, mapping and manifest-payload consume four records, so a
ScenarioNet recording can contain at most 16,004 scenario artifacts. Including the
unrecorded final manifest gives at most 16,009 physical files per recording. This is
a mechanical representation ceiling, not a chosen scenario cap; the complete
recording stops rather than truncating samples.

With at most 15 retained/published-or-failed recordings and one active transaction,
the finite layout gives:

- maximum recording directories: 15;
- two subdirectories per recording (`control`, `scenarios`): 30;
- base directories (writer root, `.staging`, `published`): 3;
- maximum total directories under/in the writer root: 48;
- maximum recording files: `15 × 16,009 = 240,135`;
- lock, state and simultaneous fixed state temp: 3;
- maximum total files: 240,138.

The adapter now enforces relative artifact depth ≤2, component UTF-8 bytes ≤255,
relative path UTF-8 bytes ≤511, ScenarioNet export filename bytes ≤255 and staging
recording ID bytes ≤222 (leaving one dot plus a 32-byte token inside NAME_MAX 255).

## Application layout fields still requiring explicit binding

1. Exact allowed directory templates beyond the enforced generic depth/byte caps.
2. Whether non-ASCII export filenames are permitted by the scientific input
   contract; byte length is already enforced regardless.
3. Exact counts for audit, summary, mapping, manifest payload/final, lock, state,
   state temp and failure-residue categories.
4. Whether any ACL, xattr, sparse, reflink, compression or inline-data behavior is
   permitted; otherwise each must be explicitly rejected/disabled for the writer
   root without changing system-wide configuration.

The current candidate already has safe recording/component IDs, a single worker,
no symlink artifacts and a fixed output template, but it does not yet bind every
field above into one reviewed config/hash.

## Target filesystem evidence still required

Read-only metadata from the exact `/mnt/disk1` filesystem and execution kernel:

- `uname -r` and exact ext4 implementation version context;
- filesystem block and cluster size, including whether `bigalloc` is enabled;
- ext4 feature flags relevant to extents, `dir_index`, `large_dir`, `inline_data`,
  metadata checksums and project quota;
- mount options and whether project quota is actually enforced;
- inode size and default/inherited ACL/xattr state on the exact task parent;
- `NAME_MAX` and `PATH_MAX` on the target;
- whether delayed allocation is fully settled by the exact flush/fsync/rename
  sequence before `st_blocks` is used;
- a justified upper bound for regular-file extent metadata and directory/HTree
  growth under the bound artifact count, names and directory templates;
- treatment of transient allocation during atomic replace and rename.

Observed target facts now bound:

- kernel `6.8.0-136-generic`;
- ext-family filesystem, block/fundamental allocation unit 4096;
- `NAME_MAX=255`, `PATH_MAX=4096`;
- task root device 2049, inode allocation reported as 8 × 512 bytes for a 4096-byte
  directory;
- root flags show extents (`e`); mode 755, no default ACL entries reported, and
  `os.listxattr(root)` returned an empty list;
- mount observed as ext4 `rw,relatime`; no project-quota option observed.

Still unavailable without block-device/admin metadata: exact enabled ext4 feature
set (including bigalloc/large_dir/inline-data), cluster size if distinct, inode size,
and a source-backed worst case for extent/HTree/transient metadata on this kernel.
Direct `tune2fs`/block-device probing was not performed and is not authorized.

A 16 MiB synthetic observation may validate implementation behavior and falsify an
incorrect profile, but cannot establish the worst-case bound by itself.

## Acceptance routes

### Route 1: finite-layout application proof

Bind the application fields, collect the target evidence, derive a conservative
per-mutation allocation delta, and enforce it through the rev4 pre-write interface.
Every assumption and source becomes part of the hashed proof profile. If any target
feature or kernel changes, the profile fails closed pending revalidation.

### Route 2: filesystem-enforced project quota

Use a task-exclusive project/block quota to enforce charged blocks for the complete
writer root. Application checks remain for diagnostics and early stopping. This
requires administrator confirmation and likely mount/filesystem configuration;
the observed `rw,relatime` options did not show project quota. It is outside current
authorization.

### Non-equivalent fallback

Strict logical bytes plus post-write `st_blocks` and a live free-space guard is a
weaker protocol. The frozen writer clauses require allocation-aware pre-write
control, so this fallback needs an explicit protocol amendment and cannot be used
to sign the current Gate F.

## Current blocker

No reviewed directory/extent metadata worst-case profile and no filesystem quota
are currently available. Formal config therefore keeps the directory mutation
bound null and fails closed. The exact next decision is whether to authorize the
finite-layout evidence work, request administrator project-quota support, or amend
the protocol to the weaker fallback. Source upload for Linux rev4 synthetic testing
also remains separately unapproved.
