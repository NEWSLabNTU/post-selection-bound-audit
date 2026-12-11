# CL v0.97 工具说明：源码口径对照、设计取舍与未复现项

依据优先级：`APPROVAL_NOTE_CL_v0_97_G3a_G3b.md`（a13447be…）> `APPROVAL_NOTE_CL_v0_97.md`（76a7d1be…）> 提示（228d7855…）。提示 §3 的「一次 SSH 内等 50,400 s」已被第一份附言撤销，工具里没有这个数字（有测试核对）。

## 1. 结构

| 文件 | 作用 |
|---|---|
| `remote_lib_cl97.py` | 三个门共用的只读库，由 CL96 `remote_g2_preflight_fix1.py` 按行切片复制，改动见 `DIFF_from_cl96_fix1.diff` |
| `remote_g1_deploy.py` | G1 |
| `remote_g3a_start.py` | G3a |
| `wait_wrapper_g3a.py` | G3a 写入 launcher 目录的等待 wrapper，SHA 绑定在载荷里 |
| `remote_g3b_read.py` | G3b；没有任何写入代码 |
| `runner_common_cl97.py` | 本地 runner 公共部分，由 CL96 `run_g2_preflight_fix1.py` 复制 |
| `run_g1_deploy.py`、`run_g3a_start.py`、`run_g3b_read.py` | 三个 runner，各含启动行、stdin SHA、SSH 上限和判定 |

stdin = `PAYLOAD_B64 = '…'` 一行 + 库 + 门脚本，所以 stdin SHA 同时绑定载荷、库和门脚本。脚本里不含批次身份（有扫描核对）。载荷带 `remote_script_sha256`，G3a 把它和载荷 SHA 写进 `launch_spec.json`。runner 自身的 SHA 只记在本地 `PAYLOAD.json`，否则会形成循环依赖。

## 2. 源码口径对照

| 项 | 源码 | 工具做法 |
|---|---|---|
| 配置读取 | `serial_driver.py` L154–194：只校验配置内容，`import v4_rules` | G1 子进程：`<python> -B -I -c <固定源码> <CODE> <配置路径> <SHA>`，cwd = `CTRL`，参数不含产物路径 |
| 验收目录 | SD L1484–1487：`accroot.mkdir(exist_ok=True)`；`accdir.mkdir(parents=True)` | `acceptance/<TOKEN>` 已由 G3a 先建，驱动的 `parents=True` 能接受；`run-<ns>` 仍由驱动自己建 |
| 引用扫描 | SD L1517 → `cross_stage_ledger._processes_referencing(out, {os.getpid()})`：只排除驱动自身，查 cmdline、cwd、fd | wrapper 的 argv、cwd、fd 都不含产物路径，驱动 argv 只存在于 `launch_spec.json`。夹具里用这个真实函数跑过，结果为空 |
| 脱离方式 | SD L1601–1617 `detach`；CL88.1 `remote_c2r_v4_1.py` | 同样是 stdin `/dev/null`、文件日志、`start_new_session`、`close_fds`，环境变量原样继承（`systemd-run --user` 需要）。wrapper 和驱动各自成一个 session |
| 四闸 | `shared_budget.py` L12–37，输入同 G2 的 `four_gates` | G3a 读取 `CODE/shared_budget.py`，核对 SHA 后执行这份字节；`four_gates` 函数与 CL96 runner 相同 |
| 通过字段 | SD L1580–1594，计划 §4.3 | `run_g3b_read.py` 的 `field_rows` 逐字段比对，只写 相符 / 不符 / 未取得 |

## 3. 我作出的取舍（附言没有逐字规定，请审阅）

