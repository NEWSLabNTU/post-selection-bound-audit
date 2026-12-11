# Dispatch: round 35, Fable 5.2 via the Anthropic API (executor: Claude Code)

Goal: one independent answer from Claude Fable 5.2 to one packet. One API call, no shared context, no follow-up turns.

1. Read the packet and check its SHA-256. Stop if it differs.
   - `D:\Codex\2026-10-23\task-5\cl484_projection_sign_v0_2_round35\PACKET_ROUND35.md` — `75569a5e2872c931baed42f55b5f246a9513b5a9543a83b83da513d34e3ff20a`
2. Make one Messages API call:
   - model `claude-fable-5-2`; no system prompt; no tools; default temperature;
   - one user message: the line `Please answer every question of the following packet, in order and in the format of its final section. Commit to one choice per question. In the Missing facts section, list every fact you needed and did not find.`, a blank line, then the full packet text unchanged;
   - `max_tokens` 64000 with streaming.
   - Use the API key already configured on this machine; never print it or write it to a file.
3. Save, under `D:\Codex\2026-10-23\task-5\cl484_projection_sign_v0_2_round35\response_fable52\`:
   - the answer text, verbatim, to `RESPONSE_ROUND35.md`;
   - the raw response (no key) to `raw_response_ROUND35.json`;
   - the model id (requested and returned), stop reason, token counts, request start and end time, whether a system prompt, tools or temperature were sent, and the packet SHA-256, to `META_ROUND35.json`.

   Also report the word count of the answer.
4. If the call errors, retry it once. If it ends with `stop_reason: max_tokens` and no answer text, stop and report; do not rerun without approval.
5. Do not read any other project file, connect to any server, or use the workflow skill, sub-agents or multi-agent workflows. Report the SHA-256 of all three files.
