# Dispatch: rounds 29, 30 and 31, Fable 5.2 via the Anthropic API (executor: Claude Code)

Send only after push 52 (CL386) has been reported complete.

Goal: one independent answer from Claude Fable 5.2 to each of three packets. Make three separate API calls with no shared context and no follow-up turns.

1. Read the three packets and check their SHA-256 values. Stop if any differs. All are in `D:\Codex\2026-10-23\task-5\cl387_external_view_rounds_29_31\`:
   - `PACKET_ROUND29.md` — `f3734ae37ac5c261aa04149e4509af19bb473632adfe712c11c10bb2aa99089f`
   - `PACKET_ROUND30.md` — `aad13ad6fd1bb02f4c56c68179015c0dfec96a999495a3b36ff5de92387141bf`
   - `PACKET_ROUND31.md` — `e400c8fda72fdff8534e61418fed358e6a232d394ded940c17a8485c90def5e1`
2. For each packet, in the order 29, 30, 31, make one Messages API call:
   - model `claude-fable-5-2`; no system prompt; no tools; default temperature;
   - one user message: the line `Please answer every question of the following packet, in order and in the format of its final section. Commit to one choice per question. For every numerical rule, give the value, units, denominator, which side equality falls on, and the handling at the boundary and when the quantity cannot be computed. The packet contains no preference of the authors about these choices; reason from the facts. In the Missing facts section, list every fact you needed and did not find.`, a blank line, then the full packet text unchanged;
   - `max_tokens` 64000 with streaming.
   - Use the API key already configured on this machine; never print it or write it to a file.
3. For round NN, save:
   - the answer text, verbatim, to `response_fable52\RESPONSE_ROUNDNN.md`;
   - the raw response (no key) to `response_fable52\raw_response_ROUNDNN.json`;
   - the model id, stop reason, token counts and request time to `response_fable52\META_ROUNDNN.json`.

   All paths are under `D:\Codex\2026-10-23\task-5\cl387_external_view_rounds_29_31\`. Also report the word count of each answer.
4. If a call errors, retry it once. If a call ends with `stop_reason: max_tokens` and no answer text, stop and report; do not rerun without approval.
5. Do not read any other project file, connect to any server, or use the workflow skill, sub-agents or multi-agent workflows. Report the SHA-256 of all nine files.
