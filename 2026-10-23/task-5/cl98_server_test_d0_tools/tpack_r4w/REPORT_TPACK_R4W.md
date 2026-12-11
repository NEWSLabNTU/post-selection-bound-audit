# CL v0.98 T4–T6 等卡脱离执行：本地开发报告

状态：**可审查的本地候选。** 这部分工作没有连接服务器，没有任何 SSH。启动和状态读取都未批准。交付后停。

依据：`PROMPT_CL_v0_98_T4T6_wait_corun_local_DRAFT.md`（56ea7b1a…）、`APPROVAL_NOTE_CL_v0_98_T4T6_wait_corun_local.md`（37d01f43…）、`RULINGS_2026-11-01_1129_corun.md`（79fe9108…），三份 SHA 开工前已核对；你的两项裁定存于 `RULINGS_2026-11-01_r4w_dev_answers.md`。

**旧交付不动：** `tpack_r3`、`tpack_r3g`、`attempt_01` 都没有改，也不被新工具读写。

## 1. 需要你先看的

1. **SSH 断开后能否存活还没有证明，** 见第 3 节。
2. **共卡的依据没有核实到“两个用户”。** 审查方已核，11:05 那次的两个进程同属一个账号。共卡是你的裁定，工具照做；只是这条依据本身没有证据支持。
3. **共卡也可能影响对方。** 8,192 MiB 只在启动时判断，之后对方涨显存，可能是对方或我们 OOM。工具没有运行中监控，也不会让路。这一点属于实验室协调，工具解决不了。
4. **有一项按字面可能不符合你的预期：** 列出的进程读不到归属（比如查询后恰好退出）时，我按“整个作业停止”处理，沿用之前“归属无法确认就停”的口径。你的裁定只说“有显存找不到归属”不算查询不明，这里是有进程却查不到主人，我没有把它归入等待。

## 2. 草稿 12 项的落实

| 项 | 落实 |
|---|---|
| 1 复用与隔离 | 新工具目录 `tpack_r4w`，新身份 `w-…`，新部署目录 `task_CL98_entry_rev8_r4w`，新写域 `task_CL98_r4w`。8 次运行（你已同意）。入口是 rev8，14 个文件中只有 2 个变 |
| 2 启动 | `run_r4w.py` + `remote_r4w_start.py`：只读检查后排他部署，独立会话启动 `job_r4w.py`，记录 PID、start ticks、argv、cgroup、`lstart` 后结束 SSH |
| 3 等待 | 每 1,800 秒查一次，从启动起总上限 86,400 秒。等待期间不预占、不写也不读账本。到上限写 `never_started` 或 `wait_limit_after_partial` |
| 4 启动判据 | A、B 和各停止分支，见申请第 3 节。`unattributed_wait` 单独记录，按你的裁定回去等 |
| 5 显存上限 | `gpu_allocator_limit_mib=4096`，首次 CUDA 分配前设置；结束时记峰值，缺记录算不符合预期。**只约束 PyTorch 分配器，不含 CUDA 上下文。** OOM 停止，不重试 |
| 6 运行之间 | 回到等待；已完成的保留，顺序不变 |
| 7 账本 | 每个运行预占前读 `status`；守护进程不答就停。工具不启动、不重启守护进程 |
| 8 停止语义 | 不重试、不发信号、不清理，写排他终态文件 |
| 9 状态读取 | `run_r4w_status.py` + `remote_r4w_status.py`：每次一个 SSH、一个 `read_NN` 目录，不写服务器 |
| 10 范围外 | T7、T8、正式训练、实验取值，都没有碰 |
| 11 交付 | 见第 5、6 节；批准行按草稿 |
| 12 两个问题 | 第 3 节 |

**我自己定的取舍（都写在申请里）：**

- **查 logind 时加了一个只读的 D-Bus 属性读取。** 只读文件时，没有显式设置就算不出值（`logind.conf` 的 Kill 行是注释）。规则：文件或属性说 yes 就停；两者矛盾就停；两者都没有答案就停。
- **compute mode 非 Default 和 MPS 在空闲卡上也停。** 草稿在“处置”里写的是整个作业停止，没有限定只在共卡时。
- **第一个运行接过 T2 的“五条例外全部匹配”检查。** T2 不重做了。
- **启动 SSH 上限和状态读取上限都提议 900 秒。**
- **`file_list.pkl` 的 SHA 要等于 T3 读到的值，** 否则不启动。

