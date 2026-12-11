<!-- Relayed by the user in the Claude Code session on 2026-11-09 (after 22:16 local), pasted verbatim below. Reviewer as stated: gpt-6.1-sol, effort xhigh, same Codex review session; cross-family relative to the author. Request: CODEX_REVIEW_DISPATCH_V8.md (round 8). -->

**Model `gpt-6.1-sol`, reasoning effort `xhigh`.** Codex / OpenAI GPT family, cross-family review of Claude Opus 5.5 / Anthropic, same session.

**The round-7 blocker is closed.** Both boundaries now use the scanner’s key-character set. A key-shaped match cannot cross either boundary of an exempt occurrence, so the reported prefix-overlap case is rejected. The exemption applies only to the scan copy, and the archive receives the original bytes. I verified that this is the only scanner with the exemption among the 25 checked. [Scanner and packing path](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_DIAG_BATCH_V1/run_server_tests_v1.py:68)

**The uploader is acceptable for reuse in the separately authorized server-test workflow.** All submitted and reference hashes matched. The 933-file manifest pins the submitted versions, and the verified server log reports 18/18 passing, including the 16,174-input comparison and the check that the corpus catches the old rule. This review was local and read-only. [Manifest](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_DIAG_BATCH_V1/SERVER_TESTS/u8d2216/MANIFEST.sha256) · [Server test log](D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_DIAG_BATCH_V1/SERVER_TESTS/u8d2216/2_run_stdout.txt)

One non-blocking edge case remains from the prior version. Replacing the exempt word with a space can make text such as `BEGIN task-evidence-readback PRIVATE KEY` look like a private-key header to the scanner. That would conservatively refuse an upload. The recorded 933-file upload passed.

VERDICT: PASS
