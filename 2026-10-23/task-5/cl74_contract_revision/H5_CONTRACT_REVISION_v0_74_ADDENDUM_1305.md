# 修订 v0.74 增补 13:05（事实更新，规则不变；APPROVED 文件 b1022060… 保持不动以维持配置绑定）

依据：CL v0.75 阶段 A 报告 §6(1)（`cl75_driver_v4\STAGE_A_REPORT.md`）。

- **§5.3(2) 更新**：`provenance.jsonl` 的逐条追加**已核不经**写前 Quota 检查——provenance 补丁（8eb457b6…）第 117 行直接 `open(…,'x')`，第 152、1137–1144 行直接 write；已落盘部分只被下一次 H5 写入（`BoundedFile.write` 前的 `quota.check`）或下一次 `quota.write_new`（`native.log`）的扫描看见，属滞后检查；内核级只有逐文件 `RLIMIT_FSIZE = R` 兜底。产物目录内的 EXPECT 外壳输出（`expected_set.json` 等）同样不经 Quota，计量时已存在即进入账本 actual。
- **§5.3(3) 更新**：措辞由"未核路径"改为"已核不经写前 Quota 的 `provenance.jsonl` 逐条追加"；全路径峰值 ≤ R 仍未证明；FSIZE 不改。
- **§6 实施事实登记**（来自阶段 A）：训练批产物目录文件数将为 16 = `d_parent.MAX_FILES`（WRITE 12 + VERIFY 2 + EXPECT 2），多一个即停；checker 身份路径改为 `EXISTING_FROZEN_START_TOKEN`，conversion binding 三项核对由 worker 承担并按类 II 判；每批新增 EXPECT 外壳（本地扫描约 19 min + 服务器 checker 约 9 min，服务器实际值待阶段 B 测得）；验证器 v2.2 = v2.1 + 报告路径参数（diff 3 处，5 夹具回归一致）。
- 本增补不改变任何判据、状态或审批项；阶段 B 的配置绑定仍指向 APPROVED `b1022060a1adb66e87be511e8bb704ac4bda384154d34aaae02ff974ccd0f005`。
