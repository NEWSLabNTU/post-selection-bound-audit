# Self-check before review round 8 (counterexample table)

> 中文摘要：第 7 轮只剩上传扫描器 1 项。先把它推广成一类问题，再写反例表。
> - **修法**：豁免词前后都不能紧挨密钥字符（`[A-Za-z0-9_-]`）。这样一来，任何像密钥的串，要么完全落在豁免词里面（就是那个已知误报），要么与豁免词完全不重叠，不受豁免影响。
> - **新增测试**：复审给的重叠反例 `sk-proj-abc` 加豁免词，以及其他"前面紧挨密钥字符"的情形，都必须被拒绝。另加一个穷举对照测试：16,174 个拼接串，与一个不用正则环视写成的独立参考规则逐条对比，结果完全一致；而且这组串确实能抓到第 7 轮那个只查右边界的旧规则的漏洞。
>
> 全部测试都在服务器上运行（`u8d2216`）：扫描器 5 项、warm_stop 9 项、估算工具 4 项，共 18 项通过。清单固定的就是本次提交的版本。`warm_stop_v7.py` 没有改动。

Author: Claude Opus 5.5, 2026-11-09 evening. Every test listed ran on the laboratory server; none ran locally.

## Round 7 item 1: the exemption must not hide a key-shaped string on either side

**Generalised.** Every key-shaped match in the original bytes must either lie wholly inside an exempt occurrence of the word (and so be the known false positive itself) or be left unchanged by the blanking. The round-7 rule guaranteed this only on the right side.

**Fix.** `SCAN_EXEMPT` now requires a non-key character, or the start or end of the text, on both sides: `(?<![A-Za-z0-9_-])` before the word and `(?![A-Za-z0-9_-])` after it.

**Why both boundaries are enough.**
- An `sk-` match consists only of key characters, so it cannot run across the non-key characters on either side of an exempt word. Any such match therefore lies wholly inside the word or wholly outside it.
- A match wholly outside keeps its bytes when the word is blanked, and `FORBIDDEN` has no anchors or lookarounds, so it still matches after the substitution.
- A private-key header uses only capitals and spaces. The word has neither, so the two never overlap.
- `re.sub` evaluates the lookarounds against the original text, not a partly substituted one, so back-to-back words cannot exempt each other.

| Counterexample | Expected | Where handled / evidence |
|---|---|---|
| `sk-proj-abc` immediately followed by the word (the reviewer's case) | Refused | `forbidden()`; unit `test_key_character_before_the_word_is_refused` |
| `sk-` or `sk-ant-` immediately followed by the word | Refused | same test |
| A single key character before the word: `x`, `-`, `_`, `9` | Refused | same test |
| The overlap case with clean outer boundaries: `` `sk-proj-abc<word>` ``, ` sk-proj-abc<word> ` | Refused | same test |
| The word twice, back to back | Refused (neither occurrence has clean boundaries) | same test |
| The word with key characters after it, `-` and more, or ` sk-…` (round 6 cases) | Refused | unit `test_embedded_and_plain_keys_are_refused` (unchanged) |
| The bare word; inside backticks, quotes or parentheses; after `/`; before `:` or a newline; between spaces | Accepted | unit `test_known_false_positive_is_exempt` (extended) |
| The exemption altering what is packed | No: the scan works on a substituted copy, and `add(name, raw)` packs the original bytes | unit `test_exemption_does_not_change_the_bytes_sent` (unchanged) |

### Exhaustive check against an independent rule

Unit `test_exhaustive_agreement_with_reference` compares `forbidden()` with a reference rule on every string in a fixed corpus.

**The reference rule** finds exempt occurrences with `bytes.find` and explicit neighbour checks, without regex lookarounds. It then refuses when, at any start position, the `FORBIDDEN` match is not wholly inside an exempt occurrence. This rule is the generalised property itself. It is computed by a different method than the substitution.

**The corpus** is built at run time, so the test file carries no key-shaped literal:
- every concatenation of 1 to 3 tokens drawn from 18 tokens: the word, `sk-`, `sk-proj-abc`, `sk-ant-`, a 26-character key tail, `abc`, `x`, `-`, `_`, `9`, space, backtick, `:`, newline, `BEGIN RSA `, `PRIVATE KEY`, `t`, `task-`;
- every concatenation of 4 tokens drawn from a 10-token subset.

That makes 16,174 strings.

**The checks:**
- `forbidden()` agrees with the reference on every string.
- **Mutation check:** the round-7 rule (right boundary only) misses at least one string that the reference refuses. This shows the corpus can detect the defect being fixed.
- The corpus also contains accepted strings that contain the word, so it exercises the exemption itself.

## Scope of the fix

- **Other scanners.** A search of the Python files under `aris-handoff/` finds 25 `FORBIDDEN` definitions. Only `run_server_tests_v1.py` has an exemption (`SCAN_EXEMPT` and its blanking substitution). Every other scanner has none and is unchanged.
- **The real upload set still passes.** Run `u8d2216` scanned the 933 project files of its upload set under the stricter rule before packing them, and refused none. These are the files in `MANIFEST.sha256`; the runner adds one marker file of its own.

## Evidence

**Server unit tests `u8d2216`:** 18/18 passed:
- uploadscan 5/5;
- warmstop7 9/9;
- estimate4 4/4.

The manifest pins exactly the submitted `run_server_tests_v1.py` and `test_upload_scan_v1.py`. It also pins the unchanged `warm_stop_v7.py` and `test_warm_stop_v7.py`.
