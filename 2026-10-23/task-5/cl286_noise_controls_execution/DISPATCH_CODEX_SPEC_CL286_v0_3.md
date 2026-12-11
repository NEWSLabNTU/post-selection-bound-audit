# Dispatch: Codex revises the CL286 execution specification to v0.3

Use a fresh Codex session. Paste only the text below the line.

---

Revise an execution specification by applying a fixed list of accepted review findings. You write documents only: you do not run anything, connect to anything or write code. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## What to read

All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first and stop if one differs. Read nothing else; do not open result files except the passages of `REPORT_CL182.md` and `REPORT_CL183.md` that the specification or the review cite; do not connect to any server.

- `cl286_noise_controls_execution\SPEC_CL286_v0_2.md` — `d97c9de083fb9cf515ca98a0d6f311bdc03127b94872de159fa7afb960722177`
- `cl286_noise_controls_execution\PROMPT_CL286_v0_2.md` — `6c1d0f6401061e8ffc7d75281d111eeeb933f288b00797076f956e0bbfa1731e`
- `cl286_noise_controls_execution\BOUND_FILES_CL286_v0_2.txt` — `8c3e3111a921f5b0d27a601a0c4e891c1878a3d51e9b71cc3808c01f8d595d97`
- `cl294_codex_review_cl286_v0_2\REVIEW_CODEX_CL286_v0_2.md` — `a487ab83f60589535bcf53260ad79731fe327d0cc2c1d67ff1e0201e088d40e5` (fourteen findings)
- `cl286_noise_controls_execution\RULINGS_BY_REVIEWER_ON_CODEX_REVIEW_CL286_v0_2.md` — `2d67373fafb745976128b81d22cb241d259d30bae0a54e9f8fa3328791937b84` (the reviewer accepts all fourteen; where a ruling adds a detail, such as the threshold in finding 3 or the owner in finding 14, the ruling governs)
- `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` — `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79`
- `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md` — `ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89`
- `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md` — `9b1255ffa486ffefa44489c3d582890bfe3c806445f47fc6700a5d20f86a3820`
- The scripts named in `BOUND_FILES_CL286_v0_2.txt`, as far as needed to correct the citations of finding 13.

## What to write

In `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\` (leave the v0.1 and v0.2 files unchanged):

1. `SPEC_CL286_v0_3.md` — the full specification. Apply the fourteen findings exactly as ruled, each with the smallest wording change that does it. Every passage the findings do not touch stays word for word as in v0.2.
2. `PROMPT_CL286_v0_3.md` — the brief, updated for findings 1 and 11 and for the new file names and hashes.
3. `BOUND_FILES_CL286_v0_3.txt` — add addendum 02; otherwise unchanged.
4. `CHANGES_CL286_v0_2_to_v0_3.md` — one entry per changed passage: finding number, section and line in v0.2, old wording, new wording. Keep each entry short. A change that is not listed counts as an error; a finding with no corresponding entry also counts as an error.
5. `NOTES_FOR_REVIEWER_CL286_v0_3.md` — only if a finding cannot be applied as ruled; state the file and line where it fails and do not improvise. Otherwise write the single line "none".

Do not change any definition, amplitude, random stream, threshold or reading. Do not add tests, checks or reported quantities beyond what the findings require. When done, print the SHA-256 of the five files and, for each of the fourteen findings, the sections of v0.3 where it was applied.
