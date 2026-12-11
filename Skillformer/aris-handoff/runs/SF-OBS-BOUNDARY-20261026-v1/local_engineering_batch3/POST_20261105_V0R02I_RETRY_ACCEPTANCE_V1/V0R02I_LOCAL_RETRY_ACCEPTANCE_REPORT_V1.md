# v0r02i 本地重跑验收报告（待跨模型复审）

## 状态

- 本地工具结论：`V0_RETRY_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY`。
- 当前正式状态：`LOCAL_ENGINEERING_EVIDENCE_PASS_PENDING_CROSS_MODEL_REVIEW`。
- 尚未对真实 policy 执行 batch-extract `record-result PASS`，尚未释放 `v0r02g-clock-hold`。
- 本轮未连接服务器、未打开数值数组、未运行 loader、未作科学分析。

## 实际证据

- 唯一父日志：`2021.07.23.00.10.00_veh-47`；attempt：`v0r02i-2021.07.23.00.10.00_veh-47`。
- driver summary：`COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`，唯一 event 为 `ENGINEERING_ACCEPTED`，worker exit 0，无自动重试或清理。
- ledger：revision 268 `FAILED_PRESERVED` → revision 269 `RUNNING` → revision 270 `ENGINEERING_ACCEPTED`。旧 `v0b05` failure record 保持为 history[0]；新 attempt 绑定 retry approval `8704c9ce…5b8bc` 并追加 terminal parent receipt `b2b8c48c…24f6c`。
- control-upload：3/3 文件通过固定路径、SHA、mode 400、nlink 1 核对；transport stderr 为空。
- worker transport stderr：0 B。远端提取 stderr：20,808 B，receipt 标为 `REVIEWED_NONFATAL`，匹配既有逐字节 warning whitelist；两者不可混称为空。
- records 1,145；formal exclusions 4；提取器网格 1,149，恒等成立。
- 冻结表 `grid_points=1,148` 与提取器网格相差 1；只披露，不推断原因，不作科学结论。
- read_bytes：2,149,126,144 / 6,855,798,784 = 0.313475674。
- rchar：37,098,045,337 / 37,999,635,661 = 0.976273711。
- output：196,044,513 / 261,095,424 = 0.750853883。
- max RSS：1,472,492 KiB；GNU wall：148.20 s。
- 两个放行样本均满足门槛；第二个样本 I/O PSI some/full avg60 均为 0.41。
- `CUDA_VISIBLE_DEVICES=` 在 extraction argv 中恰好一次且值为空。
- receipt 明确 `arrays_checked=false`、`numeric_arrays_read_by_receipt=false`、`scientific_conclusion=false`。

## 适配器范围

`validate_v0_retry_acceptance_v1.py` 固定加载并复用 full-batch validator v5 的 control-upload、clock、runtime row、grid、resource ratio、wall time、receipt 和 V0 rchar×1.1 检查。唯一语义替换是 ledger pair：前态必须为带历史的 `FAILED_PRESERVED`，RUNNING 和终态必须绑定固定 retry approval，并逐字保留旧 attempt history 后追加新 receipt。

pre-run retry validator 不能在执行后重跑，因为它正确要求 revision 268 仍是最新账本，而真实执行已推进到 revision 270。适配器因此固定其代码、spec 和 pre-run result，并逐项核对 result 的身份、状态、父日志、plan、retry SHA、未授权执行、未连接服务器和未读数组字段；随后直接用完整 revision 268/269/270 账本验证执行后的转换。

## 测试

Windows Python 3.9，`-I -B`：编译 exit 0；unittest 6/6 PASS（0.834 s）。覆盖：真实证据全链正例；前态不是 preserved failure；RUNNING 丢失旧 history；retry SHA 不符；非目标 ledger entry 改动；spec retry SHA 不符。失败路径均拒绝且不发布结果。

## 不作出的结论

- 不授权 loader、下一批、K、A4 或训练。
- 不判断 hold 是否可以释放；该判断须在正式登记之后单独完成。
- 不解释 1 条网格差异，不检查数组内容，不产生科学结论。
