# 本机固定恢复接线 v0.5

仅三处实现变更：严格 E SHA 更新；batch6 request 投影；adapter runtime batch 两字段传播。C/E源码未改。

最终同一实现59项符合预期（9新PRODUCTION控制路径+27恢复+9历史证据+14常规）。PRODUCTION正例实际到dispatch7边界，由原CLI拒绝hard_stop桩回执，exit1是预先明确的测试停止，不是生产成功。RPC/SDK/H5写入为桩；E全对象校验、cohort/expectations实际运行。

初轮两个夹具问题保留：误期望PRODUCTION接受hard_stop；第7批桩只给首recording回执。只修测试夹具，生产实现测试前后未变；第二轮59项对同一源码完成。

审批候选已绑定拟部署/输出路径及当前代码，但尚不是可只翻approved就运行的最终计划。E现有契约要求计划内213 accepted=true且与外部批准全对象相等；C要求registry approved/production_authorized=true。当前均保持false。改变这些值将改变registry/总计划SHA，需用户明确决定后再冻结；本轮不擅自接受风险、不改授权契约。

历史预算采样2026-10-25 05:04:29.691Z，只作算术预测，不是当前现场通过。启动前仍核服务/两HELD/退出身份/来源/预算/df。旧1GiB HELD不动；新index HELD关闭为独立待批先行操作。正常runtime收尾权限与异常失败残留另批严格区分。

v0.6已接受原生ISO index→AutoBot结果仅引用；本轮无SSH/服务/预占/转换/H5/close。213历史连续性缺口未消失；顺序影响仍为正式全量H5/训练前关口；WF/dev/fullH5/training不在范围。
