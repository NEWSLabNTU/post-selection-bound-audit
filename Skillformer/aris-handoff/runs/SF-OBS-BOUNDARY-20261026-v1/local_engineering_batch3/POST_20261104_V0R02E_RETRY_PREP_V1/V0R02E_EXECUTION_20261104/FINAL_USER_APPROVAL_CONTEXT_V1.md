# V0R02E final user approval context V1

Received before policy initialization and before any VPN/server action:

> 确认 occupancy window 为 `v0r02e-hold`，由我担保且尚未释放；VPN 已连接、本机保持唤醒；另一主线当前无服务器动作且未来至少 60 分钟无新 preflight/launch；\`running=false\`、共存字段全为 null；批准并绑定 request `98fa827f…f954`、sidecar `258518f9…c95`、attempt `v0r02e-2021.07.23.00.10.00_veh-47`、review `a59aaace…5f14`；已知当前 I/O PSI 未达门槛，批准等待并可能失败，不放宽门槛。

This approval is interpreted only for the exact V0R02E request and the two sequential actions it defines. Control-upload must pass and be recorded before batch-extract may open. It does not authorize retries, cleanup, automatic reconnect, threshold changes, unrelated parents, B, mini, arrays, loader, GPU, K, A4, or training.
