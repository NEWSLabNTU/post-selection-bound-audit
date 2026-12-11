# CL116：243 → 241 训练数据与环境传输

## 目的
在 241 的 `/mnt/evo`（NVMe）上放一份 seed 1 正式训练所用的数据与环境，供后续种子在 241（或之后再转拷到其他机器）上训练。本任务只做传输和校验：不改写环境路径，不配置，不训练。

## 依据
- 用户裁定：`cl115_port_prep\RULINGS_2026-11-09_2202_new_servers.md`（`ae6430d8e460049bd411adc1a0db82c48a549e58433f84196a786666804271e0`）：可在 241 `/mnt/evo` 放置；搬运不对 243 限速，接受 seed 1 在搬运期间变慢。
- 241 → 243 拉取密钥由用户本人配置（241 `~/.ssh/id_pull243`；243 端 `authorized_keys` 限定 `from="10.4.42.241"`，禁止转发与 pty）。用户已在本机验证 241 上 `ssh -o BatchMode=yes -i ~/.ssh/id_pull243 thsxw@10.4.42.243 hostname` 返回 `newslab-server243`，并核对 243 的 ED25519 指纹一致。
- 期望 SHA：`tool\expected_h5.sha256`（40 行）由 `cl107_formal_v3\evidence\formal\attempt_01\PAYLOAD.json`（`e222075394798db547fcc7301914707e7dce61118f5cd9d7c99dc925828601af`）中 20 个根的 `artifact_sha256`（`0.h5`）与 `file_list_sha256`（`file_list.pkl`）逐项生成；同一内容已嵌入 `launch_241.sh`。

