# Acceptance plan, batch 2 item 4 part A (research 11, 2026-12-26)

Tier 1 - if wrong we lose post-hoc description tables; recovered by a new version of the program and a rerun on the same stored records.
Action: run b2_item4_01.py (sha256 28f19751e03c32650f2fc1f207f9ecf5e94b070415ce8cfd9b575a1afc28f356) on 241, read-only on stored records.

Scope: the records-only items of the supplement note (470048...) section 3 and the second note (3c907ee3...) section 3.
Left to part B (needs the speed field or the streams): speed layers (second note item 4), donor-menu action counts
(second note item 2, second half; the donor is first_donor of the speed field, cl259_core.first_donor), representative
curves and the median-displacement action (supplement item 3). Left waiting for the owner: NDPNet and DenseTNT
selection utilities (journal F_statistics). Local test: test_b2_item4_01.py (f636fdc4...), run01 19/19 PASS.

| Property | Check (where) | Must pass | Must fail |
|---|---|---|---|
| Random m-subset bound equals its definition | `rand_m`, selftest against enumeration of all subsets | N = 1, 2, 5, 8; m = 1, 2, 3, 7 | reversed sort (`rand_m_rev`) differs |
| m equal to the replacement count gives H | `window_stats` need, every window | each window | (selftest: m = N case) |
| Floored single action equals m = 1 | `window_stats` need, every window | each window | n/a (identity) |
| Chosen raw gain not above H | `window_stats` need | each S-acting window | selftest: chosen position outside the menu refused |
| In/out means use the chosen outgoing object | `window_stats`, T1 block i = p // l, AutoBot same slot | local test w0: 12.5 and 7.5 | n/a |
| Strong baseline pick uses no gain of the evaluated fold | `pick_by_util` reads stored utilities only | selftest: pick unchanged when the evaluated fold's gains move | `pick_by_all_gains` moves with them |
| Strata add back to the whole by window counts | `recombine` need per cell | each cell, four quantities | one stratum dropped differs |
| W1 + B = S, W4 + B = N6, stored W2 = W1 - W4 (T1) | `t1_cell` need, 1e-3 mm | each seed | local test: stored W2 off by 1 mm stops |
| AutoBot W1 + B, W4 + B equal the totals; H equals the store | `ab_cell` need | each seed | n/a (same checks as deep_sec4_01) |
| Same menus, replaceable sets, folds across seeds; registered draw table | `run` need | each cell | n/a |
| No truth, label, stream, ledger or journal path opened | audit hook; five probes refused; OPEN_CHECK | probes refused, counts 0 | a probe accepted stops the run |
| DenseTNT numbers only in the 0600 file | `Sink` | stdout carries size and SHA-256 | n/a |
