# D0/V0 rchar + 账本/导入/验收联合包本地准备报告

## 1. 结论

已按用户新决定形成一个联合复审包：

- rchar v3 候选为现行基线加 `12 MiB * pre_run_pinned_max_records`；
- 物理读盘公式和 I/O PSI 门槛不变；
- 保留并复用已有的全量账本计划/快进合并与首个 D0 JSON-only 导入准备；
- 新增批次级 fail-closed 验收器，任一验收失败返回非零且不写新报告。

状态仍是 `UNREVIEWED / NOT_ACTIVATED / NOT_UNLOCKED / NOT_EXECUTABLE`。候选模块没有
接入 driver/worker/supervisor/policy，没有连接服务器、读真实或 mini 数据、打开
数组、运行 loader/GPU 或解锁 calib04。

## 2. rchar 候选的证据边界

- 七点 CSV SHA-256：
  `4f22333023ab74bfff3ad4905e427c59b162ed095cccccb0e964aa72ee659541`。
- 七份提取请求的 SHA 和 `max_records` 均被新输入 JSON 锁定并在测试中回读。
- 系数是七点最大 `actual_rchar/accepted_records` 向上取整到整 MiB，结果
  `12,582,912 B`。
- 该比值混有每父日志固定成本，候选公式又叠加原基线，所以是粗糙保守上界，
  不是回归结论。七点都不超限不能外推为全量保证。
- A 的保守性仅记为待首个 A 点核对的假设。

## 3. 测试证据

解释器：
`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`，Python `3.9.13`。

最终证据为 `LOCAL_SYNTHETIC_TEST_ATTEMPT3/`，`summary.json` SHA-256：
`429824f45111f57a74f7b6488675ef7dd5d282360af9376d532d9b88793ee6e0`。三组均 exit 0：

- rchar v3：8/8 PASS；
- 全量账本计划/合并与首个 D0 导入准备：8/8 PASS；
- 批次验收器：7/7 PASS。

主要负向覆盖包括：系数来源/请求 SHA 不符、非正整数，重复或漏排父日志、
ledger 分叉，已启动首个 D0，manifest 计数不符，批次 receipt/request 绑定不符，
父日志顺序不符，post ledger 多出非本批转换，plan 不绑定 pre head，失败 CLI
返回 `2` 且不写报告，已有输出不覆盖。

`ATTEMPT1` 原样保留：rchar 和旧包各 8/8 PASS；验收器 6/7，唯一失败是负向
测试夹具把“额外非本批父日志”的 receipt 也误加到待验收列表，导致在更早的
父日志列表门禁拒绝，而非预期的 revision-count 门禁。只修复夹具后 `ATTEMPT2`
23/23 PASS。随后只在成功报告中补充 acceptance spec SHA 与完整 receipt bindings，
使用新封套得到最终 `ATTEMPT3` 23/23 PASS。三次证据都保留，未覆盖失败历史。

## 4. 代码与现实边界

- 新 rchar 模块是算术/描述候选，不是生产硬上限实现。
- 验收器要求批次恰好是 plan 的下一批，并严格验证 pre→post 账本链和每个
  receipt。它不替代单父日志回执生成、worker 验收或服务器预检。
- 首个 D0 的本地 JSON readiness 不等于 receipt 已生成或 ledger 已导入。服务器
  metadata-only receipt-v2 动作及之后的本地 ledger 转换均需新授权。
- 测试只使用合成文件和已保存本地 JSON/CSV 身份证据，不是真实全量运行。

## 5. 复审与后续门禁

已准备一份 Claude 跨模型复审请求。在 verdict `PASS` 且所有 blocking 关闭前，
本包不得被写成“可用”。即使复审 PASS，系数采用、生产接入、首个 D0 导入、
calib04 与每个服务器批次仍需用户的明确后续决定/批准。
