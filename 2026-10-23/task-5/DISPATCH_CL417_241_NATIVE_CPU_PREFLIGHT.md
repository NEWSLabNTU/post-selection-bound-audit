# CL417 共享 241 原生 CPU 预检
Tier 1 - 只使用纯合成输入和短时同步 CPU 子进程；运行时环境错配可从原始记录复核。
Action: run cl417_exposure_retraining/checks/ab_shared_gpu_bindings/linux_four_workers.py

接收本轮 CL417 报告的静态与 WSL CPU 范围 [C01][C02]。用户明确必要测试应在原生服务器做。本次许可包含下述临时测试文件和 CPU 测试；[C03] 对对既有项目、环境、正式数据和生产状态只读。GPU A/B 与生产仍 HOLD。不要继续在 WSL 补装缺失依赖。
在已授权的 241、原账户、原 SSH 包装器下，先核目标、解释器、既有启动标志及模块路径。按原纪律首条服务器查询为 nvidia-smi。先审定将执行的 CPU 探针、依赖和输入，固定摘要，核无启动训练、下载、读取真值或占卡的副作用。同步执行，有超时且可确认本次 CPU 子进程退出。只准在本账户任务目录下独占新建、与影子尝试及生产目录分开的 CPU 预检目录；冲突则保留原状。本机保留请求、退出码、标准输出和错误。禁用 GPU、网络下载和向既有缓存写入，将确需的临时缓存指向本次目录。禁止安装包或改软件环境。目录与共享资源状态不明先核清，不能确认归属时不写。
1. 用实际候选解释器、入口相同的路径初始化及正式依赖解析办法测试 UniTraj/Lightning、MetaDrive、ScenarioNet 等真实导入，逐项记录模块实际文件、版本及相关 .pth/editable 解析。只用元数据或替身不能算导入通过。完整导入会触发正式任务时停在最后安全边界，说明原因。
2. 在 241 的新 CPU 目录内生成纯合成 H5/索引/成员清单，重算绑定并通过真实 CPU loader 读取四 worker 首批，核身份、内容、退出和路径。使用 WSL 已核脚本和基线 [C02]；如需本地改探针，先留存差异与摘要。已有替身反例不重复，重点检验服务器运行时差异。
3. 在不修改宿主配置的前提下查明本账户可用的隔离方式、GPU PID 可见性和拟用输出路径所在挂载的空间；如可在同一拟用隔离机制内运行短命 CPU 探针，则记录探针自身的 namespace/cgroup、挂载及退出。SSH shell 的状态、库版本、CPU 探针均不能替代训练进程的 CUDA 逻辑设备至物理 UUID 映射。不能在当前权限核定的项列出理由。
仅允许使用前次报告和已点名的本地、远端精确依赖；不从根目录递归检索。先做相互独立的可行项。禁止创建尝试标志、调用影子序列或训练入口、占 GPU、触碰其他用户进程和使用正式签署件。把真正仍待单次演练解决的 A/B 项、独立签署依据和批准前缺件分别报告。无需预约，不要求在共享卡空闲时才做 CPU 检查。
```claims
C01 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/REPORT_CL417_SHARED_GPU_BINDINGS.md | 66ddf836d9bd29db4076bcb4d1f87df4d8617e16d213a113faa04bb69a9c5ec8
C02 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/records/linux_four_workers.txt | 9668e848066e8eb4b23cefcf4452a8c945c98bfce7112befa9f550d160e951c7
C03 | exec | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/linux_four_workers.py | 84fa0d87de53176d0e2aabe7da8568a1fc6b4fa10121f64d4b02916b98789449
```