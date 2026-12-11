# CL417 共享 GPU 调度与影子包复审
Tier 1 - 本轮准备和只读核实可复核。现场执行和正式资源使用继续由负责人裁定。
Action: none

**已撤下预约门槛。** 共享 241 的影子入口按实际资源检查和单次尝试预算运行，现场与生产保持 HOLD。四个点名依赖已按候选摘要取回。本机 WSL 已用原缓存方法、POSIX 映射与原合批路径验证四 worker，共 4 批 512 条合成 H5，四个 worker 都已退出。[C01][C03][C11][C15][C19][C26]

## 第 0 步与 241 只读实测

裁定 SHA 与发送值及回执一致，回执末行 `RESULT: PASS`。旧 CPU 报告及原始记录、v5r3 候选 start/watcher 的绑定均匹配。裁定已明确旧场地预订条款失效。本轮基于原包装器的唯一现场只读请求 SSH #2832，核对了请求、响应、远端退出码和空 stderr。这次读取用于资源快照与四个精确依赖，未读正式数据或创建远端文件。[C01][C02][C03][C04][C05][C06][C07][C08][C10][C11]

| 观察项 | 23:25:59–23:26（台北时间）实测 | 后续同一检查点的条件 |
|---|---|---|
| 241 GPU1 | RTX 5090，BDF `00000000:04:00.0`，UUID `GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581`，总 32,607 MiB、已用 12,586 MiB、空闲 20,021 MiB | watcher 核实物理卡、显存至少 16,384 MiB、MPS 和本账户占用，start 再读，job 按原 `free_enough:A` 及不明状态的规则复查。[C05][C06][C08][C12] |
| MPS、进程与负载 | 原生 GPU1 表未见 MPS。四个计算 PID 的属主均可见且属于其他账户，GPU 利用率 99% | 保留候选的等待与退出逻辑。采样仅反映当时状态，不能保证下一检查点的资源或吞吐。[C05][C06][C08][C12] |
| 输出空间 | `/home/thsxw/cl417_exposure` 在 `/dev/sdb1` 的 ext4 `/home`，可用 4,436,103,282,688 字节。拟用 `ab_shadow` 尚不存在 | 须核新影子运行实际输出文件系统，使用原公式扣 4,294,967,296 字节后仍至少 150,000,000,000 字节。宿主退出回执另留 256 MiB。[C05][C08][C12][C18] |
| 账号、栈与隔离 | `thsxw` UID 1000090，Linux 6.8.0-138-generic，驱动 610.57.04，CUDA UMD 13.3。点名元数据见 Python 3.10.22、torch 2.11.0+cu128、h5py 3.16.0、NumPy 2.2.6、pytorch_lightning 2.6.6。记录的是 SSH 会话的命名空间与 cgroup | 实验要实证影子进程自己的 PID、挂载、网络与 cgroup，以及 NVML/PID 视角和 CUDA 可见性映射。[C08][C10][C18][C24] |

## 依赖、Linux 首批与四 worker

- 从候选 payload 点名的 `UniTraj_dea7c744_worker_patch` 树取回 `unitraj/datasets/types.py`、`unitraj/utils/visualization.py`、`unitraj/configs/config.yaml`、`unitraj/configs/method/autobot.yaml`。四份原件均通过远端与本地重算 SHA 和长度核对。原绝对路径、期望 SHA 和观察值在回执逐项保留。[C05][C08][C09][C11]
- 本机 Ubuntu WSL 用 Python 3.10.12、`torch 2.8.0+cpu`、h5py 3.6.0、NumPy 1.21.5 验证。WSL 现有环境没有 pip，CPU torch 与依赖使用点名 wheel，在工作区从官方分发取得并按名单解包。CUDA 保持隐藏，训练入口没有运行。[C09][C14][C15]
- Linux 正例沿用 Windows 已绑定的缓存读取方法及原 `entry_samples` 和入口 loader 函数。冻结了 512 条、batch 128、四 worker。原 POSIX 路径映射将全部 512 条指回本地 H5，成员及 H5/索引 SHA 通过。单改一条映射前缀的反例由原规则拒绝。实际四个 worker 各分派一批，合成数值与索引顺序对应，读取 512 条后四个 worker 均退出。[C04][C13][C14][C15]
- **完整 UniTraj/Lightning 导入仍待核。** WSL 缺 `omegaconf`、`metadrive`、`scenarionet`、`scipy`、`tqdm`，也不是 241 的完整绑定栈。本轮核到了四份源码和配置 YAML 的来源。完整导入仍要核对 241 候选解释器的 .pth/模块绑定，尤其是 MetaDrive 和 ScenarioNet 的 editable 路径，不用替身补证。Linux H5 清单含本地 POSIX 路径，不能直接带到 241。影子输入落位后要重生成并核 H5/索引/根和成员清单摘要。[C05][C08][C09][C11][C15][C18]

