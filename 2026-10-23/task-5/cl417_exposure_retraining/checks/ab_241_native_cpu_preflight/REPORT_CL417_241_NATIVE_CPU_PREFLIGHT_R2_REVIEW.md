# CL417 241 原生 CPU 预检 r2
Tier 1 - 点名依赖、隔离和退出证据可复核。GPU A/B 与生产保持 HOLD。
Action: none

## 第 0 步与结论

派发 SHA 与收到的摘要、回执一致，回执末行是 `RESULT: PASS`。三条上游声明的文件摘要重新核对一致。上游以 WSL 四 worker 结果作为对照，并明确将真实运行时导入留待 241 核定，派发时无具体矛盾。[C01][C02][C03][C04][C05][C06]

1. **原生验证部分完成，阻塞于两个 editable 目标。** 241 原解释器实际导入 NumPy 2.2.6、PyTorch 2.11.0+cu128、PyTorch Lightning 2.6.6、Lightning Fabric 2.6.6、h5py 3.16.0、OmegaConf 2.3.1、SciPy 1.15.3、tqdm 4.70.1。原记录保留每个模块的路径、实路径和 SHA。Lightning Fabric 从文件实际导入，模块给出版本，独立分发元数据未取得。候选四个 `.pth` 与派发绑定相符，两个 editable finder 实际加载，候选 UniTraj 的 16 个绑定源码和配置 SHA 相符。[C09][C11][C12][C18]
2. **MetaDrive、ScenarioNet 和真实 loader 阻断。** 两个 finder 把模块指向 `/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive` 与 `/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet`。四个包与子模块导入分别返回 `ModuleNotFoundError`，候选 UniTraj 路径在 `base_dataset.py:9` 导入 MetaDrive 时停止。随后只读诊断在宿主视角确认 `/mnt/disk1`、两个仓库、两个包路径及其 `__init__.py` 均为 ENOENT，`findmnt -M /mnt/disk1` 返回 1。未核实这两个仓库可用的新位置。[C11][C12][C13][C15][C16]
3. **CPU 探针实测处于隔离内，四 worker 尚未运行。** `thsxw`（UID 1000090）以原生 Python 3.10.22 运行，探针为隔离内 PID 2，PID、挂载、网络和用户命名空间均与宿主不同，网络路由表为空。cgroup 仍为原 SSH 会话的 `session-29934.scope`。原生程序和远端回执均为退出码 1，探针退出用时约 7 秒。创建的独占目录是 `/home/thsxw/cl417_exposure/ab_cpu_preflight_241_r2`，包字节逐项 SHA 通过。探针在合成输入生成之前退出。第三次 SSH 确认 `fixtures` 子目录缺失，H5、索引、绑定重算、真实四 worker 首批和四 worker 退出均待验证。[C09][C10][C11][C12][C13][C15][C16][C18]
4. **磁盘和 GPU 进程可见性为现场快照。** 第一次只读查询下 `/home` 约有 4.43455 TB 可用，GPU1 物理 UUID 为 `GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581`，三个计算 PID 属主均可见且属其他账户。原生 CPU 测试时，新根所在 `/dev/sdb1` ext4 `/home` 可用 4,434,292,559,872 字节，隔离内和宿主读数一致。拟用 `ab_shadow`、watch5 PID 标志、旧 M_X r3 code 路径在第一次查询时无条目。GPU 计算 PID 观察来自宿主，影子进程自身的 NVML 视角及 CUDA 逻辑设备到物理 UUID 映射待单次演练实测。[C07][C08][C11][C12]

## 验收计划及执行范围

执行前冻结首次查询脚本、原生请求、合成输入及包内九个文件，差异体现在冻结的源摘录和探针中。下表汇总该次冻结的判据，未另存独立的预先签核计划。派发明示已有替身反例本轮免重跑，各行反例列供复核判据。[C01][C09][C10][C18]

