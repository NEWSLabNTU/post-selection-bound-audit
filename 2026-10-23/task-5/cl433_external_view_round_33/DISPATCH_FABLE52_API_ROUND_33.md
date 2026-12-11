# Dispatch: round 33, Fable 5.2 via the Anthropic API (executor: Claude Code)

Goal: one independent answer from Claude Fable 5.2 to one packet. One API call, no shared context, no follow-up turns.

1. Read the packet and check its SHA-256. Stop if it differs.
   - `D:\Codex\2026-10-23\task-5\cl433_external_view_round_33\PACKET_ROUND33.md` — `c0c0a2c85e45282aed30a49b0f52918c65d71aae0f7506bcc4e31853bd933584`
2. Make one Messages API call:
   - model `claude-fable-5-2`; no system prompt; no tools; default temperature;
   - one user message: the line `Please answer every question of the following packet, in order and in the format of its final section. Commit to one choice per question. For every rule you propose, give which side equality falls on and the handling when the quantity cannot be computed. In the Missing facts section, list every fact you needed and did not find.`, a blank line, then the full packet text unchanged;
   - `max_tokens` 64000 with streaming.
   - Use the API key already configured on this machine; never print it or write it to a file.
3. Save, under `D:\Codex\2026-10-23\task-5\cl433_external_view_round_33\response_fable52\`:
   - the answer text, verbatim, to `RESPONSE_ROUND33.md`;
   - the raw response (no key) to `raw_response_ROUND33.json`;
   - the model id (requested and returned), stop reason, token counts, request start and end time, whether a system prompt, tools or temperature were sent, and the packet SHA-256, to `META_ROUND33.json`.

   Also report the word count of the answer.
4. If the call errors, retry it once. If it ends with `stop_reason: max_tokens` and no answer text, stop and report; do not rerun without approval.
5. Do not read any other project file, connect to any server, or use the workflow skill, sub-agents or multi-agent workflows. Report the SHA-256 of all three files.
