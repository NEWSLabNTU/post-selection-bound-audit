VERDICT: PASS（预注册 K 写入批准包，0 blocking）

本回复只针对 `PREREG_APPROVAL_V1/` 中的批准包（`K_WRITE_APPROVAL_PACKAGE_V1.md`，`fefa05b9…`）和 `prepare_prereg_k_write_v1.py`，可以作为 `delivery_review_response` 使用。写入预注册仍需用户单独批准。G1、G2、G3 的复审另见 `CLAUDE_A4_THREE_GAPS_REVIEW_RESPONSE_V1.md`。

## 核对

1. `test_prereg_k_write_package_v1.py` 我实际复跑，exit 0。结果为：
   - 草案状态的批准被拒绝；
   - 合成批准加入后，evidence 变为 5 条；
   - K 项以外的字节全部相同；
   - 在 K 项以外改动单个字节，会被拒绝。
2. `render()` 的检查链如下：
   - 原件 SHA 必须等于 `d54aee7d…`；
   - 批准记录必须是 `AUTHORIZED`，带非空的用户原文和时间，并 pin 住一份 PASS 复审；
   - 只在已复审的提案（`b8f375cc…`）基础上，替换 frozen_by 并追加第 5 条 evidence；
   - 原有 4 条 evidence 逐条重新校验 SHA；
   - 最后整体 JSON 校验：除 K 项外，与原件完全相等。
3. 新的 frozen_by 写明“经用户委托，由 Claude Opus 5.5 按 V3 冻结；写入经用户批准（附记录路径）”，evidence 中包含批准记录，符合 `frozen_entry_shape` 的要求。上一轮的 non-blocking 第 1 条已落实。
4. 先例要求写入前保存带时间戳的快照，写入后用 `verify` 复验真实文件。批准包已写明这两步。

## Non-blocking

真正写入的那一步（独占快照、pending 文件、原子替换）不在工具内，由执行者手动完成。写入完成后请回报三项：快照 SHA、写入后真实文件的 SHA、`verify` 的退出码。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。本次只读文件和复跑测试，没有修改任何真实文件。
