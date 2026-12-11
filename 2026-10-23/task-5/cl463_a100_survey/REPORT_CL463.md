# REPORT_CL463：A100 服务器摸底，第二次（10.2.15.142，只读）

- 任务：`T5\cl463_a100_survey\PROMPT_CL463_a100_survey_after_vpn.md`，SHA `55b94bc2…41f2`（开工时本机核对一致）。142 上的用户名 `thsxw` 由负责人在派发时给出。
- 读取时间：2026-11-21 16:31–16:37（UTC+08:00）。
- 方式：全部只读。142 经本目录 `remote\run142.ps1` 连接：只用密钥，`BatchMode=yes`，关掉了密码和键盘交互认证；首次连接时把主机密钥记进本任务自己的 `remote\known_hosts_142`（ED25519 `SHA256:3J1VDNYB3TwJg0v5FvQhzBtOtig/77ZcaWfZmYVAHZI`），没有改本机的 `~/.ssh/known_hosts`。每次请求、stdout、stderr、rc 都留在 `remote\ssh142_<tag>\`。241、243 经 `ssh_log.py`（#1095、#1099 为 241，#1096 为 243）。每次登录 142 的第一条命令都是 `nvidia-smi`（p1 用全文，p2、p3 用 `-L`）。没有在任何服务器上写文件、装包、建环境、启动训练或前向，没有 kill，没有用 sudo，没有输入密码，没有动本机任何 VPN 连接。唯一用到 CUDA 的调用是对 142 系统自带的 torch 1.8 做一次 `torch.cuda.is_available()`。
- 按提示词要求没有使用 workflow、子代理或多代理编排（本轮会话里加载了 workflow 技能，但提示词的约束优先）。
- 开始时（16:31:14）和结束时（16:37:20），本机到 10.4.42.241 的 22 端口都可达，NEWSLAB442 全程在线。

## 结论

**(a) 数据能不能从 243 搬到 142，走哪条路：** 不能直连，两个方向都不通。142 连 243、241、139 的 22 端口都超时（都经 10.2.15.1）；243 连 142 的 22 端口也超时（本次重测，ssh_log #1096）。**目前唯一能走的路是经本机中转**：本机同时挂着 NEWSLAB442 和 215VPN，到 243、142 都能 SSH，可以 `ssh 243 'tar …' | ssh 142 'tar …'` 流式中转，本机不用落盘。256 MiB 零字节流测得 243 → 本机 23.2 和 24.8 MiB/s，本机 → 142 9.3 和 21.9 MiB/s，142 → 本机 18.7 和 11.3 MiB/s（本机走的是 WLAN）。照这几个速度推算，1.07 TB 要传约 13–31 小时。这只是推算，没有实传过一整段。如果想走更快的路（让 142 能直接连到 243，或者本机改接有线），要找实验室网管或负责人来处理。

**(b) 有没有能放下 Wayformer 训练（约 28.5 GB）的整卡：** **有，两份 40 GB 级的显存都空着。** GPU 1 是整卡（没开 MIG），40,960 MiB，空余 40,443 MiB。GPU 0 开着 MIG，但只切了一个 `7g.40gb` 实例（MIG-1f985427…），40,443 MiB，相当于把整张卡做成一个实例。读到时两卡都是 1 MiB 已用，没有任何计算进程。有两点未核实：一是同一个进程能不能同时用 GPU 0 的 MIG 实例和 GPU 1 做双卡训练，没有测；二是 GPU 0 报了 `WARNING: infoROM is corrupted`，影响多大不知道。

**(c) 不用 sudo 能不能配齐训练环境，缺什么：** **从现有证据看能配齐，但现在什么都没装。** 现有条件：aarch64 Ubuntu 22.04、glibc 2.35、系统 Python 3.10.12（带 `venv`、`ensurepip` 和 `Python.h`）、驱动 570.124.06（CUDA 12.8）、`/usr/local/cuda-12.8` 的 nvcc、gcc 11.4、cmake 3.22、ninja。142 能访问 PyPI、download.pytorch.org、repo.anaconda.com、conda-forge 和 GitHub（都返回 200）。

缺的东西，以及由谁来做：

| # | 缺什么 | 由谁来做 |
|---|---|---|
| 1 | 一个 Python 3.10 的用户态环境。机器上没有 conda/mamba，系统 torch 是 `1.8.0a0`，没有 CUDA。可以在我们自己的目录里装 miniforge 或建 venv，不需要 sudo。 | 我们（等负责人批准写入） |
| 2 | 按 241 `unitraj_cu128` 的 166 个包逐一查 PyPI：112 个有纯 Python wheel，50 个有 aarch64 cp310 wheel。`torch 2.11.0+cu128`、`torchvision 0.26.0+cu128`（PyTorch 源）、`triton 3.6.0` 和全部 `nvidia-*-cu12` 都有 aarch64 wheel。**需要源码构建的有 3 个**：`fiona 1.10.1`（只有 x86_64 wheel，要编 C 扩展；142 上有 `libgdal-dev 3.4.1`，版本合不合用没有验证）；`antlr4-python3-runtime 4.9.3`、`progressbar 2.5`（只有 sdist，是纯 Python，不需要编译器）。**PyPI 上没有的 1 个**：`scenarionet 0.0.1`，241 上是从 `repos/ScenarioNet` 以 editable 方式装的，要把源码带过去。 | 我们 |
| 3 | 源码：UniTraj（Wayformer 用的隔离副本）、ScenarioNet、MetaDrive。142 上都没有，要经本机中转过去。 | 我们 |
| 4 | 数值环境和 241 不一样：241 是 x86_64，142 是 aarch64，wheel 各是各的构建。cu128 aarch64 的 torch wheel 里有没有 sm_80 的 kernel，没有核实（要装上才能查）。 | 负责人裁定能不能接受 |
| 5 | 写入位置和数据盘。`/tmp3` 有 4.82 TB 空余，人人可写，但没有设置 sticky bit（任何人都能删别人的文件）。是否会被定期清理：未查到相关配置。 | 负责人确认 |

## 1. 连通

- 本机到 142 的 22 端口：可达（16:31:14 和 16:37:20 两次，`raw\local_start_probe.txt`、`raw\local_end_probe.txt`）。
- 密钥登录：成功，rc 0（`remote\ssh142_p1\`）。`whoami` 是 `thsxw`，uid 1000090，组为 `users`、`wayside`、`undergraduate`（不在 docker 组）。stderr 里没有 sshd banner，只有首次记录主机密钥的提示。

## 2. 反方向与外网

命令见 `remote\s_p1_142.sh` 的第 2 节，输出 `raw\p1_142.txt`。

| 从 142 出发 | 结果 |
|---|---|
| 10.4.42.243:22 | 超时（rc 124），路由 `via 10.2.15.1 dev eno1` |
| 10.4.42.241:22 | 超时（rc 124），同上 |
| 10.4.42.139:22 | 超时（rc 124），同上 |
| `https://pypi.org/simple/torch/` | 200，0.16 s |
| `https://download.pytorch.org/whl/cu128/torch/` | 200，0.61 s |
| `https://repo.anaconda.com/pkgs/main/linux-aarch64/repodata.json` | 200，0.63 s（HEAD） |
| `https://conda.anaconda.org/conda-forge/linux-aarch64/repodata.json` | 200，0.73 s（HEAD） |
| `https://github.com/` | 200 |
| `https://files.pythonhosted.org/`（根路径） | 404，说明能连上，只是根路径没有内容 |