## 绑定文件（禁止修改）
工作目录：`D:\Codex\2026-10-23\task-5\cl116_transfer_243_to_241\`
- `tool\launch_241.sh`      SHA256 `23aabd6e44e501ce958bf30a8aa3cd2ed644cd1dca5a659f87855ad5a2c40b6a`
- `tool\status_241.sh`      SHA256 `c8c7cef4c57d1f511ecd10d64e2b128e2aaaf5ab38b7c8bf0792a277b7cabe34`
- `tool\run_cl116.py`       SHA256 `2934aa799cf151a8dc467841fc6b6748ed025601d7ce4c78917c3717f4448a8e`
- `tool\expected_h5.sha256` SHA256 `5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db`（参考副本，runner 不读取）

## 工具做什么
**`python tool\run_cl116.py launch`**（只允许一次；`evidence\launch\` 已存在则拒绝）：对 241 一次 SSH，送入 `launch_241.sh`：
1. 先打印 `nvidia-smi` 摘要。
2. 预检，任一不满足即打印 `STOP` 并退出，不创建任何东西：`/mnt/evo/thsxw` 不得已存在；`~/.ssh/id_pull243` 存在；`/mnt/evo` 可用空间 ≥ 591 GB（约 491 GB 要拷贝，另留 ≥100 GB 给其他用户）；用该密钥能连上 243。
3. 创建 `/mnt/evo/thsxw/cl116_transfer/`，写入 `expected_h5.sha256` 与 `job.sh`，打印两者 SHA256，用 `nohup setsid` 在后台启动 `job.sh`，10 秒后打印进程与事件日志。
4. 后台 `job.sh`：依次用 `rsync -a --partial` 从 243 拉取 25 项到 `/mnt/evo/thsxw/unitraj_av2_v1/` 下同样的相对路径——先拉小件（`env/miniforge3/envs/unitraj_cu128`、`repos/MetaDrive`、`repos/ScenarioNet`、UniTraj 隔离源码、`code/task_CL107_formal_v3`），再拉 20 个 `data/h5_trainorder/<根>`。任一项 rsync 非 0 → 写 `STATUS=FAILED` 并停止，不重试，不清理（保留部分文件）。全部拉完后在目标端执行 `sha256sum -c expected_h5.sha256`（40 个文件），全部 OK 才写 `STATUS=DONE`，否则 `FAILED`。
**`python tool\run_cl116.py status K`**（K = 1, 2, …；`evidence\status_K\` 已存在则拒绝）：对 241 一次 SSH，送入只读的 `status_241.sh`：GPU、`STATUS`、事件日志、相关进程、当前项的目录列表、已拷贝大小、`/mnt/evo` df、rsync 日志末尾、`verify.txt`。

## 已知影响（已披露，用户已接受或需知晓）
- 243：只有 241 发起的 `rsync --server` 以 thsxw 身份只读约 491 GB，不写入；会拖慢正在运行的 seed 1（用户已裁定不限速）。
- 241：只在 `/mnt/evo/thsxw/` 下写入；约占 491 GB。
- 241 的 logind 是否在 SSH 断开后清理用户进程未核实；若后台任务被清理，状态读取会显示 `STATUS=RUNNING` 但进程不在。出现这种情况停止并报告，不自行重启。

## 允许的操作
1. 本机核对四个绑定文件的 SHA256。
2. 用户发出启动批准后，运行一次 `python tool\run_cl116.py launch`。
3. 用户每次发出「批准 CL116 状态读取 #K」后，运行一次 `python tool\run_cl116.py status K`（K 与批准中的编号一致）。
4. 读取 `evidence\` 中的输出；新建或追加 `REPORT_CL116.md` 与 `SHA256SUMS_CL116.txt`。

## 禁止
- 修改、改写或替换 `tool\` 下任何文件；任何工具改动（即使为了重试）都必须先停止报告并经批准。
- 未经用户逐次批准的任何 SSH；重复 launch；对任何一项重试；自行重启后台任务。
- 在任何服务器上删除、移动、清理文件，或发送信号、终止任何进程（包括 241 上的传输任务和 243 上的 seed 1）。
- 读取、调用或复用本机已有密钥之外的认证状态；处理任何密码。
- 在报告中写"预期/预告"的 SHA 或输出；只写实测值。

## 步骤
0. 请用户确认 VPN 已连接；未确认不得运行。
1. 核对四个绑定文件的 SHA256，任一不一致 → 停止报告。
2. 运行 `python tool\run_cl116.py launch`。在 `REPORT_CL116.md` 写"启动"一节，原文摘录：rc 与结束标记、GPU 摘要、预检输出（df 与 avail/need 行）、`243 reachable` 行、远端打印的两个文件 SHA256、`launched_pid`、10 秒后的进程列表、`STATUS` 与事件日志。如出现 `STOP`，原文报告并停止。
3. 停下，把启动结果交给用户。之后每次收到「批准 CL116 状态读取 #K」，运行 `status K`，在报告中追加"状态读取 #K"一节，原文摘录：`STATUS`、事件日志（`BEGIN`/`END`/`VERIFY`/`STOP`/`DONE` 行）、进程列表、当前项目录列表、各根目录已拷贝字节、`/mnt/evo` 可用字节、rsync 日志末尾若有错误行则原文给出、`verify.txt`（若存在）。只摘录，不估算剩余时间。
4. 每次更新报告后重写 `SHA256SUMS_CL116.txt`，覆盖 `evidence\` 下全部文件与报告。

## 停止条件（停止并报告，不自行处理）
- 绑定文件 SHA 不一致；`evidence\launch\` 已存在；本机找不到 `ssh` 或 `python`。
- 启动输出含 `STOP`、rc 非 0、无结束标记或超时。
- 任一状态读取显示 `STATUS=FAILED`，或 `RUNNING` 但没有 `job.sh`/`rsync` 进程。

## 交付
每一步回复中给出：绑定文件实测 SHA256（首次）；runner 终端输出原文；对应报告节原文；`REPORT_CL116.md` 与 `SHA256SUMS_CL116.txt` 的 SHA256。

启动批准语句：「批准 CL116：243→241 数据与环境传输（启动）」
状态读取批准语句：「批准 CL116 状态读取 #K」（K 为编号）
