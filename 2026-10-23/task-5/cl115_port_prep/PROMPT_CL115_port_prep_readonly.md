# CL115：迁移准备只读读取（243 与 241 各一次）

## 目的
准备在 241（GPU1，`/mnt/evo` NVMe）上跑 AutoBot 后续种子。先只读量清楚两件事，不搬数据、不写入、不训练：
1. 243 上正式训练实际读取的 20 个 `h5_trainorder` 根目录：每个的实际字节、文件清单；训练环境（`unitraj_cu128`）、MetaDrive / ScenarioNet 仓库、UniTraj 源码、CL107 部署目录的大小；有没有 conda-pack；环境里 `.pth` 文件的内容（迁移时路径要改，先看清楚）。
2. 241：`/mnt/evo` 的空间与顶层情况、GPU 状态、`/home/thsxw/miniconda3` 里有哪些环境和关键包。

背景裁定：`cl115_port_prep\RULINGS_2026-11-09_2202_new_servers.md`（`ae6430d8e460049bd411adc1a0db82c48a549e58433f84196a786666804271e0`）。20 个根目录取自 CL107 正式运行的 `evidence\formal\attempt_01\PAYLOAD.json` 中 `payload_fields.roots[*].h5_dir`，已写死在脚本里。

## 绑定文件（禁止修改）
工作目录：`D:\Codex\2026-10-23\task-5\cl115_port_prep\`
- `tool\remote_survey_243.sh`  SHA256 `e9e11765817f39765dad6994d519b88bb70b155c8e698aebe54719725235141b`
- `tool\remote_survey_241.sh`  SHA256 `e7f17255b04e3d2832b6383b803e62d613c53c5a8bb7f2e54d8501ca9e4b9562`
- `tool\run_survey.py`         SHA256 `e59c0aa51f2a3ca883364295869fa26550237cb5bbb55c20a399cbab0ecd2fd9`

runner 行为：先核对两个脚本的 SHA256，不一致则退出码 2、不连接；新建 `evidence\`（已存在则报错退出，保证只运行一次）；先对 10.4.42.243、再对 10.4.42.241 各执行一次 `ssh -o BatchMode=yes -o StrictHostKeyChecking=yes ... thsxw@<host> "bash --noprofile --norc -s"`，对应脚本经 stdin 传入，单台超时 1200 秒；保存 stdout/stderr 与 `run_record.json`。脚本只读：`nvidia-smi`、`df`、`ls`、`du`、`find`、`head`（读 `.pth` 文本）、`conda --version`、`python --version`、`rsync --version`；不 import 任何 Python 包，不写入，不发信号。243 上的 `du`/`find` 会给正在训练的磁盘增加少量元数据读取，已知并接受。

## 允许的操作（仅此四项）
1. 在本机计算三个绑定文件的 SHA256 并与本文件比对。
2. 在工作目录下运行一次：`python tool\run_survey.py`
3. 读取 `evidence\` 中的输出。
4. 在工作目录下新建 `REPORT_CL115.md` 和 `SHA256SUMS_CL115.txt`。

## 禁止
- 修改、改写或替换 `tool\` 下任何文件。任何工具改动（即使只是为了重试）都必须先停止报告，经用户批准后才可进行。
- 除 runner 内两次 SSH 外的任何连接；重试任何一台。
- 向任何已存在的终端发送输入；在任何服务器上写入、安装、使用 sudo、发送信号或改动任何进程（包括 243 上正在运行的 seed 1 训练）。
- 读取、调用或复用本机已有密钥之外的任何认证状态；处理任何密码。
- 在报告中写"预期/预告"的 SHA 或输出；只写实测值。

## 步骤
0. 请用户在本会话中确认：VPN 已连接；与 243 相关的其他 SSH／项目会话、tmux 和空闲终端已处理。两项都确认后才可运行。
1. 核对三个绑定文件的 SHA256，任一不一致 → 停止报告。
2. 运行 `python tool\run_survey.py` 一次，记录终端输出。
3. 写 `REPORT_CL115.md`（中文），只摘录原始输出，不推断；找不到的写"输出中没有"：
   - 每台：rc、结束标记、stderr（前 20 行原文）、`nvidia-smi` 摘要（显存已用/总量、利用率、计算进程）。
   - 243：`/mnt/disk1` 的 df；20 个根目录表（目录名、apparent 字节、allocated 字节、文件数，标出 MISSING）及合计；每个根目录的文件清单（文件名与大小，原样）；`h5_trainorder` 总量两行原文；`env_sizes` 原文；`conda_tools` 原文；python 版本目录；每个 `.pth` 文件的完整原文（逐个列出）；rsync 版本。
   - 241：`/mnt/evo` 的 df 与 `ls -ld /mnt/evo/thsxw` 原文；`/mnt/evo` 顶层列表原文；miniconda 的 `ls -ld`、大小、conda 版本、envs 列表；`envs_detail` 原文（每个环境的 python 版本与匹配到的包目录名）；home 顶层列表原文；rsync 版本。
   - 最后一节"迁移量汇总"：只做加法，不估时间——20 个根目录 apparent 字节合计；env_sizes 中各项原值；241 `/mnt/evo` 可用字节（df -B1 原值）。
4. 写 `SHA256SUMS_CL115.txt`，覆盖 `evidence\` 下全部文件与 `REPORT_CL115.md`。

## 停止条件（停止并报告，不自行处理）
- 绑定文件 SHA 不一致；`evidence\` 已存在；本机找不到 `ssh` 或 `python`。
- 用户未确认步骤 0 的两项。
- 任何需要修改工具或额外连接才能继续的情况。

## 交付
回复中给出：三个绑定文件的实测 SHA256；runner 终端输出原文；每台 rc 与结束标记；`REPORT_CL115.md` 与 `SHA256SUMS_CL115.txt` 的 SHA256；"迁移量汇总"原文。

批准语句：「批准 CL115：迁移准备只读读取（243 与 241）」
