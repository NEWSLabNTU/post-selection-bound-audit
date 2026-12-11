# CL417 GPU A/B 作业签认与 241 CPU-only 准备请求

Tier 1 - 本页提交负责人签认与现场准备审核，错绑可在发送前从已核字节复查。
Action: none

**素材接受已记录，作业参数现提交签认。** 本包只对应 `cl417-ab-rehearsal-20261125-exit-r1`。CPU-only 静态请求已冻结、未发。GPU A/B 及生产仍为 HOLD，GPU 尝试等负责人看到本次现场身份和部署摘要后另行批准。[C01][C02][C03][C08][C09][C13]

## 请签认的作业参数

| 项目 | 拟签值 |
|---|---|
| 作业路径 | v5r3 / native rev11，AutoBotEgo。沿用候选两份 YAML、原生入口和配置生成规则。单一新影子运行，`train` 从头启动，亲本为空。512 条合成成员、batch 128、4 worker、明确不 shuffle batch、不丢尾批。[C03][C04][C05][C06][C07][C12] |
| 数值策略 | 模型和数据次序 seed 均为 20261007，学习率 0.00075，梯度累积 1，`32-true`、strategy `auto`、matmul `medium`，原模板上限 100 epoch。配置保留候选已有的 first-seed 血缘摘要字段。本轮沿用该摘要字节，未打开其血缘原件。[C03][C06][C07][C12] |
| GPU 和共享卡 | 241 GPU1、BDF `00000000:04:00.0`、UUID `GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581`。候选 `CUDA_VISIBLE_DEVICES=1`，训练逻辑设备 `[0]`，沿用 16,384 MiB、MPS／属主及 `free_enough:A`。其余使用者干扰按 `continue_disclose` 记录。CUDA allocator 限制显式 `null`，无宿主内存 cgroup 硬限，OOM 或非零退出按失败处理。[C03][C06][C12][C13] |
| 时限与停机 | CPU 准备 900 秒，GPU 行动 2,580 秒，退出窗口 120 秒。原 watcher 等卡 600 秒。1800 秒 start/job 段内拟用 60 秒复查卡门、1,740 秒 job 等待，另有 120 秒启动后观察及 60 秒采集，预算总计 3,600 秒。受控停止使用本根 `control/native_stop.json` 和原 epoch checkpoint 界线；以原监督截止与退出回执为准。[C03][C04][C06][C13][C14][C17] |
| 写入及空间 | 影子作业配额和本次 formal application cap 均为 4 GiB，另列夹具 1 GiB、宿主回执 1 GiB。保存上限 128 MiB，日志 1,280 MiB，恢复副本 128 MiB，失败留存 64 MiB，验证 16 MiB。实际输出盘至少 154,294,967,296 字节可用，回执盘至少 256 MiB。[C03][C04][C06][C13][C17] |

签认绑定本页、正式形状影子应用、`job.json` 与 `job_payload.json` 的 claims 实值。预计原生作业生成的配置 SHA 为 `6db3b2386be7e9fe81a90599df7901efb6f71fb32551f79b152a9bca075b7096`，实际启动后仍要核读回摘要。参数使用已核候选值，明确新增的裁定值为影子 cap 4 GiB、job 卡门 60 秒（5 秒查询间隔）和 job 等待 1,740 秒。用户素材批准已写进独立依据，实际素材字节及接受范围不依赖作业签认。[C01][C03][C04][C05][C06][C11][C18][C21][C22]

## 241 CPU-only 请求及现场边界

**静态落位请求**仅在签认上述参数并批准本请求确切字节后发送一次。账号 `thsxw`，主机 `10.4.42.241`，唯一可写根 `/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r1`。在 T5 根使用原通用日志包装器，脚本为 C08，参数 `--timeout 115`，远端 90 秒。首条外部命令核验 GPU1 的 index/BDF/UUID，然后核主机、账号和 UID。若新根已占用、祖先不符、空间不足或回执不清，保留证据，零重发。[C08][C09][C11][C13][C15]

只在新根排他落位 42 个已绑定常规文件（13,052,405 字节），核真实 H5 mtime、两份索引、别名同 inode、挂载及空间，发布 `control/deploy_inputs.json` 的实测 SHA。合成前序只运行受专用管道约束的标准库 CPU 替身，记录真实出生、正常退出、同 boot 两次 PID 目录缺失和 watcher 所需双状态。静态范围不启动私有监督器、watcher 或训练，不写 `approval.json`、`site_lock.json`、handoff 或尝试账。静态输出是 `CPU_STATIC_STAGED`，实际 241 文件状态以回执为准。[C08][C09][C11][C14]

**活体场地门槛。** 现有 r3 监督器会建立独立 pid/mnt/net 与私有 `/proc`。已绑定准备链还缺针对本新根的源及夹具只读挂载、生产路径不可见的实现／现场验收。原验收只证明 CPU 兄弟根的进程隔离。等场地执行方绑定上述保护措施后，才可提交并批准新根的活体准备入口，沿用 C10 的角色表及剩余 810 秒上限。保留同一 witness SSH，另以点名只读回读在有效期内取 `controller_ready`、环境、门锁、socket、控制器与 private PID 1 出生、cgroup、部署 SHA，并核同 boot 的合成前序退出。原 SSH 包装器会在子进程退出后回传 stdout，因此不能等 witness 的最终回执才询问活体签认。到期或身份不明时保持 HOLD。GPU 独立批准须绑定当时仍有效的身份、部署摘要、site lock 和入口。[C08][C09][C10][C13][C14][C15][C17]

