# SUPERSEDED — Gate F rev2 re-audit (do not use for acceptance)

Independent review found invalid file-count/allocation assumptions and incomplete
preflight/recovery/fsync behavior. See the rev3 re-audit and rev3 test results.

# Gate F rev2 final re-audit — ScenarioNet bounded call chain

## Bound execution chain

The reviewed upstream file is `scenarionet/converter/utils.py`, SHA-256
`1598ce9071293a5f588280bfb4dd0f087b6a4e7df0b840f2b88261410910c29a`.
`SCENARIONET_UTILS_BOUNDED.patch` applies cleanly to that file and changes both
public writer entries to return through `scenarionet_bounded_integration` before
the legacy body. Therefore the old `<output>_tmp`, `pickle.dump`, multiprocessing
pool, merge and overwrite/removal paths remain in the vendored source for review
but are unreachable through either patched entry.

`run_scenarionet_converter_recording` is the candidate operational entry. It
creates the recording reservation, writes the bounded audit artifact, invokes the
real ScenarioNet conversion sequence through the patched public entry, commits,
and checks the whole writer-root allocation. It passes no `output_path`, allows
one worker only, and exposes no shell or subprocess surface. The sequence retains
`preprocess`, `convert_func`, `ScenarioDescription.update_summaries`, `to_dict`,
`sanity_check`, and exact upstream export identities. A synthetic integration test
loads and invokes the patched upstream public function itself; equivalence tests
verify the resulting scenario payloads and summary/mapping keys. The physical
layout intentionally differs: numbered files live under `scenarios/`, and bounded
manifests/audit evidence are added. This is an engineering publication change,
not a scientific selection or conversion-rule change.

## Limits and provenance

The 15-recording count, 8,000,000,000-byte per-recording file cap, 900 GB later
full-build ceiling, 4 TB reserve, and component caps are bound to the referenced
candidate/frozen inputs. The 8 MiB audit-log limit and 8 MiB coordinator-state
limit are **new candidate engineering choices** set equal to the existing manifest
cap; they are not represented as previously frozen research parameters. The
270,336-byte directory allowance is likewise a new mechanical allowance: 33 fixed
directories times two 4096-byte blocks.

At most 14 scenario files fit after the fixed audit, summary, mapping and manifest
reservations. Adding those five fixed physical files gives 19 files. The allocation
envelope is consequently `8,000,000,000 + 19 * 4,095 = 8,000,077,805` bytes per
recording. It is deliberately not block-aligned: it is a conservative arithmetic
upper envelope for at most 19 independently rounded files. The adapter also checks
each actual allocation against `round_up(file_cap, 4096)` and the runtime checks
the actual entire writer-root allocation against the stage peak; an allocation
model mismatch stops execution rather than being ignored.

Fifteen retained recording envelopes total 120,001,167,075 bytes. Atomic control
state replacement contributes 16,781,312 bytes and fixed directories 270,336,
giving a writer-root peak of 120,018,218,723 bytes. With the 4 TB reserve, required
free space is 4,120,018,218,723 bytes. Against the archived same-filesystem snapshot
of 8,647,771,299,840 bytes free, the residual is 4,527,753,081,117 bytes. Existing
files are already reflected in that `df` and are not deducted twice. Future HDF5,
full-build and training costs are not set to zero; they require separate ledgers.

Failed staging remains reserved and blocks retry. Recovery is finite but explicit:
an operator first archives or removes the exact residue, then calls
`release_reviewed_reservation`; the runtime itself never deletes or moves data,
and the next begin repeats the live free-space check.

## Verification evidence

- Rev2 candidate suite: 16 run, 15 pass, 0 fail, 1 Windows symlink-privilege skip.
- Legacy adapter compatibility in a writable same-hash isolated copy: 19 run,
  18 pass, 0 fail, 1 Windows symlink-privilege skip; HDF5 flush/close tests pass.
- Archived Linux server evidence covers the skipped symlink rejection plus ext4
  4096-byte allocation observation, no-clobber rename, fsync and HDF5 close.
- `git apply --check` against the hash-bound vendor tree: PASS.

No real DB, confirmation/sealed data, conversion, pilot, GPU or training was used.
The formal vendor/server source was not modified.

## Verdict

**Gate F engineering candidate acceptance: PASS, subject to review/freeze and
deployment of this exact hash-bound patch/config.** The former call-chain blocker
is closed in the candidate: the actual ScenarioNet entry is bound and the unbounded
legacy writer is unreachable. This is not yet operationally active because the
patch/config are only local review candidates and have not been approved/frozen or
applied to the formal environment. It is not authorization to run a pilot.
