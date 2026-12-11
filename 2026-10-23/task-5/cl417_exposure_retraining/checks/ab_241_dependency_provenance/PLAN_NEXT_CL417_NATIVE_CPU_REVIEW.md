# CL417 下一次原生 CPU 预检待审计划
Tier 1 - 对照必须保留候选依赖、合成输入及原 loader 的身份。
Action: none

本地待审方案。当前输入的 `authority` 为空，草案会在候选导入前拒绝。统筹裁定后另存正式输入、复核其内容及完整请求 SHA，记录批准身份、241 账户、新且独占的任务目录、读写范围和观察路径。不占用 GPU、不启动训练、不读真实数据和签署件。上次失败的目录与记录保留。[C01][C02][C03]

| 性质 | 检查器、输入与正例依据 [C01][C02][C03][C04] | 单改一项的反例与停止条件 |
|---|---|---|
| 候选启动解析 | 用独立标准库阶段、原启动器的 `check_pth` 源摘录在候选解释器的 `-I -B -S` 进程核四个 `.pth`、精确包文件及当前可读性。草案另用同解释器 `-B` 正常启动，进程内绑定与 v2/v3 相同顺序的 `PYTHONPATH`，保留 `PYTHONHASHSEED=20261007`，记录 `sys.path` 与实际 site hooks。[C02][C03][C04] | 单个 `.pth` 摘要不同，或交换两个仓库路径顺序时退出。缺件按派发保存第一份记录。 |
| 真实导入及依赖身份 | 用候选原 `load_runtime` 和 source 检查，MetaDrive、ScenarioNet 的实路径、已核 init SHA、元数据版本都须与历史证据匹配。记录实际导入的两个入口子模块的文件和 SHA。当前两个子模块的历史 SHA 或仓库锁、finder 的历史映射均无记录，独立来源保持待核。[C02][C03][C04] | 单个包的 init SHA 不同即停止，保留模块路径及绑定证据。对子模块暂无历史 SHA 的情况记录现场观察，不判整树同字节。 |
| 合成样本与四 worker | 草案输入保存既有 512 条、4×128、种子 20261007 和字段定义。按冻结 H5 生成规则就地生成，重算成员、索引、H5 摘要，原 POSIX 路径映射与 loader 核成员、真实值、顺序、CPU 放置和四 worker 退出码。[C02][C03][C05][C07] | 单改一条旧前缀或成员，原绑定检查应拒绝。继续沿用已留的 WSL 反例证据，本轮不在 241 重做反例。 |
| 隔离和回执 | 原账户 user/PID/net/mount namespace，外网禁用，GPU 环境为空、临时目录重定向到独占测试目录，以有上限的同步请求记录探针自身的 namespace、cgroup、实际挂载和退出。独立 cgroup 若缺证单列。[C01][C02][C03] | 任一禁用 GPU 的进程环境值不同即停止。如 SSH 回执不明，保留 UNKNOWN，先复核身份及退出，原请求不重复发送。 |

待审输入给出了完整合成字段、样本数和种子，以及两个获证入口文件的路径、版本及摘要。骨干 helper 沿用已冻结的候选 route、site、entry_samples、determinism 和 fixture 摘录，最终组包时逐文件复核。服务器执行请求尚未生成；获裁定后独立冻结请求及有效输入摘要，实际生成的 H5 字节随运行记录保存。只允许短时 CPU 子进程，不将 CPU 通过提升为 GPU A/B 放行。[C01][C02][C03][C06][C07]

计划与草案是本次来源追溯后的新件，适用于未来一次经裁定的测试。上一轮的执行、验收计划缺口与失败记录均保留。[C01][C08]

```claims
C01 | sha | DISPATCH_CL417_241_DEPENDENCY_PROVENANCE.md | 97a83896001922881307704083ad8329d8aaaa501c26b3347ab561c6dcefa35a
C02 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/NEXT_CPU_PROBE_DRAFT.py | 3d5017eb2f5ddce77c9b992f7a6bed40b47993729cf9d39b005b4aa66fa4f676
C03 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/NEXT_CPU_INPUT_DRAFT.json | 83b4874bd055f625d1788a24280428aa53461f22f55a7733467a81373632af08
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2842_10.4.42.241/stdout.txt | 29c07a6fdeb433c92881146f1fff832baf0ca77d986393a80c8c610dac8d7588
C05 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/records/linux_four_workers.txt | 9668e848066e8eb4b23cefcf4452a8c945c98bfce7112befa9f550d160e951c7
C06 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/records/next_draft.sha256 | 8507e2be0d8ec2205808737b8aa5e33ccc039b1930339d529040f1624a536427
C07 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_preflight/run_241_frozen.sh | df516bd7c467b0c99da595c0bfab7837c93fd36e981bf00eede190f73c85b8e1
C08 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_preflight/REPORT_CL417_241_NATIVE_CPU_PREFLIGHT_R2_REVIEW.md | 9543f8ab6cab2d6720f8ad0edb63ff2ef0988c866297fd543c83d7e4bc9b37a4
```
