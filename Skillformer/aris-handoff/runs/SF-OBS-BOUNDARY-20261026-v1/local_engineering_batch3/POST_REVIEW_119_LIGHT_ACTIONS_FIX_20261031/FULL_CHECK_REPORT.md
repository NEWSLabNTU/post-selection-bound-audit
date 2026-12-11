# 发送复审前的全盘检查

作者 Claude Opus 5.5，这是同模型的自查，不是复审。用户要求发送前先做一次全盘检查，避免一轮轮修补。全程没有连接服务器。

## 1. 走查的范围

把 driver、worker、回执、批次工具、gate、runner 和探针从头读到尾，按真实的部署路径走一遍；用真实文件核对能核对的事实。

## 2. 发现并修复的

| 发现 | 修复 |
|---|---|
| 真实回执链路只测过 D0；校准的 10 个父日志里有 6 个是 V0 或 A | 测试加入 V0 和 A，走真实 supervisor 和真实回执 v3，确认 A 只有 inputs 清单 |
| driver 只测过 D0 的 plan | 三个角色生成的 plan 都测 |
| 传输层杀进程后等待超时：异常穿出 run_step，summary 状态停在上一步 | tool_upload 记为 `TRANSPORT_KILL_WAIT_EXPIRED_PARTIAL_PRESERVED_NO_RETRY` |
| 回执的资源上限和子进程退出码没有直接测试（复审 119 的 N3） | 加了测试 |
| worker 文档字符串还写着 v10 | 改成 v11 |
| 上一版复审包里没有历史动作的脚本和请求，复审者无法核对“打印固定值”背后的检查 | 放入复审包 |

## 3. 走查后确认没有问题的

**服务器依赖。** 上传的 4 个文件只依赖标准库；探针只依赖同目录的 worker。提取器及其依赖不在这次上传内，用的是服务器上已有的 `code/aris-handoff/tools`，批次来源文件必须写明它们的 SHA。这一部分要到批次请求阶段才核对。

**大小上限。** 真实 stat 报告 1,093,148 字节，低于回执的 8 MiB、worker 的 16 MiB 和 driver 的 32 MiB。

**A 的流程。** 读代码核对：真实提取器写出的 A 产物字段与回执 v3 的期望相符（没有 targets，`future_validity` 和 provenance 的值都对）。真实提取器没有运行，测试里的 A 产物由替身按这些字段写出。

**校准顺序。** 按 `grid_points` 从小到大（34 到 1405），不是按字节数。设计里的“从小到大”指这个。

**时间上限。** 首个 D0 是 248 个 grid、墙钟 36.6 秒、最大 RSS 约 0.97 GiB。按 grid 线性外推，最大的 1405 个 grid 约 3.5 分钟，低于请求里的 `per_parent_max_seconds=780`。**这是粗略外推，不是实测**，校准就是用来实测的。

## 4. 流程演练

`rehearse_light_actions.py` 在项目的临时镜像上走完三个动作，结果在 `LIGHT_REHEARSAL.txt`。

- **真实的部分：** gate 命令行、runner 函数、transport 的 `run_step`、`driver.run_worker`、真实 policy 的副本。
- **替换的部分：** ssh 和 scp 换成本机子进程。
- **结果：** init、open、run、close、record-result 全部走通。open 探针在上传 PASS 之前被拒；已有记录时 `close no` 被拒；PASS 之后再次 open 被拒。最终全部开关关闭，其他 policy 条目不变，driver 接受生成的时钟记录。
- 在真实目录用 `-I -B` 启动 runner，三个动作都因为 policy 条目不存在而拒绝，没有发起连接。

## 5. 此前动作记录的重算

`verify_earlier_evidence.py` 从原始文件重算，结果在 `EVIDENCE_RECOMPUTE.txt`。没有发现不一致。

- 每步 returncode 0，transport error 为空，流式完整，stderr 0 字节。
- 四城回传正文的 SHA 和字节数，与传输头、执行输出一致。
- 从报告正文重算预先规则：四城都是实际过、两个 50 m 对照不过。Las Vegas 北移 5 m 过门槛，与验收报告一致。
- I/O 低于上限；分片字节和分片数与 stat 报告一致。
- 27 份 audit 的 policy SHA 连成一条链，终点是当前的 `94c4849d…`；其他条目聚合值始终相同。

**这些只说明记录彼此一致。** 服务器上的原生 supervisor 回执不在本机，地图 SHA 来自部署记录。这是执行者本人的重算，不算独立确认。

## 6. 仍未验证

- 真实 `ssh.exe`、sshd、远端 shell 和握手的组合。
- scp 被杀后远端 scp 的退出时间。
- 真实提取器在 V0、A 和其他城市上的 stderr。白名单之外的 stderr 会让该父日志失败并停批，这是预期的失败方式，不放宽。
- 另一主线 launch 工具的判定规则；SSH 登录 shell 的启动文件。
- driver 变异基线的 1 项目录联接（junction）相关失败没有修。
