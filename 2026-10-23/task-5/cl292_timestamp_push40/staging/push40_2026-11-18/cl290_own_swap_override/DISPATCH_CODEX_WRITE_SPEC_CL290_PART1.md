# Dispatch: Codex writes the execution specification for CL290 part 1 (fresh session)

Open a fresh Codex session. Paste only the text below the line.

---

You are asked to write a task specification and a task brief that another agent (Claude Code) will execute on a lab server. You write documents only: you do not run anything, connect to anything, or write analysis code. The experiment is defined by a design document; your job is to turn its part 1 into instructions that can be followed literally against the existing scripts, after reading those scripts yourself. A reviewer will check your documents against the same scripts, so every statement you make about a script must carry the file and line it rests on.

## What to read

All paths are under `D:\Codex\2026-10-23\task-5\`. You may read the files and folders listed here and nothing else. Do not search the disk, do not open other folders, do not open any result file (`results\`, `PER_WINDOW*`, `SUMMARY*`), do not connect to any server, do not run code other than computing SHA-256 values.

1. The design (check the SHA-256 first; stop if it differs): `cl290_own_swap_override\DESIGN_CL290_v0_1.md` — `f05eb8a57b0ba257045c33a2ee372ef220c1a2a631327452e22e4dfec3741665`. Sections 0 and 2–6 are what you implement. Section 1 (part 0) is a separate task that is already dispatched; do not include it.
2. The specification and report of the experiment this one extends: `cl259_direction_prior_selection_controls\SPEC_CL259_v1_2.md` (`bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254`), `PROMPT_CL259_v1_2.md`, `CODE_FREEZE_CL259.md`, and of `REPORT_CL259.md` only section 5 (implementation details, tests, access log, writes on the server). Do not read its sections 1–4 (results).
3. The code CL290 must bind and extend (read fully): every `.py` file in `cl259_direction_prior_selection_controls\code\`, plus `config_real.json` and `config_dry.json` there, and the files in `code\tests\`.
4. `cl282_codex_definition_memo_cl253\DEFINITION_MEMO_CL253_F0.md` (`08a7952389460b127dbbcc46b84dbcdf0b567b3d187305b47a3cdf404f98f2d7`): how the baseline table, residuals, exclusion sets and the three F0 arms are computed.
5. `cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`: append-only; read entries 40 and 41 for the entry format. Do not bind it by SHA-256.

## What to write

In `D:\Codex\2026-10-23\task-5\cl290_own_swap_override\`:

1. `SPEC_CL290_PART1_v0_1.md` — the specification (in Chinese, like `SPEC_CL259_v1_2.md`). It must contain, in this order: bound files with SHA-256; notation; the regression checks of design section 4 as the first step of the real run; the exact construction of N6's frozen correction c_6 on outer and on inner-holdout windows; the second-stage rule R with its three modes; T1, T2, the descriptive arms T1[K], M1, M2; grids, tuning order and tie rules; endpoints E1, E2, the two library flags and the readings, copied from the design without rewording their content; the list of reported tables; tests; truth access; writes on the server; deliverables.
2. `PROMPT_CL290_PART1_v0_1.md` — the brief for the executor.
3. `BOUND_FILES_CL290_PART1.txt` — bound files with SHA-256.
4. `NOTES_FOR_REVIEWER_CL290_PART1.md` — open questions: every place where the design cannot be implemented as written, is ambiguous against the code, or where you had to choose between two readings. State the file and line, the alternatives, and which one the draft uses. Do not settle such points silently.

## Points that need care

- Reuse, do not rewrite: wherever CL259's code already computes something (r̂ per (outer fold, α) setting, N6's v_k and m_k, the selection of N6's parameters, `dhat`-type scoring of a menu, donor pools, `total_with_action`, `Reporter` aggregation and bands, the P6 threshold grid, `select_joint3`), the specification names the function and line and says "call as is". New code is limited to what the design adds.
- Donors: `cl240_core.donor_pools` returns a pool per window; the design uses its first K members with K in {1, 4, 16}. Verify from the code how CL259 calls it for S_donor (arguments, the restriction to replaceable windows, index mapping, pool size) and specify the K-donor menu so that K = 1 reproduces S_donor's donor exactly. If the pool can be shorter than K, say what the menu is then.
- No label may enter any score, gate or menu. For every new per-window quantity state which stored outputs and fitted parameters it is computed from, and which exclusion set the fitted parameters use (`cl245_core.model_key` and the rules in the definition memo). N6's frozen parameters for outer fold a are those CL259 selected for that fold and seed; on inner-holdout windows of fold b the same (α*, κ*, τ*) are applied with models and v_k, m_k fitted under the exclusion set for (a, b).
- Tuning is nested exactly as in CL259: θ1 by T1's own inner-holdout total gain with N6 frozen; then θ2 by T2's own inner-holdout total gain with θ1 frozen. Spell out which array holds each stage's inner-holdout predictions and how the P6 grid of each stage is built (on the stage's best score per window, per candidate setting).
- Memory and time: K = 16 donors give menus of several thousand shifts per window for 25 (outer fold, α) settings, 8 values of λ and 3 modes. Estimate the number of score evaluations from counts you can source, and say how the computation is organised (what is cached per window, what is recomputed). If the estimate cannot be sourced, write "待核" and list it as an open question.
- Truth access: one `H5Truth` per seed, one `get` per window, through `check_split`; one access-log entry, numbered after the last entry present at that moment (no number in the specification). Truth coordinates, per-frame error vectors and quantiles of cells with very few windows are never written to disk.
- Tests: a closed list, modelled on CL259's (synthetic stand-in truth, no `H5Truth`): each of the regression identities of design section 4 on synthetic data; a hand-computed 3-window example for each mode of R; nesting (T1 with the stage off equals N6, T2 with the stage off equals T1). No other tests.
- Server rules, to be copied into the brief: run `nvidia-smi` first; no `sudo`; do not kill or modify other users' processes (in particular `nvidia-cuda-mps-server`); do not delete existing server files; key-based SSH with `-o BatchMode=yes`, read-only except in this task's own new directory; VPN `rasdial NEWSLAB442`, one try; long jobs detached with `nice -n 19`; no GPU is needed, and if one is used anyway say why; stop when `/mnt/evo` has less than 70 GB free; stop and report on any uncertainty about paths, versions or logic. No workflow skill, no sub-agents, no multi-agent orchestration, for you and for the executor.
- Nothing in the specification may change an arm, a grid, an endpoint, a flag or a reading of the design. Do not add arms, tests, robustness checks or reported quantities.

## Your own rules

- Every factual statement about a script, a path or a number carries its source as `file:line` (or `file` for a record). Unknown means "待核"; do not invent paths, hashes, counts or timings.
- When done, print the SHA-256 of the four files and the list of open questions in your reply.