| 性质 | 冻结脚本与预期 [C01] | 单项不符用例及本轮结局 |
|---|---|---|
| 目标、路径和安全边界 | 首次查询绑定 241、UID 1000090、精确解释器、独占新根。原生请求重查账号、父目录及目标不存在后才创建新根。[C07][C09] | 目标先存在时停止。现场通过，原生请求 SHA 和九个内部 SHA 如证据。[C08][C11][C18] |
| 原生导入与入口解析 | 候选 `.pth` 集合逐字节通过后启用 normal site，随后按原入口的包路径和 source binding 导入。所有正例模块有实际路径和来源。[C09][C18] | 任一 `.pth` 摘要不符应拒绝。四个 `.pth` 和 16 源绑定通过。两个 editable 目标因 ENOENT 阻断，原始 stderr 保留。[C11][C12][C15] |
| 纯合成 loader | 原 WSL 样本定义、原 POSIX 映射、原成员与读绑定、原 DataLoader。512 条、四个活 worker 各分一批 128、按索引核值、四个 worker 正常退出。[C05][C06][C09][C18] | 单改一条旧前缀应拒绝，既有 WSL 已核。本轮复用真实类，原生导入错误发生在生成合成 fixture 及启动 worker 之前。[C11][C12][C15] |
| 准备隔离和见证退出 | 自己的新 PID、mount、net、user namespace、独立网络路由读数、同一挂载空间和远端同步退出。cgroup 以现场输出为准。[C07][C09] | 任一命名空间与父级相同则该项隔离缺证。四个 namespace 均分离，cgroup 未分离。探针与记录器均捕获失败退出。[C08][C11][C13] |

WSL 到原生的差异为使用 241 已绑定解释器和正常 site、替换 AST 构成的 WSL dataset 类为真实候选类、使用原入口摘录和实际模块、切入本账户的 user/mount/net/PID 隔离、就地计划合成输入。保留 WSL 的合成样本定义、数据种子、四 worker 计数和匹配规则。库模块和版本另记，未把 CUDA 编译版 PyTorch 当作分配显存的证据。冻结的 dataset-only 分支本想保留独立的 loader 检查，实际在同一 Python 进程中复遇同一个 MetaDrive 导入错误。该分支也没有启动 worker。第一次远端失败后仅发出点名路径的只读诊断。[C05][C06][C09][C11][C12][C15][C18]

本机冻包时 Python 编译通过。额外的 Git Bash 语法检查在 Windows 沙盒退出 `-1073741502`，未得到独立本机 shell 解析结论。实际远端 shell 已执行语法涉及的包校验与 Python 子进程步骤。[C09][C11][C13]

## 余项与批准条件

- 原生 CPU 前置阻塞项是两个已绑定 editable 目标。需要获批的有效精确路径与对应来源后，按新目录和新摘要走原生导入及四 worker 首批。当前保留失败目录，未安装软件、修改环境、替换模块或发出第二次执行请求。[C01][C09][C12][C15]
- 单次 A/B 演练仍需自己的实际影子根、输出挂载、进程身份及退出链、影子进程的 NVML/PID 视角、明确的逻辑 CUDA 到物理 UUID 归属，以及 watcher、首批、预算、回执的整条关联。[C01][C04][C08][C11]
- 独立签署依据仍需对应影子包的合成资料、批准范围与摘要，CPU 测试准备不产生签署或 release。批准前缺件还有影子 H5/索引/成员的真实路径和摘要、前序已退出 PID 与双字段终态、影子部署清单、watcher 摘要及单次批准。GPU A/B 与生产保持 HOLD，原有监控链未参与本轮操作。[C01][C04][C09][C16][C17]

## 前提文件与操作扫描

| 类别 | 精确证据及其作用 |
|---|---|
| 前提 | 派发、回执、核对纪律及上游 WSL 报告/脚本/原记录共同约束第 1–4 条和验收范围。[C01][C02][C03][C04][C05][C06] |
| 工具 | 冻包器读取的十个本地源及九个传输成员逐项列在冻包回执。原 SSH 包装器每次发送前核 SHA，冻结请求与记录统一核查。另有只读证据核验脚本。 [C07][C09][C10][C14][C17][C18][C19][C20] |
| 前提 | SSH 2836，2026-11-24 23:44:08 UTC+08:00。请求 1–73 行，stdout 1–35 行，stderr 空。目标、启动标志、GPU 进程与宿主资源、隔离可用性支撑第 3–4 条。[C07][C08][C17] |
| 前提 | SSH 2839，2026-11-24 23:49:17–23:49:24 UTC+08:00。请求 1–1225 行，stdout 1–41 行，stderr 1–88 行，支撑第 1–4 条。完整请求与 stdout、stderr、meta 由同目录保留，复核 15 个主机/退出码与摘要比较全部匹配。[C09][C11][C12][C13][C17] |
| 前提 | SSH 2840，2026-11-24 23:50:16 UTC+08:00。请求 1–37 行，stdout 1–11 行，stderr 空，支撑第 2–3 条的缺件结论。共 8 个精确路径，使用请求中列出的 `lstat`、`stat` 和 `findmnt -M`。[C14][C15][C16][C17] |
| 应有而缺 | 两个 editable 包及其精确祖先路径、合成 `fixtures`；测试前的 `ab_shadow`、watch5 PID、旧 M_X r3 code 路径。首次与末次请求均保留逐项有无检查的命令及结果。 [C07][C08][C14][C15] |

