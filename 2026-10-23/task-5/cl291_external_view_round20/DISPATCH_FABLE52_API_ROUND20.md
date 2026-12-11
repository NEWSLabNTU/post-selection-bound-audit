# Dispatch: round 20, Fable 5.2 via the Anthropic API (executor: Claude Code)

Goal: one independent answer from Claude Fable 5.2 to the packet below. No follow-up turns.

1. Read `D:\Codex\2026-10-23\task-5\cl291_external_view_round20\PACKET_ROUND20_v1.md` and check that its SHA-256 equals `807678f737aaef5572baf74a5486d93f9f33e13219fe6792d07d3a3e1e7873fa`. Stop if it differs.
2. Make one Messages API call:
   - model `claude-fable-5-2`; no system prompt; no tools; default temperature;
   - one user message: the line `Please answer the eight questions in section 4 of the following packet, in order. Take a position on every question and give concrete specifications (numbers, rules, thresholds). The smallest design that answers the question in section 3 is wanted. For every element you specify, say what it can and cannot identify. The packet does not say what the authors prefer; choose on the merits.`, a blank line, then the full packet text unchanged;
   - `max_tokens` 64000 with streaming.
   - Use the API key already configured on this machine; never print it or write it to a file.
3. Save the answer text verbatim to `response_fable52\RESPONSE_ROUND20.md`, the raw response (no key) to `response_fable52\raw_response.json`, and model id, stop reason, token counts and request time to `response_fable52\META.json` (all under `D:\Codex\2026-10-23\task-5\cl291_external_view_round20\`).
4. If the call errors, retry once. If it ends with `stop_reason: max_tokens` and no answer text, stop and report (do not rerun without approval).
5. Do not read any other project file, connect to any server, or use the workflow skill, sub-agents or multi-agent workflows. Report the SHA-256 of the three files.
