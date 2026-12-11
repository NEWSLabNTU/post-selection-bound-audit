# CL417 241 原生 CPU 阻塞的依赖来源
Tier 1 - 原生入口与历史对照的可比性依赖真实路径及源码身份。
Action: read-only

## 第 0 步

派发 SHA 与收到的摘要及同目录回执一致，回执末行为 `RESULT: PASS`。逐一重算派发四项前提。旧报告所述真实 loader、四 worker、独立 cgroup 和 GPU A/B 均无通过证据。本次沿用该状态，原始失败及跑前计划的缺口保留。[C01][C02][C03][C04][C05][C06]

## 实测结论

1. **v2 通过启动器设置进程级 `PYTHONPATH`，从 `/mnt/evo` 加载两个包。** 11 月 21 日的原始回执绑定启动脚本、job PID 3011940、entry PID 3012027、payload SHA 与生成配置 SHA。job 与 launcher 用绑定解释器的 `-B -I -S`。launcher 核配置、四个 `.pth` 及入口代码，设置必需环境，随后以 `execve` 进入 `python -B train_entry.py`。本次读到与该配置 SHA 和 run UUID 绑定的 entry 运行记录。该记录的 launcher 与 Python 第一行都显示 `PYTHONPATH` 为 `/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet`。四个 site hooks 均已加载，两个包记录为实际加载。五项环境例外全部匹配，未见未使用例外、未匹配例外或 bound-import SHA 问题。[C07][C08][C09][C10][C11][C12]
2. **当前 v3 候选保留同样的依赖解析绑定。** 从各自已校验启动脚本提取的字节显示，两个版本的 job、launcher、entry_env 相同，train_entry 字节不同。两个 payload 都绑定同解释器、同一顺序的 `PYTHONPATH`、`PYTHONHASHSEED=20261007`、四个 `.pth`、五项环境例外、UniTraj 根和源码摘要，以及 18 个 bound-import 文件。读回 v2 部署的配置、payload 和四份程序，六份 SHA 全匹配。v3 的路径与配置为候选静态证据，当前未执行该入口。[C09][C10][C11][C12][C13][C14]
3. **第一轮 CPU 探针漏带了正式入口的 `PYTHONPATH`。** 冻结请求用 `env -i` 启动同路径解释器，实参为 `-B -S -u`，探针后来手动调用 `site.main()`。现场 `sys.path` 有指定 purelib 和两个 editable hook，但无两个 `/mnt/evo` 仓库根。两个 finder 此次映射指向 `/mnt/disk1`。MetaDrive、ScenarioNet 的直接导入均失败，真实链又在 MetaDrive 处先停止。包解析差异在请求与进程输出中均可复核。[C03][C04][C11][C12][C15][C16]
4. **目前两个 `/mnt/evo` 初始化文件可读且与 v2 实载摘要一致。** 241 原账户的只读原件复核通过。宿主在原探针后的诊断及本次核对均返回 `/mnt/disk1` ENOENT。历史运行的模块原路径与实路径都在 `/mnt/evo`，运行记录虽载入 finder，但未留 finder 历史映射、旧挂载或命名空间拓扑。宿主旧路径是否曾改变没有证据。当前故障与已观测到的入口路径差异相符，解释它不需要假定宿主发生过迁移。[C05][C11][C12][C15]

| 项目 | 历史 v2 与候选配置 | 第一轮 CPU 探针 |
|---|---|---|
| 解释器、入口参数 | 绝对路径 `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python`，v2 启动器记录实路径后缀 `bin/python3.10`。job 和 launcher 为 `-B -I -S`，entry 为 `-B`。[C08][C09][C11][C13] | 同绝对路径，实测 Python 3.10.22，直接 `-B -S -u` 运行探针。[C15][C16] |
| site 与解析次序 | launcher 先在隔离解释器中核四个 `.pth`，再给正常启动的子解释器设置两仓库 `PYTHONPATH`。Python 初始路径已含两仓库，正常 site 加载四个 hooks，随后原入口把绑定的 UniTraj 根放到搜索路径前端。实际顶层包由这两个 `/mnt/evo` 源被找到。[C06][C09][C10][C11][C12] | `env -i` 没有 `PYTHONPATH`；启动后手动启用 site、预检 Web 下载和 GPU 隔离配置，后续导入中无仓库搜索路径。两个 finder 表内源均是 `/mnt/disk1`。[C04][C15][C16] |
| 路径重映射与挂载 | v2 与 v3 均有旧数据前缀向各自 inputs 的 H5 缓存映射，运行在数据路径解析环节。启动源未设置依赖 bind mount。v2 进程的完整 mountinfo 未留在证据里。[C09][C10][C11][C13][C14] | 命名空间隔离未挂入任何替代源码目录。宿主也查不到 `/mnt/disk1`，当前缺失无法归因给仅探针可见的挂载视角。[C05][C11][C15][C16] |
| 两包依赖链 | 候选绑定 `autobot_dataset` 接 `base_dataset`，先导入 `metadrive.scenario.scenario_description.MetaDriveType`，再导入 `scenarionet.common_utils` 的两个读函数。同 SHA 的 v2 源上这条入口已完成，v2 运行记录给出两个顶层包的实际加载结果。两个子模块的历史实路径和摘要未单独保存。[C06][C10][C11][C17] | 从 candidate 源验证通过到真实 AutoBot 导入直接复现，`base_dataset.py` 在第一个 MetaDrive 依赖报错，因此同链的 ScenarioNet 子模块没有执行到。独立导入检查另记录了 ScenarioNet 报错。[C04][C15][C16] |

