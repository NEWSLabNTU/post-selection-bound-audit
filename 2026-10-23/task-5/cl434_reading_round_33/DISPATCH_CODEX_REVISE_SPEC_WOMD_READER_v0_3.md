# Dispatch: reader specification v0.3 — the three remaining dispositions (to the Codex session that wrote `SPEC_WOMD_READER_v0_2.md`)

Written 2026-11-20 21:51 (UTC+08:00) by the reviewer. Send after that session has delivered v0.2 with its change log and report. Do not use the workflow skill, sub-agents or multi-agent orchestration.

**The lead sending this dispatch constitutes his ruling on Open items 4, 7 and 8 as disposed below.** They were put to two independent consultations (round 33); both chose the same disposition for each. They are fixed before any WOMD evaluation label is read.

---

Rules and sources as in the v0.2 dispatch (`cl433_external_view_round_33\DISPATCH_CODEX_REVISE_SPEC_WOMD_READER_v0_2b.md`, `4631d26e5ab4ddbf1334bb8732ec4fa4994577a0b34f7673e0e4177367e5e06b`). Start from the v0.2 you delivered; state its SHA-256 in the report. Do not read the consultation packet or its answers; everything needed is below.

Write each disposition into the specification as a binding rule, with the affected quantity rows completed (this closes review findings 20, 13 and 12), and move it from "Open" to the dispositions section. Change nothing else. After this revision "Open" must be empty; if it is not, say why.

**Open 8 → categorical W2 forecasts are not given a binary score.** Applies to P9 and to the first item of each of P10, P11, P12.
- Output for each: the observed W2 category (state A / state C or D / anything else), evaluated on the pooled W2 with the 98.33% band as addendum line 489 prescribes; the three stated probabilities; the field `not scored: categorical forecast`. No hit, no miss.
- If W2's state is NA: `not applicable` for all four, with no category marked; never "anything else" (addendum line 396).
- The second and third items of P10–P12 are binary and are scored as registered, each on its own event and its own required quantities.
- The forecast report counts **items**, not forecasts: 17 binary items (P1–P8 and P13–P15, one each; two each in P10–P12) with the numbers of hits, misses and not-applicable (P13 and P14 keep their registered "depends on level, not scored" and "not scored: band unavailable" outcomes as separate labels); 4 categorical items listed separately. No hit rate is printed.

**Open 7 → the ten forecasts of `WOMD_PREDICTIONS_v1_0.md` on incomplete support.** For each forecast, in this order:
1. The applicable set is the seeds, pairs or directions all of whose seeds passed the usability gate.
2. If any applicable instance has a defined value outside the interval (end points are inside; unrounded values): `miss`, listing the instance and value. This holds whatever else is missing.
3. Otherwise, if the applicable set is empty: `not applicable: no applicable instance`.
4. Otherwise, if any applicable instance's required value is undefined (the registered formula returns no finite real number): `not applicable: undefined value`, naming the instance.
5. Otherwise: `hit`.
- The tally keeps ten as the denominator: `h hit, m missed, k not scorable` with h + m + k = 10, the numbers of passing seeds and applicable pairs/directions, each miss with its instance and value, each not-scorable entry with its reason. No hit rate is printed.

**Open 4 → the signed annotation grade.** For each side and each passing seed the signed grade takes exactly one of three values:
- `criterion met; two-tail veto not registered; grade not assigned` — when the registered numerical criterion holds (distance-rank-matched signed quantity: 95% interval lower end strictly above 0.5 and point value ≥ 0.55, with at least 150 usable windows);
- `no signal` — whole interval within [0.47, 0.53], end points included;
- `cannot judge` — everything else, fewer than 150 usable windows, or a required quantity or interval not computable (state which).
- No two-tail rule is computed. The signed and absolute quantities with their intervals and the registered magnitude-only grade are reported as before. No sentence template "swapping in is beneficial" or "larger influence" is emitted for a case in the first value.

Outputs, in `cl430_womd_reader_spec\out\`: `SPEC_WOMD_READER_v0_3.md`; `CHANGES_SPEC_WOMD_READER_v0_2_to_v0_3.md` (v0.2 line, before, after, for every change; a closing statement that a full-text comparison shows no other difference, with the command); `REPORT_SPEC_WOMD_READER_v0_3.md` (the SHA-256 of v0.2 and of the three new files; whether "Open" is empty; anything you could not write as specified). Reply with the SHA-256 values and whether "Open" is empty.
