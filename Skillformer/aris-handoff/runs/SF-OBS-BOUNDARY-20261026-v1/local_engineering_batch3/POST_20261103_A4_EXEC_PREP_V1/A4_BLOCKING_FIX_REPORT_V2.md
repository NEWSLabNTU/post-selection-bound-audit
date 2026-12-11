# A4 本地入口唯一修复轮报告 V2

fresh Codex same-family provisional 首轮发现：v1 在控制认证完成后才开始任务时限，回退了原 `formal_calibration_run_v3` 的整任务墙钟边界。

本轮保留 v1，新建 `a4_remote_stage_v2.py`。唯一语义修复是在 `run()` 入口立即记录 `started=time.monotonic()`，最终 deadline 使用 `started + request.limits.seconds` 与授权剩余时间的较小值。模块 pin、计划、五项 codec-1 复用证据、K 冻结门禁、逐任务批准、D0/V0 角色、U/预算、completion 和 GPU 空闲规则均不改。

新增 `test_a4_timeout_origin_v2.py`：真实合成 calibration fixture 完成控制读取时把虚拟单调时钟推进到 121 秒，任务上限为 120 秒；v2 传给 bounded worker 边界的 deadline 固定为 120 秒，不会重新获得完整 120 秒。测试替换 worker 调用，不启动训练、GPU 或网络。

K 仍未冻结，三份真实草案仍 DRAFT/null，A4 仍不可执行。本轮不修改真实 policy、合同或预注册，不连接服务器、不读取真实数组、不使用 GPU。
