# CL119：241 NVMe 读盘基准（判断 seed 1 的瓶颈是不是读盘）

## 目的
seed 1 在 243（机械盘）上约 61% 的时间在等数据。本任务在 241 的 `/mnt/evo`（NVMe）上，用训练环境里的 Python/h5py，按训练加载器的方式读根目录 0001 的 `0.h5`，测每秒能读出多少个样本，判断换到 NVMe 能否消除读盘等待。只读数据，不用 GPU，不训练，不连 243 或 139。

## 依据
用户裁定 `cl116_transfer_243_to_241\RULINGS_2026-11-10_0017_redirect_to_139.md`（`24d63df5…`）：evo 上保留的环境与根目录 0001 用于读盘瓶颈测试。用户 00:34 要求立即测试。0001 已在 241 上完整拷完（CL116 `END rc=0`，目标端 10,756,517,963 字节，与源端相同）。

## 绑定文件（禁止修改）
工作目录：`D:\Codex\2026-10-23\task-5\cl119_readbench\`
- `tool\bench_241.sh`  SHA256 `d7814e695e6f5d6045b3c5cd04c73a89d3360c62f161f2be9c647e394ddfa11e`
- `tool\run_cl119.py`  SHA256 `f9a1a2843a8a6aaa01969c760deccc460150e6250b035fd99f8a7e03a4eed636`

## 工具做什么
`python tool\run_cl119.py bench`（只允许一次；`evidence\bench\` 已存在则拒绝；超时 1200 秒）：对 241 一次 SSH，送入 `bench_241.sh`：
1. 打印 `nvidia-smi` 摘要、主机、负载、CPU 数。
2. 预检，不满足即 `STOP`：`/mnt/evo/thsxw/cl119_readbench` 不得已存在；拷过去的环境 Python 存在；0001 的 `0.h5` 大小恰为 10,747,758,300 字节。打印 CL116 的 `STATUS`、I/O 压力。
3. 建 `/mnt/evo/thsxw/cl119_readbench/`，写入 `bench.py` 并打印其 SHA256；用 `fincore` 记录 `0.h5` 在内存缓存中的页数；用拷过去的环境 Python（`-I`）运行 `bench.py`（上限 900 秒）：
   - 元数据遍历：列出全部样本组，按每组数据在文件中的物理位置排序（重新打包后的物理顺序就是训练顺序）；
   - 每次测量前用 `posix_fadvise(DONTNEED)` 把该文件清出内存缓存（普通用户可做，不需要 sudo）；
   - A：1 个进程按顺序读 4,096 个样本（每个样本读出组内全部字段，与加载器相同）——冷读；再原样重读一次（热读，用来看缓存影响）；
   - B：另 4,096 个样本，4 个进程，按 128 一批轮流分给 4 个进程（模拟 4 个 DataLoader worker）——冷读；
   - C：从文件 4 GiB 处顺序原始读 2 GiB——冷读，测盘的顺序读带宽；
   - 输出一行 `RESULT_JSON`（每项的样本数、秒数、样本/秒、MB/秒），以及 Python、h5py、numpy、HDF5 版本。若拷过去的环境无法导入 h5py，会输出 `import_error`（这本身是 CL117 移植需要的信息）。
4. 再记录一次 `fincore`、I/O 压力与负载。
- 只在 `/mnt/evo/thsxw/cl119_readbench/` 下写入（`bench.py`、`bench.out`、`bench.err`）；不修改数据文件；不发信号。

## 审查方本地测试
本地没有 h5py，用一个替身 h5py 模块（按真实文件偏移读字节）跑通了 `bench.py` 的全部流程（元数据排序、清缓存、A/B/C 三项、多进程、JSON 输出）；shell 脚本语法检查通过；runner 一次性与 SHA 校验已测。真实 h5py 下的行为只能在 241 上验证。

## 允许 / 禁止
- 允许：核对两个绑定文件 SHA；用户批准后运行一次 `python tool\run_cl119.py bench`；读取 `evidence\`；写 `REPORT_CL119.md` 与 `SHA256SUMS_CL119.txt`。
- 禁止：修改工具；额外 SSH 或重试；在任何服务器上删除或移动文件、发送信号；连接 243 或 139；处理密码或复用其他认证；在报告中写预告值。

## 步骤
0. 请用户确认 VPN 已连接。
1. 核对两个绑定文件 SHA256，不一致 → 停止报告。
2. 运行一次 `python tool\run_cl119.py bench`。写 `REPORT_CL119.md`，原文摘录：rc 与结束标记、GPU 摘要、预检（`h5_size`、`cl116_status`、I/O 压力、负载、nproc）、`bench.py` SHA256、`bench_rc`、`RESULT_JSON` 原文（再整理成一张表：A 冷、A 热、B 冷、C 冷的样本/秒与 MB/秒，以及元数据遍历秒数、无偏移组数）、stderr 前 40 行、前后两次 `fincore` 原文。不做结论推断。
3. 写 `SHA256SUMS_CL119.txt`，覆盖 `evidence\` 全部文件与报告。

## 停止条件
SHA 不一致；`evidence\bench\` 已存在；输出含 `STOP`、rc 非 0、无结束标记或超时。

批准语句：「批准 CL119：241 NVMe 读盘基准」
