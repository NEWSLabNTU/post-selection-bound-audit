# d0b09 occupancy release record

- occupancy window：`d0b09-hold`
- 实际恢复另一主线服务器批准行时刻（Asia/Shanghai）：`2026-11-03T13:24:20.2121814+08:00`
- 释放依据：用户在批准中预先规定，只有 runner 正常结束、所有已启动父日志通过验收、证据核对无误，且先完成 `record-result` 并确认全锁后，才自动释放。
- runner 状态：`COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`；41/41 父日志通过固定 validator v4。
- batch-extract record-result audit SHA：`bd6424dd2a777fbfaf2f8d2c6e4376a4a56b5154ea1838e89fa95d635e84c6e4`。
- 释放前 policy SHA：`a9c950f602f391629802f3f1d261b3b0baa41db77ca45990c852deb6bfb0bcde`；`execution_forbidden=true`，目标条目全部授权开关为 false，control-upload 与 batch-extract 均为 PASS、attempts 均为 1。
- 无重试、无自动清理、无自动重连；没有打开数值数组、运行 loader、使用 GPU 或读取另一主线路径。
