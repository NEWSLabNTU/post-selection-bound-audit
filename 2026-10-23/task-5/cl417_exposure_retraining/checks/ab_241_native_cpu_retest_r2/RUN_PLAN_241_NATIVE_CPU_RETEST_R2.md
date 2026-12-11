# CL417 241 原生 CPU 续测执行计划
Tier 1 - 验证的是合成 CPU 加载和进程级解析，结果可从原始回执复核。
Action: none

裁定允许一次同步 CPU 续测。原 SSH 包装器连接 `thsxw@10.4.42.241`，核 UID 1000090 后只创建独占 `/home/thsxw/cl417_exposure/ab_cpu_retest_241_r2`。旧预检目录保留。完整请求、有效输入、探针、预检查、七个 helper、裁定和计划的摘要在发送前落到 `records/before_send.json`。有效输入只增补原空值 `authority`，本机独立核裁定摘要及 PASS。[C01][C02][C03][C04][C05]

| 项目 | 检查器、正例与绑定 [C01][C02][C03][C05][C06] | 单字段反例及处置 |
|---|---|---|
| 目标和独占目录 | 冻结请求首条只读 GPU 身份，验证 host、UID、父目录归属及真路径。目录缺失才原子新建，写范围以新根为界。[C01][C06] | 目标路径存在时在创建之前退出，保留原目录。 |
| 候选启动解析 | 同一隔离环境先用候选解释器 `-I -B -S` 运行 `site_precheck.py`，沿用归档的原 launcher `check_pth` 检查四个文件。检查两个 init 可读及既定摘要。随后同解释器 `-B` 运行点名探针，进程环境按输入设置两个仓库顺序和 seed，记录实际 `sys.path` 与 site hooks。[C02][C03][C04][C05][C06] | 单改任一 `.pth` 摘要、仓库顺序或一个 init SHA，首次对应检查失败即停。 |
| 真实依赖和内容身份 | 点名 probe 的 `load_runtime` 及既有候选 helper。校验两个入口路径、版本及历史 SHA，记录两个被调用子模块的实际 SHA，历史未知保持未核。[C01][C02][C03][C04] | 单改 init SHA 即拒绝，不使用替身。当前子模块摘要只作现场观测。 |
| 合成 loader | 点名探针与原归档 helper，512 条、四 worker、每批 128、种子 20261007。验证文件与成员绑定、正向 POSIX 映射、顺序和读值，并保存四 worker 退出码。沿用 WSL 单路径前缀反例。[C01][C02][C03][C04][C07] | 单改一条旧前缀或成员，原绑定应拒绝。已覆盖的反例不重发。 |
| 隔离、限时与退出 | 同一 user/mount/net/PID namespace 内设置空 GPU 可见性、CPU 线程数和任务缓存，网络只见 loopback。远端上限 110 秒，包装器 135 秒。保存同步退出码和目录下 `cpu_supervisor.txt` 与 `cpu_exit_status.txt`。终态、worker 退出和远端返回值均验收。记录 cgroup 实值。[C01][C02][C06] | GPU 可见性不为空即拒绝。超时、未知回执或返回码不明时保留首份证据，只读确认本次 PID/启动时钟/boot ID/路径及退出文件，不补发执行请求。 |

本地核验包成员字节和请求顺序，正向 loader、匹配判据和单路径反例使用已存 WSL 记录。实际依赖解析和 worker 只在获准的同步请求验证。GPU A/B 和生产 HOLD，不触碰 poll4。[C01][C02][C03][C07]

```claims
C01 | sha | RULING_CL417_241_NATIVE_CPU_RETEST_r2.md | 64d4532d8a24d78bcb2d04da3f5cbfa050ebf5375e3c878303c85b86a58c78c5
C02 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/PLAN_NEXT_CL417_NATIVE_CPU_REVIEW.md | c7d6da9583fbe8e41ae9b698878051436d1132f716d98d0b5da540f48798f0ca
C03 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/NEXT_CPU_PROBE_DRAFT.py | 3d5017eb2f5ddce77c9b992f7a6bed40b47993729cf9d39b005b4aa66fa4f676
C04 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/NEXT_CPU_INPUT_DRAFT.json | 83b4874bd055f625d1788a24280428aa53461f22f55a7733467a81373632af08
C05 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_retest_r2/site_precheck.py | 2a9547af690a000ae93c8ea2823fa5dc117a5056fce6b96b8135fea5f64e03e9
C06 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_retest_r2/run_template_241.sh | 43ea832b1c27c7a2708e67e761782482b4690b31e10e4bcf519348f793944569
C07 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/records/linux_four_workers.txt | 9668e848066e8eb4b23cefcf4452a8c945c98bfce7112befa9f550d160e951c7
```
