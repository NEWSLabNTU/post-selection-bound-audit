# Claude cross-family review request: batch static checker v1

请对 `REVIEW_INPUT_MANIFEST_V1.json`（SHA-256 `b5c035c5c7e626670846142dade82d67ea63b204b5f5b4748220b5d7f51e4eda`）固定的二级工具做一次 cross-family 复审。

请在回复中记录：审查者身份、组织、模型家族、会话是否 fresh；给出 `PASS` 或 `BLOCK`，并把 blocking 与 non-blocking 分开。non-blocking 只列清单，不要求进入当前修复轮。

## 核心问题

1. `validate_scaleout_batch_static_v1.py` 是否 fail-closed 地固定 batch_sources SHA 为 `e0a8c6af1cdb943b5a82766f1b711731524da9f09b56d554dbaf92b344e461fd`？
2. role D0 时，是否可靠拒绝历史首个 D0 `2021.05.14.00.01.18_veh-30`？
3. 是否使用 SHA 固定的真实 driver v13 截止线公式，并可靠要求 `policy_expires_at >= cutoff + 3000 s`？
4. 是否逐父日志核对 control policy 的 SHA 与 expiry，而不是只信 batch spec？
5. 所有失败是否返回非零且不写出伪 PASS 结果？
6. 测试是否确实从真实 CLI、`-I -B` 走过 a0b02 和 d0b05 两个真实 bundle 入口，并覆盖三项指定负例？
7. 是否存在能让未来服务器动作错误放行的路径、SHA、schema、时区、父日志集合或异常处理缺口？

## 边界

- a0b02/d0b05 的报告、请求文本、归档和 tracker 属于一级本地材料，不另开复审轮；两份 manifest 仅供核对本工具真实入口及抽查原件。
- 本轮没有服务器连接、真实数据读取、GPU 或真实 policy 写入。
- 此工具在本次复审 PASS 前不得用于服务器动作或正式通过判定。
- 若首轮 `BLOCK`，Codex 按用户决定可直接做一轮 blocking 修复并交回 Claude；若重审仍 BLOCK，再停下询问用户。
