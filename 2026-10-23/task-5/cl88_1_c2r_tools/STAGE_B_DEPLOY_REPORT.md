# CL v0.88.1 阶段 B 部署报告

执行日期：2026-10-30（本地 UTC+08:00）。依据：`APPROVAL_NOTE_CL_v0_88_1_stage_B_deploy.md`（c583fb6d…）。

## 0. 终态

**三个文件已部署并核验。deploy 只调用一次，只进行一次 SSH，远端退出码 0。**

- `done`：`deployed=true`、`launched=false`。
- 没有跑 `start_problems`，没有预检，没有启动驱动，没有轮询。
- 这个结果只说明三文件部署完成，不说明 50 项预检通过。

## 1. SSH 前本地核验

| 项 | 结果 |
|---|---|
| 部署附言 c583fb6d、`REPORT.md` 03ade3eb、本地实施批准附言 96b4d6fa | 全 SHA 相符 |
| 工具 remote fa71d0e8、runner 0dd4117f、poll a794e692 | 全 SHA 相符 |
| 三个待部署文件的大小与全 SHA | 相符 |
| `provenance_problems` | 空（服务器绑定 171 项） |
| `c2r_local_problems` | 空 |
| `history_problems` | 六组均空 |
| 新增部署附言的影响 | 无核验失败；对照 `final_manifest.json`（1a3863f0）只多出这份附言，无缺失、无改动 |
| deploy 门 | 第 1 次尝试，无问题 |
| deploy stdin 重新生成 | e3de8e32fe37fcdb8777d2cab2cf307daf9957e3f593702255205d886424215a，相符（330,407 B） |
| 用户确认 | 用户在本会话回复「已确认，执行 deploy」，确认其他会话和闲置终端已处理、VPN 已连接；这两项由用户声明，本工具未另行检查 |

- 确认后、调用前，包装脚本 `deploy_once.py` 又跑了一遍上述核验，全部成立才调用 runner，且不论结果都不重复调用。
- `ssh` 解析为 `C:\Windows\System32\OpenSSH\ssh.EXE`，从 PowerShell 运行。
- `attempt.json` 记录的 stdin SHA 也是 e3de8e32…。

## 2. 写前判据（`pre_deploy_verdict`）

`all_pass=true`，`stop_reasons=[]`。七项都成立：

| 判据 | 结果 | 明细 |
|---|---|---|
| `three_targets_absent_before_deploy` | 成立 | `present=[]` |
| `code_dir_14_files_unchanged` | 成立 | `problems=[]` |
| `control_dir_expected_state_before_deploy` | 成立 | `problem_count=0` |
| `control_dir_top_names_24` | 成立 | `problems=[]` |
| `payload_equals_registered` | 成立 | `bad=[]` |
| `processes_no_other_job_reference_or_unreadable` | 成立 | `stop_reasons=[]`；`CONFIRMED (3 processes; chain ends at pid 1012664 (sshd), effective uid 0)` |
| `nvidia_smi_rc0` | 成立 | 这一项只判返回码为 0 |

**这些判据证明不了的：**
- 顶层目录名检查并不验证 0002 run 内的那些文件。
- 0002 run 目录下无基线的条目在 `control_state_problems` 中只放行、不判，不算独立验证证据。deploy 的 `pre_deploy_verdict` 也不单独列出这些条目；原始输出里没有 `control_record_only_entries_listed`，那是预检才有的判据。

## 3. 实际写入的文件

目录：`/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/`。下表按写入次序排列，写入时间取服务器 `t_ns`。

| 次序 | 文件 | 大小 | SHA-256 | 权限 |
|---|---|---|---|---|
| 1 | `APPROVAL_NOTE_CL_v0_88_1.md` | 4,675 B | 96b4d6fafd1a60431232f62065cb1900c60b499b7df046be25dc0a26d1b5d38a | 0444 |
| 2 | `RESUME_EXCEPTION_RULING_dev-v1_c2r.json` | 6,035 B | 8280ade7a5c42681e9fdfd2d25c9006d0f72b4095d6ca00929a7b8d4182e4224 | 0444 |
| 3 | `serial_config_c2r_v4_1.json` | 109,118 B | 0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2 | 0444 |

**写后核验有两层，都相符：**
- 每个文件写入时（`config_written`）：全 SHA、大小、`mode=0o100444`。
- 三个文件都写完后（`deploy_verified`，`ok=true`，`bad=[]`）：重新读取得到的全 SHA 和大小、`mode=0o100444`，都是普通文件、不是符号链接、`stable=true`。