## 来源能证明的范围及最小改动

| 包 | 已绑定的源 | 版本和可核身份 |
|---|---|---|
| MetaDrive | `/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/__init__.py` | v2 实载记录的分发元数据为 0.4.3，模块无版本属性。2026-11-24 23:58 的 241 读取 419 字节，SHA 与 v2 实载及候选例外绑定一致。[C10][C11][C12] |
| ScenarioNet | `/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/__init__.py` | v2 实载记录的分发元数据为 0.0.1，模块无版本属性。同次 241 读取 436 字节，SHA 与 v2 实载及候选例外绑定一致。[C10][C11][C12] |

两个已绑定的入口文件可作为原生 CPU 续测的来源。各仓库的完整 Git commit、工作树状态、安装来源记录和两个子模块的历史内容摘要仍未获精确出处。本次未枚举 repo 或 site-packages。若统筹需要证明完整源码树身份，请环境维护方给出两个现用 checkout 的精确 commit 或可核制品摘要、脏树状态和两个被调用子模块的路径及 SHA。对启动方式的判断只用 v2 本次实际记录。[C01][C10][C11][C12][C15][C17]

最低改动方案是只给新 CPU 子进程设置两仓库的已绑定 `PYTHONPATH`，使用正常 site 的 `-B`，保留四 `.pth` 与候选导入顺序。原生产候选已含同一路径绑定。本地草案另保存合成输入、探针、判据和失败处置，并置空执行授权。该方案无需触碰共享环境、finder、链接、挂载或生产配置。来源和后续执行归统筹裁定。真实四 worker、独立 cgroup、GPU A/B 仍待验证，生产 HOLD。[C01][C09][C11][C12][C18][C19][C20]

## 验收计划、前提文件与操作扫描

本次只读验收计划与请求在发送前分别固化。控制项为 v2 运行身份、实载与现存文件一致、精确读取范围、账户和只读行为。正例、单字段反例及默认停止处置见独立计划。未来 CPU 的计划与输入无本次执行效力。[C18][C21][C22]

| 类别 | 精确证据、用途及范围 |
|---|---|
| 前提 | 派发、回执、v4 纪律、原生 r2 部分交付和两项错误记录，支撑第 3–4 条及 HOLD。候选入口和 BaseDataset 支撑第 2–3 条的代码链。[C01][C02][C03][C04][C05][C06][C16][C17][C26] |
| 前提 | 终态报告引用的 v2 启动回执与 stdout，实载身份由 241 返回的 runtime 记录独立绑定，支撑第 1–2 条。已点名的 v2、v3 启动脚本仅解析五个程序或配置成员，逐项核对内嵌与登记摘要；没有打开其中的正式签署件或真值。[C07][C08][C09][C10][C11][C13][C14] |
| 前提 | SSH 2842，2026-11-24 23:58:03–23:58:04 UTC+08:00，请求 1–150 行、stdout 1–15 行、stderr 空，远端退出码 0。确认两个精确 init、六份部署字节、5,414 字节现存 stdout 及运行记录。运行记录路径由同一 v2 的终态 stdout 行及 UUID 导出。支持第 1、2、4 条。[C11][C12][C22][C23] |
| 前提 | SSH 2839、2840 的既有输出与 r2 冻结请求，证明先前实际探针启动参数、进程路径和可见性。支持第 3–4 条，本次未重发。[C03][C04][C05][C15][C16] |
| 工具 | 原 SSH 包装器，读取计划、冻结脚本、两份本地解析和核对输出，及下一测试待审草案。签核工具仅核本地材料。[C10][C12][C18][C19][C21][C22][C24][C25] |
| 应有而缺 | `/mnt/disk1`：点名 `lstat` 与历史 `findmnt -M` 读数。两个仓库历史 commit、两个子模块历史摘要及 v2 mountinfo：点名启动、配置和运行记录未提供精确出处，没有遍历寻找。[C05][C10][C11][C22] |

首次本地对照器的汇总把环境例外字段写成了 `approved_import_exceptions`，该行相等不具证明力。原件保留。另存的核对器对 `approved_environment_exceptions` 实值逐项比较并验证两个 payload 的 `runs[0].env`，两项结论采用后者原始输出。核对只读取已保存的材料。[C10][C12][C24][C25]

