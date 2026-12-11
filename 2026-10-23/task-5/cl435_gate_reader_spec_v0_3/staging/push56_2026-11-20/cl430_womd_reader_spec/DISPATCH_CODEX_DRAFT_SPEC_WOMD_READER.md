# Dispatch: draft the specification of the WOMD single-read evaluation reader (to a fresh Codex session)

Written 2026-11-20 20:26 (UTC+08:00) by the reviewer. Open a fresh Codex session. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

## What this is for

The WOMD registration and its addendum 04 are frozen. The evaluation labels of each of the three seeds will be read **once**, by one program, and every registered number of the WOMD replication comes out of that one read. A failed or wrong run cannot be repeated. The program is assembled from pieces written at different times (listed below), plus pieces not yet written. Before any of it is implemented or frozen, we need one document that says exactly what the program computes, from which inputs, in which order, what it may write, and how each quantity is checked without labels.

You write that document. You write no code and run nothing.

This is a scientific document: an error in it changes a registered number or what is read from the labels. Write for a careful implementer who has none of our context.

## Rules

Offline, on files of `D:\Codex\2026-10-23\task-5\` only. Connect to no server. Open no WOMD evaluation label, prediction shard, per-window or per-scene result, split-list entry, nuPlan held-out or sealed data, and no training-side table or sealed array. Reports and specifications that state such results only as aggregates already delivered are fine to read. Write only the output files named below. Check each SHA-256 given here first and stop if one differs; record the SHA-256 of every other file you rely on.

## Sources

Governing (in this order when they differ; if they differ on a rule, do not choose: list the conflict):

1. `cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md` — `73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff`
2. `cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` — `9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313`, and its earlier addenda as cited by addendum 04
3. `cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md` — `ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504`
4. `cl418_execution_amendments_cl306_cl308\out\AMENDMENT_01_SPEC_CL306_v0_2.md` — `ae30fa22241124d7ca45517253cb4a0915619d06fb91c0f78e8d13b0937d7f6e`, with `cl306_womd_wrapper_port_and_window_order\SPEC_CL306_v0_2.md` — `0bc77729cd21eeb438cda8ba6f5c9e86e7cf022a91427f992a8d33b65e7bf863`
5. `cl418_execution_amendments_cl306_cl308\out\AMENDMENT_01_SPEC_CL308_v0_2.md` — `0c21f6edbf78059b64a7e0426b07537a1399cc61d28c9209bbe45805b53e9737`, with `cl308_womd_noise_controls_presealing\SPEC_CL308_v0_2.md` — `5e17c74b63200563d022682f3b3bcd22d02fe2ac136e584b7d89c6e81d43c88b`
6. `cl425_womd_rulings_1825_predictions_push54\WOMD_PREDICTIONS_v1_0.md` — `b6eab35c5d4b857a65be6e6bc0708a3e1bd357662a614754d5e78efc13bd95fd`

Existing pieces to inventory (specifications, code-freeze records and reports; find the exact files in these folders and record their SHA-256): `cl279_womd_analysis_port\` (F0 features, folds, C / CG / S(F0) analysis code); `cl298_womd_one_forward_port\` (N6, N1–N5, S_donor, M1, M2, N6-1se; code freeze v3); `cl307_womd_independent_recomputation\` (independent recomputation; its verdict limits what it certifies); `cl306_…\` and `cl308_…\` as above; `cl268_womd_training_ego_bias\` (sealed training-side arrays); `cl429_womd_train_tables\PROMPT_CL429_womd_train_tables.md` (the dispatch that computes the C-train table and the item-12b training table; its outputs are inputs to the reader and you do not open them); `cl250_*` (evaluation inputs, ledgers and the frames 21–50 eligibility ruling of 2026-11-17 23:26).

## Constraints the specification must enforce

These come from addendum 04 section 8; quote the governing sentence beside each.

1. One label read per seed; the labels stay in that process's memory; every registered score and descriptive quantity of that seed is computed from that one copy.
2. In each seed's read, the eligibility filter (ego valid on frames 21–50) is applied first and fixes the final evaluation window set and its ordinals; everything else follows.
3. Cross-seed quantities, including step 1a (T′, S′), read no labels: they use only what the per-seed processes wrote, and only the kinds of content section 8 item 4 allows. State the allowed and the forbidden output classes as a closed list and map every file the reader writes to one class.
4. The label run happens once. On any failure it stops; no code change and no rerun. So every condition that can be checked without labels must be checked before the labels are opened; list them as a preflight with an explicit order.
5. The reader refuses to start unless the release evidence of section 8 item 9 step 5 is present and verified. List that evidence item by item.
6. Before the code freeze the whole entry is run end to end once on stand-in labels. Specify the stand-in: how it is made without any real label, what it must exercise (every arm, endpoint, band, missing-input branch, the two-usable-seeds case, the step 1a branches), and what is compared with what.
7. Nothing in the specification may add, drop or alter an arm, endpoint, criterion, interval level, threshold, random stream, aggregation unit, reading or sentence. Where the frozen texts leave an implementer a choice that changes a number, do not fill it in: list it under "Open".

## What to deliver

Write to `D:\Codex\2026-10-23\task-5\cl430_womd_reader_spec\out\` (create the folder):

1. `SPEC_WOMD_READER_v0_1.md`, in English, with:
   - **Quantity table.** One row per registered output of the reader (frozen items 1–8, addendum items 9–15 including 12a, 12b evaluation side, step 1a, the predictions P1–P15 and the ten of `WOMD_PREDICTIONS`, usability gate, companion bands): definition by `file:line`; population and aggregation unit; inputs; random stream and draw range; band level; missing-input rule; the existing piece that computes it, or "to write"; the label-free check that covers it.
   - **Order of operations** for the per-seed process and for the cross-seed step, as numbered steps.
   - **Inputs and identities**: every file the reader consumes, with how its identity is bound (SHA, manifest, receipt).
   - **Outputs**: every file written, its class under constraint 3, and who may read it when.
   - **Preflight**, **release evidence**, **stand-in end-to-end run**, **failure handling**.
   - **Inventory**: for each existing piece, what it implements, at which frozen version, what was verified about it and by which record, and what of the current frozen rules it does not yet implement.
   - **To write**: the missing pieces as a list (item 12 code, step 1a implementation, the unified entry, the third seed's 36-column feature table, anything else you find), each with the clauses that define it.
   - **Open**: conflicts between sources and choices the frozen texts leave open, each with `file:line` on both sides. Do not resolve them.
2. `NOTES_FOR_REVIEWER_WOMD_READER.md`: what you could not establish from the files, and the five places where you think an implementer is most likely to compute a different number from the registered one.

Print in your reply only the two SHA-256 values, the count of rows in the quantity table, and the "Open" list. No style commentary, no proposed extra safeguards, no tests beyond those constraint 6 calls for.
