# CL172 sampler binding

This record is written 2026-11-14 at 11:01 (+08:00). It closes dispatch step 1 and is written **before any store file is opened**. At this point no store file has been opened, listed by content or hashed. The window tables have been read only for their label-free columns `window_id`, `L_w`, `n_occ`, `vehicle_day` and `recording_id`, to count windows by L_w.

## Bound files

| File | SHA-256 |
|---|---|
| `cl172_sampler.py` | `e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08` |
| `tests/test_cl172_sampler.py` | `3df0b1cc93eaf8a3ee10ebec8d95cfd091210f271eeab7fb7c93b258f5738362` |

## What the sampler implements

The sampler implements the frozen registration `9bc95cf8…`, B7 items 2–3 and B8 E-rand. Its inputs are only (model name, window_id, K, L_w, design, m). It never receives a gain, loss or label.

- **Substream.** The key string `20261113|autobot|<window_id>|<design>|<m>` is encoded as UTF-8 and hashed with SHA-256. The first 8 bytes, read big-endian, seed `numpy.random.Generator(PCG64(·))`. The value `<m>` is the cell count after the cap. For E-rand it is the budget value.
- **Numbering.** Row r is o-slot r+1. Column c follows the native candidate order. The linear index of a cell is r·L_w + c.
- **Cross design.** m = K + L_w − 1. Draw r = rng.integers(K), then c = rng.integers(L_w). The design is row r together with column c.
- **Random-connected design.** m ∈ {K + L_w − 1, 2(K + L_w)}, each capped at K·L_w.
  - Build a spanning tree from the vertex queue of rng.permutation(K + L_w), following the queue rule of B7 item 3.
  - Then add rng.choice(len(R), m − (K + L_w − 1), replace=False) of the unselected cells, taken in ascending linear order.
- **E-rand.** Make 1,000 successive draws of `rng.choice(M_w, m, replace=False)` from the `erand` substream of budget m. This is the primary primitive.
  - Census item AMB-20 notes that B8 does not fix the per-draw primitive. The alternative reading `rng.permutation(M_w)[:m]` (`erand_draws_perm`, same key) is bound here too and is reported as the second reading.
- **Budget grid.** {1, 5, 10, ⌈5%·M_w⌉, ⌈10%·M_w⌉, ⌈25%·M_w⌉}. The ceilings use exact integer arithmetic. The grid is deduplicated and run in ascending order.

## Tests (synthetic window ids and L_w only; no table values exist in them)

There are 6 tests. They cover:
- same input twice gives the same cells, for all three designs and both E-rand primitives;
- the sampled cells, and the spanning tree alone, connect all K + L_w row/column vertices;
- the cell count equals m, and the cells are distinct and in range;
- the m cap: [14, 14] at L = 1, [15, 28] at L = 2, [16, 34] at L = 3, and the key uses the capped m;
- grid deduplication with integer ceilings;
- the substream seed matches an independent SHA-256 computation;
- the cross design is exactly one row plus one column.

| Where | numpy / Python | Result | Golden fixture (`golden_fixture()`) |
|---|---|---|---|
| Local (Windows) | numpy 2.0.2 / Python 3.9.13 | 6 / 6 OK | `01bb7b1468e5c3cde8ccc00ab90b3c89b06da1260f8cf8d7ed136490d64df9e0` |
| 241, `/home/thsxw/cl131/cl172_additivity/sampler/` (ssh_log #148) | numpy 2.2.6 / Python 3.10.22 | 6 / 6 OK | `01bb7b1468e5c3cde8ccc00ab90b3c89b06da1260f8cf8d7ed136490d64df9e0` |

The golden fixture hashes the sampled cells and the first 20 E-rand draws of both primitives, for two synthetic window ids and eight L_w values. It is the same on both machines. Both seeds are run on 241 with this numpy version.

From here on the sampler file is not changed. The run script checks its SHA before every use.