## 修订入口、候选差异和退出

| 材料 | 实际修改与当前验证 |
|---|---|
| `start_shared.py`、`site_lock.shared.pending.json` | 移除预约起止，保留精确 241 账号、UID、命名空间、cgroup、磁盘、逐文件摘要及独立批准。批准后的单次 GPU 阶段仍按 45 分钟上限，最多 2,580 秒行动加 120 秒退出留量。创建并持久化独占 `attempt_started.json` 时消费尝试并记单调时钟。时长只作为上限。[C01][C16][C18][C19][C26] |
| `shadow_sequence.sh` 与 `watch_shared.py` | 影子序列只进入本尝试的 M_X watcher。保留 `cards`、`wait_card`、`gate`、`wait_release`、`run_start` 五个原函数体，静态 AST 对照一致。前序改成隔离的合成终态和已退出进程，release 绑定影子身份及 start 字节，M_Y 不在影子序列。需另建经审查的前序证据与 release，当前未生成。[C06][C09][C16][C18][C20][C22] |
| `start_241.sh`、`verify_deploy.py` | 保留 GPU1、总线/显存/MPS 快照、空间公式、分离 job 方式。生产内嵌路径与动态 payload 替换为结构化影子清单。该清单核合成 H5 的大小、mtime、文件摘要和链接、两份索引、成员清单及已审签署依据，部署前复查盘空间。原 14 个程序按候选摘要校验，部署后再哈希，应用/job/payload 走原入口。此为未执行的等序派生，动态清单及实际部署还待核。两份 Bash 通过仅语法解析。[C05][C09][C16][C17][C21][C23] |
| `observe_shared.py`、`check_shared.py` | 移到同一 241 影子树布局，通过尝试账、PID/NSpid 和 start ticks、UID、argv、cgroup、NVML GPU UUID、原生预算和首批文件关联 A/B。当前关联规则接受明确 UUID 可见性和对应 `cuda:0` 的物理证据。仅有整数 CUDA 编号或 PID 视角不明时，现场仍待核。丢失回执保留 UNKNOWN，不重复执行。两个程序均只静态核对。[C09][C16][C18][C24][C25] |

本账户的退出方法随隔离绑定。正常使用原作业在 epoch checkpoint 后读取的影子停止请求，再核原始退出状态。超时或只见 wrapper 结束时，按已捕获的 UID、PID、启动 tick、影子 cgroup、argv 与尝试身份重新识别全部子进程。在已授权的同账户范围内，才可用绑定 PID 的机制对本次确认存活者做定向停止，随后复核 cgroup/进程和 GPU 计算列表。确需人工处置的情形为 cgroup 无委托、进程身份不可验证、连接或回执遗失、或本次已确认进程超过退出留量仍存活。拟用隔离及此退出能力尚无现场证据。[C01][C05][C08][C18][C19][C24][C25]

## 留给现场复审的绑定

实际影子根目前不存在。待填的是该新根的真实挂载和隔离实证、同卡映射、影子 H5/索引的绝对路径和字节、正式影子应用和独立签署依据、合成前序的已退出 PID 及双字段终态、部署清单及其摘要、一条记录的 watcher 摘要表和单次批准。原生产签署件与正式数据留在原范围，CPU fixture 的接受依据只证明本地字节绑定。现有包已经提供序列、watcher、start、部署核实、观察器、判定器的实际静态字节和差异，动态清单没有占位 SHA。文件清单给出逐文件路径、大小、摘要及来源，离线 wheel 摘要见其原始展开记录。[C01][C03][C09][C14][C15][C18][C23][C26]

操作范围自本回合裁定核验到交付冻结。来自 Codex 调用记录的操作扫描为一次 241 点名 SSH 只读，回执位于包装器日志，其他操作为逐文件本地读取、官方 CPU wheel 本地获取与解包、合成 CPU 四 worker、阶段脚本生成及静态检查。新增部署/启动入口执行、远端写入、生产源修改、尝试标志、GPU 作业、预约与删除均为零。未执行整套 shadow 启动，也未向实验室发出调度请求。既有 poll4 独立运行，C 留在 M_Y 节点。[C01][C07][C09][C15][C16][C17]

