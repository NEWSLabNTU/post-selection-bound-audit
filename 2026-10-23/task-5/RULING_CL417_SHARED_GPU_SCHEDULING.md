# CL417 共享服务器调度更正与接续
Tier 1 - 本轮修订本地影子准备材料，现场试跑另行决定。
Action: read-only

用户说明实验室共用服务器按现场资源门槛安排，无固定预约时段。撤回前次派发对预定起止时间、单独预约场地的要求。按原目标 241 GPU1 核候选；把采样时间、动态资源门槛、批准后单次尝试预算和退出责任分别记录。一次快照不保证随后资源；在既定检查点复核，保留原有等待和退出语义。显存、MPS、卡身份、作业复查及输出盘空间条件继续适用 [C03]。隔离性质须有实证，可在获准的共享环境上实现。时长预算是上限，不是预约。具名外部操作者或专人值守并非新增门槛，应说明如何在本账户权限内识别、停止并核验本次影子进程；确需人工处置时再列技术原因。

接受 Windows CPU 缓存方法、成员校验和首批证据 [C01][C02]。继续完成本地复审包：核对报告所列缺失源码的来源和摘要；验证 Linux 导入、四 worker、合成 H5 索引与影子应用绑定及签署依据。逐项标明已测或仍缺，缺原件则给出确切路径与摘要。审查实际入口和 site_lock 对预约起止的硬编码，必要时另存修订版，保留单次批准、尝试消费点、身份绑定和运行超时；不改生产候选。把影子序列、实际 watcher/start、观察器与判定器的字节和差异一起提交。按原许可和记录包装器，可对 241 点名设备、实际输出目录和点名依赖作有界只读核实；禁止递归搜文件、读取生产数据、探测其他节点或申请预约。未授权远端写入、GPU 试跑或建立 attempt_started.json。真实占卡及生产维持 HOLD，C 留至 M_Y。
```claims
C01 | sha | cl417_exposure_retraining/checks/ab_site_loader_bindings/REPORT_CL417_AB_SITE_LOADER_BINDINGS.md | 06135f7754265a07a5643a28243d629815700816ac8cd57a3a591e91760a5d3f
C02 | sha | cl417_exposure_retraining/checks/ab_site_loader_bindings/records/cpu_probe.txt | e73f2ba91655d6d91161dd29c5ad43aeebf6333080d0c100f220fb4752eb7d28
C03 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/package_final/scripts/00000000_04_00.0/cl417-mx-s20261007-v3/start_241.sh | 06ecde0dd250890df2f48910a9ce98534f0616edb0d1236d271dbdcc4926356b
```