**按字面无法照做的两处，你已同意：** “10 个运行”按 8 次；“复用已部署代码”按同样的字节部署到新目录。

## 3. 第 12 项的两个问题

### 3.1 本账号无 linger 时，脱离进程和 D0 守护进程在 SSH 断开后能否存活？

**结论：现有证据指向能，但没有证明。** 这是推断。

**现有证据：**

| 证据 | 说明了什么 | 没说明什么 |
|---|---|---|
| D0 守护进程：10-31 23:46 前后启动，SSH 约 13.5 秒；11-01 11:05 的 T2–T6 里 `status` 可读，两次结算成功 | 账本服务在 D0 的 SSH 结束约 11 小时后还在工作 | **没读过 PID。** 答话的是不是 2553001，只是推断（D0 之后没有别的启动操作） |
| CL88.1 驱动：启动 SSH 18:48 结束，驱动一直工作到 00:01 | 约 5 小时，中间只有间隔的轮询 SSH | 这期间是否一直有别的登录会话没读；当时的 linger 状态也没读 |
| G3a 驱动：比启动 SSH 多活约 222 秒 | 同类方式能跨过断开 | 只有一次，时间短 |
| 10-31 读数：`/var/lib/systemd/linger/thsxw` 不存在；`logind.conf` 的 Kill 行全是注释 | 没有 linger；主配置文件未改默认值 | **drop-in 没读，实际生效值也没读** |

**缺的：**

1. **`KillUserProcesses` 的实际值和 drop-in。** 启动 SSH 会读，yes 或无法判定就不启动。
2. **作业自己断开后还在的直接证据。** 只有启动后的状态读取能给：它比较 PID 和 `lstart`。
3. **长于约 11 小时的观察。** 等待上限是 24 小时，目前没有这么长的先例。
4. **作业的 cgroup。** 启动时记录。之前的工具笔记说这类进程留在 `session-N.scope`，这个作业实际在哪要到时才知道。
5. **`systemd-oomd`。** 10-30 读到 `user@1000090.service` 有内存压力 50% 时杀进程的设置。作业如果不在 `user@` 下，这条未必适用，但没有验证。之前有两批 WRITE 以 -9 结束，原因至今不明，不能排除同类风险。
6. **最后一个会话退出后的清理。** `RemoveIPC`（文档默认 yes，这是我的记忆，服务器上没读到实际值，启动时会记下这一行）和 `/run/user/<uid>` 的移除，可能影响依赖它们的程序。这个作业用 `load_num_workers=0`，已知代码不依赖它们，但第三方包没有逐一核过。

**重启后都不会自动恢复：** 工具不做这件事。

**本地测试的边界：** 夹具验证了作业有独立会话、stdin 是 `/dev/null`、输出在作业目录、SSH 通道结束后继续运行。它在本机 WSL 里跑，证明不了服务器上 logind 的行为。

### 3.2 启动时的 logind 只读检查具体读哪些文件？

| 读什么 | 用途 |
|---|---|
| `/etc/systemd/logind.conf` | 主配置 |
| `/etc/systemd/logind.conf.d/*.conf` | drop-in，优先级最高 |
| `/run/systemd/logind.conf.d/*.conf` | drop-in |
| `/usr/local/lib/systemd/logind.conf.d/*.conf` | drop-in |
| `/usr/lib/systemd/logind.conf.d/*.conf` | drop-in，优先级最低 |
| `/var/lib/systemd/linger/thsxw` | 只看是否存在，只记录，不决定启动与否 |

drop-in 按文件名排序，后读的覆盖先读的；同名文件以前面的目录为准。目录不存在算没有内容。只取 `[Login]` 段内未注释的 `KillUserProcesses`；含 `Kill` 或 `RemoveIPC` 的原始行都保留在证据里。

**另外读一个不是文件的：** `busctl --system get-property org.freedesktop.login1 /org/freedesktop/login1 org.freedesktop.login1.Manager KillUserProcesses`，得到正在运行的 logind 实际持有的值。这条的 drop-in 优先级规则来自我对 systemd 文档的记忆，服务器的 man 页没有读过。

## 4. rev8

逐行说明：`REV7_TO_REV8_NOTES.md`；diff：`DIFF_rev7_to_rev8.diff`。

**你的三个限定：**