没有设置代理环境变量，也没有 pip 或 conda 的配置文件。

243 → 142 的 22 端口：超时（`raw\p2_243_to_142.txt`，ssh_log #1096）。

中转测速（`raw\bandwidth.txt`）：用 256 MiB 的 `/dev/zero` 流，两头都没有写文件（本机用 `wc -c` 接收，142 端用 `cat > /dev/null` 接收），没有压缩：

| 方向 | 第 1 次 | 第 2 次 |
|---|---|---|
| 243 → 本机 | 23.2 MiB/s | 24.8 MiB/s |
| 本机 → 142 | 9.3 MiB/s | 21.9 MiB/s |
| 142 → 本机 | 18.7 MiB/s | 11.3 MiB/s |

## 3. GPU

输出 `raw\p1_142.txt`（`nvidia-smi` 全文、`-L`、`--query-gpu`、`mig -lgi/-lci/-lgip`）。

- 驱动 570.124.06，CUDA 12.8。两张 A100-PCIE-40GB，Persistence On，Compute Mode Default。
- **GPU 0**：MIG Enabled（current 和 pending 都是 Enabled）。只有 1 个 MIG 设备：GI 0 / CI 0，`MIG 7g.40gb`，UUID `MIG-1f985427-c4d5-5325-8248-9d6294931ce8`，显存 40,443 MiB，98 个 SM。`nvidia-smi mig -lgi/-lci` 都返回 "Insufficient Permissions"，所以实例列表是从 `nvidia-smi` 主表和 `-L` 读出来的。另有 `WARNING: infoROM is corrupted at gpu 0000:01:00.0`。
- **GPU 1**：MIG Disabled，整卡 40,960 MiB，空余 40,443 MiB。
- 占用：两卡都是 1 MiB，`No running processes found`，compute-apps 为空。
- 与 Wayformer 估计峰值 28.5 GB 对比：两份 40 GB 级的显存都放得下。这只是按显存对比，没有实测。
- 其他情况：登录时有 5 个会话（3 个其他用户），load average 是 6.58 / 14.42 / 19.13（80 核）。CPU 上有别人在跑活。

