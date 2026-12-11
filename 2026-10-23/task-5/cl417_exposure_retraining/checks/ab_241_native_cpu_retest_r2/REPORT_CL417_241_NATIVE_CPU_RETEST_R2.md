# CL417 241 原生 CPU 续测 r2
Tier 1 - 已运行一次纯合成 CPU 续测，GPU A/B 与生产仍 HOLD。
Action: none

## 第 0 步与放行范围

裁定、同目录回执和 v4 纪律逐一核对。裁定摘要与收到的值一致，回执末行为 `RESULT: PASS`，五个绑定前提重算一致。历史 v2 的实载路径证据与获审计划一致。两个仓库的完整提交与子模块历史摘要未列为本次前提，保留待核。[C01][C02][C03][C04][C05][C06][C07][C08]

发送前独立封存执行计划、完整请求、有效输入、探针、预检器、七个 helper 和任务目录及超时参数。有效输入相对草案只将 `authority=null` 改为本裁定的路径和摘要。裁定字节和 PASS 与输入字段分别核对。探针字节与点名草案完全相同，七个 helper 沿用已归档的字节，远端运行前后十件包成员逐一核 SHA。[C01][C06][C07][C09][C10][C11][C12][C13][C14][C15][C17]

## 现场结果

1. **绑定解释器和正常 site 实测通过。** 241 原账户 `thsxw`、UID 1000090，候选 Python 3.10.22。独立 `-I -B -S` 阶段检查四个 `.pth` 的精确文件集和 SHA、两个包入口的实路径及可读性。随后同解释器以 `-B` 正常启动，`no_site=0`、`ignore_environment=0`。观测到 `sys.path` 依次为探针目录、`/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive`、`/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet`、解释器标准库及 purelib、两个 editable 路径 hook。现场 hook 采样列出两个 editable finder 和 CUDA redirector，四个 `.pth` 完整文件校验另有原始行。[C10][C13][C15][C17]
2. **两个真实依赖、UniTraj 和 Lightning 加载成功。** 两个顶层包的原路径、实路径、分发元数据及 init SHA 均匹配历史绑定。候选 UniTraj 源码与配置的 16 项绑定匹配，原 AutoBot 路径实际加载，原候选入口的真实 Dataset、Lightning 2.6.6、PyTorch 2.11.0+cu128、h5py 3.16.0 进入验证。两个被调用子模块的 SHA 是本次首次观测，完整值在原始回执，没有历史对子。[C04][C08][C12][C13][C15][C17]
3. **合成 H5 与真实四 worker loader 通过。** 512 条同规则合成样本现场生成，以 seed 20261007 对应原 shuffle 调用一次。原 POSIX 映射修正 512 条路径，剩余旧前缀为 0，成员检查与 H5/索引读绑定均无差异。H5、`file_list.pkl`、成员清单、根记录的路径及 SHA 保存在 `synthetic_frozen` 行。四个 worker 依次各分配一批 128 条，核对全部索引、H5 样本值及 CPU tensor 放置。[C10][C11][C13][C15][C17]
4. **四 worker 与探针退出正常。** 隔离 PID 8、9、10、11 的退出码均为 0，回报时均已退出。同步 CPU 子进程与 SSH 远端退出码均为 0，stderr 空。CUDA 前后均未初始化。探针的 user、mount、net、PID 命名空间与宿主 shell 不同；net 只见 loopback，路由表为空。探针和 shell 仍在同一 SSH cgroup `session-29995.scope`，独立 cgroup 未证。新 CPU 目录和实际可见文件系统为 ext4 `/dev/sdb1` 的 `/home`，当时可用 4,434,186,977,280 字节。[C10][C13][C15][C16][C17][C18]

| 依赖 | 实际路径（均在 `/mnt/evo/thsxw/unitraj_av2_v1/repos/` 下） | 版本及摘要范围 |
|---|---|---|
| MetaDrive | `MetaDrive/metadrive/__init__.py` | 0.4.3，SHA `ca707531ce36` 开头，与 v2 实载匹配。[C08][C15] |
| MetaDrive 入口子模块 | `MetaDrive/metadrive/scenario/scenario_description.py` | SHA `f4b440f479bd` 开头，本次首次记录。[C15] |
| ScenarioNet | `ScenarioNet/scenarionet/__init__.py` | 0.0.1，SHA `9592c51e3ec5` 开头，与 v2 实载匹配。[C08][C15] |
| ScenarioNet 入口子模块 | `ScenarioNet/scenarionet/common_utils.py` | SHA `e5743911f4ca` 开头，本次首次记录。[C15] |

| 批次 | 分配 worker | 样本索引 | H5 数值与 CPU 放置 |
|---|---:|---|---|
| 0 | 0 | 0–127 | 128 条相符。[C15][C17] |
| 1 | 1 | 128–255 | 128 条相符。[C15][C17] |
| 2 | 2 | 256–383 | 128 条相符。[C15][C17] |
| 3 | 3 | 384–511 | 128 条相符。[C15][C17] |

## 验收计划与范围

执行前独立计划已冻结，含每项脚本、摘要、正例、单字段反例和失败处置。使用已存 WSL 正例和旧前缀反例，本次 241 只执行核准的正向请求。新目录取 `/home/thsxw/cl417_exposure/ab_cpu_retest_241_r2`，远端 110 秒与包装器 135 秒，实际从发送到回执约 8 秒。新目录内写本次包、缓存、纯合成数据、监督身份和退出文件。CPU 测试完成。独立 cgroup、影子进程 GPU 可见性映射、现场 A/B 与正式生产仍待各自证据，既有 poll4 未参与或调整。[C01][C05][C09][C10][C13][C15][C16][C17][C19]

