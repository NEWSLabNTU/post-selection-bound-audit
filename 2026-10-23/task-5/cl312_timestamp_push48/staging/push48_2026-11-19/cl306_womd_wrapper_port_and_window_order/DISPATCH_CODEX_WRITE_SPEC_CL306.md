# Dispatch: draft the specification for the WOMD ports of the two cross-seed wrappers and for the window order (Codex, fresh session)

Paste only the text below the line into a fresh Codex session.

---

Draft a specification, to be executed later by another agent, for (a) running the two frozen cross-seed analyses on WOMD and (b) fixing the order of the final evaluation window set. You write documents only: you do not run anything, connect to any server, or write implementation code. Do not use any workflow skill, sub-agent or multi-agent orchestration. All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 given below first and stop if one differs. Do not open result files (`results\`, `PER_WINDOW*`, `SUMMARY*`, scored tables) except header lines; of reports that contain results read only what you need to learn file layouts, column names and counts. Never read or list WOMD evaluation labels. Where the inputs do not settle a point, do not choose: list it in the notes for the reviewer with the alternatives and what each would change. Cite `file:line` for every claim about existing code or frozen text.

Governing texts (read first):
- `cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` — `9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313`
- `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_7.md` — `aa154de8a9186b124015d4f5fc2851d733e83b99b4ae709f3ae02e9563693836` (draft, not frozen; it names the specification you are writing as a precondition of freezing)
- `cl303_codex_review_addendum04_v0_6\REVIEW_CODEX_ADDENDUM04_v0_6.md` — `afca9f0528c0c4a350f01fe9751c0a1b5b54ca02a74418cd6275ffee9b0a8c72` (its sections "Checked by section" list requirements for this specification; treat them as a checklist to satisfy or to refute with evidence)
- `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` — `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79`, with `NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md` and `NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md`
- `cl197_womd_probe_stage1\PROMPT_CL197_womd_probe_stage1.md` and its four supplements (the definitions the frozen registration cites), and `cl250_womd_eval_ledger_forward\RULINGS_2026-11-17_2326_window_eligibility_deferral.md`

Also read:
- `cl189_cross_seed_wrappers\wrap_cl168.py`, `wrap_cl176.py`, `WRAPPER_BINDING.md`, `PROMPT_CL189_cross_seed_wrappers.md`, `PROMPT_CL189_SUPPLEMENT_01.md`
- the original programs the wrappers call: `cl168_cross_seed_s2_s3\cl168_cross.py` and its prompt; the corresponding program and prompt in `cl176_cross_seed_additivity\`; the description-table program of `cl152_seed2_oracle_descriptives\` that both depend on
- the WOMD side: `cl250_womd_eval_ledger_forward\` (prompts, supplements, `REPORT_CL250_PHASE_B.md` for layouts only, the conversion and ledger scripts), `cl279_womd_analysis_port\SPEC_CL279_v1_1.md` and `port\adapters.py`, and the scoring scripts delivered with `cl197_womd_probe_stage1\`

## What the specification must fix

Part 1, the two wrappers on WOMD (frozen registration section 4 item 7; noise-controls item N2):
1. For each wrapper and for each original program it calls: every input file and every field actually read (transitively, not only what the wrapper dereferences), with `file:line`; which of them exist in the WOMD pipeline as delivered, which must be produced, and by which step.
2. The mapping from the nuPlan identifiers (`vehicle_day`, `recording_id`, `window_id`, city strata) to WOMD (scenario as the only unit; no recording or day level): where each is used for pairing, where for aggregation, where for bootstrap, and what replaces it. The outer aggregation is scenario-equal; the literal selector `day-equal mean` in the tables the wrappers read must have a bound WOMD counterpart in every producer, selector and reconciliation check.
3. What is unchanged: action keys `(a_type, o_slot, i_index)`, ties, abstention, zero extension, undefined-ratio rules, each ledger scored with its own S0, both directions for ordinary seed pairs, only original → perturbed for N2. State for each how the port proves it is unchanged (a back-test on nuPlan against delivered wrapper outputs, where possible without reading labels again: say exactly which delivered files serve as reference).
4. The numeric threshold `m_mm` that `wrap_cl168.py` requires: its source, population, units and reference seed for every ordinary pair and every N2 pair on WOMD, kept distinct from the endpoint threshold Δ_W of the draft; or, if only threshold-independent outputs are needed, name them and show their code paths do not use the classifier. If the frozen texts do not settle this, put it in the notes with alternatives.
5. Order of execution (CL168 tables T3 and T4 exist before CL176 runs), the outputs, their units, and failure behaviour (including CL176's tied-maximum check).
6. Confirm or refute, with lines, that no field consumed is one the draft forbids writing to disk (label coordinates, per-frame error vectors, quantiles of cells with at most 4 units). Staging directories count as disk.
7. How every band the draft requests for cross-seed quantities is obtained from what each seed's process may write (draft section 8 item 4): which per-draw numerators and denominators are stored, keyed how.

Part 2, the window order:
8. One table binding, for every window: scenario_id, cache superset index, the ordinal by UTF-8 byte order of scenario_id on the 5,858-window label-free superset (used only by the random streams of items 9, 10 and 12a), the compact ordinal on the final eligible set, and the bootstrap row. State from the frozen texts and the 23:26 ruling which order defines the compact ordinal that the random streams of frozen items 4, 5 and 8 use (CL197 section 3 C, D, E); if they do not determine it, say so in the notes and give the candidates.
9. Whether the stored superset index order equals the byte order of scenario_id cannot be decided without the data: specify the label-free check that decides it and what the executor does in either case.
10. The bootstrap: one integer matrix from `PCG64(20261115)`, shape (2000, n), bound to the final scenario list, shared by all seeds, contrasts, subgroups and both forecast-scoring levels.

## Output

In `D:\Codex\2026-10-23\task-5\cl306_womd_wrapper_port_and_window_order\`: `SPEC_CL306_v0_1.md`, `BOUND_FILES_CL306.txt` (full-file SHA-256 of everything the specification binds), `NOTES_FOR_REVIEWER_CL306.md`. Do not write an executor brief yet. Reply with the three paths, their SHA-256 and the open items. Do not dispatch anything.
