# CL417 2895 handoff 与 2896 watcher 拒绝的独立证据

Tier 1 - 核对精确影子根中交接、消费、watcher 与退出回执。
Action: read-only

#2895 只证明已提交交接。#2896 未看到绑定 watcher。按原签认在回执不明时先核实已绑定的记录与原出生身份。当前只读请求固定 C04，首次命令核设备身份，随后只读同一 boot 和既有 R2 根。诊断不会追加 handoff、release、尝试或状态写入。[C01][C02][C03][C04]

```claims
C01 | sha | GATE_CL417_AB_GPU_HANDOFF_2893.md | 9c5f93d3a5d0b2d488f032f7b518fa26c936064e8b4fdadf96fc20f83db5799c
C02 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2895_10.4.42.241/meta.json | c641d99fc382fa607eb38cd57f6d70e32d00620bbc24bb34f5d42ca6fc3fa447
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2896_10.4.42.241/stderr.txt | 9ff688b6c5eeb03c4d05e79f62d14ad637ca062eb73e58044064d2c2fb3a29a9
C04 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_resume_mx_v3/CL417_241_READ_ONLY_GPU_HANDOFF_2895_DIAGNOSTIC.sh | ea6ad092b4e37dec8f746a754ba497462904b0948e8c23a3025f4c1251d6d9dc
```
