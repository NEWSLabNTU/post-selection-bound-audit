# Codex binding review attempt 9 (readback; `RESPONSE_TEXT.md` `5c916e03…`): VERDICT BLOCK, checked by Claude (2026-11-08)

Reviewer: Codex (OpenAI GPT family), a known cross-family review run in an existing session (not fresh). The author does
not change the verdict. Nothing was executed on the server. The training is still running. Live policy: `c4427dbf…`.

Codex confirmed:
- review 8's B1: a refusal before any gate step no longer blocks a later run;
- review 8's B2: reconcile_state and target_state are read from the policy, and the four states are correct.

## B1 (true)

Per-run directories plus per-run input claims let two invocations with different valid inputs both pass the "entry absent"
precheck. The reviewed policy writer checks the before-SHA and then os.replaces a full snapshot without comparing again
just before the replace. So a stalled init can overwrite a later run's registered result: Codex reproduced the target
going back from RELEASED/COMPLETE to LAUNCHED. Sequentially, an init that fails before committing can be attempted again
with new inputs, which breaks "once init has been attempted, the attempt is spent".

The executor must therefore claim the entry itself, exclusively, after the prechecks and before the first init, and keep
that claim whatever init does.

## Correction to my v9 fixes record

I wrote that the longest test path was "about 228 characters". Codex measured 243–244 characters on its rerun, still under
the 260 limit. My measurement covered too little.

Per the ARIS rule, preparation stops here and the user decides.
