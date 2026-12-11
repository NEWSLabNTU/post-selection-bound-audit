# d0b07 C2 VPN 命令补充集成记录

- 记录时间：`2026-11-03T00:06:04.9851762+08:00`
- 用户补充原文：`C2_VPN_CHECK_COMMANDS_USER_SUPPLEMENT_VERBATIM_V1.txt`
- 原文 SHA-256：`145895181170680ddcc419bf295e676a33d15f9256abaec0074babab42e9b9d1`
- 作用：只把 C2 的本机 VPN/路由检查与一次重连写成确切命令；不改变批准范围、时间窗口、门槛、停止规则或 hold 规则。
- 应用内一次性 heartbeat：`d0b07-04-00`，状态 `ACTIVE`，仍为下一次本地 `04:00`、`COUNT=1`；更新后的本机 automation 记录 SHA-256 为 `9f8805a78f7bfd80e4f250f88a0a01b1e9f76d48d43004df2ff525abd192f9d3`。
- 唤醒提示已绑定补充原文 SHA，并明确：每个动作 open 前按顺序运行 `Get-VpnConnection`、`Get-NetRoute`；任一不满足时只运行一次不带凭据的 `rasdial NEWSLAB442`，等待两分钟后复查；仍失败或要求凭据时记录 `NOT_RUN_VPN_UNAVAILABLE` 并保留 hold。
- 检查和重连不得使用 SSH，也不得连接服务器 22 端口。
- 既有 `CONTROL_UPLOAD_approval.json` 未修改，SHA-256 仍为 `1ad87ba5e3cde0ead6b6e8f20f1f811f71334ce78f91ad96779fd281aa3a4d2e`。
- 既有 `BATCH_EXTRACT_approval.json` 未修改，SHA-256 仍为 `1b2af3e001edbe653ee4dbdaaf70cc35970a83c9393939945bcbe9ab519807cc`。
- 本次只做本地记录和产品内 heartbeat 提示更新；没有检查 VPN、运行 `rasdial`、打开 gate、使用 SSH、连接服务器或触碰数据。
