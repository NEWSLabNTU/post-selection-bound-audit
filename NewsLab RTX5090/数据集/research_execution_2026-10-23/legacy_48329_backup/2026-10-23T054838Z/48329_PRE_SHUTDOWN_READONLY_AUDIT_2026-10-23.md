# 48329 关机前只读审计（2026-10-23）

状态：`READ_ONLY_AUDIT_COMPLETE`。本报告不执行关机、不停止进程、不修改远端文件。

## 结论

截至 2026-10-23 13:29:21 UTC，48329 容器内未发现仍活动的训练、推理、Python 用户程序、打包、上传、下载或后台实验任务。仅有平台常驻服务（`supervisord`、`jupyter-lab`、`tensorboard`、`autopanel`、两个 `proxy`、TensorBoard data server、`sshd`）及本次只读 SSH 检查。所有常驻服务均为 sleeping 状态，CPU 使用接近 0；没有 GPU 设备。

结合本机备份已完成并全量回读通过，当前证据支持：用户可以关闭 48329，不会中断本项目已识别的计算或备份任务。该结论只覆盖容器内可见进程和本项目备份，不声称识别宿主机其他租户的任务；宿主机负载不属于本容器关机阻塞项。

## 备份终态

- 本机 `status.json`：`status=complete`
- 文件：30,431 / 30,431
- 逻辑字节：910,012,819 / 910,012,819
- 剩余文件/字节：0 / 0
- 全目录回读：`bad=[]`
- 完成时间：2026-10-23 13:14:27 UTC
- `status.json` SHA256：`51b0ab836dbbac5bb53c19890a2dfc85fc4becdab297dd35e3c595454c4038d3`

## GPU 与进程证据

- `nvidia-smi -L` 无设备输出；`/dev/nvidia*` 不存在。这与无卡模式一致。
- 完整 RSS 排序进程表没有训练、推理、用户 Python、`tar`、`rsync`、`sftp`、`scp`、`tmux` 或 `screen` 任务。
- 平台服务主要 RSS：`autopanel` 94,808 kB、`tensorboard` 87,712 kB、`jupyter-lab` 78,884 kB、`supervisord` 20,368 kB、两个 `proxy` 合计 35,516 kB、TensorBoard data server 9,600 kB。
- 额外 `sshd` 进程处于 sleeping、无子进程、约 10.5 MB RSS、0 CPU；属于连接本身/连接收尾，不是计算任务。
- 没有登录用户、无 screen 会话；tmux 未安装。

## 57% 内存说明

容器 cgroup v2 的检查时点数据：

- `memory.current`：1,436,790,784 bytes（约 1.34 GiB）
- `memory.max`：2,147,483,648 bytes（2 GiB）
- `file`：1,047,855,104 bytes（约 0.98 GiB 文件页缓存）
- `anon`：302,915,584 bytes（约 0.28 GiB 匿名内存）
- `slab`：71,850,928 bytes（约 0.067 GiB）

因此界面显示的高比例主要可由 cgroup 将文件页缓存计入使用量解释，不是模型或训练进程驻留。比例会随页缓存回收而波动，故检查时点约 67% 与用户此前看到的 57% 不要求相等。

`free -h` 的 1 TiB 总量是宿主共享视角：used 55 GiB、buff/cache 688 GiB、available 906 GiB；它不能解释为本容器独占 55 GiB，也不能据此推断容器仍有用户任务。

## 边界

- 未读取或输出私钥、环境变量、令牌或完整命令行。
- 未向既有终端输入，未发送信号，未停止进程，未关机。
- 未连接实验室服务器 `.243`。
- 本结论基于 48329 容器在上述时间点可见的 `/proc`、cgroup、GPU 设备和本机备份证据。
