# CL v0.98 本地开发：T4–T6 等卡脱离执行（草稿，待用户批准后派发）

依据：RULINGS_2026-11-01_1129_corun.md（79fe9108306b265fde8b677c7f6e44b1d34339f218c2cbf52934d9694dc6618d）；T2T6_EXECUTION_REPORT_CL_v0_98.md（1b288b83…）；APPROVAL_NOTE_CL_v0_98_T2T6_execution.md（6217f100…）。
范围：只做本地开发与本地列示，不连服务器。交付后停。

1. 复用与隔离
   - 复用已部署代码、五个已批准环境条目、路线 A、entry_lr_adapter（drop_verbose_keyword_v1）、全部测试取值、第 0007 批 8 个样本、T4–T6 的 10 个运行计划（从 t4-a 开始，T2/T3 不重做）。
   - 新工具目录 tpack_r4w，新运行身份，新远端作业目录。不得读写或复用 tpack_r3g 的部署目录与 attempt_01。
2. 启动（一次 SSH，随后断开）
   - 先做只读检查：nvidia-smi；身份；账本守护进程经 status RPC 存活；只读 logind 配置中的 KillUserProcesses 与本账号 linger 状态。
   - KillUserProcesses 为 yes 或无法判定时，不启动，报告后停。
   - 排他新建作业文件；以 setsid 脱离启动，stdin 接 /dev/null，输出写作业目录；记录 PID、start_ticks、argv；然后结束 SSH。
3. 等待
   - 每 1,800 秒只读查询目标卡一次；从启动起计，总上限 86,400 秒。
   - 等待期间不预占、不写账本。到上限仍未启动：写终态 never_started 后退出。
4. 启动判据（每个运行在预占前现场检查）
   - A 空闲：沿用现有 GPU 门。
   - B 共卡：查询完整；compute mode 为 Default；卡上没有 MPS 类进程（M、M+C）或 nvidia-cuda-mps-server；所有计算进程均属其他账号，本账号零个；剩余显存（total − used）≥ 8,192 MiB。
   - 处置：
     - 仅因剩余显存不足而不满足：继续等待（仍受总上限约束）；
     - 出现本账号进程、查询不明、MPS 或 compute mode 非 Default：整个作业停止。
   - 每个运行记录走的是 A 还是 B，并保存完整快照。
5. 自身显存上限
   - 所有 T4–T6 运行（不分 A/B，统一）在首次 CUDA 分配前调用 torch.cuda.set_per_process_memory_fraction，使本进程分配器上限为 4,096 MiB，device 0。
   - 运行结束时记录 max_memory_allocated 与 max_memory_reserved。
   - 报告中写明：该上限只约束 PyTorch 分配器，不含 CUDA 上下文。
   - OOM 视为运行失败：停止，不重试。
6. 运行之间判据不成立：回到等待。不消耗未预占的身份；已完成的运行保留；有依赖的运行（T4 双跑比对、T5 恢复、T6 截断）保持原顺序。
7. 账本
   - 每个运行照旧预占与结算，预占前读 status RPC。
   - 守护进程不在：停止。不得启动或重启守护进程。
8. 停止语义：不重试、不发信号、不清理；遗留预占交人处理；写终态文件。
9. 状态读取（单独工具，只读）
   - 每次 SSH 由用户单独批准，一次一个。
   - 只读点名的作业状态、输出和证据路径，以及作业 PID 与 D0 守护进程 PID 2553001 的 ps 信息；每份文件设大小上限。
   - 不发信号，不在服务器上写入。
10. 不在范围内：T7、T8、正式训练；任何实验取值的改动。
11. 交付
    - 代码、交付清单、读写清单、执行申请草稿。
    - 测试，含变异检查：判据 B 的各分支、等待上限、本账号进程停止、MPS 停止、中途回到等待。
    - 批准行：启动为「批准 CL v0.98：T4–T6 等卡脱离执行」，读取为「批准 CL v0.98：T4–T6 状态读取」。
    - 不带 --confirmed 做本地列示后停。
12. 报告中一并回答：
    - 本账号无 linger 时，脱离进程与 D0 守护进程在 SSH 断开后能否存活？现有证据是什么，缺什么？
    - 启动时的 logind 只读检查具体读哪些文件？
