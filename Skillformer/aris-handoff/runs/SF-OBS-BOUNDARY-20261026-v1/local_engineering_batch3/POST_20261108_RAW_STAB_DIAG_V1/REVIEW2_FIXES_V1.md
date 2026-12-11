# Codex 代码复审第二次（BLOCK，2 项）的修复记录 V1（2026-11-08，Claude Opus 5.5）

- **复审回执：** `CODEX_REVIEW_ATTEMPT2/RESPONSE_TEXT.md`（`0af72e05…`）。复审者是 Codex（GPT 家族），属于已知跨家族复审，非 fresh。Claude 的核实见同目录 `CLAUDE_VERIFICATION.md`。
- **用户决定（原话）：** "我觉得可能我们修复后在本机的测试作用有限，因为任务是在服务器上面跑，所以我觉得可能拿去服务器跑测试。你觉得呢？ / 最后修一轮"；"我刚才不是说了本机的测试不代表在服务器上就有效吗？我的意思是批准你去服务器测试"。
- **被审文件原样保留：** `REVIEWED_ATTEMPT2_FILES/`。

## B2　更新后检查把 CPU 与 CUDA 上的标志放进同一次 `torch.stack`

- **修复：** `check_after_update` 先按设备分组，在各设备内 `torch.stack(...).all()`，再在 Python 里合并结果。检查范围（全部可训练参数，以及全部浮点 AdamW 状态，含 `step`）、坏值的名字与计数、AdamW 配置、optimizer 与 scheduler 的顺序都不变。
- **同类排查：** v6 里其余把多个张量合并的地方（`preclip` 和 `gradient_stats` 的 stack、`parameter_update_stats` 的 cat、注意力统计）都只涉及同一设备，这一点已在核实记录中列明。
- **证据：**
  - `post_update_check_groups_by_device_attempt2_refused`（CPU，不需要 GPU）：参数与 moment 放在 meta 设备，`step` 放在 CPU。用严格拒绝跨设备的 stack 替身检查：第二次被审的版本被拒绝；修复后的版本分两次 stack（meta、cpu），通过。
  - `cuda_default_adamw_and_short_training`（真实 CUDA）：默认 AdamW 的 `step` 在 CPU、moment 在 CUDA；正常更新通过；CUDA 上的 moment 为 NaN、CPU 上的 `step` 为 inf 时都被拒绝并带出名字；随后跑一次 20 步的 ego_only v6（带记录器）。
  - **服务器 GPU 自测：** `SERVER_SELFTEST/st1108t2227/`，在 RTX 5090 上 13/13 通过，见下文。

## B5　门槛的输入校验没有同时约束两道门

- **修复：** 先统一校验三件事：horizon 是 20 的正整数倍、曲线是完整有序有限的 20 点网格、第 0 步 V0 是有限的 float。任何一项不合格，`numerical_gate`、`learning_gate` 和 `pass` 都为 false，并写明原因。无效 horizon 不再生成空的预期网格，所以空曲线不会再被当作合格。完整曲线上的严格比较边界不变。
- **证据：** `diagnostic_gate_table` 新增 8 个 `invalid_*` 用例：
  - step-0 为 None、NaN、inf；
  - horizon 为 0 且曲线为空；
  - horizon 不是 20 的倍数；
  - horizon 不是 int；
  - validations 为 None；
  - 行不是 dict。

  每个用例都分别断言两道门和总判定为 false，并且有原因说明。

## 非阻断：熵字段

`entropy_over_valid_keys` 改为正熵（单位 nats）的 p1、p5、p50 与 max。证据 `entropy_fields_positive`：两个等权 key 时，熵等于 ln 2 = 0.693147。

## 服务器 GPU 自测（用户批准，2026-11-08 约 22:27–22:35 本地）

- **执行前检查：** 只读探针 `POST_20261108_STABILIZED_DEPLOY_V1/SERVER_PROBES/selftest_20261108T2225`，INSPECTION 为 CLEAR，有 CL107 在跑，GPU 空闲约 10.6 GB。
- **执行方式：** `run_server_selftest_v1.py`，共两次 SSH。
  - 上传：在我们自己的目录 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/selftests/raw_stab_diag_st1108t2227` 中独占新建目录，再解包镜像文件和清单；
  - 运行：先做 `sha256sum -c`，再用我们自己的环境 Python，加 `nice -n 19`、`timeout 1200`，线程限为 4。
  - 只用合成数据，不访问数据集，不触碰任何其他进程、文件或环境；不重试，不清理。
- **结果：** `status PASS`，13/13，用时 240.6 s，torch 2.7.1+cu128，NVIDIA GeForce RTX 5090，测试开始前空闲 11,035 MiB。
- **full q、20 步、每 5 步诊断一次的实测：**

| 变体 | 已分配峰值 | 已保留峰值 | 20 步耗时（含 20 次 V0 和 4 次诊断） |
|---|---|---|---|
| B | 5,771 MiB | 6,578 MiB | 9.5 s（含预热） |
| L | 5,855 MiB | 6,650 MiB | 6.6 s |
| Q | 6,439 MiB | 7,186 MiB | 6.4 s |

  `pack_inputs` 把每个 batch 填充成固定的 20 个 agent 和 60 条车道，所以显存峰值与数据内容无关，这组数可以作为诊断批次显存上限的依据。**Q 的保留峰值已经超过此前计划里的 7,168 MiB 上限**，诊断批次要按实测值加余量重新设定。
- **本地镜像预演：** 上传之前，先在 WSL 里解开同一个 tar、校验清单，并在隐藏 GPU 的情况下运行，11 个 CPU 测试通过。

## 本地整套测试

在 WSL 中隐藏 GPU 运行，CUDA 测试按设计跳过（它已在本机 RTX 4050 和服务器 RTX 5090 上分别通过）。结果见 `TEST_RESULT_V3.txt`。

共 19 个测试：18 个 OK，1 个跳过（即上面的 CUDA 测试），`status PASS`，用时 2,141 s。
