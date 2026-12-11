# Input specification — synthetic Stage-2 action semantics v0.2

## Boundary

This package consumes synthetic NumPy arrays only. It does **not** read deployed
code or configuration, SSH information, real scenes, ledgers, model inputs, or
model outputs. The schema below is an isolated contract for action mechanics;
it is not a claim about a production pipeline.

## Window mapping

The window is a mapping with exactly these keys. Unknown or missing keys are
rejected, so an array cannot silently bypass object/window classification.

| Classification | Key | Shape | dtype |
|---|---|---:|---|
| per-object | `obj_trajs` | `(K, Th, A)` | `float32` |
| per-object | `obj_trajs_mask` | `(K, Th)` | `bool` |
| per-object | `obj_trajs_pos` | `(K, Th, 3)` | `float32` |
| per-object | `obj_trajs_last_pos` | `(K, 3)` | `float32` |
| per-object | `obj_trajs_future_state` | `(K, Tf, 4)` | `float32` |
| per-object | `obj_trajs_future_mask` | `(K, Tf)` | `bool` |
| window-level | `map_polylines` | `(P, Q, 7)` | `float32` |
| window-level | `map_polylines_mask` | `(P, Q)` | `bool` |
| window-level | `center_gt_trajs` | `(Tf, 4)` | `float32` |
| window-level | `center_gt_trajs_mask` | `(Tf,)` | `bool` |
| metadata | `slot_ids` | length `K` | list/tuple |
| metadata | `ego_id` | scalar | hashable, non-`None` |
| metadata | `track_index_to_predict` | scalar | integer, not bool |

`K`, `Th`, `Tf`, and `A` are positive. `P` and `Q` may be zero at the module
level. Occupied identities in `slot_ids` are unique and form a nonempty prefix;
the remaining entries are `None`. Every per-object array row corresponding to
`None` must be bit-exact canonical zero/False. In particular, a float `-0.0`
padding bit pattern is rejected so an unchanged compact round trip can be
bitwise exact. `ego_id` occurs once in the occupied prefix and
`track_index_to_predict` equals that slot; ego need not be in slot 0.

The task brief did not explicitly state dtypes for the four window-level
arrays. This reference uses the natural explicit choice `float32` for numeric
arrays and `bool` for mask arrays, matching the per-object convention. This is
a documented synthetic API choice, not an inferred deployment fact.

## Candidate pool

The pool is a sequence. Each candidate mapping has exactly `candidate_id`,
`rank`, and the six per-object array keys. Each array is one row with the
window's trailing shape and dtype (for example, `(Th, A)` for `obj_trajs`).
Candidate identities are non-`None`, unique within the pool, and absent from
S0. `rank` is an integer at least `K`; ranks need not be consecutive or unique
and are never used to sort. A nonempty pool is accepted only when S0 occupies
all `K` slots.

## Transform and records

One internal rebuild path allocates zero/False arrays and copies source rows:

* no-op round trip: copy all occupied S0 rows in their existing order;
* delete: omit the named occupied non-ego identity, compact survivors, pad;
* swap: perform that deletion and append the named pool candidate to the next
  slot (the final occupied slot).

There is no in-place replacement, sorting, or distance computation. Window
arrays are bitwise copied. Each action record contains before/after IDs,
ordered survivor mappings, old/new ego indices, and a summary for every slot:
history mask has any valid frame, its last frame is valid, and an occupied
object has all history frames masked. An empty slot is marked unoccupied and
not marked as an all-masked *object*.

`output_arrays_sha256` covers the ten arrays in the table's fixed order
(six per-object, then four window-level). For each array it length-frames the
UTF-8 field name, NumPy dtype string, ASCII shape tuple, and C-order raw bytes,
then hashes the concatenation with SHA-256. IDs and ego metadata are recorded
separately rather than being mislabeled as arrays.

## Synthetic generation

`fixture_generator.py` derives each case independently as
`SeedSequence([20261024, case_index])`, converted to one `uint64` seed. Random
validation uses the required ranges: `K=2..33`, `Th=1..21`, `Tf=1..60`, and
candidate count `0..5`. The unmodeled feature width and map dimensions use
compact synthetic ranges `A=1..12`, `P=1..8`, `Q=1..16`.

When candidates exist, S0 is full; otherwise the occupied prefix length is
random in `1..K`. Ego slot and full-mask probability are random. A designated
full-mask row sets both history and future masks False, while its identity and
data rows remain real. Synthetic ties are encoded as equal exact Euclidean
radii in declared `obj_trajs_last_pos` rows; no undeclared distance array or
distance-based behavior is introduced.

`fixtures/example_fixture/` is an on-disk example generated from the same code.
All `.npy` files are non-object arrays loadable with `allow_pickle=False`.

## Explicitly not modeled

No real identity source, preprocessing, coordinate transform, filtering, map
selection, top-K construction, ego insertion/reordering, `remove_outliers`,
`masked_attributes`, legality rule, population inference, model forward pass,
loss, metric, ledger, or deployment integration is modeled.