1. **launcher 目录名在工具制作时固定：** `run-launcher-1793457600000000000`，不在运行时取 ns。这样 G3b 不必搜索就能指名读取，它的 stdin 也能现在定稿，不必等 G3a 跑完再改工具。一次性由 `os.mkdir(<TOKEN>)` 保证：目录已存在就启动失败。形式上仍是 `run-launcher-<ns>`，但这个 ns 不是启动时刻。
2. **G3b 的身份来源：** 远端从指名目录的 `started.json` 取 PID 和 start_ticks，本地再与 G3a 带回的回执比对。不符判 UNKNOWN；G3a 没带回回执时，如实写 `not_obtained_in_g3a`。
3. **再读不需要改工具：** 第一次用启动行 `批准 CL v0.97：G3b 只读取回`；另批再读时用 `… 第 02 次`，证据各放 `evidence\g3b\read_NN\`，stdin 不变，必须按序。这里没有预批任何再读。
4. **启动前扫描两次：** 隔离账本读取依赖第一次扫描，而账本读取会拉开时间窗口，所以决定启动前再扫一次，两次都要过。sshd 缺口也逐次判定。
5. **G3b 碰产物目录的条件：** 只有退出记录与身份都相符才读树和代码。运行中不读产物、不读 run 目录、不读记录。记录缺失且两进程都没了时，读 run 目录的证据文件，但不碰产物根。
6. **`exit 0` 比三条件略严：** G3b 还要求本次重读的树值等于期望值。树不符时 `three_conditions` 可能全真，但退出 8。判定以三条件为准，这一条只防止误读退出码。
7. **G1 的树值只比前后是否相同：** 提示没有把「等于 25a1e50d…」列为 G1 写前条件，所以 G1 不因此停；G3a 才判。
8. **sshd 判据写死 `sshd: thsxw@notty`：** 名称只是必要条件。这与 G2 实测一致，且本工具不申请 pty。服务器上写法若不同，会停而不是放行。
9. **额外登记两项（不作判据）：** G3a 读 `/var/lib/systemd/linger/<账号>` 的 stat，以及 `/etc/systemd/logind.conf` 中的 Kill 相关行，见 §4 第 1 条。

## 4. 我想挑战或提醒的点

1. **断连后能否存活，本地证明不了服务器策略。** wrapper 和驱动留在 SSH 的 `session-N.scope` 里，外壳在 `user@` 下（`systemd-run --user`）。如果 `KillUserProcesses=yes`，或该账号的 `user@` 随最后一个会话退出而停止，它们可能被杀。已知支持的证据：G2 显示 `user@` 自 10-13 起一直 active；C2R 以同样方式启动后，驱动在 SSH 结束后继续运行过。这些是先例，不是证明。drop-in 目录没有读。真出现这种情况，G3b 会报 UNKNOWN 或 rc 为信号，不会误判通过。
2. **启动前被拦也会用掉这次 attempt。** G1 或 G3a 若写前核 / 启动判定不过，`evidence\<gate>\attempt_01` 已存在，再跑退出 4。这符合「无重试」，但意味着瞬时的 `exited_during_scan` 也需要你另行裁定和处置。`exited_during_scan` 只统计本账号进程，G2 时为 0，但两次扫描比一次多一点暴露面。
3. **我们的扫描看不到其他账号进程，驱动看得到 cmdline。** 与 G2 记录的差异相同：工具放行后，驱动仍可能以 REFUSED 退出。这是预期路径，不是工具失败。
4. **新增写入须披露。** 计划 §1 的写入表没有 `launch_spec.json`、`wait_wrapper.py`、`started.json`、`exit_record.json`、`wrapper.log`。已写入 G3a 申请草稿。
5. **G1 的 1,800 s 和 G3b 的 7,200 s 是我的提议，没有裁定依据。** 只是等待上限，请在批准时确认。其他证据文件的 2 MiB 上限也是我定的，超限只记不完整。
6. **`load_config` 在 G1 通过，不代表 G3a 时驱动一定接受。** 驱动还有 `check_code` 与参数比对，由驱动自己执行。

## 5. 未复现项

- 没有连接服务器。真实的 sshd 受限 `/proc`、logind / systemd 行为、服务器 Python 与 SQLite 版本都没有在这里复现。sshd 缺口只用服务器形状的数据和整形后的扫描结果测过。
- 没有运行真实 `accept_residual`，用的是桩驱动。`start_tokens`、`compare=false` 分支的实证状况不变（计划 §7）。
- 真实 `load_config` 跑过真实采纳配置字节，但 numpy 是空的替身，解释器是 WSL 的 3.10。
- 断连用杀掉远端脚本并关闭管道来模拟，不是真实 SSH 断开。runner 的超时和 255 用桩验证，没有真实 kill `ssh.exe`。
- 取回上限只测了报告（8 MiB + 1 B）和上限常量，没有传输 64 MiB 文件，也没有测 VPN 吞吐。
- wrapper 被杀后的「记录缺失」是测试用 SIGKILL 造的。工具本身没有这种能力。