| 限定 | 结果 |
|---|---|
| 只限设置上限和记录峰值 | 语法树比较：只多两个函数，只改 `run_inner`、`_reserved_run` 两处调用，有测试 |
| 不改训练计算路径 | `trainer.fit` 的调用和参数不变，`run_fit` 不变 |
| CPU 上完全不生效 | 守卫在第一步返回，不碰 `torch.cuda`；CPU 配置带值会被拒绝；同一夹具跑 rev7 和 rev8，每步记录相同 |

**T2、T3 证据是否仍有效：** 走的代码路径相同，所以论证上有效；但它们不是在 rev8 字节上跑的，这一点不能写成“已在 rev8 上验证”。

## 5. 实际跑的测试

| 范围 | 结果 | 文件 |
|---|---|---|
| rev8 全部单元测试（19 个文件） | 589 项通过，跳过 6 项（Windows 不能建链接或没有真实 `/proc`） | `test_results\rev8_unittest_full.txt` |
| 本地（两个 runner、配置规则、取值、扫描） | 65 项，0 失败 | `test_results\runner_tests.json` |
| 远端夹具（WSL；真实的启动、作业和状态脚本，替身入口、`nvidia-smi`、`busctl` 和账本 socket） | 300 项，0 失败 | `test_results\remote_fixture_tests.json` |
| 变异：工具，本地 | 11 条全部拦住，对照组干净 | `test_results\mutation_r4w_local.json` |
| 变异：工具，远端 | 74 条，第一轮 71 条拦住；另 3 条补测试或修正后重跑，都拦住 | `test_results\mutation_r4w_remote.json`、`mutation_r4w_remote_rerun.json` |
| 变异：rev8 入口新增 | 14 条全部拦住 | `test_results\mutation_rev8_new.json` |

**草稿点名的变异都覆盖了：** 判据 B 的各分支、等待上限、本账号进程停止、MPS 停止、中途回到等待。

**过程中发现并修好的问题：**

- **`lstart` 解析错位：** 状态工具把正在运行的作业判成已消失。夹具查出后修好。
- **僵尸进程：** 判成运行中。修好并加了测试。
- **静态测试：** “`torch.cuda` 只能在设备守卫后”的规则对新函数不适用。这条规则我放宽了，只针对这两个函数，要求开头有 accelerator 守卫，另有 CPU 不碰 `torch.cuda` 的测试。
- **没拦住的变异：** 一条是测试的总显存恰好等于变异写死的值，两条是真实测试缺口，一条是我写的变异本身没有改变行为。都已处理。

**没有重跑：**

- **远端第一轮后，71 条已拦住的变异没有再跑。** 之后只改了测试文件，脚本没有变。
- **rev7 原有的 179 条入口变异没有重跑。** 单元测试全部重跑了。
- **`mutation_route.py` 和 3 个 `wsl_*` 脚本。**
- **1 条标记为跳过的变异**（作业脚本不扫描），它只影响 `prepare` 的检查，由“bindings, scans and lists hold”这一项间接覆盖。

## 6. 本地列示（不带 `--confirmed`）

| 工具 | stdin | 退出码 |
|---|---|---|
| `run_r4w.py` | `a165098de5312a5174722dd8e18c7a8be4233a3f3eee5005cce2d9999a137d97` | 5，11 项绑定相符 |
| `run_r4w_status.py` | `bf1559085dfa3d2d2fec414303f35de6adc13f2ab147112b66b6e43a07b18da8` | 5，1 项绑定相符 |

两次都没有 SSH，也没有建 attempt 目录。扫描记录在 `evidence\local_scan\`。VPN 已连接，路由走 VPN，无 SSH 进程，无阻塞问题。这是当时的读数，真正执行前要重新确认。

## 7. 没有覆盖的

- **最大的缺口：** 真实 GPU 前反向、真实 Lightning 调度、真实分配器上限都没有运行过。T4–T6 仍是第一次。
- **`compute_mode` 这个查询字段没在服务器跑过。** 不认识就在启动 SSH 内按 `query_unknown` 停，不部署。
- **共卡时的确定性：** 没有依据说明共卡不影响逐位比对。比对不一致就停，不预设原因。
- **4,096 MiB 够不够：** 未知。不够就 OOM 停止。
- **3,600 秒在共卡下够不够：** 未知。
- **`owner_unknown` 竞态：** 见申请第 5 节。

SHA：`FINAL_SHA_TPACK_R4W.txt`。清单：`DELIVERY_MANIFEST_TPACK_R4W.sha256`。
