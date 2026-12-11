# Review round 8: fix for the 1 blocking item of round 7

> 中文摘要：第 7 轮只剩上传扫描器 1 项，这一轮已修好。
> - **修法**：豁免词前后都不能紧挨密钥字符。这样，像密钥的串要么完全落在豁免词里面（也就是那个已知误报），要么与豁免词不重叠，不受豁免影响。
> - **测试**：复审给的重叠反例和同类情形都必须被拒绝。另加穷举对照：16,174 个拼接串，与一个独立写成的参考规则逐条一致，而且这组串能抓到第 7 轮旧规则的漏洞。
> - 全部测试都在服务器上运行：18 项通过，清单固定的就是本次提交的版本。`warm_stop_v7.py` 没有改动。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5 (Anthropic), 2026-11-09 evening, relayed by the user. Please state your model name and reasoning effort at the top of your reply.

**Scope.** Read-only. Do not run training, connect to the server, or modify any file, the contract, the preregistration or any policy.

**Prior round.** Your round-7 reply is archived verbatim at `POST_20261109_STEP2_PREP_V1/CODEX_REVIEW_ATTEMPT8/RESPONSE_TEXT.md` (`49e70ab9…d28d`). It closed `warm_stop_v7.py` for a separately authorized w0658 stop under checklist v7. The file has not changed since (`ce3c7350…20de0`).

**Author's position.** The author agrees with the remaining item. All tests ran on the laboratory server; none ran locally. The counterexample table is in `SELF_CHECK_ROUND8.md`.

## Fix

**The defect (round 7, item 1).** The exemption checked only the right boundary of the word.

**The fix, in `run_server_tests_v1.py`.** `SCAN_EXEMPT` now requires a non-key character, or the start or end of the text, on both sides of the word: `(?<![A-Za-z0-9_-])` before it and `(?![A-Za-z0-9_-])` after it.

**Why this is enough.**
- An `sk-` match consists only of key characters. It cannot cross the non-key characters around an exempt word, so it lies wholly inside the word (the known false positive) or wholly outside it.
- A match wholly outside keeps its bytes when the word is blanked. `FORBIDDEN` has no anchors or lookarounds, so it still matches.
- A private-key header has only capitals and spaces. The word has neither, so the two cannot overlap.
- `re.sub` evaluates the lookarounds against the original text.

**New tests, in `test_upload_scan_v1.py`.**

`test_key_character_before_the_word_is_refused`: each of these must be refused:
- your case, `sk-proj-abc` followed directly by the word;
- `sk-` or `sk-ant-` followed directly by the word;
- a single `x`, `-`, `_` or `9` before the word;
- the overlap case inside backticks or spaces;
- the word twice, back to back.

`test_exhaustive_agreement_with_reference` compares `forbidden()` with an independent reference on 16,174 strings:
- **Reference rule:** it finds exempt occurrences with `bytes.find` and explicit neighbour checks. It refuses when the `FORBIDDEN` match at any start position is not wholly inside an exempt occurrence.
- **Corpus:** every concatenation of 1–3 tokens from 18, plus 4 tokens from a 10-token subset, all built at run time.
- **Mutation check:** the round-7 right-only rule must miss at least one string the reference refuses.
- **Exemption check:** the corpus must also contain accepted strings that hold the word.

`test_known_false_positive_is_exempt` is extended to cover these accepted forms: the bare word; the word inside quotes or parentheses; after `/`; between spaces.

**Scope check.** There are 25 `FORBIDDEN` scanners under `aris-handoff/`. Only this one has an exemption.

**The real upload set still passes.** Run `u8d2216` scanned all 933 project files under the new rule and refused none.

## Files and SHA-256

Paths are relative to `.../local_engineering_batch3/`.

| File | SHA-256 |
|---|---|
| `POST_20261108_DIAG_BATCH_V1/run_server_tests_v1.py` (scanner at lines 68–79) | `4861acedc37c10d5ca4b5b0dc5807115fe0eed821375a11d16969929fbaab7a7` |
| `POST_20261108_DIAG_BATCH_V1/test_upload_scan_v1.py` | `b14bc537568327aa8f9d4628d30455074c18c0f8df9b79019b348024e9e3a6d7` |
| `POST_20261109_STEP2_PREP_V1/SELF_CHECK_ROUND8.md` | `7e57286c81de9d3ab1222fd5b4ae1487007f44e35750b729dbb61377b4620b14` |
| Server unit tests 18/18 (uploadscan 5/5, warmstop7 9/9, estimate4 4/4): `POST_20261108_DIAG_BATCH_V1/SERVER_TESTS/u8d2216/METHOD_RECORD.json` | `b21e1be03ff75015c3573d163993ef1d14f999e55c0007ce45a77dae9ca02c4b` |
| Its manifest: `.../SERVER_TESTS/u8d2216/MANIFEST.sha256` (933 lines; pins the two files above and the unchanged `warm_stop_v7.py` and `test_warm_stop_v7.py`) | `4acd2db487f010fdd58ba0dd52d2d0e2e4f7feaefd978c2f4635f48b647c34ab` |

Reference files, unchanged since round 7:

| File | SHA-256 (abbreviated) |
|---|---|
| `warm_stop_v7.py` | `ce3c7350…20de0` |
| `test_warm_stop_v7.py` | `eb67d4c3…7256` |
| `READBACK_CHECKLIST_V7.md` | `81a74ecc…c9` |
| `DELEGATED_DECISIONS_V5.md` | `ea07d1aa…5158` |
| `STEP2_AMENDMENT_DRAFT_V6.md` | `521651c3…7c7d` |
| `FORMAL_GRID_CHAIN_DESIGN_V5.md` | `64c923b4…72d3` |
| `aris-handoff/AMENDMENT_REQUEST.md` | `e7b9498b…084e` |
| `aris-handoff/config/preregistration.json` | `0fa06289…1524` |

## Please review

1. Is the round-7 item fixed, and does the fix introduce new problems?
2. Is the uploader in `run_server_tests_v1.py` now acceptable for reuse?

End with `VERDICT: PASS` or `VERDICT: BLOCK`. For each blocking item, give the file, the line or section, the reason and the fix.
