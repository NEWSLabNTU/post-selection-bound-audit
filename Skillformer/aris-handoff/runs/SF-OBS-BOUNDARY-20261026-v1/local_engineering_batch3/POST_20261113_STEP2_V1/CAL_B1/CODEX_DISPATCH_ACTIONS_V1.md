Codex review request (relayed by the user): PER-ACTION review of the six server actions of pre-U calibration batch 1, contract SF-OBS-BOUNDARY-20261026-v1

Role: reviewer only. Do not run any SSH, server, training, VPN or network command, and do not change any existing file. The only file you create is the response file below. You may read any project file and run local read-only Python (for example re-running prepare_step2_v1.build on the config and comparing bytes, or common v25 validate_plan on each plan).

1. Read the whole review prompt (UTF-8, about 175,300 characters):
   D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261110_FORMAL_CHAIN_V1\CODEX_REVIEW_ATTEMPT17\INPUT.txt
   It is the ARIS experiment-bridge Phase 2.5 prompt with 19 files inline: your 2a code PASS and the carry-forward; each action's request document (the scopes the user will approve), the prepare config and the bindings manifest; the six plans (UPLOAD_PLAN, UPLOAD_BUNDLE, LAUNCH, READBACK_R1..R3) and the executor v15, gate v25 and runner v25 that run them. The generated controls are in POST_20261113_STEP2_V1\CAL_B1\bindings\PREP\.
2. Review as the prompt's context asks: plans valid against the frozen chain, launch controls equal to the generator's output, limits and storage, scopes complete and accurate, serial calibration, nothing beyond amendment v6.1 and the user's decisions.
3. Write your complete answer to this new file (create it; do not overwrite anything), UTF-8:
   D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261110_FORMAL_CHAIN_V1\CODEX_REVIEW_ATTEMPT17\RESPONSE_TEXT.md
   Format, exactly:
   - line 1: VERDICT: PASS   or   VERDICT: BLOCK
   - line 2: REVIEWED_INPUT_SHA256: 22d50fedf1e4fce1a6bb41b682e70394a44f64f18294ef7c9b51a8a945984d68
   - line 3: REVIEWED_REQUEST_SHA256: 96490df6b442c3222df100000cc10ab2c3328137b1ae868ba5fbec0a97083a66
   - then sections BLOCKING and NON-BLOCKING
   - last line: REVIEWER_MODEL: <your model name and reasoning effort>
   The parser accepts exactly one line that starts with "VERDICT:" and exactly one line that starts with "REVIEWED_REQUEST_SHA256:" in the whole answer, so do not repeat or quote those words elsewhere.
4. Print the same answer in your reply.
