# 脱离式 pidfd 兼容与未启动回执 · Claude 交付复审请求 V1

旧诊断 launch `a4_raw_diag_task_20261106_v1` 的实际回执为 `LAUNCH_REFUSED`，理由为 `pidfd API unavailable`。已用原 v10 runner 的记录验收重验，原始 stdout SHA-256 `ee4d1ed99f5fa0614888ac1ab57bc30722c368664d24f1c1ffda9bdd38e104f1`，summary SHA-256 `8f38feb98fec41754cc330174765d5460e71e00821f86b7e11b93160773e5e91`。旧回执没有任务根不存在和未 spawn 两项证明。真实 `remote_occupancy=LAUNCH_UNKNOWN` 保留，请 Claude 复核历史处置条件。

## 实现审查

1. `a4_detached_process_v3.py` 在两项标准库 API 均存在时保留原生路径。否则在检查 Linux 和 `platform.machine()=="x86_64"` 后使用 `libc.syscall`，参数为 434(pid, 0) 和 424(fd, sig, NULL, 0)。ESRCH 映射为 `ProcessLookupError`，其他 errno 走 `OSError`。前置探测实际为自己打开 pidfd 并发信号 0。清场和限时证据写入子进程都复用同一 PIDFD 实现，保留身份、marker 和保护命令行检查。
2. `a4_detached_remote_v4.py` 只在进入 launch 前的 pidfd 拒绝分支尝试出具未启动证明。由父目录 FD 对精确 task 根做不跟随链接的 stat，仅在 ENOENT 时确认根不存在。该分支从未调用写入和 spawn 所在的 launch。路径已存在、检查失败或时间耗尽时仍可记录拒绝，但不出具证明。回执与目标、marker、plan SHA 和传输时刻绑定。
3. `a4_detached_accept_v4.py` 要求 SSH exit 2、精确的前置阶段、两个布尔值和一致的回执身份。只有 record-result 重新验收完整证明时，`a4_action_gate_v11.py` 才写 `RELEASED_NEVER_STARTED`。缺证明的已认证拒绝仍登记 `LAUNCH_REFUSED` 并保留占用。错误证明、传输失败和未知状态都无法释放。全局 hold 独立保留。

## 新草案

| 动作 | 条目 | 计划 SHA-256 |
|---|---|---|
| `PIDFD_DRAFTS_V1/DIAGNOSTIC_BUNDLE_UPLOAD_PLAN_DRAFT_V3.json` | `a4_raw_diag_bundle_20261106_v2` | `29f42bc577215c9f6ba3b19133d6f1da986c2db03a2e82473fa14bdd5c5e53d1` |
| `PIDFD_DRAFTS_V1/DIAGNOSTIC_RAW_LAUNCH_PLAN_DRAFT_V3.json` | `a4_raw_diag_task_20261106_v2` | `7f915958aa211e0e6d0dd6daeb61117c87f0b939c476576aad11ca444258c9b6` |

38 项前驱清单 SHA-256 `c8f062299adac8acf748bac9db9b1da8acedddb94c7a9da1e42a6e1cace1c04f`。替换 process 和 supervisor 两个模块，保持其他包文件、阶段计划、科学参数、角色清单和 codec 前驱不变。两个计划及批准文本仍为草案。诊断 launch 仍受旧诊断条目占用和新包 upload PASS 门禁约束。诊断结果不参与 U 或解锁 output_only。

## 本地验证

- WSL 指定环境 `/home/thsxw/skillformer_envs/sf_server_cu128/bin/python -I -B` 实测 3.9.25、x86_64，两项标准库 API 均缺失。实际 fallback 通过进程回归，包括信号 0、目标退出 ESRCH、EBADF、架构拒绝、spawn、watchdog、孤儿清场和迟到子进程。保留原回归场景，改用 v3 PIDFD 实现。`test-evidence/WSL_PIDFD_1793982742899137404.json`，SHA-256 `25e8bbfa888cc622a7269a0e455da34f2ffc910f4563ba85afd33793f9936891`。
- 进程扫描保护和原 R1 回传两组版本均在上述 conda Python 复跑。另用同一 conda Python 运行真实远端 preflight handler 的故障注入，验证根缺失、已存在、symlink、无法打开父目录四种情形，且拒绝时未调用 launch 或 spawn。`test-evidence/WSL_PIDFD_PREFLIGHT_1793982875422881071.json`，SHA-256 `c40e09ae979032be89e89a4950027ffdeaa432550f10b3f08b82e8b7878f706d`。
- 仅追加一轮 `/usr/bin/python3 -I -B`，3.10.12 原生 PIDFD 全套进程回归通过。`test-evidence/WSL_PIDFD_1793982746417972057.json`，SHA-256 `1a3836d91637c62ee8ebb2503a0b5e88d2df6bca202c34d2fe1d9ae2e85ea5f0`。
- 两份实际草案在 Windows policy 副本上用真实 v11 gate/runner 到注入 SSH Popen。保留真实旧占用的副本拒绝新 launch。其余场景仅在夹具模拟前驱已解除，覆盖上传 38 项及单项错误、正常握手、完整/缺失/矛盾的证明、marker 不匹配和未知回包。`test-evidence/PIDFD_1793982869135391100/SUMMARY.json`，SHA-256 `528b3df6ad240b9d7224379b6271379e868a61479b4f0013912072c34c28d1b8`。

本次仅做本地工作。真实 policy SHA-256 `56b9030845cf323ea6ec775bf2d87d535c355c3fa0275bad3226409b24e0c112`，旧结果及占用和 `read2-final-20261105-hold` 均保留。请记录 PASS 或 BLOCK、blocking 和 non-blocking、审查者身份、模型家族及会话是否 fresh。所有执行仍需另行批准。
