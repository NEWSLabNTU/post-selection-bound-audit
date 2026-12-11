# Dispatch: one independent review of the WOMD single-read reader specification v0.1 (to a fresh Codex session)

Written 2026-11-20 21:13 (UTC+08:00) by the reviewer. Open a fresh Codex session that did not draft this specification, the CL306/CL308 amendments or WOMD addendum 04. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

The WOMD evaluation labels of each seed are read once; a wrong or failed run cannot be repeated. The specification under review says what that one program computes. It will be implemented as written. Review it once, for scientific errors only.

## What counts as a finding

Report only what would, if implemented as written, compute a registered value, band, state, forecast score or sentence differently from the frozen texts; read from the labels something the frozen texts do not allow, or fail to read something they require; write a forbidden kind of content; leave a registered output without a row; or let two careful implementers obtain different results. Give each as MUST, with the specification `line`, the governing `file:line`, and the smallest rewording.

Do not report style, layout, file naming, engineering preferences, missing tests, or safeguards you would add. Do not propose new checks. If a section has no such finding, say so in one line.

## Rules

Offline, on files of `D:\Codex\2026-10-23\task-5\` only. Connect to no server; run no study code. Open no WOMD evaluation label, prediction shard, per-window or per-scene result, split-list entry, nuPlan held-out or sealed data, training-side table or sealed array. Write only your output file. Check each SHA-256 first and stop if one differs.

## Inputs

- `cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_1.md` — `0c9c666607074573f75f01fec0055aaafc0deccbb097073ab9003b68bbe1fdae`
- `cl430_womd_reader_spec\out\NOTES_FOR_REVIEWER_WOMD_READER.md` — `946090f0e0f28ae1454b8f03ac666771a5ab23d0e962de3a033928f63e9a8ca2`
- The sources: every file in the specification's "Source register" (its last section), each with the SHA-256 printed there. The governing ones are `cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md` (`73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff`), `cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` (`9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313`), the noise-controls addendum 03, the two execution amendments with their specifications, and `WOMD_PREDICTIONS_v1_0.md`.
- `cl429_womd_train_tables\REPORT_CL429.md` — `1f78562d9fb03c0a5535388139529d04da723fbdbcffa8571b2fe01fc0cdce55` (delivered after the specification was written: the C-train and item-12b training tables now exist; the report contains counts and hashes only).

## What to check

The reviewer has read and checked against the sources: the binding rules, inputs, preflight, order of operations, output classes, stand-in section, inventory, failure handling and the Open list. The reviewer has **not** read the calculation contracts (specification lines 65–123) or the quantity table (lines 125–397). Spend your effort there.

1. **Quantity table, every row.** Against the cited `file:line`: definition, population and aggregation unit, inputs, random stream and draw range, band level, missing-input rule. Report each row that differs from its source. Then the reverse direction: list every registered output of the frozen registration (items 1–8), addendum 04 (items 9–15, step 1a, P1–P15, usability gate, Δ_W, companion bands, literal sentences) and the ten forecasts of `WOMD_PREDICTIONS_v1_0.md` that has **no** row.
2. **Calculation contracts.** Each contract against its source; in particular: the shared 20,000-row matrix and its 2,000-row prefix; which quantities use which draws and which percentile rule; pooling within scene before resampling; T′, S′ and H̄′/H̄ with their denominators; C-train and C-eval application including the 0.5 m/s rule and the fold exclusions; the order "score the menu without the recipient's truth, then realise".
3. **Labels read.** Is anything read from the labels beyond what addendum 04 section 8 and the base registration allow, or anything required left unread? Include the future-validity check on the nine native-failure candidates.
4. **Outputs.** Does any file in "Files written" carry content outside the closed list of addendum 04 section 8 item 4?
5. **The nine Open items.** For each: is it a real gap or conflict, or do the frozen texts already answer it? If they answer it, quote the sentence. If not, state the options and what each changes, without recommending beyond what the sources support. Three need tracing:
   - **Open 1** (boundary swap when L = 0). Trace how the nuPlan registered analysis and the WOMD probe actually aggregated this quantity when it was missing: follow `cl197_womd_probe_stage1\bound_tools\cl152_desc.py:265–272` through `score_and_analyze.py` and `statistics_core.py` to the reported mean, and find the nuPlan registration sentence that `PROMPT_CL197_womd_probe_stage1.md:57` refers to ("按 nuPlan 的登记处理"). Report what each source literally does.
   - **Open 5** (where the training high-speed mean T comes from). With `REPORT_CL429.md` now delivered: does its 12b table contain exactly the quantity addendum line 478 calls T (training set, ≥ 5 m/s stratum, Top-1 e_x at 3 s, record-equal mean) with its count? Would taking T from that table give the same number as computing it in the seed process from the same records?
   - **Open 9** (per-window wrapper diagnostics). For each field of the legacy per-window files the wrappers consume, say whether it is a deterministic function of content the closed list already allows on disk.
6. **Anything the frozen texts require of the reader that the specification does not supply.**

## Output

Write `D:\Codex\2026-10-23\task-5\cl430_womd_reader_spec\REVIEW_SPEC_WOMD_READER_v0_1.md`, then print it in your reply with its SHA-256: the MUST findings in order of specification line; the list of registered outputs without a row; one paragraph per Open item; what you did not check; and a last line "Ready to gate: 0 MUST" or "Edits required: N MUST".
