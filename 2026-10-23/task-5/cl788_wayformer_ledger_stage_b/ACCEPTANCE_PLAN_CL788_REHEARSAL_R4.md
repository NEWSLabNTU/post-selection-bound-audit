# CL788 演练 r4 验收计划

Tier 1 - GPU 识别或保护线错误会影响训练或演练证据。先以本机替身复核，再在每次实际 GPU 步骤进入前核对。
Action: none

本机替身入口为 `code/test_gpu_rehearsal_r4.py`，摘要见 C04。登记和判据见放行 01 r2 及补充 02。此次证书保持单进程逐动作前向。批大小、窗口顺序、模型、缓存、数值比较沿同一登记 [C01][C02][C03][C04]。

| 性质 | 值和依据 | 通过例 | 单处修改应拒绝的例 |
| --- | --- | --- | --- |
| P1 设备 [C01][C04] | 固定 GPU 0 MIG UUID，当前 step 开始读回进程占用。训练若在跑，其 PID 归 GPU 1。 | 目标 MIG 空闲，训练在 GPU 1。 | 改可见 UUID 为 GPU 1，或附上一条 MIG 活跃 PID。 |
| P2 护栏 [C01][C04] | 同一个训练文件的完整 batch_s 行，基线最新 60 行，运行期间取从基线边界后的最近至多 60 行。相对升幅严格大于 10% 触发。 | 0.400 秒基线，1.10 比率边界可进。 | 改同长度窗口步时到 0.460 秒，触发；文件 inode 单处改动时也拒绝采样。 |
| P3 停演练而保留回执 [C01][C04] | 进程内监视观察到超过保护线时退出自身。 | 模拟超线时调用演练的停止分支一次。 | 模拟保护线未超时不触发。 |
| P4 修改范围与实测 [C01][C03][C04][C05] | r3 与 r4 的非 GPU 分支逐字相同。前向适配器原返回值及身份保持同对象，保留动作数、批大小、耗时与逐批峰值。 | 合成 3 行的前向结果原样返回，测量含 3 行和指定峰值。 | 改绑定种子或窗口键，r4 的 GPU 入场条件拒绝。 |

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md | 5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b
C02 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_02_CL788_REHEARSAL_FACT_CORRECTION.md | 4db695d1395a58ff67e70be3124497ba0b1f055b9c16fc214837b4a43ec6cd6b
C03 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r4.txt | 31bb652b4acc956ba15e541a3a46e3c9cb0d2c816e7341db23d63b3124896914
C04 | sha | cl788_wayformer_ledger_stage_b/code/test_gpu_rehearsal_r4.py | e4074d8db91da5f72c1193a8c73bc201f6850a1fd8d5e71a4021f96df79551cb
C05 | sha | cl788_wayformer_ledger_stage_b/records/RUN_STAGE_B_R3_TO_R4.diff | 9b84706e591679e712a2c7afbf79b09adb581d3658d889bb2289d6e7da2256b4
```
