# Dispatch: revise the WOMD single-read reader specification to v0.2 (to the Codex session that wrote `SPEC_WOMD_READER_v0_1.md`)

Written 2026-11-20 21:31 (UTC+08:00) by the reviewer. Do not use the workflow skill, sub-agents or multi-agent orchestration.

**The lead sending this dispatch constitutes his ruling on the nine Open items as disposed in section 2.** They are dispositions of gaps in frozen texts, made before any WOMD evaluation label is read.

---

## Rules

As in the drafting dispatch (`cl430_womd_reader_spec\DISPATCH_CODEX_DRAFT_SPEC_WOMD_READER.md`, `ad67f93fb7a286a3bfbcb6d9574d260323f0a2324dc87fe82c0cd6b558a664bb`): offline, local files only, no server, no code run, no evaluation label, prediction shard, per-window or per-scene result, split entry, held-out or sealed data, training table or sealed array. Write only the three output files below. Check each SHA-256 first.

## Inputs

- `cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_1.md` — `0c9c666607074573f75f01fec0055aaafc0deccbb097073ab9003b68bbe1fdae`
- `cl430_womd_reader_spec\REVIEW_SPEC_WOMD_READER_v0_1.md` — `a0aff1e0d26642ae6bfe913ffbb529a3da07db63c7a50b7105494ef5c9855714` (independent review: 23 MUST)
- `cl429_womd_train_tables\REPORT_CL429.md` — `1f78562d9fb03c0a5535388139529d04da723fbdbcffa8571b2fe01fc0cdce55`
- the source register of v0.1, unchanged.

## 1. Apply the review

Apply all 23 MUST findings with the reviewer's wording or an equivalent that binds the same computation, and the review's section "Registered outputs without a row" (add the missing rows). Where a finding refers to an Open item (5, 12, 13, 15, 16, 20, 21, 23), apply it with the disposition in section 2. If you believe a finding is wrong against the sources, do not apply it: list it in the report with both `file:line` citations. Change nothing else.

The reviewer of this dispatch verified against the sources findings 1, 2, 3, 4, 6, 7, 9, 15, 17, 18, 19, 21 and 22; the others are taken on the review's citations, so check their citations as you apply them.

## 2. Dispositions of the nine Open items

Write each into the specification as a binding rule, citing this dispatch and the sentence quoted, and move it from "Open" to "Documented changes of scope and precedence" (or a new section "Dispositions of 2026-11-20"). The principle throughout: where a frozen text is silent, no new decision rule is invented after the freeze; the reader reports the facts and marks the item unscored.

1. **Boundary swap without both endpoints (incl. L = 0): excluded and counted.** Signed D and |D| are used only where CL152 identifies both endpoints; otherwise missing; the mean and every frozen draw use defined scenes; exclusions are counted. Sources: nuPlan registration, `REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:281` "L_w = 0 的窗口无定义，单独计数"; `cl152_desc.py:265–272`; `statistics_core.py:103–119`. The general zero-extension sentence (`PROMPT_CL197…:57`) does not apply to this quantity.
2. **Bands of H/E and Hcomb/E: as CL197 implements them.** Ordinary `numpy.quantile` over the 2,000 quotients (`statistics_core.py:121–124`); a non-finite draw makes that band NA while a finite point stays. Source: addendum line 209 "冻结版第 1–8 项的带……照 CL197 的实现……本稿不改它们"; its paraphrase "忽略缺失值的分位数" describes the other rows of `statistics_core.bootstrap` and does not change these two.
3. **No WOMD/nuPlan native-error ratio in the formal run.** The reader computes each seed's native error and the registered CV gate only. Source: registration line 79 "与 nuPlan 的比较只并列报告，不设判读线"; line 66 specifies the gate. The probe's ratio (`PROMPT_CL197…:32`) was a diagnostic for nuPlan-trained models applied zero-shot and has no bound reference for seed 20261006.
4. **Signed annotation grade: no two-tail veto rule is invented.** The reader reports the signed and absolute matched quantities with their intervals and the magnitude-only grade as registered (registration lines 74–76). If the numerical positive criterion of the signed grade is met, the signed grade field is `positive criterion met; two-tail veto not registered; grade not assigned`. Otherwise the signed grade follows the registered rule.
5. **T is read from the CL429 table.** For each seed: `TABLE_12B_<seed>.json`, `top1_e → P3 = high → t30`, fields `mean` and `n` (n = 19,468), bound by `TABLES_SHA256SUMS.txt`. The sealed per-record array is not a reader input. E is computed in the seed process; the cross-seed handoff carries the two means and the cell counts as addendum line 478 says. Line 478's phrase that both are computed "在该种子的进程内存里" predates the ruling of 2026-11-20 12:54 (addendum section 8 item 3) that the training tables are computed by a separate post-freeze dispatch; same records, same definition, same number.
6. **P3 with a small cell: NA.** With at least two passing seeds, any passing seed's high-speed evaluation or training cell empty or with ≤ 4 units gives the direction reading and P3 the result NA, with counts (addendum line 479). With fewer than two passing seeds the forecast is "不适用" (lines 396–397).
7. **The ten forecasts on incomplete support.** A forecast with at least one applicable instance out of range is a miss. Otherwise, if it has no applicable instance or any required point of an applicable instance is undefined, it is "不适用": not a hit, not a miss. All ten entries stay visible; the tally is reported as hits and misses among the scored entries plus the count of "不适用" with reasons. By analogy with addendum line 396 ("终点或所需的量为 NA 时，相关预测记"不适用"，不算作…命中").
8. **Three-category W2 forecasts (P9 and the first component of P10–P12): no binary hit is assigned.** The reader records the observed W2 category, the three event indicators, and the probability each forecaster assigned to the observed category; the field for hit/miss is `not scored: categorical forecast`. An undefined W2 state gives "不适用" and is never counted as "其余". The second and third components of P10–P12 are scored as binary events as registered. This departs from addendum line 489 ("只判命中或不中") for these four entries only because that line gives no event to score; it is to be disclosed with the forecasts.
9. **Legacy per-window wrapper diagnostics: in memory only.** Persist only the enumerated content classes of addendum section 8 item 4. Per-window R², rank correlations and decomposition terms are recomputed in the joint consumer's memory from the permitted keys and ADE/gain scalars and are not written to disk (review finding 23).

## 3. Outputs (in `cl430_womd_reader_spec\out\`)

- `SPEC_WOMD_READER_v0_2.md`
- `CHANGES_SPEC_WOMD_READER_v0_1_to_v0_2.md`: one entry per MUST finding and per disposition, with the v0.1 line, before and after; a closing statement that a full-text comparison shows no other difference, with the command used.
- `REPORT_SPEC_WOMD_READER_v0_2.md`: findings you did not apply and why; anything still open; the SHA-256 of the three files.

Reply with the three SHA-256 values, the count of quantity rows, and the list of findings not applied (or "all 23 applied").
