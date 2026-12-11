# CL279 派发 v1.1：WOMD 分析代码的移植、nuPlan 回测与替身真值干跑

执行方：Claude Code。审查方派发，2026-11-18。v1.1 已按 Codex 复审（`a547e9cc…`）修订；用户 2026-11-18 13:35 已同意其中的 dev 真值读取；推送时间戳后发出。

## 你要做的事

照 `D:\Codex\2026-10-23\task-5\cl279_womd_analysis_port\SPEC_CL279_v1_1.md` 执行。开工前核对它的 SHA-256 与 `SHA256SUMS_SPEC_v1_1.txt` 一致，并按 `SHA256SUMS_BOUND.txt` 核对被绑定的文件。规格与本文件冲突时以规格为准并停下报告。

## 最要紧的四条

1. **WOMD 评估真值一个字节都不碰。** `/mnt/evo/thsxw/womd_eval/` 下既有的东西只许读 `formal_v1/cache/` 与 `formal_v1/phase_b_r3/ledger_*/`；本任务自己写进 `formal_v1/cl279_port/` 的折表、特征与干跑输出可以读回。不打开、不列出转换后的场景文件与原始分片。不写任何读取 WOMD 未来帧的函数，连占位也不写。
2. **定义由回测保证，不由你重新推导。** 核心里的计算必须调用被绑定的函数；在 nuPlan 上逐窗重现 CL253 的 `PER_WINDOW` 里规格第 1 节列出的八列（其余的列不比较）。回测不过就停，不改参数、不改容差。
3. **nuPlan 的 dev 真值只为回测读，每颗种子一次**，只经 `H5Truth`（先 `check_split`）。不算任何新的量。读之前写好访问记录条目的文本。confirmation 与封存集不读、不列。
4. **不读 CL268 的封存目录**（`/mnt/evo/thsxw/womd_train/cl268_trbias/sealed/`）。

## 服务器规则（原文，全部适用）

- 执行任何任务前必须先 `nvidia-smi` 检查
- 不要 kill 或修改任何其他用户进程，尤其不要动 `nvidia-cuda-mps-server`
- 不允许使用 `sudo`
- 不要把大型数据集复制到 `/home`
- 不要删除服务器已有文件，除非确认是本次迁移自己创建的
- 不要安装或升级服务器 NVIDIA driver，不要安装系统级 CUDA toolkit
- 遇到不确定的数据路径、依赖版本或实验逻辑时停下来告诉我，不要猜
- 不向任何已存在的终端发送输入；SSH 用密钥加 `-o BatchMode=yes`
- 需要登录、认证或接受条款的列举或下载一律不尝试；不复用本机或服务器已有的认证状态
- VPN：`rasdial NEWSLAB442`，只试一次
- 本任务不需要显卡；`/mnt/evo` 可用空间低于 70 GB 时不写
- 长任务用"启动后脱离"的形式在服务器上跑，不依赖 SSH 会话保持；CPU 任务用 `nice` 与 `ionice` 降低优先级

## 范围

- 本机可写：只有 `D:\Codex\2026-10-23\task-5\cl279_womd_analysis_port\`。
- 241 可写：只有 `/home/thsxw/cl131/cl279_port/` 与 `/mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/`（都是新建）。
- WOMD 的逐窗数据（特征表、折表、干跑的逐窗输出）留在 241，不拷回本机；本机只留聚合量、计数与 SHA。
- 测试：只做规格第 7 节的 5 项。
- 不使用工作流（workflow）skill，不派生子代理，不做多代理编排。

## 回报

`REPORT_CL279.md`（内容限于规格第 6 节）、`access_entry_40.md` 与 `SHA256SUMS_CL279.txt`。
