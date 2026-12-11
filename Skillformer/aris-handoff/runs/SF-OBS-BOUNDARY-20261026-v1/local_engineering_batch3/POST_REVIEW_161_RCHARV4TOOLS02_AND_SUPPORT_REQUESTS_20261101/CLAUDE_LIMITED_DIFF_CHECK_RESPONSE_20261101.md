有限核对结论：PASS

这个结论只针对 `rcharv4tools02`：差异和报告一致，没有放宽门槛。两份支持请求也如实披露了各自的缺口，仍然不能批准，其中时钟请求有两处文字要在下一版改掉，见第 3 节。

这是有限差异核对，不是新一轮完整代码复审。它不授权上传、服务器动作、GPU 查询、时钟重测、回执或实验。

## 1. rcharv4tools02 差异

| 项 | 结果 |
|---|---|
| `control_upload.sh` | 新旧文件逐字节相同，SHA `599228b0…dc2b` |
| plan `3b931093…176b` | 相对旧 plan 只改了 `batch_id` |
| manifest `0bc6de1c…7f68` | 只改了 `batch_id` 和 plan 的路径与 SHA；`files` 完全相同；plan 路径指向新目录，SHA 与文件一致 |
| 七个服务器文件和远端目录 | 没有变化 |
| 门槛 | 脚本没变，所以预检门槛没变；请求写的四项门槛与脚本一致 |
| 重传请求 `07874aaa…9795` | 如实披露 `load1=26.49 > 24.0`，写明旧证据保留、不放宽门槛 |
| 目标目录 | 上次在预检就停了，脚本的控制流到不了 `mkdir`，所以不会被“目标目录必须不存在”挡住。这一点没有在服务器上实测，只能从输出推出 |

## 2. policy 与 SSH 边界

- 当前 policy SHA 是 `aafba6e7…1a4b`，与报告一致。
- init audit `9c8fd276…df00` 记录：before 是 `7ab2d3f5…`，after 是 `aafba6e7…`，`non_target_entries_equal=true`，`server_connection_performed=false`。
- 新条目全锁，两个动作的 attempts 都是 0。runner、gate、plan、manifest、driver、ledger 的绑定都与当前文件的 SHA 一致。
- 旧条目 `rcharv4tools` 保持 FAILED、attempts 1。`readonly_gpu_status_v2` 全锁，attempts 0。calib04 全锁。
- 测试 `8e8ea88b…e7e8` 用真实 gate、真实 runner 和 policy 副本，只替换 `subprocess.Popen`。我读了源码并重跑一次：1/1 通过，真实 policy SHA 不变，也没有留下临时目录。这是本地边界测试，不是真实服务器上传。

这条路径的负例我在上一批 `rcharv4tools` 上跑过（脚本改动、manifest 改动、runner SHA 错误、多开开关、动作未打开，都不会启动 SSH）。代码相同，这次没有重跑。

## 3. 支持请求

### 首个 D0 元数据回执请求 `1a611705…1d75`

准确性没有发现问题：

- spec 和 decision 都是 canonical JSON，decision 的 SHA 与 spec 中的绑定一致。
- 我在 WSL 上用真实的 `validate_spec` 校验 spec，除了服务器目录在本机不存在这一项（我绕过了这一项）外全部通过。
- 限额符合旧公式：`rchar 5,692,522,496 = 4*(S+M)+512 MiB`，`read 3,436,396,544 = S+M+2 GiB`。
- 所有证据 SHA 在已存工程记录里都能找到。我只比对 SHA，没有核对服务器上的文件内容。
- 回执工具只用标准库，服务器上用 `-E -s -B` 启动没有依赖问题。
- 远端 argv 里的 python 路径与 `batch_sources_v2` 一致。
- 时间预算 240+720+10=970 秒，小于 20 分钟。

缺口的披露属实：现在确实没有固定的 runner/gate 能投送这三个文件并取回回执。

### 时钟请求 `80ae23de…e43c`

SHA 和远端命令都对：runner v4、clock tool、transport 的 SHA 相符，`REMOTE_COMMAND` 是 `/usr/bin/date -u +%s.%N`，10 秒和 24 小时的门槛也对。没有 load、内存、I/O 预检这一点也如实写了。

**有两处文字要在新版里改：**

1. **第 2 节写“代码路径的唯一命令保持”，这走不通。** `scaleout_light_runner_v4.py` 把条目名写死为 `scaleout_light_actions_v2_20261031`，命令行也不接受条目参数。要建新实例，就得有一个新的 runner 文件。v4 本身不能改，因为 `scaleout_batch_runner_v1.py` 固定了它的 SHA `fdc29f93…`，上传动作也依赖它。所以新实例的命令和 SHA 都会和第 2 节不同。
2. **第 3 节写“offset 不慢于 -300 秒”，这比实际门槛松。** driver 的条件是 `offset - ceil(round_trip) - 30 >= -300`，RTT 1 秒时要求 offset ≥ -269。上一次测得的 offset 是 -240，余量约 29 秒。同一句前半的“driver 的时钟验证接受该记录”才是真正的门槛，后半应当删掉或改成这个公式。

这两处不影响 `rcharv4tools02`，请求本身也写明了当前不可批准，所以不阻塞本次结论。

## 4. 实际运行和读取了什么

**运行：**

- `test_rcharv4tools02_policy_to_ssh_boundary_v1.py`（Windows，`-I -B`，固定解释器）。
- 我自己写的只读脚本：差异、policy 绑定、spec 校验和 SHA 比对。

**读取：** 核对请求、准备报告、三份请求、spec、decision、init audit、新旧控制文件、`formal_parent_receipt_v2.py`、`scaleout_light_runner_v4.py`、`server_clock_measure_v2.py` 和 driver v11 的相关部分。在已存工程记录里按 SHA 搜索时只统计了命中数，没有打开历史结果表。真实 policy 只读。

**没有做：** 没有连接服务器，没有读真实数据、mini、数组，没有查 GPU，没有改 policy，没有初始化条目，也没有写批准文本。除这份回复外没有写项目文件。

## 审查者身份

Claude Opus 5.5（`claude-opus-5-5`），Anthropic。作者是 Codex，所以是 cross-family。**会话不是 fresh。** 这个会话提出了重传方案，也做过前面的复审。
