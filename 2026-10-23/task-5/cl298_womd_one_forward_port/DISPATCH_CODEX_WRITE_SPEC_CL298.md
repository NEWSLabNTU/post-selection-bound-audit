# Dispatch: Codex writes the specification for porting the one-forward arms to WOMD (CL298, fresh session)

Open a fresh Codex session. Paste only the text below the line.

---

You are asked to write a task specification and a task brief that another agent (Claude Code) will execute on a lab server. You write documents only: you do not run anything, connect to anything, or write analysis code. A reviewer will check your documents against the same scripts, so every statement about a script carries the file and line it rests on. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## The task to specify

An earlier task (CL279) ported three arms (C, CG, S with feature set F0) of a nuPlan analysis to the layout of a second dataset (WOMD), back-tested the port on nuPlan against delivered per-window outputs, and dry-ran it on WOMD with stand-in truth. CL298 extends that port by the arms listed in section 6 of the addendum draft below: N6 (the main one-forward arm), N1–N5, S_donor, and three descriptive arms M1, M2 and N6-1se. Like CL279 it has three parts:

- A. Dataset-independent implementations of the new arms inside the CL279 port, with the WOMD adapter differences (unit of aggregation is the scenario; "another vehicle-day" in the donor rule becomes "another scenario").
- B. A back-test on the nuPlan development set: the ported code must reproduce, per window and per seed, the delivered totals and action flags of N1–N6 and S_donor from CL259 and of M1 and M2 from CL290, and the per-fold chosen parameters. This reads the nuPlan development labels once per seed.
- C. A dry run on WOMD with the stand-in truth of CL279 for two seeds, covering all new arms, the four endpoints W1–W4 with 98.75% scenario-bootstrap intervals, and the descriptive contrasts. Output is marked STAND-IN and carries no scientific meaning. No WOMD evaluation label is read, and no code that reads one is written.

N6-1se has no nuPlan reference (it was never run there, by decision). Its back-test is limited to a hand-computed example and to the identity "with SE set to zero it selects exactly N6's threshold whenever that threshold has the lowest action rate among the settings tied at U*".

## What to read