## 前提文件与操作扫描

| 类别 | 对应结论及记录 |
|---|---|
| 前提 | 裁定、回执、现行纪律、来源报告与获审计划约束执行范围及第 1–4 条，v2 原记录支撑第 2 条的历史绑定。[C01][C02][C03][C04][C05][C08] |
| 前提 | 探针和草案、冻结记录、独立执行计划、有效输入与本机包核验，为第 1–4 条的运行身份。计划摘要和完整请求摘要均在发送前留存。[C06][C07][C09][C10][C11][C12][C13][C14] |
| 前提 | SSH 2845，2026-11-25 00:08:06–00:08:14 UTC+08:00。请求 1–1312 行、stdout 1–86 行、stderr 空。stdout 包含包哈希、precheck、实际 site、包路径、fixture、批次及退出，支撑第 1–4 条。[C15][C16][C17][C18][C20] |
| 工具 | 本地组包器、SSH 包装器、pre-site 标准库脚本、原受审扩展脚本和本地回执核验器。核验器保存原始扫描，不从根目录枚举。[C10][C14][C17][C21][C22][C23] |
| 背景 | WSL 正例、旧前缀反例与上轮冻结请求保留，当前继续使用其七个 helper，作为第 3 条比较起点。[C10][C14][C19] |
| 未有 | 两个入口子模块的历史 SHA、完整仓库提交、独立 cgroup 及真实 GPU 影子设备映射。读取与检查命令限于本次绑定上下文，未搜索其他仓库或运行目录。[C04][C08][C13][C15] |

Codex 的操作扫描覆盖本会话冻结生成、一次 SSH 请求及其本地回执核验。破坏性命令模式匹配为零，未使用替身或共享环境改动、GPU、训练、正式数据、预约和尝试标志。文本扫描的未覆盖项包括其他会话与 C 扩展的副作用；本次实际进程的隔离、子进程退出和 CUDA 状态另由 stdout 支撑。[C10][C13][C15][C17][C21]

```claims
C01 | sha | RULING_CL417_241_NATIVE_CPU_RETEST_r2.md | 64d4532d8a24d78bcb2d04da3f5cbfa050ebf5375e3c878303c85b86a58c78c5
C02 | sha | CLAIMS_RULING_CL417_241_NATIVE_CPU_RETEST_r2.txt | 06766fc7ab3768a2e4af3cc331a0c2e5890a804766f92c36c3fb71a9f8033c75
C03 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/REPORT_CL417_241_DEPENDENCY_PROVENANCE.md | 800da57159281f940c4e2e211d6d6ed05a9f96e59cd13027a10b2ca8fe2be555
C05 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/PLAN_NEXT_CL417_NATIVE_CPU_REVIEW.md | c7d6da9583fbe8e41ae9b698878051436d1132f716d98d0b5da540f48798f0ca
C06 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/NEXT_CPU_PROBE_DRAFT.py | 3d5017eb2f5ddce77c9b992f7a6bed40b47993729cf9d39b005b4aa66fa4f676
C07 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/NEXT_CPU_INPUT_DRAFT.json | 83b4874bd055f625d1788a24280428aa53461f22f55a7733467a81373632af08
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2842_10.4.42.241/stdout.txt | 29c07a6fdeb433c92881146f1fff832baf0ca77d986393a80c8c610dac8d7588
C09 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_retest_r2/RUN_PLAN_241_NATIVE_CPU_RETEST_R2.md | 49470bc59db794e4035ede6b4d05dfaaea0bc545832b69473c3cf8ca1f8abeef
C10 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_retest_r2/records/before_send.json | f952a13f0927c29fa2e02aac31fc51bef241c3882dd48c9896d7486088d3ec05
C11 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_retest_r2/input_241_cpu_effective.json | 266b3d00bec33c39d01be34d3dcb1fb458fd3507d8af3e875bccb9d614b6d9c1
C12 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_retest_r2/site_precheck.py | 2a9547af690a000ae93c8ea2823fa5dc117a5056fce6b96b8135fea5f64e03e9
C13 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_retest_r2/run_241_cpu_retest_frozen.sh | 2b01fb678c8ef90e92b79ca345ecb899be9e007f0781b2d8a7dacb7a91aea8b4
C14 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_retest_r2/records/freeze_records.txt | 8409c7d3e33a1b67b24065544473d4d623adf72049f83fff6d08c80b1700c6a1
C15 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2845_10.4.42.241/stdout.txt | 7c44a2934d9c839fcdcfdeeb943ac93065240dd7a3f2ed50c0afa2d5cc536fc1
C16 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2845_10.4.42.241/meta.json | 883ece0a2dfd4dd6a0649fbb2c0998055cca1e5c88bcaee8d9cf1beb3a1eb688
C17 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_retest_r2/records/receipt_check.jsonl | 17f2c7f81d2eeb7b43177c10045b1ab0effac7008ab414e870111447c0ba6cfd
C18 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2845_10.4.42.241/stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C19 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/records/linux_four_workers.txt | 9668e848066e8eb4b23cefcf4452a8c945c98bfce7112befa9f550d160e951c7
C20 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2845_10.4.42.241/request.txt | 4274b68c499b0ce9e92e5941cb272a1e026552014faad277e10698684434916b
C21 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_retest_r2/verify_retest_receipt.py | 5956c2dac500e3429ef453f8747df61ce4e39410e00d88a79cbdeca7bd904a5e
C22 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_retest_r2/freeze_request.py | 06b5fa011a87f71ccecbbf43b76d349c79ff0d8d8548709a89c9ba8bbc04919d
C23 | sha | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
```
