总判定：PASS

Blocking 为 0。共存分支、固定 pin、请求和测试都成立。`CUDA_VISIBLE_DEVICES=` 的绑定链满足用户要求的实质目的和可审计性，详见第 3 节。

这个 PASS 只表示可以由用户决定是否初始化完全上锁的新时钟条目。它不授权时钟测量、首批 bundle、批次、服务器、GPU、训练或任何其他实验动作。

请求 SHA `a5aa9bcc…8877` 和第 2、4 节所列文件的 SHA 全部相符。真实 policy 仍是 `13ca123c…4bfd`，没有新条目。

## 1. Blocking：0

## 2. Non-blocking

1. **请求 v4 不要再改，也不要另存新版。** runner v3 固定读这个文件。复审回复的 SHA 只写进 approval JSON。这和之前 GPU 查询失败的原因相同。
2. **true 路径下，“下一次 preflight/launch 至少 N 分钟后”的含义要写进批准原文。** gate 在两条路径上都要求这个字段（时钟 ≥20，提取 ≥60）。而 T7 可能随时自行开始训练，所以 true 路径下它只能指 T7 之外的新动作。请求第 2 节写了 T7 之外要另行确认，但没有把这个字段和这句话连起来。
3. **“既有 T7 已在运行”用户无法核实。** T7 可能已经结束，本线也不读它的状态。true 路径的含义应是“T7 已启动，且未确认结束”。这不影响安全，只影响记录的准确性，批准原文要这样写。
4. **23,040 秒不含冷却和上传。** driver 每个父日志前有 60 秒冷却（含第一个），8 个共 480 秒，再加上传 SSH 上限 120 秒，极端上界约 23,640 秒。22:30 到 09:00 之间是 37,800 秒，所以最晚启动约 02:25，装得下。真实请求要用含这些项的数字。
5. **真实请求可以用 driver 自带的截止线，这样比按整批上界拆批更直接。** 计划里的 `true_next_mainline_action_utc` 会让 driver 算出启动截止线（`compute_start_cutoff`），过线不再开新父日志，已启动的父日志仍要留出 gate 加运行的时间。把它和 `true_start_deadline_utc` 设好，再在请求里算清楚“最后一个父日志最晚结束时间早于 09:00”，就能给出硬保证。没跑完的父日志留在 `NOT_STARTED`，下一批接着跑。
6. **“20:30 前后避开”的余量。** 另一主线说的是“前后”，请求只留了 50 秒。批准时建议避开前后 5 分钟。
7. **本包的提取边界测试用的是合成 plan。** 请求和报告都如实写了。它证明 runner v2 → 真实 `run_batch` → worker SSH 这条控制流能走通，补上了之前留下的缺口。真实 bundle 的同一测试仍是首批的必选门槛。
8. **内存风险没有因此消除。** 门禁只在开始前看 `MemAvailable`。这是用户已接受的代价，不是工具缺陷，这里只是提醒。

## 3. 关于 `CUDA_VISIBLE_DEVICES=`：满足

**结论：当前绑定链满足用户要求的实质目的和可审计性，不需要改 driver。**

用户要的是：提取绝不上卡，并且事后能逐条查证。外层 `worker_argv.json` 确实不含这个 token，这没有问题，因为外层只是启动 worker，提取器的环境由内层决定。上一条用户文本写的“worker_argv 里有这一项”是 Claude 写得不准确，请求如实纠正是对的。

**我实际验证的（WSL，真实 worker v12 → 真实 supervisor → 合成提取器 → 真实回执）：**

| `extraction_argv` | 结果 |
|---|---|
| 未改 | token 恰好 1 次，位置在 `env -i` 之后、提取器 Python 之前；`ENGINEERING_ACCEPTED` |
| 删掉 token | `Refused: extraction argv differs from the one fixed command` |
| 改成 `CUDA_VISIBLE_DEVICES=0` | 同样拒绝 |
| 重复 token | 同样拒绝 |

