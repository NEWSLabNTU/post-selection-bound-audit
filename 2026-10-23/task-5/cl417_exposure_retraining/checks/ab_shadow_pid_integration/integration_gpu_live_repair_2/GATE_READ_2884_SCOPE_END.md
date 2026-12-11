# CL417 现场退出读回
Tier 0 - 读回原回执以确定见证退出原因。
Action: read-only READ_2884_SCOPE_END.sh

cl635 active / v4。#2884 结束后按确切路径读取控制器输出、ready、终态、hold、传输及尝试文件是否存在。远端零写入；以 C01 经 C02 向 241 发送一次，禁止重发启动请求。[C01][C02]
```claims
C01 | exec | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_live_repair_2/READ_2884_SCOPE_END.sh | f900c029299fe7cc22d32f60033057969ecb2ddf369735657727b0499dff9843
C02 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
```
