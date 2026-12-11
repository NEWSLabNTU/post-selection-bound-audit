# v1.2 薄批次控制补丁

本版本在 v1.1 生产入口旁新增独立 batch-control SQLite/Unix endpoint，不改变场景内容、H5 writer、科学步长或生产预算账本 schema。

实现要点：

- 哈希绑定的新批次登记和唯一末级输出目录；
- `COMMITTED/PASS` 同绑定幂等回执，不重复 charge；
- 哈希冲突、运行中、部分提交、门控失败均拒绝重放；
- commit 与 gate 两套状态，失败残留继续计费；
- PASS 绑定批次、manifest、gate/commit 版本摘要、已提交/在途、剩余名单和估算配置；
- 下一批一次性消费 PASS，现读 df，并要求 fresh live-ledger in-flight=0；
- 初始并发 1、内部线程 1、最高 4，仅允许批次边界经主会话确认逐级 `1→2→4`；
- 全批廉价身份闭合检查和 Task E 真实预处理抽样检查接口；
- 机器计划模板默认首批未批准，不能自动进入生产。

本轮仅运行两个本机隔离测试。没有连接服务器、生产 SQLite 或 endpoint，也没有部署或执行 `close-held`。
