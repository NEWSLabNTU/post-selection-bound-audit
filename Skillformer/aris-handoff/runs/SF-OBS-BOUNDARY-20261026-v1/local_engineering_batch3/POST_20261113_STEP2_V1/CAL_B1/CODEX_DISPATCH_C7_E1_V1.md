Codex review request (relayed by the user): PER-ACTION review of the C7 evidence readback EVIDENCE_E1 of pre-U calibration batch 1, contract SF-OBS-BOUNDARY-20261026-v1

Role: reviewer only. Do not run any SSH, server, training, VPN or network command, and do not change any existing file. The only file you create is the response file below. You may read any project file and run local read-only Python (for example common v25 validate_plan, check_evidence_admission and evidence_target on the plan with the live policy, or bindings_s2_v1 evidence logic compared with the stage-1 entry).

1. Read the whole review prompt (UTF-8, about 149,700 characters):
   D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261110_FORMAL_CHAIN_V1\CODEX_REVIEW_ATTEMPT29\INPUT.txt
   It is the ARIS experiment-bridge Phase 2.5 prompt with 13 files inline: your per-action PASS for the batch's first six actions and the 2a carry-forward; the evidence action's request document, the stage-1 entry written by readback r1, and the rehearsal runbook; the plan EVIDENCE_E1_FINAL.json, bindings_s2_v1, accept_evidence_v1, the executor v15, gate v25 and runner v25, and the two local helpers run_with_closure.py and write_u_confirmation.py (delivery look). Files and SHA-256 are in REQUEST_RECORD.json in the same folder; BUILD_NOTE.txt explains the one false-positive exemption in the input builder's credential scan.
2. Review as the prompt's context asks: the plan valid against the frozen chain; admission and target on the live policy and stage-1 entry; requested files and pins equal to the stage-1 entry's; scope complete and accurate; nothing beyond amendment v6.1; and the two helpers (they run no server action).
3. Write your complete answer to this new file (create it; do not overwrite anything), UTF-8:
   D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261110_FORMAL_CHAIN_V1\CODEX_REVIEW_ATTEMPT29\RESPONSE_TEXT.md
   Format, exactly:
   - line 1: VERDICT: PASS   or   VERDICT: BLOCK
   - line 2: REVIEWED_INPUT_SHA256: 1dc325bfef43ee28d00cd5f4c303531f6e49c1d3fed0251cdd37811fb91d8481
   - line 3: REVIEWED_REQUEST_SHA256: 560d005c133449460a5b4a0ad149f215f008eadafde6d31c89aee62180dd7990
   - then sections BLOCKING and NON-BLOCKING
   - last line: REVIEWER_MODEL: <your model name and reasoning effort>
   The parser accepts exactly one line that starts with "VERDICT:" and exactly one line that starts with "REVIEWED_REQUEST_SHA256:" in the whole answer, so do not repeat or quote those words elsewhere.
4. Print the same answer in your reply.
