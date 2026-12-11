# Dispatch: round-36 consultation on the donor criterion, Fable 5.2 via the Anthropic API (executor: Claude Code)

Goal: one independent answer from Claude Fable 5.2 to one packet. One API call, no shared context, no follow-up turns.

1. Read the packet and check its SHA-256. Stop if it differs.
   - `D:\Codex\2026-10-23\task-5\cl486_projection_sign_v0_4\PACKET_ROUND36_DONOR_CRITERION.md` — `094f5e4d10ba04c30faaad43b30bb26f192999c1cc07afec9fee8f33cfe9e1a8`
2. Make one Messages API call:
   - model `claude-fable-5-2`; no system prompt; no tools; default temperature;
   - one user message: the line `Please answer the questions in the following packet, in the format it specifies.`, a blank line, then the full packet text unchanged;
   - `max_tokens` 64000 with streaming.
   - Use the API key already configured on this machine; never print it or write it to a file.
3. Save, under `D:\Codex\2026-10-23\task-5\cl486_projection_sign_v0_4\round36_fable52\`:
   - the answer text, verbatim, to `RESPONSE_ROUND36.md`;
   - the raw response (no key) to `raw_response.json`;
   - the model id (requested and returned), stop reason, token counts, request start and end time, whether a system prompt, tools or temperature were sent, the packet SHA-256 and the SHA-256 of the exact user message, to `META.json`.
4. If the call errors, retry it once. If it ends with `stop_reason: max_tokens` and no answer text, stop and report; do not rerun without approval.
5. Read no other project file, including your own memory notes about this project. Connect to no server other than the Anthropic API. Do not load any skill, and do not use sub-agents or multi-agent workflows. Report the SHA-256 of all three files.
