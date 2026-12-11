# CL v0.75 阶段 B-3：本地准备与 WSL 演练（未连服务器）

## 0. 状态

- 本地脚本与 WSL 演练已完成，演练 **PASS**（12 例）。
- **未连服务器**：`stage_b3\evidence\` 不存在，本地 `cl74_contract_revision\ACCEPTANCE_LEDGER.jsonl` 也未创建。
- 连接服务器的条件：B-2 报告经审查，并收到粘贴行「批准 CL v0.75 阶段 B-3」。`run_stage_b3.py` 只接受这一行作为唯一参数，其他参数一律拒绝。
- `stage_b\` 下的文件均未改动；B-3 不重部署，以逐文件核对代替部署。

## 1. 文件

| 文件 | SHA-256 | 作用 |
|---|---|---|
| `stage_b3\remote_stage_b3.py` | `2091ea420e9180f55334501de35b7413a55388ffd06af7243abf77d9fa3757f9` | 服务器端：预检、启动、等待、收集、写入范围核对 |
| `stage_b3\run_stage_b3.py` | `63662b663b34e7dd3af6af3ee5e9f2d1d71c26743f187c521743701b74ca444c` | 本地：一次 SSH；载荷取自 `stage_b\evidence\PAYLOAD_MANIFEST.json`（`2afe0f9f…`，原样）与绑定配置（`0fb017ff…`，只取其中的 `python`）；解包；PASS 记录追加到本地登记簿 |
| `stage_b3\rehearse_stage_b3_wsl.py` | `f684d6c6e35bc57949575007064fecf82417076c2a4c18f60f3c707aad69a35d` | WSL 演练 |
| `stage_b3\rehearse_stage_b3_wsl.out.json` | `dc65de08f72f562aaae45be00ceeee699d300ffb6c1818ae7c7d0efcd362a546` | 演练结果 |

**干构建**（未发送）：
- 脚本 14,964 字节；stdin SHA `441fd3301e7e82b1d4a56cc679aca7dbb3836c8a12adec034f2e46191d42b9e8`，正式运行时会重算并登记。
- 载荷含：11 个代码 SHA、4 个输入 SHA、`serial_config_v4.json` 的 `0fb017ff…`。
- 验收参数：批 8，token `b7e7505a…`，output_root `P/data/h5/train-s02-batch-0008-autobot-full`，tree_state `096c4181…`，manifest `9f7c9ac3…`。不带 `--ruling`。
- `wait_seconds` 为 18,000（5 h）。

## 2. 远端顺序（对应 PROMPT B-3 第 1–4 条）

1. 执行 `nvidia-smi`，记录 identity 与服务器时间（CST）。
2. **预检（只读）**：
   - 代码目录：恰好 11 个代码文件，外加 `inputs/` 下 4 个文件，共 15 个；子目录只允许 `inputs`。
   - 每个文件都必须是普通文件、mode `0o100444`、SHA 与 manifest 相同。
   - 不得有其他条目，`__pycache__` 也算在内。
   - 控制目录只有 `serial_config_v4.json`（普通文件、0444、`0fb017ff…`），因此不能有 `acceptance/`。
   - 任一条不满足：exit 3，不启动验收，不创建任何东西。
   - 预检同时登记产物目录的 stat 清单（文件名、大小、mode、mtime），只读。
3. **验收**：执行 `serial_driver.py accept-residual <cfg> 0fb017ff… train-s02-batch-0008 b7e7505a… <output_root> 096c4181… 9f7c9ac3…`。账本只经驱动内的 `StatusOnly`。
4. **写入范围**：结束后与预检时的清单逐项比对：
   - 控制目录的新条目只能是 `acceptance/`、`acceptance/<token>/`、`acceptance/<token>/run-*` 或 `acceptance/ACCEPTANCE_<token>.json`；
   - 已有条目不得变化；
   - 代码目录清单不变（含 SHA 与 mtime）；
   - 产物目录清单不变。
   - 比对结果登记在 `write_scope` 事件中。

结束后收集控制目录全部文件（SHA、大小、mode，内容不超过 32 MB 时一并打包）、`ledger_after`、服务器结束时间。

## 3. 需要审查方确认的三处（与 stage B 载荷设计的差别）

**(1) 启动方式**
- stage B 的设计是由驱动的 `launch-accept` 启动脱离会话的子进程。但 `launch-accept`（部署代码 `567968a6…`，第 1338 行起的 `detach`）会把 `driver-accept-residual-<批>-<ns>.stdout.log` / `.stderr.log` 写在**控制目录根**，不在 B-3 第 4 条的写入范围内。
- 部署代码不能改，所以 B-3 远端自己启动 `detach` 原本会启动的同一条子进程命令，参数相同：`start_new_session`、stdin `/dev/null`、`close_fds`、cwd 为控制目录。
- 只把日志改放在 `acceptance/<token>/run-launcher-<ns>/driver.{stdout,stderr}.log`，落在 `acceptance/<token>/run-*` 之内。
- 阶段 C 的续跑检查（`start_problems`）只读 `acceptance/ACCEPTANCE_<token>.json`，不读 `run-*` 目录，所以多一个日志目录不影响续跑。

**(2) 等待方式**
- B-3 远端是子进程的父进程，因此用阻塞的 `wait()` 等它结束，不轮询；另开一个线程每 60 s 输出一行心跳，让连接保持有输出。
- 子进程有独立会话（演练中 sid = pid）。SSH 若中途断开，子进程继续运行，日志写在文件里，不会因管道断开而中止。
- 断开后的任何查看都要另开 SSH，需另批，间隔 ≥ 10 min。

**(3) 账本读取**
- 验收本身只经驱动的 `StatusOnly`。
- 另外，远端在验收结束后自己调用一次 RPC `status`，这是报告中"RPC status 读到的账本状态"的来源。函数里 op 写死为 `status`，没有其他 op 可发。
- 如果审查方要求账本只由驱动读取，可以删去这一次调用，改用 ACCEPTANCE 记录中的 `ledger_row_at_acceptance`。

## 4. WSL 演练（Ubuntu 22.04，python3.10；`/var/tmp/cl75_b3`，结束后已删除）

**真实驱动树**：
- 11 个真实代码文件和 4 个真实输入（SHA 与 manifest 相同，0444）；
- 真实的 `cross_stage_ledger.py`（`81af7620…`）；
- v0.72 第 8 批的真实 close 回执（`85ae617f…`）。
- 绑定配置把服务器前缀 `/mnt/disk1/thsxw/unitraj_av2_v1` 换成演练树，因此其 SHA 变为 `50e5cdc1…`，演练载荷用这个值。
- 产物目录为 3 个小文件。
- 假账本 socket 只回答 `status`，并逐条记录收到的请求。
- WSL 没有 numpy，本次也不下载。配置中的解释器 `unitraj_cu128/bin/python` 用 venv 式布局（`pyvenv.cfg` 加指向 `/usr/bin/python3` 的符号链接）搭建，其 site-packages 放一个 numpy 替身：可以 import，任何属性使用都会报错。`v4_rules` 只在模块级 import numpy，数值比较函数只在第三层调用；本演练的真实驱动在第一、二层即拒绝，未触及替身。

**桩树**：`serial_driver.py` 换成桩，用于 PASS 收集和越界写入两例。

| 用例 | 路径（PROMPT） | 结果 |
|---|---|---|
| `real_driver_layer_a_fails` | 预检通过 → 进入验收；验收一层失败 | 真实驱动 exit 1，`ACCEPT_RESIDUAL_REPORT.json` 为 REFUSED，problems 只有 "product tree_state differs from the close_held residual (files changed)"；没有第三层，没有 ACCEPTANCE；产物目录、代码目录不变；写入只在 `acceptance/<token>/run-*`；账本请求全部是 `{"op":"status"}`；本地登记簿未创建 |
| `real_driver_layers_a_b_fail_ledger_held` | 同上，账本行为 HELD | 另增 "ledger state HELD, want CLOSED_RESIDUAL"；其余同上 |
| `preflight_code_extra_pycache` / `_extra_file` / `_missing_file` / `_changed_file` / `_mode_0644` | 代码目录多 / 少 / 改一个文件 | 各自 exit 3，问题文字见 out.json；不启动、不连账本，整棵树（含 mtime）不变 |
| `preflight_control_has_acceptance` / `_extra_file` / `_config_changed` | 控制目录已有 `acceptance/` 等 | 同上 |
| `stub_pass_collected` | PASS 收集 | exit 0；出现心跳（桩运行 65 s）；ACCEPTANCE 记录收集回本地，追加到**临时**登记簿 1 行；`run-launcher-*` 在写入范围内；`ledger_after` 只发 `status` |
| `stub_out_of_scope_write_flagged` | 写入范围核对本身 | 桩在控制目录根写 `stray.log`，`write_scope.ok = false`，`outside_scope = ["stray.log"]` |

**演练中修正的三处**（都在演练脚本，不在远端脚本）：
1. `wsl.exe` 命令行上的 `$!`、`$?` 失效，改为把每例写成 shell 脚本文件再执行。
2. 系统 python3 没有 numpy，改用上述 venv 式布局。
3. 假账本进程的命令行带着产物路径，触发了驱动第二层的 "a process references the product dir"。改为从文件读参数后，这一项不再出现。
   - 由此可知，第二层会检查所有进程的命令行、cwd 和打开的描述符。
   - 服务器上 B-3 远端经 stdin 运行（命令行为 `python -B -I -S -`），本身不带产物路径；子进程由驱动用自身 pid 排除。

**演练未覆盖**：
- 真实驱动的第三层（ACCEPT_EXPECT / ACCEPT_VERIFY 外壳、systemd-run、Landlock、真实场景数据）以及真实驱动的 PASS 路径，需要真实产物与数据，本地做不到。
- 阶段 A 的 `test_serial_driver_v4.py`（替身环境下的 `accept_residual` 通过与拒绝）与 `test_accept_shell_landlock_wsl.py`（ACCEPT_EXPECT 外壳的写入域）只覆盖了其中一部分。

## 5. 审查方登记的期望（不是放行依据）

- S = H = 33,590。
- D 只有 1 条正向 ego 差异，锚点为 `("2021.05.26.17.38.48_veh-47", 1622065746000411)`，归类 I；类 II / 反向 / 未归类均为 0。
- tree_state 在验收前后均为 `096c4181…`。
- 若有偏离，按驱动规则处置并在 STAGE_B3_REPORT 中报告。
