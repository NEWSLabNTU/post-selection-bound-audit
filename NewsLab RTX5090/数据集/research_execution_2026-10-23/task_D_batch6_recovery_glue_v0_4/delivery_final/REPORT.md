# v0.4 本机接线结果

已完成：首批显式 legacy_first_batch_corrected_reuse 证据索引；第2–5批原标准索引；14批runtime绑定。没有创建原首批ACCEPTED_BATCH/PASS。

测试：新增真实CLI证据链9/9、原恢复27/27、原常规14/14。直接读取实际五批证据通过；本机完整恢复输入验证函数结果见ACTUAL_INPUT_VALIDATOR_RESULT.json。以上不代表完整生产CLI/原生SDK/H5/服务器状态通过。

实测入口位置为无空格本机副本，交付/执行源码SHA一致。RPC、SDK、H5外部动作仍用明确桩；正例实际调用序列index6→gate6→dispatch7各一次。负例均在预期位置拒绝，无后续派发或重试。第2–5原比较条件不变，仅以SHA定位本机同字节副本；C/E源文件未改。

原索引含1416场景和3元数据。第一次组装断言错误已保留在delivery，修正后完整新输出在delivery_final；无原证据覆盖。读取1416索引场景记录及冻结1416身份、原闭合checks，不重读场景/H5。

候选仍不可部署执行：run_id占位、output_namespace=null、production registry及213风险接受未取得、真实Linux恢复接合未执行；当前批准全部false。旧生产HELD未处理。顺序对正式预处理影响仍不作一致性结论。

完整原始输入/输出/调用trace位于test_results；完整SHA见根FILES_SHA256.json。仅交付事实，不作生产放行判断。
