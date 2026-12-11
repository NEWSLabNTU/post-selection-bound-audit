# Stage-2 action semantics: synthetic reference report (v0.2)

## Result first

**PASS for the synthetic contract only.** On cloud CPU, the fixed-master-seed
suite validated 2,000 synthetic windows, enumerated 117,134 actions, and checked
33,724 selected actions (all actions when at most 20, otherwise a deterministic
20). All 11 required property groups passed. The focused unit suite also passed
3/3 tests. Exact counts, versions, all derived seeds, invalid-case names, and
per-property check counts are in `TEST_RESULTS.json`.

This is **not UniTraj deployment acceptance** and is not evidence about a real
population, real legality, real preprocessing, or model behavior.

## Implemented semantics

The reference accepts only the schema in `INPUT_SPEC.md`. Delete is specified
by identity: reject empty/nonexistent/ego, remove the row, copy every survivor
in original S0 slot order, and zero/False/None-pad the tail. Swap executes that
same delete and appends one validated external candidate in the final occupied
slot. It does not replace in place, re-rank, sort, or use distance.

The same `_rebuild` function handles no-op compact round trip, delete, and
swap. All six per-object arrays move together. All four window arrays are
copied bitwise. Ego index is recomputed from its identity. Full-history-mask
objects remain ordinary identified action members.

Every action record includes:

* `slot_ids_before` and `slot_ids_after`;
* ordered `{slot_id, old_slot, new_slot}` entries for retained S0 objects;
* ego indices before and after;
* per-slot occupied/history-any/history-last/history-all-masked flags;
* a documented SHA-256 over all ten output arrays.

## Verification coverage

The test runner checks raw dtype, shape, and C-order bytes; it uses no
approximate comparison or invented tolerance.

1. unchanged S0 rebuilt via the common path reproduces all arrays, IDs, and ego
   index bitwise;
2. delete/swap set algebra, survivor order, candidate append, and record mapping;
3. ego deletion rejection, before/after-removal index shifts, and all six ego rows;
4. every occupied row of every object field against its exact S0/candidate source,
   plus bit-exact zero/False padding;
5. all window-level arrays unchanged bitwise;
6. full-mask enumeration, movement on deletion, and per-slot summaries;
7. exact tied synthetic radii without sorting;
8. all brief-listed invalid classes, with additional schema boundary checks;
9. repeat digest/output determinism, deep input snapshots, and output non-aliasing;
10. exact delete and Cartesian swap enumerator counts on every random window;
11. 2,000 independently derived seeds across all required parameter ranges,
    checking every action or a deterministic cap of 20 per window.

The capped selection retains boundary delete/swap actions and, when available,
a full-mask delete, then fills the remaining slots without replacement from a
per-case deterministic RNG. Full enumeration is still used for property 10.

## Harmless API decisions made explicit

The brief does not define a candidate serialization, an array-hash wire format,
window-array dtypes, or ranges for `A/P/Q`. Those choices are documented in
`INPUT_SPEC.md`. It also names tied “distance” values without declaring a
distance array. The fixture therefore uses equal exact radii in the declared
last-position field; the action module never consumes them. The record's
`history_all_masked` means an **occupied** object's history mask is all False;
the generator's designated full-mask cases set both history and future masks
False to avoid ambiguity. None of these choices adds a deployment assertion.

## Deployment binding checklist for D

Before any separate deployment-level acceptance, D must verify at minimum:

1. the authoritative real-pipeline source of each slot identity, including its
   stability through preprocessing;
2. that real S0 is exactly the first `K` from the same ordering and that every
   external candidate is truly outside that truncation with native rank `>=K`;
3. that the center object is not forcibly inserted or separately reordered
   before/after truncation;
4. that post-truncation steps such as `remove_outliers` and
   `masked_attributes` are disabled or explicitly incorporated into the real
   source/mapping contract;
5. the real key inventory, dtypes, shapes, padding bit patterns, mask meaning,
   and identity uniqueness/prefix invariants;
6. the real candidate-row extraction path for every per-object field and the
   real handling of window-level fields;
7. the required persistence/audit representation of identities, mapping, mask
   summary, and digest;
8. real action/legal-set rules, if any, separately from this purely mechanical
   synthetic contract;
9. integration behavior under real coordinate transforms, filtering, map
   selection, batching, model forward passes, and downstream consumers.

Until those checks are performed against authorized deployment materials, this
package remains only an independent synthetic reference.

## Reproduction

Requires Python 3.10+ and NumPy.

```bash
python -m unittest -v
python run_validation.py --windows 2000 --output TEST_RESULTS.json
python fixture_generator.py /tmp/example_fixture   # destination must not exist
python make_archive.py
```

`make_archive.py` normalizes archive order, uid/gid, names, modes, timestamps,
and gzip mtime. `SHA256SUMS.txt` covers package files (except itself), and the
archive has a sibling external `.sha256` file.

