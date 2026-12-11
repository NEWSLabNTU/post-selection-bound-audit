# Dispatch: draft the execution specification for the two noise controls on WOMD, up to sealing (Codex, fresh session)

Paste only the text below the line into a fresh Codex session.

---

Draft a specification, to be executed later by another agent, for items 9 and 10 of the draft on WOMD (N1, N1b, N2): everything up to and including the sealing of positive-amplitude predictions. Scoring is out of scope here: on WOMD it happens inside the single label read per seed, which is specified elsewhere. You write documents only: you do not run anything, connect to any server, or write implementation code. Do not use any workflow skill, sub-agent or multi-agent orchestration. All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 given below first and stop if one differs. Do not open result files (`results\`, `PER_WINDOW*`, `SUMMARY*`, scored tables) except header lines; of reports that contain results read only what you need to learn file layouts, column names and counts. Never read or list WOMD evaluation labels. Where the inputs do not settle a point, do not choose: list it in the notes for the reviewer with the alternatives and what each would change. Cite `file:line` for every claim about existing code or frozen text.

Governing texts (read first):
- `cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` — `9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313`
- `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_7.md` — `aa154de8a9186b124015d4f5fc2851d733e83b99b4ae709f3ae02e9563693836` (draft, not frozen; it names the specification you are writing as a precondition of freezing)
- `cl303_codex_review_addendum04_v0_6\REVIEW_CODEX_ADDENDUM04_v0_6.md` — `afca9f0528c0c4a350f01fe9751c0a1b5b54ca02a74418cd6275ffee9b0a8c72` (its sections "Checked by section" list requirements for this specification; treat them as a checklist to satisfy or to refute with evidence)
- `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` — `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79`, with `NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md` and `NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md`
- `cl197_womd_probe_stage1\PROMPT_CL197_womd_probe_stage1.md` and its four supplements (the definitions the frozen registration cites), and `cl250_womd_eval_ledger_forward\RULINGS_2026-11-17_2326_window_eligibility_deferral.md`

Also read:
- the nuPlan execution specification this adapts: `cl286_noise_controls_execution\SPEC_CL286_v0_3.md` — `4f7030b3da600d0a5a2902ab0b4b50794edc15d0c817beb274ae0cd2d963c3a7`, `SUPPLEMENT_01_SPEC_CL286_v0_3.md` — `6092513594e001515dc0bb03710d27e150a491e5bee7b6973c0eaf7db34c197b`, `BOUND_FILES_CL286_v0_3.txt`, `CHANGES_CL286_v0_2_to_v0_3.md`, and the independent review that shaped it `cl294_codex_review_cl286_v0_2\REVIEW_CODEX_CL286_v0_2.md`
- the WOMD forward path: `cl250_womd_eval_ledger_forward\` (prompt, three supplements, `REPORT_CL250_PHASE_B.md` for layouts and counts only, the ledger and conversion scripts, `STORAGE_POLICY.json`), `cl279_womd_analysis_port\port\adapters.py`

## What the specification must fix

1. Draft v0.7 sections 1–3, points 1–6, turned into instructions: window numbering by UTF-8 byte order of scenario_id on the 5,858-window label-free superset (windows later excluded keep their ordinal); random streams and experiment numbers exactly as the frozen noise-controls registration; perturbation of all object types; ledger format xy30; gate R over 6 modes × 30 frames (fail above 1e-3 m or on any Top-1 change, investigation above 1e-4 m before the code freeze, probability differences reported); gate V bit-identical on the stored N2 action fields; the count-matched prefixes (32 draws per slot for N1, first 448 draws for N1b on windows with L ≥ 32).
2. The eight pre-label checks of noise-controls addendum 01 (P, T, U, K, R, V, pseudo-truth, sealing): for each, what changes on WOMD and what does not, with the WOMD file or function it runs against. Pseudo-truth and any scorer check must not read, list or be able to reach WOMD evaluation labels; if a check as written for nuPlan needs a scorer that only exists with labels, say what replaces it.
3. Predictions for all three registered seeds on the superset are generated and sealed before any label is read, because neither the usability gate nor final eligibility is known then. The third seed (20261008) is still training: specify the task so that seeds 20261006 and 20261007 can run now and the third later under the same frozen code, and say what is frozen when.
4. Volume and storage: the count of forwards (from the delivered action counts, not estimated from nuPlan), output size per seed and amplitude, where it is written (the SSD `/mnt/evo` is short of space and holds training checkpoints that must not be endangered; generated outputs go under `/home/thsxw/cl131/` with a stop line at 1 TB free on `/home`; gate V writes, compares and deletes shard by shard), GPU co-running rules (an idle card first; otherwise at least 8 GiB free; never change batch size; stop on out-of-memory; never touch another user's process), and a stop-and-report line on estimated wall time. A training run is using a GPU on the same server: the specification must not let this task slow or endanger it; state how.
5. What the sealed set must contain so that the later single read per seed can score N1, N1b and both N2 ledgers and produce the tables the cross-seed wrapper needs, without regenerating anything.
6. The lessons of the nuPlan run that apply: bindings must not resolve label-derived tables before the freeze; the table writer must not write quantiles for cells with at most 4 windows; adding 0.0 to −0.0 changes bytes at zero amplitude; a zero-amplitude prediction difference between 1e-4 m and 1e-3 m appeared at full scale and not in an 8-window smoke test, so the smoke test must not be the only evidence for gate R.
7. Record of the clock offset between the local machine and the server at first connection.

## Output

In `D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\`: `SPEC_CL308_v0_1.md`, `BOUND_FILES_CL308.txt`, `NOTES_FOR_REVIEWER_CL308.md`. Do not write an executor brief yet. Reply with the three paths, their SHA-256 and the open items. Do not dispatch anything.
