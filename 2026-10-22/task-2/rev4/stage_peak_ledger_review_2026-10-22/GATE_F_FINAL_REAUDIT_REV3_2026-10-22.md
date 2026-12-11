# Gate F rev3 re-audit after independent counterexamples

## What rev2 got wrong

Rev2 inferred 14 scenario files and 19 total files from the 8 GB recording cap and
512 MiB per-file cap. That inference was false: small pickles can produce many more
files, so its 8,000,077,805-byte per-recording allocation envelope and fixed
directory count were not proofs. Rev2 also reserved only logical remaining bytes
plus the current file's rounding slack, used unbounded UUID state temp names after
replace failures, and did not fsync each nested parent directory. The rev2 PASS
statement is superseded.

## Rev3 controls

Rev3 replaces file/directory-count arithmetic with an explicit
`writer_allocation_hard_limit_bytes = 122,000,000,000` over the entire writer root.
This includes published files, active staging, retained failure residue, every
directory, coordinator state, lock and state-replacement temp. It is a new candidate
engineering hard limit, not a frozen scientific parameter or an empirical size
claim. Crossing it raises a hard stop; scenarios are never silently truncated or
dropped. The separate logical cap remains 15 × 8 GB = 120 GB.

Every preflight now requires current free space to cover the 4 TB reserve plus the
entire remaining portion of the 122 GB physical cap. This occurs before writer-root
creation, staging/published directory creation, state temp creation, recording
staging creation, each artifact and final commit. After mutations the whole-root
allocation is checked again. Against the archived `/mnt/disk1` snapshot, the
conservative empty-stage requirement is 4,122,000,000,000 bytes and residual is
4,525,771,299,840 bytes. Existing files remain already reflected in `df`.

Coordinator replacement uses exactly `budget_state.next.tmp` under the existing
single lock. A failed replace leaves one known, counted residue. Further writes and
startup fail closed until that exact file is explicitly reviewed and removed; no
automatic deletion occurs. Unknown writer-root entries also fail startup. Artifact
creation fsyncs every newly created parent entry and fsyncs the direct parent after
the file fsync; manifest writes/rewrite do the same before publication.

## ScenarioNet scope and loader semantics

The hash-bound upstream `scenarionet/converter/utils.py` remains
`1598ce9071293a5f588280bfb4dd0f087b6a4e7df0b840f2b88261410910c29a`.
`SCENARIONET_UTILS_BOUNDED.patch` still applies cleanly and makes both old `_tmp` /
direct-pickle bodies unreachable. The bounded entry is deliberately the reviewed
single-worker nuPlan path; it does not claim generalized PG equivalence.
`BOUNDED_WRITER_REV3.patch` and `FORMAT_ADAPTERS_REV3.patch` record the adapter
deltas against the same-hash rev2 copy; the full rev3 files are packaged alongside.

For each upstream export filename `key`, rev3 writes `scenarios/key` and stores
`mapping[key] = "scenarios"`. The synthetic integration test loads exactly as the
real ScenarioNet API does: `dataset_root / mapping[key] / key`, then verifies the
materialized payload and summary metadata. Duplicate export identities hard-stop
instead of reproducing upstream's overwrite behavior; this is an explicit safety
difference, not a scientific selection rule.

## Verification

- Candidate/integration/regression suite: 22 run, 21 pass, 0 fail, 1 Windows
  symlink-privilege skip.
- Rev3 adapter suite: 19 run, 18 pass, 0 fail, 1 Windows symlink skip. One old
  bootstrap assertion was intentionally updated because rev3 now pauses before
  creating any writer directory, rather than leaving an empty `.staging` directory.
- Archived Linux evidence supplies symlink rejection, ext4 allocation observation,
  no-clobber rename, fsync and HDF5 flush/close evidence.
- Candidate upstream patch applicability: PASS.

No real DB, confirmation/sealed data, conversion, pilot, GPU or training was used.
No formal frozen protocol, server repository or scientific anchor was changed.

## Verdict

**Rev3 closes the identified Gate F engineering defects at synthetic-test level,
but formal Gate F remains REVIEW-READY, not user-frozen PASS.** The 122 GB physical
cap and revised adapter/config are new review candidates. They must be independently
accepted and deployed as the exact hashed revision before the gate can be signed.
This verdict is not pilot authorization.
