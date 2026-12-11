# CL417 原生 CPU 验收与 GPU 送审准备
Tier 1 - 本轮整理执行前证据与审批缺件，GPU 一次尝试另行裁定。
Action: read-only

关闭 241 上候选导入、纯合成 H5 与四 worker CPU 验收。绑定原运行计划、报告和 SSH 2845 原输出 [C01][C02][C03]。保留首次观测的子模块摘要和仓库历史未核的边界；四个命名空间已观察到，独立 cgroup 未证。该 CPU 试验不消耗 GPU 尝试。不要重复 CPU 或 WSL 演练。

下一项是为负责人准备一次 GPU A/B 影子演练的决策包，沿用已接受的方案与影子入口 [C04]。用已绑定的合成材料逐项核实实验输入是否满足真实模型首批要求；列明已具备的正式影子应用、独立签署依据、配置、启动序列、观察器、判定器与逐件 SHA。若某项尚未生成，能在本地依原约束完成的直接完成，禁止伪造签署、引用正式授权或以占位摘要冒充实件。核实共享 241 本账户能否隔离并定向停止分离 job 和后代、SSH 中断后如何认领并确认退出。优先用已有记录；确有缺项可经既有包装器对点名的本账户路径做有界只读核实，禁止修改宿主 cgroup 或操作其他用户进程。若缺隔离委托或合规签署来源，请直接报具体缺件、责任方及所需最小决定。
区分启动前能验证的约束和须在获准尝试内观察的事实，例如 CUDA 逻辑设备与物理 UUID 的同进程绑定、真实首次前向。交付一项可明确批准或暂缓的动作，说明精确运行入口、一次尝试消费点、资源门、预算、结果未知时的停止处置。沿用共享服务器现场门槛，无需预约。在单独批准后才能部署、建立尝试标志或占卡。本轮不写远端、不运行可启动入口；生产 HOLD，C 留至 M_Y。
```claims
C01 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_retest_r2/REPORT_CL417_241_NATIVE_CPU_RETEST_R2.md | be6eb425a8ed272e6496ae4df84e3acb1191218159b4de003025a9f219122737
C02 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_retest_r2/RUN_PLAN_241_NATIVE_CPU_RETEST_R2.md | 49470bc59db794e4035ede6b4d05dfaaea0bc545832b69473c3cf8ca1f8abeef
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2845_10.4.42.241/stdout.txt | 7c44a2934d9c839fcdcfdeeb943ac93065240dd7a3f2ed50c0afa2d5cc536fc1
C04 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/REPORT_CL417_SHARED_GPU_BINDINGS.md | 66ddf836d9bd29db4076bcb4d1f87df4d8617e16d213a113faa04bb69a9c5ec8
```