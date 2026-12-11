# A4 本地入口 V2 Claude cross-model 重审请求

请只读核对首轮唯一 blocking：`a4_remote_stage_v2.py` 是否恢复原 calibration 入口从 `run()` 开始覆盖认证、初始化、数据访问、计算和提交的墙钟上限，并核对 `test_a4_timeout_origin_v2.py` 的虚拟时钟反例。

同时确认 v1 保留；K 未冻结；三份真实草案仍不可执行；五项 codec-1 复用证据、逐任务批准、角色、预算/U、completion、GPU 空闲和无自动重试规则未回退。首轮 non-blocking 只保留记录，不在本轮扩修。

不得连接服务器、读取真实数据/数组、使用 GPU、修改 policy、init/open 或启动 A4。同家族临时复审已给出 PASS，但它不能替代本次 Claude cross-family 重审或解锁 A4。请输出 PASS/BLOCK、blocking/non-blocking、实际读取范围、审查者身份、模型家族及会话是否 fresh。
