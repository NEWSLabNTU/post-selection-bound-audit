# Dispatch: one independent review of the execution amendments of CL306 and CL308 (to a fresh Codex session)

Written 2026-11-20 17:43 (UTC+08:00) by the reviewer. Open a fresh Codex session that has not drafted or reviewed these amendments, CL306, CL308 or WOMD addendum 04. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

Two short amendments tell the WOMD reader how to compute what addendum 04 registers. They are scientific documents: an error in them changes a number, a band, a reading, or what is read from the labels. Review them once for exactly that. After your review and the reviewer's gate they are pushed for a timestamp, the lead approves the addendum, and the WOMD evaluation labels are read once per seed.

## What counts as a finding

Report only what would, if left as written, change a computed value or band, change which sentence is issued, change which data are read or written, make two careful implementers obtain different results, or contradict the addendum or a ruling. Give each such finding as MUST, with `file:line`, the conflicting source `file:line`, and the smallest rewording.

Do not report style, layout, wording that is already unambiguous, missing tests, extra safeguards you would like, or engineering preferences. Do not propose new checks. If you find nothing of the first kind, say so in one line; that is a complete review.

## Rules

An offline document review. Run no study code, connect to no server, open no WOMD evaluation label, prediction shard, per-window or per-scene result, split-list entry, held-out or sealed data. Write only your output file. Check each SHA-256 first and stop if one differs.

## Inputs

All under `D:\Codex\2026-10-23\task-5\`.

In `cl418_execution_amendments_cl306_cl308\out\`:
- `AMENDMENT_01_SPEC_CL306_v0_2.md` — `ae30fa22241124d7ca45517253cb4a0915619d06fb91c0f78e8d13b0937d7f6e`
- `AMENDMENT_01_SPEC_CL308_v0_2.md` — `0c21f6edbf78059b64a7e0426b07537a1399cc61d28c9209bbe45805b53e9737`
- `BINDINGS_AMENDMENTS_CL306_CL308.md` — `b8662fc09f724e3251e25cf8b38dc24bfb3c82d878faecad040fdeb254258e3b`
- `NOTES_FOR_REVIEWER_AMENDMENTS.md` — `ab859db17b37024bb33b8bee45dc8f024dea7bbfc85560e1e03925a247bc622e`

The sources:
- `cl306_womd_wrapper_port_and_window_order\SPEC_CL306_v0_2.md` — `0bc77729cd21eeb438cda8ba6f5c9e86e7cf022a91427f992a8d33b65e7bf863`
- `cl308_womd_noise_controls_presealing\SPEC_CL308_v0_2.md` — `5e17c74b63200563d022682f3b3bcd22d02fe2ac136e584b7d89c6e81d43c88b`
- `cl366_draft_womd_addendum04_v0_11\out\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_14.md` — `a17e5c2b403f1c3baa22237fd19a9a0c5e6b4d4602d65c16fe68bebed35648d4`
- `cl415_gate_push53_cl286_rev04_womd_v0_14\CONFIRMATION_WOMD_ADDENDUM04_v0_14.md` — `8ecb29a6ae4ffbfd10aa4863e5d297281732a8d3e0a78c9030675204681ec640`
- `cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md` — `ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504`
- the ruling records and other files listed with their SHA-256 in the bindings file.

## What to check

1. **Each clause against the addendum.** For A1–A10 and B0–B4: does the clause compute, order, select, withhold and output exactly what the addendum's corresponding section registers? Pay particular attention to: the definition of T′, S′ and H̄′/H̄ and their denominators (A6b) against the frozen noise-controls addendum 03 and the addendum's items 9 and 10; the tie-break of the original winner (A6a); the reference seed and population of `m_mm` and its separation from Δ_W (A4); the order of integrity stop, missing R, negative witness and missing band (A7a, A8a, B2a) against the addendum's Q12 paragraph and section 3 of the confirmation; which draws each quantity uses (A3, B1).
2. **Consistency between the two amendments** where they state the same rule (matrix construction, draw ranges, retest precedence, companion bands).
3. **Scope of the CL308 amendment.** Does anything in B0–B4 change a rule of CL308 sections 2–5? B4 says it adds no production rule; confirm or refute.
4. **What the amendments leave to the lead** (C1, C2, C6, the English sentences): is any of these silently decided in the amendment text?
5. **Anything the addendum requires of these two specifications that neither amendment supplies.**

The reviewer has already checked one point: the two-call construction of the 20,000-row matrix in A2 and B1 is the construction the addendum itself prescribes (v0.14, the resampling paragraph of section 7).

## Output

Write `D:\Codex\2026-10-23\task-5\cl418_execution_amendments_cl306_cl308\REVIEW_EXECUTION_AMENDMENTS.md`, then print it in your reply with its SHA-256: the MUST findings, if any; one line each for items 2–5; what you did not check; and a last line "Ready to gate: 0 MUST" or "Edits required: N MUST".