All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 given and stop if one differs. Read these and nothing else; do not open result files (`results\`, `PER_WINDOW*`, `SUMMARY*`) except where listed; do not connect to any server; run no code other than computing SHA-256 values.

1. `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md` — `51b3525449b7b16414096f47327f36f8d1a9604ef62cb92d57f76d66ba9f44cf`. Sections 5, 6 and 7 define the arms, the endpoints and the interval level. It is a draft; if it is ambiguous or cannot be implemented as written, say so in your notes and do not settle the point.
2. CL279: `cl279_womd_analysis_port\SPEC_CL279_v1_1.md` (`cc7bb5639572b36140b1dd0602b940d95e26069f270a3d2dbe8988b9457556b7`), `PROMPT_CL279_SUPPLEMENT_01.md` (`496bacc29588f7a67b1d59730eb5eed2321d18f61823ad656411e0b5b2bc02c1`), `REPORT_CL279.md` (`a4f7502ac9e4169bd1f96a0159868a0c5bc46f88a1d639563f47c76ec93fc142`; its STAND-IN table is not a result), and every file in `cl279_womd_analysis_port\port\`.
3. CL259: `cl259_direction_prior_selection_controls\SPEC_CL259_v1_2.md` (`bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254`), `CODE_FREEZE_CL259.md`, every `.py` in `code\`, `config_real.json`, and of `results\real\out\PER_WINDOW_s20261006.csv` the header line only.
4. CL290: `cl290_own_swap_override\DESIGN_CL290_v0_1.md` (`f05eb8a57b0ba257045c33a2ee372ef220c1a2a631327452e22e4dfec3741665`), `SPEC_CL290_PART1_v0_1.md` (`5ea0a50c3c4216e4faa27fbf1ae285f44556f560849c2ccff10e49d72a2dfbb6`), `SUPPLEMENT_01_CL290_PART1.md` (`048ed675dcf4ba26cf77ffa75c65c44f138d748a3a3159391e55733d99e1e5bd`), `part1\CODE_FREEZE_CL290_PART1.md`, the code files it lists, and of one per-window file in `part1\results\real\out\` the header line only. Of `part1\REPORT_CL290_PART1.md` read section 5 only.
5. `cl282_codex_definition_memo_cl253\DEFINITION_MEMO_CL253_F0.md` (`08a7952389460b127dbbcc46b84dbcdf0b567b3d187305b47a3cdf404f98f2d7`).
6. `cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`: append-only; read the last three entries for the entry format; do not bind it by SHA-256.

## What to write

In `D:\Codex\2026-10-23\task-5\cl298_womd_one_forward_port\`:

1. `SPEC_CL298_v0_1.md` (in Chinese): bound files with SHA-256; notation; part A (each new arm: definition copied from the addendum, the existing function and line it reuses, what is new); part B (reference columns per arm, exact-match criterion as in CL279 and CL290: `numpy.array_equal` on parsed float64, action flags as integers, chosen parameters including infinite thresholds); part C; tests (closed list); truth access for part B; writes on the server; deliverables.
2. `PROMPT_CL298_v0_1.md`: the brief for the executor.
3. `BOUND_FILES_CL298.txt`.
4. `NOTES_FOR_REVIEWER_CL298.md`: open questions with file and line, the alternatives, and which the draft uses.

## Points that need care

- Reuse, do not rewrite. The CL279 port is the base; CL259 and CL290 code defines the arms. Name the function and line for everything reused. If a needed piece exists only inside a driver's `run` closure, say how it is lifted without changing the order of floating-point operations.
- Which per-window columns of CL259 and CL290 hold the references for each arm, taken from the header lines and the writer code. If M1 or M2 was not written per window, say so and specify what the back-test compares instead; do not invent a reference.
- Donor pools on WOMD: `cl240_core.donor_pools` takes tiers, days, a sort key and window ids. State exactly what replaces "day" (the scenario id, so every other scenario qualifies) and confirm from the code that nothing else assumes several windows per day. On nuPlan the call must be identical to CL259's.
- N6-1se: implement the definition of addendum section 6 literally. State how the per-unit increments are obtained from the existing inner-holdout arrays for the setting N6 selected, on nuPlan (unit: vehicle-day) and on WOMD (unit: scenario), and what happens when fewer than two units are available.
- No label may enter any score, gate, menu or parameter choice other than through the nested inner-holdout tuning that the arms already use. For every new per-window quantity state its inputs and its exclusion set.
- Endpoints in part C: W1 = S − C-eval, W2 = S − N6, W3 = C-train − S0 (with the synthetic external table of CL279), W4 = N6 − C-eval; 98.75% intervals; the scenario bootstrap and state rule as CL279 implemented them.
- Part B truth access: one `H5Truth` per seed, one `get` per window, through `check_split`; one access-log entry numbered after the last entry present when it is appended (no number in the specification). Truth coordinates, per-frame error vectors and quantiles of groups with four or fewer windows are never written.
- Compute: before the truth read the executor estimates wall time from label-free counts and a timed synthetic run; above 8 hours or 12 GB resident memory it stops and reports, and does not change the implementation to get under the line without asking.
- Server rules for the brief: `nvidia-smi` first; no `sudo`; do not kill or modify other users' processes (in particular `nvidia-cuda-mps-server`); do not delete existing server files; key-based SSH with `-o BatchMode=yes`; VPN `rasdial NEWSLAB442`, one try; long jobs detached with `nice -n 19`; no GPU needed; outputs under `/home/thsxw/cl131/` in a new directory of this task, reads from `/mnt/evo` unchanged; stop and report on any uncertainty. No workflow skill, no sub-agents, no multi-agent orchestration.
- Do not change any arm, grid, endpoint or reading of the addendum. Do not add arms, tests or reported quantities.

## Your own rules

- Every factual statement about a script, a path or a number carries its source as `file:line` (or `file` for a record). Unknown means "待核"; do not invent paths, hashes, counts or timings.
- When done, print the SHA-256 of the four files and the list of open questions in your reply.
