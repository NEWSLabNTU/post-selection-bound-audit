# CL120：241 移植只读检查

## 目的
在 241 上跑真实训练测速（读盘瓶颈测试第二步）和后续移植（CL117）之前，先只读查清楚拷过去的环境、源码和数据里有没有写死 243 的绝对路径，以及能否导入。只读，不在服务器上写任何文件（Python 用 `-B`，不写 `.pyc`），不分配 GPU 显存，不连 243 或 139。

## 依据
CL119（`cl119_readbench\REPORT_CL119.md` `564cf736c798943fbc7c685eeba4d81cbe510fa2b5aac2e447af7d34ce7abb84`）已证明拷过去的环境能导入 h5py。用户 00:43 同意 CL120。

## 绑定文件（禁止修改）
工作目录：`D:\Codex\2026-10-23\task-5\cl120_port_probe_241\`
- `tool\probe_241.sh`  SHA256 `ec6f6c01e13664114729b643e0f48b7a7ea54ebeba41169f61a5eee3adb0b345`
- `tool\run_cl120.py`  SHA256 `35f3f169aee8589f5be0d43724510bc0e1ba9a64b8fd67bc4adf0272f50781dd`

## 工具做什么
`python tool\run_cl120.py probe`（只允许一次；`evidence\probe\` 已存在则拒绝；超时 600 秒）：对 241 一次 SSH，送入 `probe_241.sh`，依次打印：
1. GPU 摘要与计算进程；主机、内存。
2. 两个 editable 安装的 finder 文件中含 `MAPPING`、`NAMESPACES` 或 `/mnt/` 的行；site-packages 中提到 `/mnt/disk1` 的 `.pth`、`.egg-link`、`direct_url.json` 文件名；`pip` 的 shebang 行。
3. 拷过去的仓库与 UniTraj 源码目录列表。
4. 用拷过去的环境 Python 读取根目录 0001 的 `file_list.pkl`：类型、长度、前两项（截断到 600 字符），以及前 1000 项里以 `/mnt/` 开头的字符串数量。
5. 拷过去的 `unitraj/datasets/base_dataset.py` 中与路径、缓存、h5 打开相关的行（grep，最多 60 行）。
6. 拷过去的 CL107 部署目录文件列表；`job_payload.json` 中 `/mnt/disk1` 的出现次数；含 `/mnt/disk1` 的 `.py` 文件名。
7. 导入测试（每个 Python 进程的 stdin 都接 `/dev/null`）：
   - torch 版本、CUDA 版本、`cuda.is_available()`、`device_count()`（不分配显存）；
   - 默认 site 下导入 metadrive、scenarionet；
   - 设置 `PYTHONPATH` 指向拷过去的 MetaDrive、ScenarioNet、UniTraj 源码后，导入 metadrive、scenarionet、unitraj、`unitraj.datasets.base_dataset`、`unitraj.models`。
8. `/mnt/evo` df。

## 允许 / 禁止
- 允许：核对绑定文件 SHA；用户批准后运行一次 `python tool\run_cl120.py probe`；读取 `evidence\`；写 `REPORT_CL120.md` 与 `SHA256SUMS_CL120.txt`。
- 禁止：修改工具；额外 SSH 或重试；在任何服务器上写入、删除或移动文件、发送信号、分配 GPU；连接 243 或 139；处理密码或复用其他认证；在报告中写预告值。

## 步骤
0. 请用户确认 VPN 已连接。
1. 核对两个绑定文件 SHA256，不一致 → 停止报告。
2. 运行一次 `python tool\run_cl120.py probe`。写 `REPORT_CL120.md`，按上面 1–8 节原文摘录（file_list 前两项、grep 行、导入测试每行结果都原样给出），不做推断。
3. 写 `SHA256SUMS_CL120.txt`，覆盖 `evidence\` 全部文件与报告。

## 停止条件
SHA 不一致；`evidence\probe\` 已存在；rc 非 0、无结束标记或超时。

批准语句：「批准 CL120：241 移植只读检查」
