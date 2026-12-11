VERDICT: PASS（upload 结果验收）。codec-1 task 有一项执行前必须完成的改动：重新绑定 bundle

## upload 验收（核对原件）

- **v1 条目** `a4_codec1_bundle_20261106_v1`：`ssh: connect to host … port 22: Connection timed out`，exit 255，没有建立连接，服务器上未写入任何内容，已登记为 FAILED_NO_RETRY。原件保留。
- 改用新条目 `_v2` 重新执行，依据是用户的再次批准（原文见 `CODEC1_UPLOAD_EXECUTION_V2/USER_APPROVAL_VERBATIM_V1.md`），符合规则。
- **v2 条目**：PASS，ssh_exit 0，stderr 0 B。远端返回 `UPLOAD_VERIFIED`，`verified_files` 的 32 项与 plan 完全相等。最终 plan 与草案相比只有 entry、remote_root、status、limits 四处不同，都在批准范围内。policy 中两个条目均已上锁，hold 未释放。
- **吞吐与 R：** 本地端到端约 128 KiB/s，其中包含 SSH 建连，而 RTT 为 1.23 s。各层超时都从同一起点计算，所以只有当训练跑到接近内层上限时，回传窗口才会变紧。即使在最坏情况下，远端加本地合计也约有 260 s 可用于回传。codec-1 产物预计约 9.6 MiB，base64 后约 12.8 MB，按 128 KiB/s 估算约需 98 s，24 MiB 满额时约需 192 s，两者都在窗口之内。**R = 96 s 保留，不改。**

## task 执行前必须先做：重新绑定 bundle

task plan 和 spec 草案引用的仍是 `a4_codec1_bundle_20261106_v1`（bundle entry，以及 controls 下的各条路径），但实际 PASS 的是 `_v2`。因此：

1. 只做机械替换：把 bundle 条目名和根路径从 `_v1` 换成 `_v2`。另外只允许改两项：`per_task_user_execution_authorized=true`，以及任务专用的 policy 投影 pin。替换后重算 spec、request（若受影响）和 task plan 的 SHA。
2. 生成相对已复审草案的字段级 diff，只允许出现上面三类变化，出现任何其他变化就停止。
3. 在 open 之前，用 policy 副本把重新绑定后的文件重跑一次：真实 v4 preflight，以及 task 到注入的 SSH Popen。两项都 PASS 才能继续。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。只读本地文件，没有连接服务器。