**代码目录：** 只读核对，没有写入；写后 `code_dir_problems=[]`。

**没有的情况：** 没有部分写入，没有 `deploy_failed`，也没有重试、删除或补齐。

## 4. 退出码与时间

| 项 | 值 |
|---|---|
| 远端退出码（SSH 退出码） | 0 |
| stderr | 0 B |
| stdout | 192,525 B，10 行，全部可解析 |
| 超时 | 无（`note=null`） |
| 本地起止（UTC） | 09:04:56.78 → 09:05:03.50，约 6.7 秒 |
| 服务器时钟 | 2026-10-30T17:01:04 CST +0800 |
| 服务器身份 | `thsxw`，uid 1000090，主机 `newslab-server243` |
| 事件序列 | nvidia_smi、identity、server_clock、process_scan、pre_deploy_verdict、config_written ×3、deploy_verified、done |

服务器时钟比本地慢约 4 分钟：`done` 的服务器时间与本地结束时间相差约 238 秒（含连接关闭耗时，是上限），与此前记录的约 236 秒偏差相符。本次未改动时钟。

## 5. 原始证据

目录：`cl88_1_c2r_tools\evidence\deploy\`。

`attempt_01\`（runner 写入）：

| 文件 | 字节 | SHA-256 |
|---|---|---|
| `stdout.jsonl` | 192,525 | bd6442199065f4d0c2d4070f8ecc8f91ca9434a6b9466ae01dc3704c934c4b61 |
| `stderr.raw` | 0 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| `attempt.json` | 614 | fb23db3c13f18365852a281f246d5ea4b2d3ac707d5c05db1e9b948c97492817 |
| `SSH_EXIT.json` | 1,122 | 3c35005694a4e0530f210c2cbc48d51081d0bfaaf58976fae1136b643166d240 |
| `PAYLOAD.json` | 45,844 | de18448d612f062f4025a51ada7b59f57099d0a6cec2420bb888c2e07339a099 |
| `stdin.sha256` | 66 | 5d7eb9822d6b180f6692c4241ed9ba19e431a5f6da0a439b5bc3875c9039f264 |

`local_wrapper\`（SSH 后从会话临时目录原样复制）：

| 文件 | 字节 | SHA-256 |
|---|---|---|
| `pre_ssh_check.py` | 4,204 | 2639dde0117790306e5bd0179f3fe5ad784cd4b1b907aedfca00e9630f893f7c |
| `deploy_once.py` | 2,975 | 5944e16bd05b2ca1b9ed8755142b5776f0bccc81643ef6b7c84e66f7aa4c4a62 |
| `LOCAL_PRE_SSH_CHECK.json` | 3,127 | d35773c01530d32619cfe0b08f05baceb2315c939a2291e4feddeaca9183afef |
| `LOCAL_PRE_SSH_CHECK.stderr.txt` | 0 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| `DEPLOY_ONCE_LOG.json` | 417 | 8015676971746e4727a9fa46771c1784dc04c173c32104026694bece0b2c42e4 |
| `RUNNER_STDOUT.txt` | 1,124 | 628c3a9510dbdc01b11537455a2ee51a9bb5f208b6aba33223754680f7f42dc7 |
| `RUNNER_STDERR.txt` | 0 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |

`LOCAL_PRE_SSH_CHECK.json` 是 SSH 前紧接着那一次核验的输出。

## 6. 部署后的本地状态

- 部署证据写入后重新计算（只在本地，没有连接服务器）：deploy e3de8e32…、preflight 19fb7173…、launch 3309611c…，与 `REPORT.md` §4 相同；`provenance_problems`、`c2r_local_problems`、`history_problems` 仍为空。
- `final_manifest.json` 未重新生成，所以它不含部署附言、本报告和 `evidence\deploy\`。
- 工具目录没有 `__pycache__`。

## 7. 未验证、未批准

- 服务器上的启动核对、50 项预检、四闸当次值：都没有运行。三个文件尚未被驱动读取过。
- 此次写前判据只是部署时的快照，不代替预检。
- WSL 中未走到的真实绑定 / 四闸通过分支，以及 reserve 后的真实外壳路径，仍是未验证项，不能据此预批 launch。
- 第 0003 批此前失败的原因不在本任务范围内。
- 下一步的 preflight、launch 都未获批准，各需单独批准。

本任务到此停止。
