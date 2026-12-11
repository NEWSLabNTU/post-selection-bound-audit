# Package 1 round 2: build brief (2026-11-13)

Authoritative inputs, in priority order (later items never override earlier ones):
1. User decisions and amendments at the end of D:\Codex\Skillformer\aris-handoff\AMENDMENT_REQUEST.md: coexistence relaxation (2026-11-13), amendment v6.1 (U by complete-schedule doubling test; a separately approved PRE-U CALIBRATION batch that is NOT batch E), two-tier OOM definition.
2. ENGINEERING_DECISIONS_V1.md (this folder): 17 engineering decisions (boundary v17 closure-only and formal gate renumbered to v18; one WORKER_RESERVE_SECONDS; frozen attempt-evidence schema; canonical helpers from formal_data_boundary_v3; paused outcome option A; stage v19 ports v17r spawn-clock rules; one Q lock per plan; etc.).
3. P1_FIX_DESIGN_WORKFLOW_V1.json (this folder): per-finding designs (key `results`, entries with `finding`, `general_rule`, `fix_design`, `adversarial_cases`, `tests_to_add`) and the integration entry (`version_plan`, `conflicts_between_designs` C1-C19 with resolutions, `repins`, `combined_adversarial_cases`).
4. The Codex round-1 review: ..\POST_20261110_FORMAL_CHAIN_V1\CODEX_REVIEW_P1_ATTEMPT1\RESPONSE_TEXT.md.
5. Existing code in ..\POST_20261110_FORMAL_CHAIN_V1 (reviewed v1/v7/v16/v18 files; never edit them).

Folder for all new files: D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261110_FORMAL_CHAIN_V1 (call it P1). Already written there: failure_kind_v1.py (shared failure kinds; read it and use it, do not change it unless a defect is found, and then report it instead of silently editing).

## Global rules for every new file
- New files only. Never modify an existing reviewed file. Never edit anything under RERUN_V1_241, RERUN_V1 or other folders.
- Python 3.9-compatible, standard library plus the project modules the predecessor imported (torch only where the predecessor used it). Top docstring: purpose, what changed vs the predecessor and which finding/decision each change closes (cite finding numbers and decisions).
- Every fix closes the whole class (the design's general rule), not only the reviewer's example.
- Pins: where a predecessor pins other files by SHA-256 (e.g. stage REVIEWED dicts), list the new names; put the literal placeholder string "PIN_AFTER_FREEZE" for SHAs of files that are not frozen yet, and report each placeholder. Do not invent SHAs.
- No local test execution (the user forbids local tests); you may run `python -I -c "import py_compile; py_compile.compile(r'<file>', doraise=True)"` to check syntax only. Server tests on 241 come later.
- Write the matching new test file(s) (pytest-free style like the existing test_*.py files in P1: plain functions, a main runner) covering the design's adversarial cases for your files.
- Byte hygiene: write files with the Write tool (LF line endings). No CRLF.
- Do not run SSH, VPN, network, server, training or GPU commands.

## Calibration batch (amendment v6.1) — required in this round
- e_roster_v1 defines a separate CALIBRATION roster, not an E segment: exactly six rows {q: full, head: raw_waypoint | output_only_frozen_D, seed: 1001 | 1002 | 1003, lr: 3e-4, attention: qk_rms, updates: 38,400, interval: 1,920, role: u_calibration_2h}.
- The E gate module (formal_eng_coverage_run_v2) accepts two plan kinds: (a) E plans (schema skillformer_e_plan_v2) which require the U approval (u_approval_check_v2) and the E rules; (b) the pre-U calibration plan (schema skillformer_ucal_plan_v1) which requires NO U approval, must bind the amendment v6.1 log entry (the excerpt file POST_20261113_STEP2_V1/AMENDMENT_V6_ENTRY_EXCERPT_V2.md and its SHA-256 as a pinned control) and must equal the six calibration rows exactly; a separately approved subset (a batch) is allowed. Calibration rows are never E evidence, never replace E rows, never enter formal LR selection or B scoring.
- Calibration gates: formal_s6_diag_record_v1.diagnostic_gates(step0_v0, validations, completed_updates, horizon=38400, rescaled_count, zeroed_count, all_finite, alarm_after=7680) (pinned b95c1e3e...). Distinguish accepted gate failure from malformed or missing evidence (invalid input is NOT instability: classify as evidence problem, stop and report).
- Calibration failure handling (v6.1 item 7): accepted NUMERIC or gate failure -> CAL_STOP_STABILITY (no U); tier-A OOM or evidenced disconnect -> INFRA_RETRY_ONCE with the registered count (history required, missing = refuse); tier-B memory-like (failure_kind_v1.memory_like label) -> STOP_REPORT_USER_RULING; NOT_STARTED / NOT_STARTED_PAUSED -> REQUEUE_UNDER_APPROVAL (not a retry); time limit, configuration, missing or incomplete evidence after one reread, UNKNOWN, transport and other OTHER -> STOP_REPORT (never labelled instability). No automatic rerun.

## U approval for E (u_approval_check_v2)
- Accepts only the NEW U tool's output, schema skillformer_u_rule_application_v4 (to be written later as compute_u_v4; contract below), and refuses v2 (reference-only per amendment v5 section 5.3) and v3 (its only lawful status here is U_UNDETERMINED, which cannot authorize E).
- v4 output contract (freeze this in u_approval_check_v2 as the expected shape): {schema, status in {U_SELECTED_H, U_SELECTED_UMAX, STOPPED_REPORT}, selected_candidate: "Q", U: 19200 | 38400 | null, U_max: 38400, rule: "amendment v6.1", per_seed: {head: {seed: {m_H, m_2H, g}}}, per_head_G: {head: G}, h_arm: {run_id: pins}, calibration_arm: {run_id: pins}, amendment_excerpt: {path, sha256}, tool: {compute_u_v4_sha256}}. Status U_SELECTED_H requires U=19200 and both G < 0.01; U_SELECTED_UMAX requires U=38400 and not both G < 0.01; STOPPED_REPORT cannot authorize E.
- The user's U and scale confirmation record must name selected_candidate, U and the v4 output SHA. COMPUTE_U_V4_SHA256 = "PIN_AFTER_FREEZE" for now.

## Coexistence relaxation
Admission depends only on free GPU memory >= cap + 2,048 MiB and our own process state; other users' processes never block and are never signalled. Package-1 stage v19 admission keeps the VRAM rule; do not add any other-process blocking. (The package-2 coexistence cascade is out of scope this round.)

## OOM two tiers
Use failure_kind_v1: tier A = OOM_KINDS after verify_kind (gpu_out_of_memory with anchored message, host_out_of_memory from MemoryError) -> retry eligibility with the registered count; tier B = memory_like() label -> stop and report for a user ruling. Neither is a stability failure; neither triggers Q-b.

## Pending user matters (do not decide; leave hooks)
Joint identity under Q (entry v2 refuses Q2a/Q2b joint rows unless a pinned user decision record exists); parallelism (keep max_parallel from the approved batch spec; E-det pair needs explicit authorization); Q-b protection (lock_q_grid_v2: implement the current rule DD5 rule 6, plus a clearly separated, disabled-by-default hook `HEAD_DISCORDANT_STOP` that the user may enable by amendment; document it).

## Report back (structured)
Files written with SHA-256, public interfaces (function signatures and record schemas other modules rely on), placeholders, deviations from the design with reasons, open issues.
