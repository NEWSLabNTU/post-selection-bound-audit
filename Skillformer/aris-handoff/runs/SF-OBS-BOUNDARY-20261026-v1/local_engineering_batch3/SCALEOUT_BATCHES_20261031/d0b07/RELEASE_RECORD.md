# d0b07 occupancy release record

- occupancy window：`d0b07-t8-coexist-hold`
- 用户决定：T8 已结束；释放 `d0b07-t8-coexist-hold`。
- 实际恢复另一主线服务器批准行时刻：`2026-11-03T08:30:59.5952338+08:00`
- d0b07 工程状态：`NOT_RUN_WINDOW_EXPIRED`
- 原因：沙箱内固定 VPN 检查无法访问 CIM 资源，唯一无凭据 `rasdial` 返回 `Access is denied.`；随后固定 control-upload 启动窗口与 batch cutoff 均已过期。
- 服务器动作：0。
- `control-upload` attempts：0；`batch-extract` attempts：0。
- 真实 policy SHA-256：`5c5a6f3fbebe794b1b53e61695ced80748a9b7c8817bfa0dc14a5523e2f01abe`。
- `scaleout_batch_d0b07` 保持原样全锁：`execution_forbidden=true`、`active_action=null`、18 个授权开关全 false；未写 policy。
- 旧 bundle、审批、失败与 NOT_RUN 证据均保留，没有清理。
- 本记录只释放 occupancy hold；不授权 d0b08、服务器连接、真实数据读取、GPU、K、A4 或训练。
