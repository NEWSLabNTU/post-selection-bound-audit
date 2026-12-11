# A4 G3 B1 单轮修复复审请求

合同 `SF-OBS-BOUNDARY-20261026-v1`。依据 Claude Opus 5.5（Anthropic，cross-family，非 fresh）的 [三缺口复审](CLAUDE_A4_THREE_GAPS_REVIEW_RESPONSE_V1.md)，SHA-256 `501792859acdc310bd095df406a2c9d9e1ef1a849842ef3bfa0ec24210b1ee54`。本轮只修 G3 的 B1。G1 待用户采纳。G2 的既有汇总输入、资源估算与验收规则沿用。Non-blocking 已登记到 tracker。

## 超时层级

以 `T = action_seconds`，`R = ceil(return_bytes / 262144)` 秒。 `return_bytes` 指整个回传封套，已包含 base64 膨胀。256 KiB/s 是此次实现采用的保守估算，实际 VPN 低于该吞吐时，动作仍可能超时。草案中的实际 T 与回传上限留空。

| 层 | 触发与硬上限 |
|---|---|
| A4 内层 | 固定远端单调时钟起点 + T，并和原任务限时及授权到期取较早者。预留 5 s 供原 bounded supervisor 回收。 |
| 远端子进程组 | 同一起点 + T+20 s 触发 killpg，T+25 s 为含 5 s 回收的硬上限。 |
| GNU 远端外层 | 同一 bootstrap 在 exec 前捕获时钟起点。T+55+R 发 SIGTERM，T+60+R 为含 5 s kill grace 的硬上限。R 为远端写回封套的时间余量。 |
| 本地 SSH | T+60+R+30+R 触发终止，再预留 5 s 回收。30 s 供 SSH 建连与收尾，第二个 R 给本地传输余量。 |

远端命令仍只用本线环境。bootstrap 在 GNU watchdog 启动前捕获单调时钟。远端入口 v4 接受同一绝对 deadline，Python 启动、读取 stdin 和认证的耗时计入 T。v4 仍调用已复审的原 `bounded_call`。内层标准 time-budget 错误留在受限 stderr 并分类为 `A4 inner time budget`。远端对子进程使用 `start_new_session=True`。子进程组超时或接到 GNU 外层的 SIGTERM 时，用 `killpg(SIGKILL)` 覆盖 leader、spawn worker 及同组后代。SSH 仍只启动一次，已有权限和证据校验继续适用。

## 实测

- [Windows 真实动作链 v2](test-evidence/G3_B1_ACTION_CHAIN_V2.log) 4 项通过。验证实际构造的 timeout 顺序、原有 gate/runner 正负分支及 v4 preflight。大回传使用含 14 MiB 合成 checkpoint 的合法封套，按 256 KiB/s 模拟等待，传输时间超过旧 55 s 余量，真实 runner 仍能通过 SHA 验收。SSH 在 policy 副本上以注入的 Popen 为边界。
- [本机 Linux 进程组测试](test-evidence/G3_B1_LOCAL_LINUX_PROCESS_GROUP_V2.log) exit 0。原监督器先报告 `extraction time budget exceeded; child terminated`，外层保留为内层错误，worker 已回收。另用真正的慢孙进程测试子进程组超时和 GNU watchdog SIGTERM，均已回收。此项经本机提权使用 WSL 的系统 Python，只运行合成 sleeper。

从交付目录复跑 Windows：`python.exe -I -B .\test_a4_action_chain_v2.py`。本机 Linux 用 `/usr/bin/python3 -I -B <交付目录>/test_a4_timeout_process_group_v2.py`。真实服务器的吞吐及完整 SSH 路径仍未实测。

## 绑定与保护

K 写入已按独立批准完成。[写入记录](PREREG_APPROVAL_V1/K_WRITE_20261106T035925283982Z/K_WRITE_RESULT_V1.json) 固定快照、候选及复验结果。两份 G1 新草案绑定新预注册 SHA `d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809`。G2 原 finalizer 请求没有 prereg pin，保留其原字节，只另存了绑定新版外层的两份 plan。G3 上传与任务草案固定新预注册和 v4 入口。所有新草案仍为 DRAFT，旧文件保留。文件与 SHA 见 [修复 manifest](MANIFEST_A4_G3_B1_REREVIEW_V2.json)。

请只复审 B1，核对绝对 deadline、两处 5 s grace 的实际触发点、进程组清理及大回传预算。请注明审查者、模型家族、是否 fresh、PASS/BLOCK 与 blocking/non-blocking。当前复审待用户转交，hold 继续有效。
