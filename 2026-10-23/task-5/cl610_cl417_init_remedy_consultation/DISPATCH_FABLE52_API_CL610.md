# Dispatch: CL610 consultation, Fable 5.2 via the Anthropic API (executor: a fresh Claude Code session)

Written 2026-11-23, clock read 19:52 (UTC+08:00). Goal: one independent answer from Claude Fable 5.2 to one packet. One API call, no shared context, no follow-up turns.

Before anything else: read no project file other than the packet named in step 1 (no other file in the cl610 folder, nothing in `cl603_cl417_handoff`, no memory notes about this project), and run no recursive search or listing.

1. Read the packet's bytes and check its SHA-256. Stop if it differs.
   - `D:\Codex\2026-10-23\task-5\cl610_cl417_init_remedy_consultation\CONSULT_CL417_INIT_REMEDY_PACKET_r2.md` — `0a1064d635c334e845de739d811576e074049666a8687ffc493458612f5a5acf`
2. Make one Messages API call:
   - model `claude-fable-5-2`; no system prompt; no tools; default temperature;
   - one user message: the line `Please answer the questions in section 8 of the following packet. The files it cites are not available to you; answer from the packet.`, a blank line, then the full packet text unchanged;
   - `max_tokens` 64000 with streaming.
   - Use the API key already configured on this machine; never print it or write it to a file.
3. Save, under `D:\Codex\2026-10-23\task-5\cl610_cl417_init_remedy_consultation\response_fable52\` (create the folder; it must not exist yet — if it does, stop):
   - the answer text, verbatim, to `RESPONSE_CL610.md`;
   - the raw response (no key) to `raw_response.json`;
   - the model id (requested and returned), stop reason, token counts, request start and end time, whether a system prompt, tools or temperature were sent, the packet SHA-256 and the SHA-256 of the exact user message, to `META.json`.
4. If the call errors before any output, retry it once. If it ends with `stop_reason: max_tokens` and no answer text, stop and report; do not rerun without approval.
5. Read no other project file, including any memory notes about this project and every other file in the cl610 folder. Do not open anything in `cl603_cl417_handoff`. Connect to no server other than the Anthropic API. Do not load any skill, and do not use sub-agents or multi-agent workflows. Report the SHA-256 of all three files, then stop.