可分别签认两项：**接受本页参数和 C04–C06 的确切文件；批准在 241 执行一次 C08 的静态 CPU-only 落位。** 活体场地准备与实际 GPU 尝试仍按上述门槛办理。[C03][C04][C05][C06][C08][C09][C13]

## 核对与证据

| 前提或工具 | 支撑内容 |
|---|---|
| 前提 | C01–C02 记录用户素材批准与原件。C12 只解包两份确切作业 JSON，按原摘要核过后提取参数和非保护源角色。C03–C07、C18、C21 是签认件及生成回执。 |
| 前提 | C08–C11、C15 约束静态请求、角色及可执行包装器。离线核验包括全包重建、单角色摘要反例、六件与 14 代码 SHA、JSON 符合原生规则、语法及首查。 |
| 前提 | C13、C14、C17、C20 是此前裁定、现场边界、本轮不继承旧 CPU 身份及核对纪律。 |
| 工具 | C16 为本轮 Codex 工具输入扫描，扫描边界以原记录第 3997 行到第 4280 行前为准。两个 `RM` 命中均为本地匹配器字典键。两次提升仅用于 Git Bash 本机语法解析和同一离线核对，远端请求为零。测试后动作只有本地材料与回执写入。[C16] |
| 首次输出 | Windows 路径语义拒绝 Linux 停止路径，按 POSIX 语义复核原字段通过。初版压缩 Base64 出现 `su` 正则误命中，改为十六进制后，42 份解包内容和部署字段逐字节及逐字段一致。沙箱中 Git Bash 的 DLL 初始化失败，在宿主本机用同一个 Git Bash 作纯语法解析通过。原记录均保留。[C11][C18][C19] |
| 待现场 | 尚无新根实测摘要、活 namespace、保护挂载及 GPU 锁；本轮没有连接 241，也没有消费第 2 次 CPU 修补或任何 GPU 尝试。[C09][C11][C13] |

```claims
C01 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/MATERIAL_ACCEPTANCE_CL417_AB.md | a93b1ae7fd59fe236b2df9a944b849464b8bc4ddd26241fec3d47ebe33ee38ce
C02 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/CLAIMS_MATERIAL_ACCEPTANCE_CL417_AB.txt | 5d40fb0da73e57506888889c4f3eb8dad4a774ec586e306ea12f2b62157d8844
C03 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/JOB_PARAMETERS_FOR_SIGNOFF.json | 9027cf2ae5a84b9bd60c29f301021182ab81f61733fdbe0516a45d0c6dcd4620
C04 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/review_bytes/frozen/formal_application.json | 5ae08f66ab9e727145eb7c0f5c7af1d9627533e2ffc3364f4e61163212f90a26
C05 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/review_bytes/job/job.json | c65cf0e776378934e969e1b88fd3f5802e7bccc9011121c42d31bf1bcd6ea5c6
C06 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/review_bytes/job/job_payload.json | ea8e8d661bcd1a5b7112e4d3f456971ef92573ae3521264e09c1e1e9637b63c8
C07 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/PREVIEW_NATIVE_CONFIG.json | 8219f68c3250500a70bc6536806995f6f53e979c2098d4e52e4fae64f7f8528f
C08 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/CL417_AB_GPU_CPU_STATIC_STAGE_241_r2.sh | f2b0f65ec0f794b6fc69f5a95fd49aa3de7f512962bb85511287d2a520a7eca3
C09 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/FROZEN_241_CPU_STATIC_STAGE_REQUEST_r2.json | a13bf9c79aa398375eec6a8e7bdc2f4d1ae5dd75a557e3a7e704c5f2c55b80d7
C10 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/PREPARE_SCOPE_LIVE_TEMPLATE_r2.json | 695b6a95ee9ff94766039e9c2f3a4b55ed195f6c88eeb6d5652953e3ed50c528
C11 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/records/verify_cpu_request_offline_r2_posix_shell.jsonl | 691f759ea1a037ac9f470837f4ee3e583397042650f9dffbd2e58ff4fa8d19b1
C12 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/package_final/scripts/00000000_04_00.0/cl417-mx-s20261007-v3/start_241.sh | 06ecde0dd250890df2f48910a9ce98534f0616edb0d1236d271dbdcc4926356b
C13 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_cpu_repair_1/REPORT_CPU_REPAIR_1_AND_GPU_DECISION_2874.md | fd1204d3f15350ff39716f7180586ecf45435c252f279a03c61835c91e087c78
C14 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_site_r3/supervise_private_scope.py | 34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b
C15 | sha | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C16 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/records/audit_codex_job_signoff.jsonl | 34189a54768d7ae9210cc2473e30a546a58a8aa56531946e7d0614d486af3c71
C17 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_plan/PLAN_CL417_V3_AB_REHEARSAL_r2.md | c26d53670947a67c8a7ef2fb15890e618777447a933aec21b4ec3fb0be6e1ec6
C18 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/records/build_job_signoff_posix.jsonl | 3459581bb03a519f755aeb411c5af526d4fb8779f785fdd77312574e8ddbb0f2
C19 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/records/diagnose_transport_pattern.jsonl | 208c15bd72491c4f8c0253c0d0311b0470f7e2d7f845612cfc2bbfd94e9313c4
C20 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C21 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/review_bytes/frozen/frozen_roots.json | df2707e0e51ed4650a630dc04befb7aef8ef8356cc1e73720876e5085c96506f
C22 | sha | cl417_exposure_retraining/checks/ab_shadow_pid_integration/integration_gpu_job_signoff/PREVIEW_NATIVE_CONFIG_CANONICAL.json | 6db3b2386be7e9fe81a90599df7901efb6f71fb32551f79b152a9bca075b7096
```
