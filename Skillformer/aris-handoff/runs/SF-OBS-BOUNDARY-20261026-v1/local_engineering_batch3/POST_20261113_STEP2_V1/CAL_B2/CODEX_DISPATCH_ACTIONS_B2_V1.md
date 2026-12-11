Codex review request (relayed by the user): PER-ACTION review of the five server actions of pre-U calibration batch 2 (amendment v6.2), contract SF-OBS-BOUNDARY-20261026-v1

Role: reviewer only. Do not run any SSH, server, training, VPN or network command, and do not change any existing file. The only file you create is the response file below. You may read any project file and run local read-only Python, for example:
- re-run prepare_step2_v1t.build on the config and compare bytes with CAL_B2\bindings\PREP;
- run common v25t validate_plan / task_config on each plan.

1. Read the whole review prompt (UTF-8, about 176,300 characters):
   D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261110_FORMAL_CHAIN_V1\CODEX_REVIEW_ATTEMPT34\INPUT.txt
   It is the ARIS experiment-bridge Phase 2.5 prompt with 17 files inline:
   - plan slot: your 2d code PASS and the carry-forward;
   - method slot: the five request documents (the scopes the user will approve), the prepare config and the bindings manifest;
   - implementation slot: the five plans (UPLOAD_BUNDLE, LAUNCH, READBACK_R1..R3) and the executor v15t, gate v25t and runner v25t that run them.
   The generated controls are in POST_20261113_STEP2_V1\CAL_B2\bindings\PREP\. UPLOAD_PLAN is generated but not requested: the plan folder is already uploaded with the same SHA-256.
2. Review as the prompt's context asks:
   - the plans are valid against the frozen chain s2t;
   - the launch controls equal the generator's output;
   - the extension record and the 36,000 s cap rule;
   - limits and storage;
   - the authorization expiry 2026-11-19T04:00:00Z against the 124,380 s window;
   - the scopes are complete and accurate;
   - calibration is serial;
   - nothing exceeds amendments v6.2 and v6.1 and the user's decisions.
3. Write your complete answer to this new file (create it; do not overwrite anything), UTF-8:
   D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261110_FORMAL_CHAIN_V1\CODEX_REVIEW_ATTEMPT34\RESPONSE_TEXT.md
   Format, exactly:
   - line 1: VERDICT: PASS   or   VERDICT: BLOCK
   - line 2: REVIEWED_INPUT_SHA256: 17fa2cd75fb850bc9c54ca9d08ca0fdfacf185208c1812568eec7bcf9731b786
   - line 3: REVIEWED_REQUEST_SHA256: 50826fdbbc4ec721d664423123e2ef2a278703e1d54109e82847fbc922ad4864
   - then sections BLOCKING and NON-BLOCKING
   - last line: REVIEWER_MODEL: <your model name and reasoning effort>
   The parser accepts exactly one line that starts with "VERDICT:" and exactly one line that starts with "REVIEWED_REQUEST_SHA256:" in the whole answer, so do not repeat or quote those words elsewhere.
4. Print the same answer in your reply.