Codex 自用扫描覆盖本轮唯一的只读 SSH 请求与封存回执，输出原样附于核对记录。破坏性模式命中零项。其他操作限精确本地读、计划及本地报告生成。扫描不覆盖其他线程、外部进程及历史 finder 映射。远端无写入，未重跑探针、安装、改环境、占卡或消费尝试。[C11][C12][C22][C23][C25]

```claims
C01 | sha | DISPATCH_CL417_241_DEPENDENCY_PROVENANCE.md | 97a83896001922881307704083ad8329d8aaaa501c26b3347ab561c6dcefa35a
C02 | sha | CLAIMS_DISPATCH_CL417_241_DEPENDENCY_PROVENANCE.txt | 934627711303ed2937e5ff21288f83b8395444d4473d9d7c32ba30fcee5f9e5d
C03 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_preflight/REPORT_CL417_241_NATIVE_CPU_PREFLIGHT_R2_REVIEW.md | 9543f8ab6cab2d6720f8ad0edb63ff2ef0988c866297fd543c83d7e4bc9b37a4
C04 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2839_10.4.42.241/stderr.txt | 6e847cdc43a01531b811150f735fe084b7055b5d00d741e8687efb069aafebb0
C05 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2840_10.4.42.241/stdout.txt | 75ec4e7b889b1394e3b44d4ab4578dfbafad7a188b144b510a58ccf760a24d94
C06 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/train_entry.py | c67875a05117c72e4c4f9bf57bcddf7272551c1ba300ddd64da2b4037c0fcd25
C07 | sha | cl417_exposure_retraining/evidence/start_mx-v2/run_record.json | 75f4a39e2ca265beb858b33cbef3920ca23742185e5e075fd2d17866bf74e6d9
C08 | sha | cl417_exposure_retraining/evidence/start_mx-v2/stdout.txt | 3455760f94ec6538fb98ee5956a6ffb56909101c84a19333fc9b46789cc5766d
C09 | sha | cl417_exposure_retraining/launch/out_r2/241/00000000_04_00.0/cl417-mx-s20261007-v2/start_241.sh | 152f35991664a0a9319e4b0ae5753377777d62d9c7dda6d93f995a6cb508126e
C10 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/records/compare_start_sources.jsonl | 9dde6a3896988659a413864823d4b5b64ce65ca3f5760a720810f2c24ce63651
C11 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2842_10.4.42.241/stdout.txt | 29c07a6fdeb433c92881146f1fff832baf0ca77d986393a80c8c610dac8d7588
C12 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/records/verify_provenance.jsonl | 61b74bd7fb1207943a4ef54ad04a3c7b209720a2163cf272a8dcb94bd6218b36
C13 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/package_final/scripts/00000000_04_00.0/cl417-mx-s20261007-v3/start_241.sh | 06ecde0dd250890df2f48910a9ce98534f0616edb0d1236d271dbdcc4926356b
C14 | sha | cl417_exposure_retraining/launch/job_formal_local.py | a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533
C15 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2839_10.4.42.241/stdout.txt | bfa8fd974a42ec1a80708d33675c991805e81af7b417a825fa7c10b16ee8842b
C16 | sha | cl417_exposure_retraining/checks/ab_241_native_cpu_preflight/run_241_frozen.sh | df516bd7c467b0c99da595c0bfab7837c93fd36e981bf00eede190f73c85b8e1
C17 | sha | cl117_port_entry/rev11/tests/real_chain/unitraj/datasets/base_dataset.py | c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3
C18 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/PLAN_NEXT_CL417_NATIVE_CPU_REVIEW.md | c7d6da9583fbe8e41ae9b698878051436d1132f716d98d0b5da540f48798f0ca
C19 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/NEXT_CPU_PROBE_DRAFT.py | 3d5017eb2f5ddce77c9b992f7a6bed40b47993729cf9d39b005b4aa66fa4f676
C20 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/NEXT_CPU_INPUT_DRAFT.json | 83b4874bd055f625d1788a24280428aa53461f22f55a7733467a81373632af08
C21 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/READONLY_CHECK_PLAN.md | a80698c2721eab3ebb451e75b817a9f349a40752c319bd720c4b7556159ddebb
C22 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/read_v2_provenance_241.sh | 10961dca558e2c5a4f1c66269aa500e42cd3f483f064d4f825facee91b575631
C23 | sha | cl131_post_seed2_tools/phase_b/ssh_log/2842_10.4.42.241/meta.json | daed95dcaed0bb0132bbece267b11905c1f03a2d36829822155a4c0152cab160
C24 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/compare_start_sources.py | fbd28066e1d1d8998a4ad829b31cca9e0659083d3b1da56b9e53de5e2a0e87a8
C25 | sha | cl417_exposure_retraining/checks/ab_241_dependency_provenance/verify_provenance_records.py | 1a53afac099514e15d82d9746a86f5e56ad1014bcea9576e3706f6bb7e9ac2cf
C26 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
