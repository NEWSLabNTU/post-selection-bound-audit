# Dispatch: round 19, Fable 5.2 via the Anthropic API (executor: Claude Code)

Goal: one independent answer from Claude Fable 5.2 to the packet below. No follow-up turns.

1. Read `D:\Codex\2026-10-23\task-5\cl289_external_view_round19\PACKET_ROUND19_v1.md` and check that its SHA-256 equals `ce01507135497c899c361e98bc5d6174094f3d5d2d3ba9192cd1e231f05a641d`. Stop if it differs.
2. Make one Messages API call:
   - model `claude-fable-5-2`; no system prompt; no tools; default temperature;
   - one user message: the line `Please answer the seven questions in section 6 of the following packet, in order. Commit to positions and numbers. Where your reading rests on arithmetic from the tables, show the arithmetic in one line so it can be checked. The packet contains no interpretation by the authors; reason from the numbers.`, a blank line, then the full packet text unchanged;
   - `max_tokens` 64000 with streaming.
   - Use the API key already configured on this machine; never print it or write it to a file.
3. Save the answer text verbatim to `response_fable52\RESPONSE_ROUND19.md`, the raw response (no key) to `response_fable52\raw_response.json`, and model id, stop reason, token counts and request time to `response_fable52\META.json` (all under `D:\Codex\2026-10-23\task-5\cl289_external_view_round19\`).
4. If the call errors, retry once. If it ends with `stop_reason: max_tokens` and no answer text, stop and report (do not rerun without approval).
5. Do not read any other project file, connect to any server, or use the workflow skill, sub-agents or multi-agent workflows. Report the SHA-256 of the three files.