## 4. 软件环境

输出 `raw\p1_142.txt`（第 3、4 节）、`raw\p2_142.txt`、`raw\p3_142.txt`。

- aarch64（Neoverse-N1，80 核，1 个 NUMA 节点），Ubuntu 22.04.5 LTS，内核 5.15.0-176，glibc 2.35。
- conda、mamba、micromamba 都没有；常见的 miniconda/miniforge/anaconda 目录都不存在。
- 系统 Python 3.10.12（`/usr/bin/python3`），pip 22.0.2，有 `venv`、`ensurepip` 和 `/usr/include/python3.10/Python.h`。系统包有 numpy 1.21.5、scipy 1.8.0、torch `1.8.0a0+unknown`（`/usr/lib/python3/dist-packages/torch`）：`torch.version.cuda = None`，`torch.cuda.is_available() = False`。
- CUDA 工具链：`/usr/local/cuda` 指向 `cuda-12.8`（nvcc V12.8.93），另有 11.3–12.6 多个版本；nvcc 不在 PATH 上。系统 cuDNN 是 8.9.7（`/usr/lib/aarch64-linux-gnu`）。
- 编译工具：gcc/g++ 11.4.0，cmake 3.22.1，ninja 1.10.1；`libgdal-dev 3.4.1`。
- 其他：有 Environment Modules，但只有默认的 modulefiles，没有 CUDA 或 conda 模块。有 docker 和 podman，但我们不在 docker 组；podman 的 rootless 用法没有查。没有 slurm 或 PBS。
- **wheel 对照**（`raw\wheel_check_aarch64.tsv`，脚本 `remote\wheel_check.py`）：基准是 241 `unitraj_cu128` 的 `pip list --format=freeze`（`raw\pip_241.txt`，ssh_log #1095，Python 3.10.22，x86_64，共 166 个包）。只读 PyPI 的 JSON 文件清单；带 `+cu128` 的包查 PyTorch 源的目录页。没有下载或安装任何包。

| 分类 | 个数 |
|---|---|
| 纯 Python wheel | 112 |
| aarch64 cp310 wheel | 50（含 torch 2.11.0+cu128、torchvision 0.26.0+cu128、triton 3.6.0、全部 nvidia-*-cu12、numpy、scipy、h5py、shapely、pyarrow、opencv-python、Panda3D） |
| 只有 sdist（要从源码构建） | 3：`fiona 1.10.1`（C 扩展，要 GDAL；PyPI 上只有 x86_64 wheel）、`antlr4-python3-runtime 4.9.3`（纯 Python）、`progressbar 2.5`（纯 Python） |
| PyPI 上没有 | 1：`scenarionet 0.0.1`（241 上从 `file:///mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet` 以 editable 方式安装，`raw\p3_241.txt`，ssh_log #1099） |

这些包是 Wayformer 训练真正要用的，还是只是环境里顺带装着的，本任务没有查（241 上没有 `repos/UniTraj`，没法 grep 引用）。

