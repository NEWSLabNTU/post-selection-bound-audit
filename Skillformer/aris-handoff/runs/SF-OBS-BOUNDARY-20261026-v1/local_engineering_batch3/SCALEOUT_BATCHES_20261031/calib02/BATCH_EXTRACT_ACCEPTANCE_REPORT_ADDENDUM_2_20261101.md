# calib02 batch-extract 验收报告第二份补充更正

日期：2026-11-01。

本文件不修改以下两个历史文件：

- `BATCH_EXTRACT_ACCEPTANCE_REPORT.md`，SHA-256 `70ecef9e663041350f19cec2ff2b451be7d8fe8949f777eb0294a0ae6f752c57`；
- `BATCH_EXTRACT_ACCEPTANCE_REPORT_ADDENDUM_20261101.md`，SHA-256 `4a0ff5e5a59580ae818f2afceb2f22a90cca7676ed5a7220791b770a41839fbe`。

## 对第一份 addendum 的再次收窄

第一份 addendum 所写“尾点解释合理”仍然过强。代码核对表明：`formal_data_extract_v5.py` 的 V0 实际入口会复用 `formal_data_extract_v3.py` 的 `anchors()`，并用 `formal_time_grid_v3.py` 的 `sample_grid()` 和 `validate_times()` 检查未来；每个采样点允许与理想网格相差严格小于 150 ms。已存核对材料所述 veh-16 尾点距最后一帧约 2.9497 秒，并不能单凭源码推出该尾点必然被排除；它在实际时间和位姿条件满足时可能通过。

因此，当前最强、且不超出现有证据的表述是：

> 记录数与排除数之和符合提取器网格计数；实际唯一排除的原因未知。尾点解释没有得到代码支持，不能再称为“合理解释”、已查清或必然如此。

本轮没有读取服务器上的 208 字节排除文件，也没有读取其中的 `reason`。该文件仍须用户另行逐项批准后才能读取。本更正不推翻 calib02 的工程验收 PASS，也不产生科学结论；它只撤回未经证据支持的原因解释。
