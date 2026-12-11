Codex review request (relayed by the user): re-freeze after compute_u_v4 (pin, deferred wording, stage pins), contract SF-OBS-BOUNDARY-20261026-v1

Role: reviewer only. Do not run any SSH, server, training, VPN or network command, and do not change any existing file. The only file you create is the response file below.

1. Read the whole review prompt (UTF-8, about 143,000 characters):
   D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261110_FORMAL_CHAIN_V1\CODEX_REVIEW_ATTEMPT12\INPUT.txt
   It is the ARIS experiment-bridge Phase 2.5 prompt with 8 files inline: the package-1 carry-forward note, your compute_u_v4 PASS (CODEX_REVIEW_ATTEMPT11) and package-1 PASS (CODEX_REVIEW_ATTEMPT9), the re-freeze note (section 2 lists every change), and the changed files u_approval_check_v2.py, formal_training_run_v17.py, a4_remote_stage_v19.py and test_lock_u_v2.py. The files and their SHA-256 are listed in REQUEST_RECORD.json in the same folder.
   The previously approved bytes, for comparison, are inline in earlier inputs in the same parent folder: u_approval_check_v2 in CODEX_REVIEW_ATTEMPT8\INPUT.txt and CODEX_REVIEW_ATTEMPT11\INPUT.txt; run v17 and stage v19 in CODEX_REVIEW_ATTEMPT9\INPUT.txt. Server test record: POST_20261110_FORMAL_CHAIN_V1\SERVER_TESTS\t241rf1 (13 suites, all OK).
2. Review as the prompt asks: are the changes exactly those listed (the compute_u_v4 pin, the soft_limits wording, the two stage pins, the placeholder test), correct, and is nothing else changed or blocking.
3. Write your complete answer to this new file (create it; do not overwrite anything), UTF-8:
   D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261110_FORMAL_CHAIN_V1\CODEX_REVIEW_ATTEMPT12\RESPONSE_TEXT.md
   Format, exactly:
   - line 1: VERDICT: PASS   or   VERDICT: BLOCK
   - line 2: REVIEWED_INPUT_SHA256: 448709afba99ffad531d23204fe81b1e3ca54331e3adca4053a6655e7d1efd96
   - then sections BLOCKING and NON-BLOCKING
   - last line: REVIEWER_MODEL: <your model name and reasoning effort>
   The parser accepts exactly one line that starts with "VERDICT:" in the whole answer, so do not repeat or quote that word elsewhere.
4. Print the same answer in your reply.