## 5. 磁盘与内存

输出 `raw\p1_142.txt`（第 5 节）、`raw\p2_142.txt`。

| 挂载点 | 盘 | 可用（B） | 用量 | 挂载选项 | 我们能写 |
|---|---|---|---|---|---|
| `/` | Intel SSD 1.7 T（LVM） | 56,051,654,656 | 97% | rw,relatime | — |
| `/home` | Seagate 机械盘 18.2 T（sda1） | 1,347,401,830,400 | 94% | rw,relatime | `/home/thsxw` 可写（700，现在 876 K） |
| `/tmp2` | Seagate 机械盘 18.2 T（sdd1） | 800,023,511,040 | 96% | rw,relatime | 可写（root:root 777，没有 sticky bit） |
| `/tmp3` | HGST 机械盘 5.5 T（sdc，整盘 ext4） | 4,824,492,343,296 | 19% | rw,relatime（fstab 按 UUID 挂载） | 可写（root:root 777，**没有 sticky bit**） |
| `/poc-zfs` | zfs 池 | 18,253,873,152 | 1% | — | 没有查 |

- 配额：没有 `quota` 命令，也没有查到配额配置（`raw\p1_142.txt`）。
- `/tmp3` 是什么：一块 5.5 T 的 HGST 机械盘，整盘直接格式化成 ext4，fstab 里固定挂载。现有子目录属于 aesop、tkyen、shiritai，没有 README 或说明文件。**是否会被定期清理：未查到。** systemd-tmpfiles 只配置了 `/tmp`（`D /tmp`），cron.d 和 cron.daily 里没有提到 `/tmp3` 的条目，我们的 crontab 为空。别人的 crontab 和 root 的 cron 读不到。
- 写入不能只看是否可写：`/tmp3` 没有 sticky bit，放在那里的文件任何用户都能删除或改名。
- 与 1.07 TB 的 H5 对比：放得下的只有 `/tmp3`（4.82 TB）和 `/home`（1.35 TB，但已经用了 94%）。
- 内存：534,872,088,576 B，可用 497,150,320,640 B（大部分是页缓存）；swap 8.6 GB，已用 2.9 GB。

## 6. 使用规矩

输出 `raw\p1_142.txt`（第 6 节）、`raw\p2_142.txt`。

- `/etc/motd`：没有这个文件。`/etc/issue.net`、`/etc/issue` 只有 "Ubuntu 22.04.5 LTS"。`/etc/update-motd.d` 里都是 Ubuntu 默认脚本，按 gpu、rule、queue、登记等关键词检索没有命中。没有 sshd banner（stderr 里没有出现）；`sshd_config.d/50-cloud-init.conf` 没有读权限。
- home 和根目录下没有 README、rule 或 notice 一类的说明文件。没有 slurm 或 PBS 这类排队系统。
- **排队、占卡登记、时长限制：在这台机器上未查到。** 实验室 wiki 的 "Before Using Workstations" 一节没有在本机读到（不在服务器上），需要负责人提供或确认。

## 文件

- `remote\run142.ps1`：142 的记录式 SSH 包装（会拒绝 sudo、kill、rm、mkdir、touch、安装类命令）；`remote\known_hosts_142` 存 142 的主机密钥
- `remote\s_p1_142.sh`、`s_p2_142.sh`、`s_p3_142.sh`：142 的三次只读查询；`remote\ssh142_p1|p2|p3\`：原始请求和输出（p2 第一次被包装器拦下，原因是脚本里有 sudo 一词，删掉那行后重跑）
- `remote\s_pip_241.sh`、`s_p3_241.sh`、`s_p2_243_241.sh`：241 和 243 的只读查询（ssh_log #1095、#1099、#1096）
- `remote\wheel_check.py`：aarch64 wheel 对照脚本
- `raw\`：`p1_142.txt`、`p2_142.txt`、`p3_142.txt`、`pip_241.txt`、`pip_241_freeze.txt`、`p3_241.txt`、`p2_243_to_142.txt`、`bandwidth.txt`、`wheel_check_aarch64.tsv`、`local_start_probe.txt`、`local_end_probe.txt`
