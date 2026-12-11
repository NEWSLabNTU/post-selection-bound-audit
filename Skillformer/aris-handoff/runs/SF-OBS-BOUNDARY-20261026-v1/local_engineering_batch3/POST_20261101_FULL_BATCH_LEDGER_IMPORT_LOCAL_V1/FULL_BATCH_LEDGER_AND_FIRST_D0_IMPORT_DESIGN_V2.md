# 全量批次账本续接与首个 D0 导入设计 v2

状态：`LOCAL_DESIGN_ONLY / PENDING_REREVIEW / NOT_EXECUTABLE`。v1 原样保留。

## 1. 更新 v1 的过时文字

D0/V0 的本地全量准备不再等待真实 A。七个 D0/V0 工程点已形成 rchar 记录数项
候选，但用户尚未采用 12 MiB 系数；生产公式仍未改变。真实全量 plan 仍须在公式、
验收器和生产接线分别复审、用户决定后生成。calib04 继续锁定。

## 2. 权威账本与批次续接

每个角色只有一个 SHA 铂定的权威账本链。批次只能从当时 head 开始，结果只能在
完整验证为其后代时 fast-forward；分叉拒绝。每个成功父日志仍必须是
`NOT_STARTED -> RUNNING -> ENGINEERING_ACCEPTED` 两步。失败历史保留，不能自动
retry 或清理。

干净截止造成的部分完成只允许验收计划的严格已接受前缀。验收后从 post head
生成新 plan，剩余父日志保持 `NOT_STARTED`；失败或未闭合父日志不走此路径。

## 3. 首个 D0

`2021.05.14.00.01.18_veh-30` 的历史工程提取尚未正式进入 D0 ledger。正式 receipt-v2
服务器动作、白名单回读/复审及两步本地 ledger 转换仍须分别批准。

在导入前，plan v2 会拒绝调度该父日志，并要求真实 plan 明示 deferred：

```text
reason = legacy_first_d0_pending_receipt_import
```

导入后它成为已接受项，不能再次调度。任何届时 head 变化都必须重新 pin 并验证
祖先关系，不能沿用当前 revision 8 快照。

## 4. 与验收器的关系

批次验收器 v2 核对完整运行证据和账本转换，但不写账本、不生成 plan、不判断释放。
完整与 clean-cutoff partial 的具体路径见
`D0V0_RCHAR_LEDGER_ACCEPTANCE_DESIGN_V2.md`。本设计不授权服务器、真实数据、批次、
loader、GPU 或训练。