```claims
C01 | sha | RULING_CL417_SHARED_GPU_SCHEDULING.md | d2783190bdc9f2d6e1bd86c094f834379b1ae21a6cecef14aa96f456f5f1fafd
C02 | sha | CLAIMS_RULING_CL417_SHARED_GPU_SCHEDULING.txt | 3530cb83a387af3333199c47f7249931c0351f8ee6bc39e50730117a3292995f
C03 | sha | cl417_exposure_retraining/checks/ab_site_loader_bindings/REPORT_CL417_AB_SITE_LOADER_BINDINGS.md | 06135f7754265a07a5643a28243d629815700816ac8cd57a3a591e91760a5d3f
C04 | sha | cl417_exposure_retraining/checks/ab_site_loader_bindings/records/cpu_probe.txt | e73f2ba91655d6d91161dd29c5ad43aeebf6333080d0c100f220fb4752eb7d28
C05 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/package_final/scripts/00000000_04_00.0/cl417-mx-s20261007-v3/start_241.sh | 06ecde0dd250890df2f48910a9ce98534f0616edb0d1236d271dbdcc4926356b
C06 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/watch_241_v5r3.py | 9b5b5a5a4c3751f9eefc0d03d6dfea362080398f7418a249c090bc683064c3e5
C07 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2832_10.4.42.241/meta.json | 06a02666931dfe2d6a3fa6a74c8a649ebf39ed17bc8d9fddb2430c5815cd6cff
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2832_10.4.42.241/stdout.txt | e76e6121fff4a0e7684625cec875bf45af48d5b5c495b513b4610a4d7f423bad
C09 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/bundle_inventory.json | 28fad0aa30958dcfa2a52c1eed8fa1ff6a640744aa34d0aaea24a622ebff6a59
C10 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/read_241_shared.sh | ac8783716829cc748c57b70e41cacaf3748dae45830e27dd2b34b6be174487ce
C11 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/records/recover.txt | 7d6b97f95af59de53ad11bc8fe482c5c66f974991976c760cc170c675919692e
C12 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/records/snapshot.txt | 83e0923e7ad79325a4a76755ac000cda0078ac2b01e2b6d043df18ed58bb3c41
C13 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/linux_four_cases.json | 24e11c64bc5b0943fb57e0da0728d43ef428026d6d39fa995ec9e066c618100a
C14 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/linux_four_workers.py | 84fa0d87de53176d0e2aabe7da8568a1fc6b4fa10121f64d4b02916b98789449
C15 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/records/linux_four_workers.txt | 9668e848066e8eb4b23cefcf4452a8c945c98bfce7112befa9f550d160e951c7
C16 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/records/audit_shared.txt | 523f63f7e39da38702d703f16c079a11f1dc25973732e1b1077a5bc16cfb6f5e
C17 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/records/static_shell_check.txt | 6630ed2d933ed60f198cb3c2a4ec342b0234ed0b0ca3e19303c689b57dceb9ff
C18 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/staged/shared_contract.json | 49300db5a89f0b43a7aa43f1ac6fe3f9e8c8caace9ea73329a04b1167287b7a5
C19 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/start_shared.py | ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310
C20 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/watch_shared.py | 5991ba697ffa5a960342a86b620c74f52d980ed65db962bafba8f23a9726cfc9
C21 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/start_241.sh | e758393f7b08f44d5b9d8a94007033e2a7c0719c84c1da303b34de1a526a7365
C22 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/staged/shadow_sequence.sh | b5d0ae164496e1228efd9f7836b1f36f0658613b01847af844d61e0f0c5955ec
C23 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/staged/verify_deploy.py | 901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c
C24 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/observe_shared.py | 58d7af37818f6f66c33bd3d349908b89f63147fe70c93267dd1c29c00219ef44
C25 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/check_shared.py | 193f7871a14d974b6dea2c8cd43a2f745df4738dbb1cf49887358b9db3f541ca
C26 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/staged/site_lock.shared.pending.json | 0284ec4e529bf735bb2d6d059f3b97ae03915ebc9d66c636e88efcdac358c0f4
```
