# CL417 CPU 退出与真实断线见证待审计划
Tier 1 - 本地冻结待审材料。
Action: none

本次裁定只覆盖本地修订、冻结及离线验收。后续可单独裁定的动作是以 `thsxw@10.4.42.241`、UID 1000090 执行一个 CPU 替身树及一对专用 OpenSSH 请求。只在 `/home/thsxw/cl417_exposure/ab_exit_cpu_disconnect_r2` 原子新建并写文件。GPU 和 NVIDIA 可见性均空。正式、GPU 影子身份和既有 poll4 均不参与。旧 CPU 方案与探针原件保留。[C01][C02][C03]

## 实际冻结请求与监督

1. `request_01_frozen.sh` 首条外部查询为 `nvidia-smi` 只读设备身份。检查账户、主机、父目录、解释器及新目录缺位，原子独占建立 CPU 根。请求内嵌并核对两份 Python 实字节。为 controller 使用结合 `nohup`、`setsid`、23 秒 `timeout` 的独立会话，重定向全部标准流，留专用日志。controller 只起私有 user/PID/mount/net namespace，保存宿主 UID、boot、PID view、PID/PPid、SID、NSpid、出生时钟和绑定 argv。测试 job 与 leaf 各自分离会话。[C01][C02]
2. 同一次非 TTY 专用 SSH 的前台 witness 读取真实 `SSH_CONNECTION` 和同一树，向 stdout 流发 READY。Windows 配套脚本仅结束本次创建的一个独立 OpenSSH 子进程，保持输出读取器直到 EOF，保存启动、READY、close 调用、退出和原输出。OpenSSH 使用固定 exe、`-F none`、严格 host key、无复用、无 TTY、一次连接尝试。准备检查使用 `ssh -G` 的纯本地配置展开。实际认证或服务器通道关闭行为留到批准后的见证。[C01][C02]
3. 服务器前台 witness 保留已绑定 stdout FD（非 TTY pipe 或 socket），实际观察写入 `EPIPE`，记时后重采样同一存活进程树，再持久化 `disconnect_live.json`。controller 只在该文件、同连接标识、同 boot/view 和原进程指纹全部匹配后提交自己目录内的退出请求。私有 PID 1 读取它后主动退出，等待主程序及原三层受试进程实际退出。阶段间先后用服务器同一 boot 的单调时钟比较。[C01][C02][C03]
4. Windows 客户端进程确认退出后，只发送一次 `request_02_frozen.sh`。它从独立 SSH 的服务器端确认四元组不同，核自己目录和两 Python 文件 SHA，只读观测第一次 observer、controller、timeout 和 init/job/leaf 六个身份的退出。第二端最多 7 秒（服务器读取子程序上限 6 秒）；第一端 controller 则有 23 秒总上限，PID 1 有 17 秒自主上限。启动、读回或身份不明时原样保留日志和 UNKNOWN，零重发。[C01][C02]

每份 JSON 实体最多 8 KiB，使用同目录临时文件与硬链接原子完成，同一实体最多两个目录项。两份脚本大小、记录数以及单一控制器日志文件的 128 KiB 上限，静态合计低于 1 MiB。第二请求只读。无证据时不触发受控退出请求；等独立 namespace 本地止限。外层 timeout 未知、某 PID 身份不明或接收端超时均不能结案。[C01][C02][C03]

## 跑前冻结的验收矩阵

执行前将本计划、被测代码、合成用例、打包和两个真实请求的摘要记录到独立锁。离线只向判定函数注入 JSON 或 fake proc 读方法，现场依赖的原生行为必须另行验证。[C01][C03]

| 性质 | 检查器、正例与依据 [C01][C02][C03] | 单字段反例 |
|---|---|---|
| 认领与结案 | `exit_identity_r2.py` 同 boot、同 PID 视角内稳定 reads 显示同出生时钟则仍在。确实两次未见 PID 目录可记 gone，完整稳定出生时钟不同才能记 pid_reused。 | 仅改 argv、UID 或进程隔离标签，不能支持原身份消失。[C01] |
| PID 可见性与采样竞争 | PID 目录三点身份一致、两次 stat 出生时钟一致、boot/view 前后相同。 | 子 stat 消失、拒读、目录抖动、出生时钟不稳定、boot 或视角不一致均归 UNKNOWN。 |
| 真断线及独立读回 | `run_ssh_pair_pending.py` 要求收到 READY、确认专用 SSH 客户端实际退出、服务器同路连接的 EPIPE 晚于 READY、其后同一树仍活、第二 SSH 四元组不同且退出通过。 | 只改 transport 种类为模拟、复用四元组、缺客户端退出事件或提前断线证据，均不能通过。 |
| 准确退出 | `cpu_exit_probe_r2.py --role verify` 要求全树和两个监督进程及第一 observer 有原始身份，受控退出并六项结案。 | 同一出生时钟仍在或权限不明时不结案。 |

当前没有写入实际 CPU 行为批准。后续由统筹给出独立的负责人裁定路径及 SHA，批准文件绑定确切清单摘要和本 case。一条 `--execute` 调用至多尝试一对固定请求，执行子目录独占防重；清单核验模式仅读本地。批准载体含 `action=APPROVED_CL417_CPU_EXIT_ONCE`、`case`、`manifest_sha256`、`ruling_path`、`ruling_sha256`、`approver_record`，真实负责人确认是前置。当前不声称完成任何 241 行为实验。[C01][C02][C03]

```claims
C01 | sha | RULING_CL417_EXIT_PROBE_IDENTITY_AND_DISCONNECT_r2.md | 630cfb4f78ccfbd1d89320169ccc0de60512925a97632540ece890c639b3b741
C02 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/CPU_EXIT_PROBE_REVIEW_PLAN_R2.md | de0f64e27adc2994be113b36787e73b8e962f697f7b68aed2e17a66c97d11e0c
C03 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/cpu_exit_probe_pending.py | 7d3824dc2c009bc8bd517d7d16516b280fe52faee91d627c9b89b673f8ad616f
```
