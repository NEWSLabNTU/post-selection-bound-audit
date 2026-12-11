# CL121：241 NVMe 真实训练测速（读盘瓶颈测试第二步）

## 目的
CL119 证明在 241 的 NVMe 上读取并解析样本远快于 GPU 需要。本任务用真实的 AutoBot 数据集类、DataLoader（4 个 worker，batch 128）和真实的前向、反向与 Adam 更新，在 241 一张**空闲**的 GPU 上跑完根目录 0001 一遍（约 124 步），逐步记录"等数据时间"和"计算时间"，直接回答：数据放在 NVMe 上时，训练还要等多少数据。对照：seed 1 在 243 上读取 1 时等数据约 0.594 秒、计算约 0.381 秒（每批）。

**这只是测速，不是研究用的训练**：不保存 checkpoint，结果不进入任何研究数据；配置只在吞吐相关项上与 seed 1 一致。

## 依据
- CL119（`cl119_readbench\REPORT_CL119.md` `564cf736c798943fbc7c685eeba4d81cbe510fa2b5aac2e447af7d34ce7abb84`）；CL120（`cl120_port_probe_241\REPORT_CL120.md` `1cc430b63fc6a5f4dd891ef171d959ccf878fc2ec816f2bc7aceb673cdac558b`）。
- 用户 00:29–00:43 要求尽快验证读盘瓶颈并同意推进。

## 绑定文件（禁止修改）
工作目录：`D:\Codex\2026-10-23\task-5\cl121_trainspeed_241\`
- `tool\speed_241.sh`  SHA256 `c6d3eee1eebcd2311b1105e975c2006a9311380de91c66ec535b3456936dd16e`
- `tool\run_cl121.py`  SHA256 `3b80d19fc626193717cd9874180c9ea5672395e72825baf5df9b2d9311a1b6d7`

## 工具做什么
`python tool\run_cl121.py speed`（只允许一次；`evidence\speed\` 已存在则拒绝；超时 1200 秒）：对 241 一次 SSH，送入 `speed_241.sh`：
1. 先打印完整 `nvidia-smi`、主机、内存、I/O 压力。
2. 预检，不满足即 `STOP`：`/mnt/evo/thsxw/cl121_trainspeed` 不得已存在；环境 Python 存在；0001 的 `0.h5` 为 10,747,758,300 字节；**按 GPU1、GPU0 的顺序找一张空闲卡（已用显存 < 1000 MiB 且没有任何计算进程），两张都不空闲就 `STOP`，不与别人共用卡**。
3. 建 `/mnt/evo/thsxw/cl121_trainspeed/`，写入 `speed.py` 并打印其 SHA256；在该目录下用拷过去的环境 Python（`-B -s`，stdin 接 `/dev/null`，上限 900 秒）运行，只让选中的那张卡可见。`speed.py`：
   - 导入方式与 CL107 正式入口相同：只把 `unitraj.datasets`、`unitraj.models` 注册为空包，再直接导入 AutoBot 数据集类与 `AutoBotEgo`（不执行包初始化文件，因此不需要 natten）；MetaDrive、ScenarioNet 通过 `PYTHONPATH` 指向拷过去的副本。
   - 配置：上游 `config.yaml` 合并 `autobot.yaml`，覆盖项与 CL107 入口相同（seed 20261006、4 个 worker、batch 128、学习率 0.00075、`use_cache`、不重建缓存），`cache_path` 指向 241 的副本，只读根目录 0001。
   - 数据集建好后，**只在内存里**把每个样本 `h5_path` 的前缀 `/mnt/disk1/thsxw/unitraj_av2_v1` 换成 `/mnt/evo/thsxw/unitraj_av2_v1`（`file_list.pkl` 文件本身不动），并把 `0.h5` 清出内存缓存（冷读）。
   - 每步：取下一批（计为等数据时间）；搬到 GPU、前向、反向、Adam 更新、同步（计为计算时间）。最多 200 步，0001 读完即停。
   - 输出一行 `RESULT_JSON`：数据集构建秒数、样本数、改写路径数、步数、峰值显存、去掉前 3 步后的等数据与计算的均值和中位数、等数据占比、每秒样本数、前 3 步原始时间；出错时给出 `error` 与 traceback 末尾。
4. 打印运行后的 GPU 状态、I/O 压力与运行目录列表。
- 只在 `/mnt/evo/thsxw/cl121_trainspeed/` 下写入；不修改任何数据或环境文件；不发信号；不连 243 或 139。

## 审查方本地测试
本地没有 torch/h5py：`speed.py` 通过语法检查；shell 部分用替身 `nvidia-smi` 测了选卡逻辑（GPU1 空闲选 1；GPU1 忙、GPU0 空闲选 0；两张都忙 `STOP`；显存低但有计算进程也算忙 `STOP`）；runner 一次性与 SHA 校验已测。真实导入与训练行为只能在 241 上验证；导入或运行出错会写在 `RESULT_JSON` 的 `import_error` 或 `error` 里，这本身也是 CL117 移植要的信息。

## 允许 / 禁止
- 允许：核对绑定文件 SHA；用户批准后运行一次 `python tool\run_cl121.py speed`；读取 `evidence\`；写 `REPORT_CL121.md` 与 `SHA256SUMS_CL121.txt`。
- 禁止：修改工具；额外 SSH 或重试（包括 STOP 后换卡重跑）；在任何服务器上删除或移动文件、发送信号；连接 243 或 139；处理密码或复用其他认证；在报告中写预告值。

## 步骤
0. 请用户确认 VPN 已连接。
1. 核对两个绑定文件 SHA256，不一致 → 停止报告。
2. 运行一次 `python tool\run_cl121.py speed`。写 `REPORT_CL121.md`，原文摘录：rc 与结束标记、运行前 `nvidia-smi`、预检各行（含 `gpu1/gpu0 used_mib`、`picked_gpu`）、`speed.py` SHA256、`speed_rc`、`RESULT_JSON` 原文（再整理成表：等数据均值/中位数、计算均值/中位数、等数据占比、每秒样本数、步数、峰值显存、数据集构建秒数）、stdout 与 stderr 末尾、运行后 GPU 状态与目录列表。不做结论推断。出现 `STOP` 则原文报告并停止。
3. 写 `SHA256SUMS_CL121.txt`，覆盖 `evidence\` 全部文件与报告。

## 停止条件
SHA 不一致；`evidence\speed\` 已存在；输出含 `STOP`、rc 非 0、无结束标记或超时。

批准语句：「批准 CL121：241 NVMe 真实训练测速」
