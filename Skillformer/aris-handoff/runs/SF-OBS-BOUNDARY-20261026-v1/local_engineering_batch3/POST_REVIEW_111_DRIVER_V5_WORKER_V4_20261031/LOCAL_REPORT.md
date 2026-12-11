# driver v5 和 worker v4：复审 111 修复报告

状态：`LOCAL_ONLY / NOT_REVIEWED / NO_SERVER_ACTION / ALL_SWITCHES_FALSE`

作者 Claude Opus 5.5。复审 111（OpenAI gpt-6.1-sol）判 driver v4 和 worker v3 BLOCK。旧文件原样保留，不再使用。本轮没有连接服务器，没有打开 DB、地图、数组或标签，没有改真实 policy。

## 1. 逐项处理

| 复审 111 | 处理 |
|---|---|
| P1-1 最后一次截止检查后还有阻塞操作 | worker 在磁盘门之后、创建 attempt 前再查一次，写完 request 副本后、启动提取前再查一次。driver 在创建本地 attempt 前查一次，在账本进入 `RUNNING` 后、SSH 启动前再查一次。最后这次失败时走 `FAILED_PRESERVED` 流程，不留下无终态的 `RUNNING` |
| P1-2 测量误差和后续校时不在预算内 | 见第 2 节 |
| P2-1 只比较 cutoff | 增加 `--clock-binding-sha256`，绑定两个真实时间、basis、offset 和 margin。worker 重算后比较，不同则拒绝 |
| P2-1 “attempt 之前”的说法 | 复审说得对。远端校验失败发生在远端 attempt 之前，但本地 attempt 和账本 `RUNNING` 已写入，结果是该父日志 `FAILED_PRESERVED` 并停批。我没有增加本地预检 request 副本，保留这个失败方向：提取没有启动，代价是该父日志要走重试批准 |
| P3-1 argv 测试自行补参数 | fixture 现在带完整位置参数，测试原样取 worker 路径之后的全部参数 |
| 附带：巨大 offset 引发 `OverflowError` | offset 上限 3,600 秒，超过则拒绝。因此“快时钟无上限”不再成立 |
| 附带：`worker_drop_margin` 变异失败多项 | 复审说得对，这些失败多在同一处提前发生，不算独立覆盖。这次增加的每个变异都有针对它的专门测试 |

## 2. 时钟保证现在怎么成立

**测量记录（driver 校验，每个父日志都查）**

- 往返不超过 10 秒（原 30 秒），记录不超过 24 小时。
- 新增误差预算：`offset − ceil(往返) − 30 秒漂移 ≥ −300`。例如往返 2 秒时，offset 必须 ≥ −268。现有证据的 −240 可以通过。

**实时检查（worker 每次启动时查，复审建议之外我加的）**

单靠 24 小时内的记录，发现不了之后的校时，复审也指出了这一点。所以 driver 在启动 SSH 前传入本机时间 `--driver-now-utc`，worker 一启动就计算 `live = 服务器时间 − driver 时间`，不增加连接：

- `live − 30 秒 ≥ −300`，否则拒绝。
- `|live − 记录的 offset| ≤ 60 秒`，否则拒绝。

SSH 启动延迟只会让 live 看起来偏快。只要延迟不超过 30 秒，就有 `真实 offset ≥ live − 30 ≥ −300`，worker 的截止点在真实时间上不晚于主线动作前 2,880 秒。按 −240 算，仍是本机 53 分钟、服务器约 49 分钟。

**这个保证的前提**

- SSH 启动延迟超过 30 秒时，上面的下界不成立。SSH 连接超时是 15 秒，但服务器过载时 Python 启动可能更慢，这一点没有更硬的保证。
- 门禁等待可达 30 分钟，等待期间不再比较时钟。这段时间内的校时检查不到。
- 检查和进程启动之间总有极短间隙，不可能为零。

## 3. 需要复审者判断的参数

往返 10 秒、漂移 30 秒、记录 24 小时、SSH 延迟 30 秒、实时差异 60 秒、快时钟上限 3,600 秒。都是我定的，设计和之前的复审都没有给出。

## 4. 测试

| 测试 | 环境 | 结果 |
|---|---|---|
| `test_formal_scaleout_driver_v5` | Windows Python 3.9 | 30 项通过 |
| `test_formal_scaleout_v5_real_reports` | Windows Python 3.9 | 2 项通过 |
| `test_formal_scaleout_remote_worker_v4` | WSL，Python 3.9，服务器同款环境的本机副本 | 24 项通过 |
| 变异检查 | 同上 | 21 个全部被抓到，见 `MUTATION_RESULTS.json` |

`baseline_worker` 退出码是 1，原因同上一版：警告白名单测试读取项目内的证据文件，放到临时副本后找不到。统计时已排除这一项；正常运行时它通过。

这一轮写测试时有 3 项新测试先失败，都是测试自己写错（替换遗漏、假时钟前进过头、缺 driver 时间），改的是测试，被测代码没动。

## 5. 未覆盖

- 没有在服务器上运行，SSH 到远端 shell 的完整参数链未验证。
- 时钟测量工具和真实 plan、request 生成工具还没写。
- 未贴出的账本、回执、监督器代码不在这次复审范围。
- 设计文档尚未更新。