Codex 自用扫描以本轮三次 SSH 包装器原始请求和本轮工具调用为范围。原样输出见扫描记录。两次只读，一次仅向已授权的新目录写测试包和临时目录并执行短命 CPU 探针。每次以只读 `nvidia-smi` 作首条服务器查询。记录扫描命中破坏性模式零项，本轮无训练、GPU 作业、尝试标志、进程信号、预约或删除。扫描的覆盖缺口包括 Python/C 扩展副作用、其他会话和全局宿主状态。请求显示 cache 与临时目录设置、CPU 可见性及进程命令的实参，隔离与退出由实际输出补证。[C07][C09][C11][C14][C17][C19]

```claims
C01 | sha | DISPATCH_CL417_241_NATIVE_CPU_PREFLIGHT_r2.md | 593adcaf0d5f917a78a386dc7201bb1e25a1d5f11f0d15528a9935e9831b1188
C02 | sha | CLAIMS_DISPATCH_CL417_241_NATIVE_CPU_PREFLIGHT_r2.txt | 00c1af0a4ccb1453d5c1d84a6b24b0a64187dbd3331ff94df26bdaf80178536b
C03 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/REPORT_CL417_SHARED_GPU_BINDINGS.md | 66ddf836d9bd29db4076bcb4d1f87df4d8617e16d213a113faa04bb69a9c5ec8
C05 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/records/linux_four_workers.txt | 9668e848066e8eb4b23cefcf4452a8c945c98bfce7112befa9f550d160e951c7
C06 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/linux_four_workers.py | 84fa0d87de53176d0e2aabe7da8568a1fc6b4fa10121f64d4b02916b98789449
C07 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_preflight/read_241_first.sh | 14257bc0d66e818836703e1354f1f313c3a74f2ebdbc107ca17713dda3c61f44
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2836_10.4.42.241/stdout.txt | 6aee398638282f6b5da4580377ece30f02a9093bcd8d8a2cab33157745cff585
C09 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_preflight/run_241_frozen.sh | df516bd7c467b0c99da595c0bfab7837c93fd36e981bf00eede190f73c85b8e1
C10 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_preflight/records/cpu_input.json | e41f3541887dbad712e6e5d393d8856e9ecf559f02509443fac6e80af9d3ee56
C11 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2839_10.4.42.241/stdout.txt | bfa8fd974a42ec1a80708d33675c991805e81af7b417a825fa7c10b16ee8842b
C12 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2839_10.4.42.241/stderr.txt | 6e847cdc43a01531b811150f735fe084b7055b5d00d741e8687efb069aafebb0
C13 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2839_10.4.42.241/meta.json | bc3e157898e166e145c6b95986b862f8cb49150906a4136cf6406ee544c516cb
C14 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_preflight/read_editable_targets_241.sh | 883d386e76df29d73fe281c43646c7f739a2708f0dd50399406f3adbe7286201
C15 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2840_10.4.42.241/stdout.txt | 75ec4e7b889b1394e3b44d4ab4578dfbafad7a188b144b510a58ccf760a24d94
C16 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2840_10.4.42.241/meta.json | 37f95ae5a69180c897fbf11857ce74e7f0ca8c84e6c275757f56b563c0715ce1
C17 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_preflight/records/audit_native.txt | 97eefb981352e09f2e607fc526b178563908895c39ee7a0503c28f87e014a269
C18 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_preflight/records/bundle_sha.json | 5fbd197bb3c72f05e3811243bdb9f4afc3babebc143dd719d1a3fe0470b34273
C19 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_preflight/verify_native_records.py | 9513d6c390c2653cfb4d6e4851be592cab03b84ef7d35c2f2552769af62b0347
C20 | sha | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
```
