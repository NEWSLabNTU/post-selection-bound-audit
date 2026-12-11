# Codex binding review 12: executor v12 and BINDINGS_V11

`RESPONSE_TEXT.md` `d124b404…` gives VERDICT PASS. Claude checked it.

- **Reviewer:** Codex (OpenAI GPT family). This is a known cross-family review, run in the existing session, not a fresh
  one. The user relayed it on 2026-11-08 at about 18:40 local.
- **Verdict authority:** the author does not change the verdict.
- **Machine check:** the first line is exactly `VERDICT: PASS`, and no other line states a verdict. The SHA-256 values
  checked are:
  - `REQUEST.md` `1166d235…`;
  - `REQUEST_RECORD.json` `cfd3d21f…`.
- **Rerun evidence:** Codex reran the tests and the dry walk. The directories `test-evidence/G839` and
  `test-evidence/F37f` exist.

## N1 (non-blocking): checked, true, left unchanged

Line 5 of each of the three `BINDINGS_V11/*_REQUEST.md` files cites the templates as `5337bd8c…`. That is the V10
`APPROVAL_TEXTS.json`. The V11 file is `68240748…`, and line 5 does not mention the quiet sentence; line 12 of each
document does.

**Cause:** `build_bindings_v11.py` rewrote only the executor name, the directory and the latest answer in the V10 request
documents. It did not update the cited template SHA.

**Why it is not fixed now:** the machine binding covers the correct V11 bytes, and the generated approval carries the
full quiet sentence. Changing the documents would change the request SHA that both the review and the approval bind, so
it would need another review. The correction will go into the next bindings generator, if there is one.

## Next

Per the delegated execution order, the next steps are:

1. a fresh read-only probe plus inspection;
2. the VPN check with the bare `rasdial`;
3. `execute_delegated_action_v12.py raw_readback` with clock `scaleout_clock_remeasure_rb1108a`.
