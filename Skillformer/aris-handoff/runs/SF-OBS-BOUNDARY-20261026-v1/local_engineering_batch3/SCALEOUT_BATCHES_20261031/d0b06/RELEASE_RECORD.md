# d0b06-t8-coexist-hold 释放记录

- contract：`SF-OBS-BOUNDARY-20261026-v1`
- batch：`d0b06`
- occupancy window：`d0b06-t8-coexist-hold`
- 实际恢复时刻：`2026-11-02T22:34:17.3823965+08:00`
- 释放类型：按用户在 d0b06 批准中预先规定的条件自动释放。

## 条件核对

1. control-upload runner 正常结束并完成工程验收；120/120 文件通过，result 已登记 PASS。
2. batch-extract runner 正常结束，40/40 已计划父日志均为 `ENGINEERING_ACCEPTED`，没有未关闭父日志、失败、部分完成或状态未知。
3. 固定 validator v4 exit 0，状态为 `BATCH_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY / COMPLETE`；本地独立核对覆盖整个 hold 内的 1 条 control-upload SSH 和 40 条 worker SSH。
4. batch-extract 已执行唯一一次 `record-result PASS`；result audit SHA 为 `51d2fd85fb8482b5d28b2a5c22f4e4339f9e35b8b78d67e132a9d0501707c3ec`。
5. release 前最终 policy SHA 为 `d80e087eb43a505f4c73f81633299f492151fb8876994dfc1ab28ca45df34265`；目标条目 `RESULT_PASS_RECORDED`，全部授权开关为 false，`execution_forbidden=true`，`active_action=null`。

因此，从上述实际恢复时刻起，恢复另一主线的服务器批准行。正在运行的 T8 不受本次释放影响。

本释放记录只固定占用状态；它不授权新的服务器动作、下一批、loader、K、A4、GPU 或训练。本记录形成时没有新增服务器连接。

