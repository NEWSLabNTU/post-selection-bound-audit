# CL123：种子 2（20261007）在 139 上开跑前的准备（139 沙盒自动执行；241、243 只读）

## 目的
seed 1 继续在 243 上跑完，不迁移（用户 09:46 裁定）。本任务把**种子 2 在 139 上正式开跑前**能做的事全部做完，并把需要用户裁定的事项连同实测数据一起交上来：
1. 139 上 rev11 能否正常运行，139 自身是否逐次可复现；
2. 初始权重随 CPU 指令集变化的问题：139 在哪种设置下与 243 或 241 得到相同的初始权重；在初始权重相同的前提下，跨机 123 步是否逐字节一致；
3. 139 机械盘上"按 seed 1 顺序（顺序读）"与"按种子 2 自己的顺序（根目录内随机读）"的读盘与训练速度。这是 D2 裁定的依据；
4. 本地准备：rev12（可选的 CPU 数值环境固定字段）、不依赖账本的正式 job、139 正式启动工具。**只准备，不运行。**
本任务不启动任何正式训练，也不替用户做任何裁定。

## 依据与绑定输入（开始前逐一核对 SHA256；不一致就记录，凡依赖该文件的步骤都不做）
路径都相对 `D:\Codex\2026-10-23\task-5\`。
- 用户裁定：`cl123_seed2_139_prep\RULINGS_2026-11-10_0946_seed1_stays.md` `23be9da972cf6d79a516219c2d644103aaaf3d6fec87b2ad762960af76e05a9b`
- 包装器：`cl123_seed2_139_prep\sandbox_tool\sandbox_ssh.py` `08732c4b995fd06791199570d1cd726df3f0ef6c9ce57bc45c9867dc03e7bc9a`
- CL117 交付清单：`cl117_port_entry\DELIVERY_MANIFEST_CL117.sha256` `aa431b9fb3e9ef9fb5d74d17d84798c40cc6aa3400bacce162802656798d7464`。按它核对 283 项全部一致，其中特别用到：`rev11\src\`（全部文件）、`make_payload_rev11.py` `82d8ee68…`、`p_seg_241.json` `cd2753b0…`、`formal_template_rev11.json` `41aa785d…`、`compare_seg.py` `49b88ea9…`、`sandbox\diag_init.py` `76178c94…`、`sandbox\seg_tool.py` `8d46b502…`、`sandbox\make_sandbox_scripts.py` `c19bb2c5…`、`sandbox\scripts_a01\*.sh`、`evidence\seed1_steps\*`、`evidence\seg241_a01\*`、`REPORT_CL117.md` `ec250405…`、`DECISIONS.md` `09b020e1…`。
- 权威 payload：`cl107_formal_v3\evidence\formal\attempt_01\PAYLOAD.json` `e222075394798db547fcc7301914707e7dce61118f5cd9d7c99dc925828601af`
- 正式 job 与工具（只读参考）：`cl98_server_test_d0_tools\cl99_formal\` 下 `job_formal.py`、`run_formal.py`、`remote_formal_start.py`、`stdin_formal.py`、`run_formal_status.py`；`cl107_formal_v3\` 下 v3 相关文件。
- CL118：`cl118_transfer_243_to_139\tool\expected_h5.sha256` `5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db`、`tool\status_139.sh` `d09d273f691a774885b9df0a6d02e3dde88db62b58d21168f1227db6a2f748c0`
- 读盘与训练速度先例：`cl119_readbench\tool\bench_241.sh` `d7814e695e6f5d6045b3c5cd04c73a89d3360c62f161f2be9c647e394ddfa11e`、`REPORT_CL119.md` `564cf736c798943fbc7c685eeba4d81cbe510fa2b5aac2e447af7d34ce7abb84`；`cl121_trainspeed_241\tool\speed_241.sh` `c6d3eee1eebcd2311b1105e975c2006a9311380de91c66ec535b3456936dd16e`、`REPORT_CL121.md` `6cd951c48b74c9819439ab077b56c7d90904780ad47097292a458ec13db08fd4`
- 种子 2 的数值 20261007：`cl109_ruling_audit\RULING_CONSISTENCY_TABLE.md` 第 10 行（引 `RULINGS_2026-10-28_1859.md` L43–48 与 `STAT_INFERENCE_REGISTRATION_V1.md` L93–100）。

## 一、自动执行原则（与 CL117 补充文件相同）
1. 整个任务一次做完。**不要向用户提问，不要停下来等批准。**
2. 遇到不确定或受阻：在下面的边界内选**最稳妥、可逆、不伤他人**的做法，写进 `DECISIONS.md`（时间、问题、可选做法、选了哪个、理由、证据），然后继续。
3. 某一步因边界不允许或前置条件不满足而做不了：只放弃那一步，其余照常完成，最后在报告中写明。
4. 不要为了让结果"通过"而改动数值相关设置（确定性模式、精度、batch、worker 数、学习率、种子、数据顺序）。比对不一致时如实报告，并做只读诊断。下面 W5/W7 中明确列出的 CPU 数值环境变量（`ATEN_CPU_CAPABILITY`、`MKL_CBWR`）只用于沙盒诊断运行，并且每次都要记录。
5. VPN/连接：每次都经过包装器。返回码 255 时等 2 分钟再试，最多 3 次。仍失败就记录，先做不需要服务器的部分，之后每 20 分钟再试一次。

## 二、所有远程命令必须经过包装器
- `python sandbox_tool\sandbox_ssh.py HOST --cmd "..."` 或 `--script FILE.sh`，SHA 见上。禁止直接调用 ssh/scp/rsync 连接服务器。每条命令与输出都会写进 `sandbox_log\`。不得修改、删除或绕过包装器与日志。
- 包装器只允许 10.4.42.139（沙盒）、10.4.42.241 与 10.4.42.243（只读），并拒绝 sudo、pkill、killall、systemctl 等。对 241 与 243，它还拒绝写入、信号、重定向、`python -c`、`ssh`。被拒绝时换成合规写法，不要设法绕过。
- 远端脚本里每个可能读 stdin 的子命令（python、其他解释器）都必须加 `< /dev/null`，或使用显式 here-document。
- 每台主机当天第一次调用时，先执行 `nvidia-smi`（只查询）。每次使用 GPU 前，再执行一次。

## 三、主机与范围
**139（沙盒，10.4.42.139）**
- 只在 `/mnt/wd/thsxw/cl123_sbx/` 下写入与删除。该目录由你创建；若创建前已存在，就改用 `/mnt/wd/thsxw/cl123_sbx_b/` 并记录。路径中不要出现 `dev`、`val`、`validation` 这些路径段（入口会拒绝，见 CL117 D03）。只删除你自己在这里创建的东西。
- 目录总量不超过 20 GB。不复制任何 H5 或数据到沙盒。每次较大写入前查 `df -B1 /mnt/wd`，可用空间低于 150,000,000,000 字节（CL118 的下限）就不再写入新内容，整理已有结果并报告。
- 只读：`/mnt/wd/thsxw/unitraj_av2_v1/`（CL118 拷来的环境、源码、数据）、`/mnt/wd/thsxw/cl118_transfer/`。**不碰 CL118 的 job 与进程**，不重启、不清理、不改它的任何文件。
- 允许对数据文件做两件不改内容的事：`fincore`（查页缓存）和 `os.posix_fadvise(fd, 0, 0, POSIX_FADV_DONTNEED)`（只读方式打开，清除页缓存）。做法同 CL119。
- `/home`（96% 已用）不写入任何东西。
- GPU：只用空闲卡，即已用显存 < 1000 MiB 且没有任何计算进程。没有空闲卡就先做其他工作，每 10 分钟查一次；累计等待超过 4 小时，就放弃剩余的 GPU 步骤。只能停止你自己在沙盒里启动、且已核实 PID 属于本账号的进程。
- 后台运行用 `nohup setsid`（CL118 的 job 用这种方式，在 SSH 断开后仍在运行），然后轮询状态。

**243（只读，10.4.42.243；seed 1 正在运行）**，只允许以下命令：
- `nvidia-smi`（只查询）；`lscpu`；`grep -m1 '^flags' /proc/cpuinfo`；`grep -m1 'model name' /proc/cpuinfo`。
- 初始权重文件。seed 1 的 formal 流程不保存初始权重（REPORT_CL117 第 5 节），所以要从本地证据（CL117 D06 引用的 T7、T8、r5w、wk_r2 的 `budget_log`）中找出 243 上此前 segment 运行保存的 `initial_model_state.pt` 路径（完整 SHA 以 `85e6b420` 开头，从同一证据取全值）。找到后：
  - 对该文件做 `ls -la`、`stat`、`sha256sum`；
  - 若 SHA 等于该全值且文件 ≤ 200 MB，用一次 `base64 -w0 <路径>` 取回，本地解码并核对 SHA，存到 `evidence\243_init\initial_model_state.pt`；
  - 若本地证据中找不到路径，或文件已不存在，记录后跳过，**不在 243 上搜索**。
- 不读 H5，不读 seed 1 运行目录里的任何其他文件，不碰任何进程，不向任何终端输入。

**241（只读，10.4.42.241）**，只允许以下命令：
- `nvidia-smi`（只查询）；
- `cat` / `sha256sum`：`/mnt/evo/thsxw/cl117_dev/diag/init_01/{entry,nocuda,nocuda_avx2,nocuda_default}/` 下的 `param_sha.json` 与 `initial_model_state.pt`（路径见 CL117 `sandbox\scripts_diag\diag_init.sh` 与 `sandbox_log\0021_*`），以及 a01 运行目录中的 `initial_model_state.pt`；
- `ls /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages | grep -i einops`（Wayformer 依赖，见 CL122）。

## 四、硬边界（任何理由都不越过；碰到就放弃该步、记录、继续其他步）
- 用户通用约束全部有效：先 `nvidia-smi`；不 kill 或修改他人进程，尤其不动 `nvidia-cuda-mps-server`；不用 sudo；不往 `/home` 放大型数据；只删自己创建的文件；不装或升级驱动，不装系统级 CUDA；不向已有终端输入；不读取、调用或复用他人的认证或本机其他认证状态；不下载完整数据集。
- **seed 1 不动**（用户 09:46 裁定）。对 243 只做第三节列出的读取。
- 不在 241、243 上写入任何东西。不在 139 沙盒目录以外的位置写入。
- 不修改 `file_list.pkl`、任何 H5、拷来的环境文件、rev10/rev11 原件或任何已有本地目录。本地只在 `cl123_seed2_139_prep\` 下新建文件。需要改的已有脚本，先复制到本目录再改，并保留与原件的 diff。
- 不安装软件包（包括往拷来的环境里 pip/conda 安装）。
- **不启动正式训练。**不填写 D2（`data_order_seed` 的正式值）、CPU 数值环境的正式值、正式主机或 GPU。所有正式工具只准备、只做本地测试。

## 五、工作项（按依赖关系执行，顺序可调；把等待时间用在本地工作上）
**W0 输入核对（本地）**：核对上面全部 SHA 与 CL117 清单的 283 项，结果写进 `DECISIONS.md` 的 D01。

**W1 139 初查**：先 `nvidia-smi`，然后用 `--script` 跑 CL118 的 `status_139.sh`（只读）。另记录：GPU 的 `pci.bus_id`、`hostname`、`date -Is`、`uptime`、`nproc`、`lscpu`、`free -b`、`df -B1 /mnt/wd /home`、`cat /proc/pressure/io`。之后创建沙盒目录。

**W2 243 只读**：按第三节执行。记录 CPU 型号与 flags（特别是有没有 avx512f），以及初始权重文件的取回结果。

**W3 241 只读**：取回四个变体的 `param_sha.json` 与 `initial_model_state.pt` 的 SHA，存到 `evidence\241_diag\`；记录 einops 是否存在。

**W4 139 部署与环境检查**：
- 把 CL117 交付的 rev11（不作任何修改）部署到沙盒内 `code_rev11/`，并在服务器上核对每个文件的 SHA。
- 把 `make_payload_rev11.py` 复制为 `make_payload_139.py`，改出 139 版本，保留 diff。项目根是 `/mnt/wd/thsxw/unitraj_av2_v1`；输出写在沙盒内；本地预算的每次运行配额为 4 GiB（同 seed 1）；剩余空间下限为 150,000,000,000 字节（同 CL118）；GPU bus 取 W1 实测值。
- 环境检查照 CL117 `scripts_a01\envcheck.sh` 的方式做：5 个环境例外条目逐一匹配且 SHA 相同；导入检查；PYTHONPATH。
- 冻结输入检查照 `frozen.sh` 的方式做：根目录 0001 的 manifest 应与 CL107 冻结 manifest 的 0001 行逐字节相同。

**W5 139 初始权重诊断（CPU 为主）**：
- 把 `sandbox\diag_init.py` 复制为 `diag_init_v2.py`，只做两处增加：输出里加 `torch.__config__.show()` 全文和 `MKL_CBWR` 的值。
- 依次跑以下变体，每个都是新进程：
  - `entry`：不设变量，初始化 CUDA，用前先查空闲卡；
  - `nocuda`：不设变量；
  - `nocuda_avx512`、`nocuda_avx2`、`nocuda_default`：分别设 `ATEN_CPU_CAPABILITY=avx512`、`avx2`、`default`；
  - `nocuda_mklcompat`、`nocuda_avx2_mklcompat`：加 `MKL_CBWR=COMPATIBLE`，第二个同时设 `ATEN_CPU_CAPABILITY=avx2`。
- 把 W2 取回的 243 文件上传到沙盒，在 139 上用拷来的环境 `torch.load` 它，按 `diag_init.py` 的同一方法算出每个参数的 SHA。
- 本地生成 `INIT_DIAG_CROSSHOST.md`：
  - 一张表，列出 243、241 四个变体、139 七个变体的整文件 SHA、参数字节 SHA、实际 `cpu_capability`；
  - 两两比较时哪些参数不同（按参数名列出）；
  - 139 上哪种设置得到 243 的 `85e6b420…`，哪种得到 241 的 `d19ee90c…`；若没有，如实写"没有"；
  - 只写事实。若要做推断，例如哪个初始化算子对指令集敏感，标为【推断】。

**W6 根目录 0001 完整性（139）**：在 CL118 的 events.log 出现 `END data/h5_trainorder/train-s02-batch-0001-autobot-full rc=0` 之后，对该根的 `0.h5` 与 `file_list.pkl` 做 `sha256sum`，与 `expected_h5.sha256` 的前两行（`80b83101…`、`afd48d7c…`）比对。不一致 → 所有用到根 0001 的步骤都不做，并记录。

**W7 139 上的 123 步运行**：
- 统一配置：rev11 原样；`run_phase` 用 `server_test`；只用根 0001；batch 128；4 个 worker；123 步；本地预算模式。用前查空闲卡。每次输出到沙盒内的新目录。
- S1（对照 243）：种子 20261006，`data_order_seed` 20261006。CPU 数值环境用 W5 中得到 `85e6b420…` 的设置；若没有这样的设置，就不设变量，并在报告中注明"初始权重不同，loss 不可比"。用 `compare_seg.py` 与 `cl117_port_entry\evidence\seed1_steps\` 比对。
- S2（对照 241）：只有当 W5 中有设置得到 `d19ee90c…` 时才跑，用那个设置，与 CL117 `evidence\seg241_a01\step_log_rank0.jsonl`（`99554fc0…`）比对。
- S3（139 同机重复）：与 S1 配置完全相同，新目录。与 S1 比对，判断 139 是否逐次可复现。
- S4（D2"各自顺序"的冒烟测试）：种子 20261007，`data_order_seed` 20261007，不设 CPU 数值变量。记录 manifest、步记录、曝光文件、初始权重的 SHA；确认根 0001 的 manifest 与 seed 1 不同。**这个 manifest 也是 W8 中"种子 2 顺序"的来源。**
- S5（D2"共用顺序"的冒烟测试）：种子 20261007，`data_order_seed` 20261006，不设 CPU 数值变量。确认 manifest 前 15,744 行等于 seed 1 的（`60a5a8a6…`），曝光文件等于 seed 1 的（`6e80e99d…`），初始权重与 S1 不同。
- 每次比对只写事实，例如"前 123 步逐字节一致"或"第 k 步起不一致，字段为……"。若步记录带时间戳，同时给出每步耗时统计。
- 根 0001 已完整（W6 通过）时，S1–S5 可以在 CL118 传输结束前运行。这几次运行只看逐位结果，不看速度。

**W8 139 机械盘速度测试**
- 前提：W6 通过，且 CL118 的传输已结束，即 `STATUS` 为 `DONE` 或 `FAILED`，并且 139 上已没有 CL118 的 `job.sh`/`rsync`/`sha256sum` 进程。等待期间每 20 分钟只读查一次，并做本地工作。从本任务开始算起超过 10 小时仍未结束，就放弃 W8 并在报告中写明。传输结束后，先只读记录 `verify.txt` 全文，以及 `expected_h5.sha256` 所列 40 个文件的 `stat -c '%s %Y %n'`，存为 `evidence\h5_stat_139.txt`。
- B1 读盘基准：把 CL119 的 `bench.py`（内嵌在 `bench_241.sh` 中）复制为 `bench_139.py`，保留 evict 与物理顺序逻辑，改成 139 路径，读根 0001 的 `0.h5`。每种模式前先 evict，并用 `fincore` 确认缓存为 0 页。模式如下（每种 N=4096）：
  - `seq_1proc`、`seq_4proc`：按文件顺序读，等于 seed 1 的顺序；
  - `rand_1proc`、`rand_4proc`：按 S4 manifest 中根 0001 的种子 2 顺序读，取该顺序的前 4096 个样本，找出各自在文件中的位置后读取；若无法从 manifest 得到位置，退而使用 `numpy.random.RandomState(20261007).permutation`，并记录；
  - `raw_seq_2GiB`：原始顺序读 2 GiB。
  4 进程模式仿照 DataLoader：按顺序每 128 个样本为一批，各批轮流分给 4 个进程。测试前后都记录 `/proc/pressure/io`、`/proc/loadavg`，以及 139 上其他用户正在运行的进程（只看 `ps`）。
- B2 训练吞吐：把 CL121 的 `speed.py`（内嵌在 `speed_241.sh` 中）复制为 `speed_139.py`，加一个顺序选项：`file`（文件顺序）或 `seed2`（S4 manifest 的顺序）。每个顺序跑 124 步，按 ABBA 次序跑四次：file、seed2、seed2、file。每次前先 evict，并查空闲卡。输出每批等数据时间与计算时间的均值和中位数、每秒样本数、等数据占比。
- 【估计】换算：每个 D2 选项一个 epoch 的时间 = 5,515 步 × 实测平均每步时间；再乘 100 得到 100 个 epoch 的时间。写明"假设根 0001 有代表性"。对照 seed 1 在 243 上的数字（等数据约 0.594 秒/批，计算约 0.381 秒/批，出处是 CL121 PROMPT 的引文）和 CL121 在 241 NVMe 上的数字。139 的驱动版本与 243 相同（580.105.08），所以计算时间的对比可以参考；对计算时间差异的任何解释都标【推断】。

**W9 本地准备（不连接服务器；等待期间做）**
- **rev12**：从 rev11 复制后只加一个字段 `cpu_numerics_env`。
  - 必须显式给出，可以为 `null`。
  - 为 `null` 时，行为与 rev11 逐字相同：不读也不改任何环境变量。
  - 为对象时，键只能取 `ATEN_CPU_CAPABILITY`、`MKL_CBWR`，值为字符串。启动器/job 在启动解释器之前，把这些变量写进子进程环境。入口在导入 torch 之前核对 `os.environ` 与 payload 完全一致，未列出的那个键必须不存在；导入 torch 后核对 `torch.backends.cpu.get_cpu_capability()` 与期望一致（avx2→AVX2，avx512→AVX512，default→DEFAULT）。任何不一致都按 rev10 的配置拒绝语义退出。实际值写进运行记录。
  - 附 `REV12_CHANGES_FROM_REV11.md`（每处改动的文件、行号、理由）和 diff。
  - 测试只写这些：`null` 时行为与 rev11 相同；对象且一致时通过；环境不一致时拒绝；出现未知键时拒绝；能力不一致时拒绝（可 mock torch）；字段缺失时拒绝。rev10 原套件与 rev11 新测试在 rev12 上全部通过。钉子类测试只能照 CL117 D05 的方式扩充期望名单。
- **不依赖账本的正式 job**：`formal_139\job_formal_local.py`，从 `cl99_formal\job_formal.py` 复制后修改。
  - 删去账本核对，改用入口的本地预算模式。
  - 把"seeded 与 shuffle 前 numpy 状态相等"的核对改成随 D2 变化：`data_order_seed == seed` 时保留原核对；不相等时，核对 shuffle 前的 numpy 状态等于 `np.random.seed(data_order_seed)` 之后的状态。
  - 其余核对全部保留。
  - 入口版本（rev11 或 rev12）由 payload 决定。附与原件的 diff 和改动说明。
- **正式工具（只准备，不运行）**，放在 `formal_139\` 下：
  - `make_formal_payload_139.py`：从 `formal_template_rev11.json` 出发，用命令行参数接收三项裁定：`data_order_seed`、`cpu_numerics_env`（可为 null）、GPU bus。任一项未给就拒绝。种子固定为 20261007，run 名建议 `formal-s20261007-v1`。目标目录在 `/mnt/wd/thsxw/unitraj_av2_v1/` 下，命名由你提出并在报告中说明。本地预算的配额与下限给出依据。
  - `run_formal_139.py` 和远端脚本：照 CL114–CL121 的 runner 写法，一个工具 = 一次 SSH、一次性 evidence 目录、SHA 写死。远端：先 `nvidia-smi`；目标目录已存在就 STOP；GPU 不空闲就 STOP；剩余空间低于下限就 STOP；核对代码、payload 与 `file_list.pkl` 的 SHA；H5 以 CL118 的 `verify.txt` 为 40/40 OK、且 40 个文件的大小与 mtime 与 W8 记录的 `evidence\h5_stat_139.txt` 一致为准（启动时不重算 481 GB 的 SHA；入口自身若有核对，照常保留）；然后用 `nohup setsid` 启动 job；打印 PID、10 秒后的进程列表和 STATUS。**每个可能读 stdin 的子命令都要加 `-n` 或 `< /dev/null`。**
  - `run_formal_status_139.py`：只读状态工具。
  - 本地测试：用会读空 stdin 的假 ssh，证明远端脚本能跑到结束标记；三项裁定缺任一项时拒绝；目标目录已存在、GPU 忙（假 nvidia-smi）、空间不足时都拒绝。

## 六、交付（全部放在 `cl123_seed2_139_prep\` 下）
- `REPORT_CL123.md`，各节如下：
  - 0 输入核对；
  - 1 139 现状与 CL118 状态（原文摘录）；
  - 2 243 的 CPU 与初始权重文件；
  - 3 初始权重诊断与跨机参数对比（引 `INIT_DIAG_CROSSHOST.md`）；
  - 4 S1–S5 的结果与比对；
  - 5 B1/B2 的结果与【估计】换算；
  - 6 rev12、正式 job、正式工具与测试结果；
  - 7 **需要用户裁定的事项**，每项写选项、各自的代价与实测依据。你的倾向可以写，但必须单独标明。至少包括：
    - D2（共用 seed 1 顺序 vs 各自顺序）：139 上的速度、对研究含义的影响（引 `cl110_order_review\response_01\response.md` 中关于"三种子实验到底改变了哪些随机性"的意见）；
    - CPU 数值环境：不固定 / 固定为某值 / 改为从带 SHA 的文件加载初始权重（最后一项本任务不实现，只列出）；
    - 主机与 GPU；
    - 配额与下限；
  - 8 139 上写入过的全部路径与总大小，以及运行结束后没有残留本账号进程的证据；
  - 9 偏离与 `DECISIONS.md` 摘要；
  - 10 未决事项。
- `DECISIONS.md`、`sandbox_log\`（完整）、`evidence\`、`INIT_DIAG_CROSSHOST.md`、`rev12\`、`formal_139\`、测试结果、`DELIVERY_MANIFEST_CL123.sha256`（覆盖全部交付文件）。
- 报告里只写实测值，不写"预期/预告"的 SHA。估计值一律标【估计】。139 沙盒内容全部保留，供审计。

批准语句：「批准 CL123：种子 2 在 139 的准备（139 沙盒自动执行，241/243 只读）」