绑定也是连续的：外层 argv 带 `worker_request` 的路径和 SHA（`formal_scaleout_driver_v11.py:461-462`），worker 先核 SHA 再逐项比较。worker v12 的 SHA 由 READY 行回报，并在上传验收中回读过。

**没有证明的：** 这是命令行层面的证明。提取进程的实际环境和卡上进程列表没有实测过。真实的上卡情况，由首批运行后的 T7 状态间接反映。

## 4. 分项结论

**薄包装和共存分支：成立。**

- 三个文件都按字节 pin 旧版本，SHA 与实际文件一致，并从校验过的字节加载。
- 模块全局替换只改身份和解析器：批次 gate 只替换 schema、keys、`read_approval`、审计 schema、`__file__`；时钟 gate 另改条目名、记录目录和 `configure_base`；runner 另改条目名、请求路径、gate 路径、记录目录和 `validate_policy`。状态机、开关集合和门槛都是旧代码。
- 用户原文和回复 SHA 在三个文件中完全相同，回复 SHA 也与实际文件相符。
- runner v3 独立核对共存字段，不只依赖 gate。

**负例（我自己跑的）：** 时钟和批次的 approval 中，这些情况全部拒绝：原文改动或为 null、SHA 错误或为 null、false 路径夹带证据、`running` 为 1、`"true"`、null、窗口 19 分钟（提取 59 分钟）、已释放、VPN 为 false、多一个键、复审非 PASS。

**时钟动作：成立。** 我用真实 gate v2、runner v3 和 policy 副本跑了 true 和 false 两条路径：都只启动一次，远端命令是 `/usr/bin/date -u +%s.%N`，`shell=False`；记录恰好七字段，真实 driver 原样接受，offset 约 -240。在副本上 init，只新增这一个条目。init v3 的绑定全部正确。20 分钟窗口、40+10 秒、公式、24 小时年龄和失败停止规则都没有变。

**请求文字：成立。** 两份都准确表达了新的占用含义，也明确不读 T7 的状态文件、`ps` 和目录。首批文档明确只是约束草案。

**测试：成立。** 我重跑了：基础测试 13/13 通过，提取边界 3/3 通过（120.8 秒）。确实用真实 gate、真实 batch runner v2、真实 driver v12 和真实 policy 的字节副本，只替换 `subprocess.Popen`。证据目录 ATTEMPT1、3、4、5 都是 exit 1，ATTEMPT2、6 是 exit 0；ATTEMPT6 的 SHA 与报告一致。attempt 3–5 确实是测试基础设施的问题，报告如实保留了，也没有把 attempt 6 写成真实批次验证。

## 5. 实际运行和读取了什么

**运行：**

- `test_t7_coexistence_policy_to_ssh_boundary_v2.py` 和 `_v6.py`（Windows，`-I -B`，固定解释器）。
- 我写的探针：真实 gate、runner 和 policy 副本，再交给真实 driver；另有上述负例。
- WSL 上用真实 worker v12 做的 token 增删改测试（`sf_server_cu128`，`-I -B`，合成提取器，只写临时目录）。
- 我的运行建了一个空目录 `LOCAL_TEST_TEMP_T7_V1`，已删除。真实 policy 跑完后复核未变。

**读取：** 请求、报告、三个实现文件、时钟请求 v4、首批草案、测试 v3 和 v6、证据退出码和 SHA、driver v11 的相关部分。真实 policy 只读。

**没有做：** 没有连接服务器，没有发起 SSH，没有读真实数据、mini、数组，没有读 T7 的 `terminal.json`、`ps` 或它的目录，没有查 GPU，没有改 policy，也没有初始化条目。除这份回复外没有写项目文件。

## 6. 审查者身份

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。代码作者是 Codex，所以是 cross-family。**会话不是 fresh。** 这个会话提出了共存方案和这轮的修改范围，也写了上述不准确的 token 要求。

这个结论不授权任何服务器动作或实验。
