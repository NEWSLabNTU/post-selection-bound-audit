# REPORT CL123：种子 2（20261007）在 139 上开跑前的准备

- PROMPT `PROMPT_CL123_seed2_139_prep.md` SHA256 实测 `50583f098ed17ceef5a03b4080523cb8fcd6c7617fb967e93b054501aeffd85a`（与批准消息一致）。
- 批准语句：「批准 CL123：种子 2 在 139 的准备（139 沙盒自动执行，241/243 只读）」。
- 本任务没有启动任何正式训练，没有填写任何裁定值。自动执行期间的选择见 `DECISIONS.md`（D01–D17）。所有远程命令都经 `sandbox_tool\sandbox_ssh.py`（08732c4b…，未改），记录在 `sandbox_log\`（#1–#88；其中 #86、#87 不是本执行者发出的，见报告末节"241 空间与 GPU 现状"与 D17）。
- 用户中途决定（本机约 11:3x）：**种子 2 改到 241（NVMe）上跑，B2 不再需要**；本执行者随即停止了自己启动的等卡循环，只再读取一次 139 最终状态（#88），之后没有对任何服务器做其他操作（D16）。
- 时间：本机 +08:00；139 服务器时钟比本机慢约 6.5 分钟（D15）。

## 0. 输入核对（D01，`evidence\w0_inputs.json`）

| 输入 | 结果 |
|---|---|
| RULINGS_2026-11-10_0946、sandbox_ssh.py、CL117 清单、权威 PAYLOAD.json、CL118 expected_h5.sha256 与 status_139.sh、CL119 bench_241.sh 与报告、CL121 speed_241.sh 与报告（11 个绑定 SHA） | 11/11 一致 |
| CL117 交付清单逐项 | 283/283 一致，0 缺失；PROMPT 点名的 9 个文件前缀全部一致；`rev11\src\` 18 个文件全在清单内 |
| 种子 2 = 20261007 | `RULING_CONSISTENCY_TABLE.md` 第 10 行所引（只读） |

## 1. 139 现状与 CL118 状态（原文摘录）

W1（#1–#3，09:59–10:00）：
```
NVIDIA GeForce RTX 5090 | 00000000:01:00.0 | Driver Version: 580.105.08 | CUDA Version: 13.0 | 2MiB / 32607MiB | No running processes found
newslab-server139 ; 2026-11-10T10:00:15+08:00 ; up 91 days ; load average: 24.08, 21.76, 41.85 ; nproc 32
Model name: AMD Ryzen 9 9950X 16-Core Processor（flags 含 avx2、avx512f、avx512_bf16 等）
Mem: 64887828480 total
/dev/sdb1 5952693100544 3047430840320 2845233750016 52% /mnt/wd
/dev/sda1 5952692637696 5757641089024  135023042560 98% /home
pressure io: some avg10=56.70 avg60=52.72 avg300=52.93 ; full avg10=52.30
```
CL118（`status_139.sh` 原样，#2）：
```
=== status
DONE
2026-11-10T01:54:42+08:00 END data/h5_trainorder/train-s02-batch-0001-autobot-full rc=0
… （20 个根全部 END … rc=0）
2026-11-10T06:53:51+08:00 VERIFY begin
2026-11-10T07:48:21+08:00 VERIFY end rc=0
2026-11-10T07:48:21+08:00 DONE
=== job_procs
（空）
=== verify
train-s02-batch-0001-autobot-full/0.h5: OK … train-s02-batch-0020-autobot-full/file_list.pkl: OK（40/40）
```
- 沙盒目录 `/mnt/wd/thsxw/cl123_sbx` 创建前不存在（#3），用原名。
- W6（#16）：根 0001 `0.h5` = `80b83101…`、`file_list.pkl` = `afd48d7c…`，与 `expected_h5.sha256` 前两行一致 → 通过。
- W4（#15、#17、#18）：rev11 13 个入口文件部署后服务器 `sha256sum` 与 REPORT_CL117 表逐一相同；冻结输入：根 0001 manifest 15,772 行，与 139 上 CL107 冻结 manifest 的 0001 行逐字节相同；环境检查：例外表 5/5 匹配、0 未匹配、0 未用、0 SHA 问题，torch 2.11.0+cu128、numpy 2.2.6、h5py 3.16.0、pytorch_lightning 2.6.6。`make_payload_139.py` 与原件的差异见 `DIFF_make_payload_rev11_to_139.diff`。
- W8 记录（#72）：`verify.txt` 全文 40/40 OK（`evidence\verify_139.txt`）；40 个文件的 `stat -c '%s %Y %n'` 存为 `evidence\h5_stat_139.txt`（a70434ec…）。

## 2. 243 的 CPU 与初始权重文件（#4–#7）

- CPU：`AMD Ryzen 9 9950X 16-Core Processor`；flags 有 `avx512f`（全文见 `evidence\243_init\cpu_243.txt`）。flags 字符串与 139 相同。
- 初始权重文件路径出处：本地 T8 证据 `tpack_t8r2\evidence\t8_status\read_05\attempt_01\files\678ce90e578546aa_rows.jsonl` 第 4248 行 run_tree（D03）。
- `ls -la`/`stat`/`sha256sum`：`/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_t8/t8-full/runs/22718d6974f04161ab5854b0c6e9b535/initial_model_state.pt`，6,070,601 B，mtime 2026-11-02 23:57:17，SHA256 `85e6b420c82a4ae1c88ed40e253510cc56c7be36882ddf0af252d1bd226211cd`。
- `base64 -w0` 一次取回，本地解码 SHA 相同，存 `evidence\243_init\initial_model_state.pt`。243 上没有搜索、没有读其他文件、没有碰进程。

## 3. 初始权重诊断与跨机参数对比（详见 `INIT_DIAG_CROSSHOST.md`）

| 主机/设置 | 整文件 SHA | cpu_capability |
|---|---|---|
| 243（T8 文件） | `85e6b420…` | 未测（只读） |
| 241 entry / nocuda / nocuda_avx2 | `d19ee90c…` | AVX2 |
| 241 nocuda_default | `8ee995c7…` | DEFAULT |
| 139 entry / nocuda / nocuda_avx512 / nocuda_mklcompat | `85e6b420…` | AVX512 |
| 139 nocuda_avx2 / nocuda_avx2_mklcompat | `85e6b420…` | AVX2 |
| 139 nocuda_default | `a0752038…` | DEFAULT |

- 139 上得到 243 `85e6b420…` 的设置：不设变量、avx512、avx2、MKL_CBWR=COMPATIBLE、avx2+COMPATIBLE 六种。得到 241 `d19ee90c…` 的设置：**没有**。
- 参数级：243/139 与 241 只差 `pos_encoder.pe` 一个张量（2,688 个元素中 147 个不同，最大绝对差 1.43e-6，最多 128 ULP）；`default` 分派在两台机器上都改变同一组 58 个张量；两台的 default 结果之间也只差 `pos_encoder.pe`。
- 【推断】见 `INIT_DIAG_CROSSHOST.md` 第 5 节（ATen 分派只影响随机初始化内核；`pos_encoder.pe` 的差异与分派无关，可能来自主机相关的数学库路径）。
- 种子 20261007（S4/S5 的 payload）在 139 上不设变量：`af7e8bbc…`。

## 4. S1–S5 的结果与比对（`compare\`）

| 运行 | 设置 | 结果 |
|---|---|---|
| S1（#21，PID 3362058） | 种子 20261006，data_order_seed 20261006，不设 CPU 变量（D05） | 退出码 0，`finished`，`LOCAL_SETTLED`（用 27,750,400 B）；初始权重 `85e6b420…` |
| S1 对 243 seed 1（`COMPARE_S1_vs_seed1`） | — | **前 123 步逐字节一致**（loss_hex、lr_hex、loss_dtype、样本下标、样本身份 123/123）。步记录原始行第 1–122 行逐字节相同；第 123 行只差 `scheduler_states`（139 为 `_step_count 2 / last_epoch 1`，243 为 `1 / 0`）。【推断】分段运行在第 123 步结束 epoch，调度器在 epoch 末多走一步；seed 1 的 epoch 在第 123 步尚未结束。曝光 123 行 = seed 1（6e80e99d…）；manifest 前 15,744 行 = seed 1（60a5a8a6…） |
| S2 | — | **未跑**：W5 中没有设置得到 `d19ee90c…` |
| S3（#34，PID 3524271） | 与 S1 完全相同，新目录 | 退出码 0；**S3 对 S1 前 123 步逐字节一致**，步记录整文件 SHA 相同（5a45a50b…） → 139 逐次可复现 |
| S1 对 241 a01（参考） | — | 第 1 步起不一致，字段为 loss_hex（初始权重不同） |
| S4（各自顺序） | 种子 20261007，data_order_seed 20261007 | **入口拒绝，未运行**：rev11 `check_seed` 在 server_test 下拒绝种子 20261007（#19：`ConfigRefused: seed 20261007 needs first_seed_lineage_sha256`，D04）。替代诊断（D08，#61，不训练）：manifest `5728b4bc…`（15,772 行），根 0001 前 15,744 行 `658b8fb3…`，与 seed 1 的 `60a5a8a6…` 不同（逐位置 0/15,744 相同、成员相同）；123 批的样本下标与 seed 1 曝光的下标相同；初始权重 `af7e8bbc…`；`RandomState(20261007).permutation` 作用于 file_list 顺序与此 manifest 顺序相同 |
| S5（共用顺序） | 种子 20261007，data_order_seed 20261006 | **入口拒绝，未运行**（同上）。替代诊断：manifest = S1 的 `1c2aa9eb…`，前 15,744 行 = seed 1 的 `60a5a8a6…`；`data_order_seeded` 事件的 numpy 状态 = seed 1 的 seeded 状态 `6bf926f1…`；批下标与 seed 1 相同（曝光文件本身需训练才产生，未得到）；初始权重 `af7e8bbc…` ≠ S1 的 `85e6b420…` |

- 诊断忠实性：用 S1 的 payload 跑同一诊断，manifest 与 S1 真实入口运行逐字节相同（`1c2aa9eb…`）。
- 每步耗时（S1、S3 的 `timing_rank0.jsonl`；入口开头对 0.h5 做 SHA 核对，数据已在页缓存中，属热缓存，W7 只看逐位结果）：S1 去掉前 3 步 平均 0.2289 s/步、中位数 0.2294 s；S3 平均 0.2276、中位数 0.2294；每步中 before_batch（取数据）平均约 0.056–0.057 s。

## 5. B1/B2 的结果与【估计】换算

### 5.1 B1 读盘基准（#73，`evidence\b1_bench_stdout.txt`；`tools\bench_139.py` 与 CL119 原件的差异见 `tools\DIFF_tools_from_originals.diff`）

测试前 `/proc/pressure/io` some avg10 = 99.99、full avg10 = 93.22，`loadavg` 518.60；测试后 some avg10 = 70.25。他人进程：aeon 的大量 rustc、FVP；shiritai 等的 D 状态 python（D09）。**以下为高负载下的实测值。**每种模式前 evict，fincore = 0 页。

| 模式 | 样本 | 秒 | 样本/秒 | MB/秒 |
|---|---|---|---|---|
| seq_1proc（文件顺序） | 4,096 | 50.903 | 80.5 | 54.3 |
| seq_4proc（文件顺序，4 进程按批轮流） | 4,096 | 40.420 | 101.3 | 68.4 |
| rand_1proc（种子 2 顺序，S4 manifest 前 4,096 个） | 4,096 | 104.969 | 39.0 | 26.4 |
| rand_4proc | 4,096 | 98.076 | 41.8 | 28.2 |
| raw_seq_2GiB | — | 14.388 | — | 149.3 |

- 元数据遍历 230.6 s（CL119 在 241 NVMe 上 16.5 s）。种子 2 顺序前 4,096 个样本在文件中的位置：16–15,766，相邻位置跳跃中位数 4,565 组，相邻（跳 1）的只有 1 次。
- 文件物理顺序与 seed 1 manifest 顺序：15,699/15,772 个位置相同（不是完全相同）。
- 对照 CL119（241 NVMe，冷）：1 进程 360.3 样本/s，4 进程 1,507.5 样本/s，原始顺序 2,648.7 MB/s。

### 5.2 B2 训练吞吐：未完成——因主机改为 241，用户决定放弃

- `tools\speed_139.py`（CL121 `speed.py` 加 `file`/`seed2` 顺序选项）与 ABBA 脚本 `scripts_139\w8_speed.sh` 已准备。#77（服务器时钟 10:43）启动时 GPU0 被他人 `VLLM::EngineCore`（PID 3588573）占用 4,124 MiB，四次运行按"只用空闲卡"全部跳过，没有产生任何 B2 数据；沙盒中只留下 `speed_01/speed_139.py`。
- 之后只读查卡（`w8_gpucheck.sh`）：#78–#84 全部被占用（VLLM 17,826–22,002 MiB，利用率 0–100%）；#85（11:26）连接超时 rc 255。手动查卡 #79–#83 的间隔短于 10 分钟（只读，D10）；#84 起改由后台循环每 10 分钟查一次（`evidence\b2_wait_gpu_loop.log`）。为重跑准备的 `scripts_139\w8_speed_02.sh` 从未发送。
- 用户决定种子 2 改到 241，B2 不再需要：本执行者停止了等卡循环（含残留的本机 bash 进程，D16）。等待累计约 50 分钟，未到 4 小时上限。#88 时 GPU0 仍被他人两个进程占用（VLLM 22,002 MiB、另一 python 9,828 MiB）。

### 5.3 【估计】换算（`tools\estimate.py`；假设根 0001 有代表性，每 epoch 5,515 步）

B2 没有数据，139 只能给出 B1 的"纯读盘"界（4 进程读取速度换算的每步取数时间，未计入计算、也未计入与计算的重叠；测于高负载）：

| 来源 | 每步秒 | 每 epoch 小时 | 100 epoch 小时 | 100 epoch 天 |
|---|---|---|---|---|
| 139 B1，A 共用顺序（seq_4proc 101.3 样本/s）【估计】 | 1.2636 | 1.94 | 193.6 | 8.07 |
| 139 B1，B 各自顺序（rand_4proc 41.8 样本/s）【估计】 | 3.0622 | 4.69 | 469.1 | 19.55 |
| seed 1 在 243（CL121 PROMPT 引文：等数据 0.594 + 计算 0.381） | 0.975 | 1.49 | 149.4 | 6.22 |
| CL121 在 241 NVMe（等数据 0.0291 + 计算 0.1218，文件顺序） | 0.1509 | 0.23 | 23.1 | 0.96 |

- 139 与 243 驱动版本相同（580.105.08），S1/S3 在 139 的热缓存下每步约 0.229 s（第 4 节），可作计算时间的参考；【推断】139 上计算时间与 243 同量级，B 选项在 139 上会是取数受限。
- 主机已改为 241：241 上只有文件顺序（= seed 1 顺序）的吞吐实测（CL121）；**种子 2 自身顺序（根内随机读）在 241 NVMe 上的读盘与吞吐本任务没有测**（CL119 的 241 读盘也只测了物理顺序）。

## 6. rev12、正式 job、正式工具与测试结果

- **rev12**（`rev12\`，`REV12_CHANGES_FROM_REV11.md`、`DIFF_rev11_to_rev12.diff`）：只加 `cpu_numerics_env`；改 4 个入口文件（entry_config、entry_determinism、entry_launcher、train_entry）。null 时与 rev11 逐字相同（不读不改环境变量、不调用 get_cpu_capability、运行记录与启动记录结构同 rev11，只多 values 中的一个键）；对象时启动器写入子进程环境，入口在导入 torch 前核对环境、导入后核对能力，不一致 → 退出码 2（预占前，无写入），实际值写进运行记录 `import_report.cpu_numerics_env`。测试：rev10 原套件 + rev11 新测试 + rev12 新测试 **677 项 OK，跳过 12**（`test_results\rev12_full_run2.txt`）；钉子测试照 CL117 D05 只扩充名单 3 处。实测：本地 torch 2.8.0 在 default 下报告 `NO AVX`（D12）。rev12 没有在服务器上运行。
- **不依赖账本的正式 job**（`formal_139\job_formal_local.py`，`CHANGES_job_formal_local.md`、`DIFF_job_formal_to_job_formal_local.diff`）：账本读取换成入口本地预算的只读预检与运行后读数；结算核对换成 `LOCAL_SETTLED`；numpy 核对随 D2（相等保留原核对；不等则核对 shuffle 前状态 = `np.random.seed(data_order_seed)` 的状态，job 内不用 numpy 计算，测试中与 numpy 及 139 日志一致）；入口版本由 payload 的 `entry_revision` 决定；其余核对全部保留。
- **正式工具**（`formal_139\`，只准备，不运行）：
  - `make_formal_payload_139.py`：必填 `--data-order-seed`、`--cpu-numerics-env`、`--gpu-bus`，另加入口要求的 `--first-seed-lineage-sha256`（D13）；任一缺失或不合法即拒绝。种子固定 20261007，run 名 `formal-s20261007-v1`。目标目录（提议）：部署 `/mnt/wd/thsxw/unitraj_av2_v1/code/task_CL123_formal_s20261007`，写域 `/mnt/wd/thsxw/unitraj_av2_v1/runtime/task_CL123_formal_s20261007`。配额 4,294,967,296 B（依据：seed 1 正式运行预占）；下限 150,000,000,000 B（依据：CL118 在同一 /mnt/wd 的下限）。`frozen_roots.json` 的生成函数在 243 路径下逐字节复现 CL107 的 `8eeb9cdb…`。
  - `run_formal_139.py`（CL118 写法：一次 SSH、一次性 evidence 目录；`EXPECTED_START_SHA = None`，批准前拒绝）与远端 `start_139.sh`（由生成器产出）：先 nvidia-smi；目标目录已存在 / GPU 不空闲或 bus 不符 / 剩余空间低于下限（以及 剩余−配额 低于下限）→ STOP；核对 verify.txt 40/40 OK 与 40 个文件大小+mtime（= `evidence\h5_stat_139.txt`）、20 个 file_list.pkl 的 SHA、冻结 manifest 源的 SHA；部署后核对代码与 payload 的 SHA；`nohup setsid` 启动 job；打印 PID、10 秒后的进程列表和 STATUS；每个可能读 stdin 的子命令都加 `< /dev/null`。
  - `run_formal_status_139.py` + `status_139.sh`（只读，SHA 写死 0af66c54…）。
  - 本地测试（`test_results\formal_139_tests_run3.txt`）：**15 项 OK**。用假 ssh（本地 `bash -s` 从 stdin 读脚本）与会先读完全部 stdin 的假 nvidia-smi/df/ps/python：远端脚本跑到 `=== end` 并启动（假）job；反向对照——去掉一处 `< /dev/null` 后脚本丢失后半段、到不了结束标记；三项裁定（及 lineage SHA）缺任一项或不合法时拒绝（7 种不合法值）；目标目录已存在、GPU 忙（显存 5000 MiB / 有计算进程 / bus 不符）、空间不足（低于下限 / 减配额后低于下限）、verify.txt 不是 40/40 都在任何写入前 STOP；runner 在 `EXPECTED_START_SHA` 为 None 或与脚本不符时拒绝，写入后 evidence 目录不可复用；job 的无 numpy 状态计算与 numpy、与 139 日志一致，D2 两个分支各有通过与拒绝。测试中的脚本与真实脚本控制流相同，只替换了路径头与数据块（H5 stat 行、file_list SHA、冻结 manifest SHA），断言其余行一致（`test_body_is_the_real_body_but_for_its_data_blocks`）。早先两轮（run1、run2）的失败原因：测试夹具缺 `code/` 父目录、Git Bash `sha256sum` 输出格式（D13），均已处理。
- 其他复制改动的文件与原件的差异：`tools\DIFF_tools_from_originals.diff`（diag_init_v2：只加两行输出；make_sandbox_scripts_139；bench_139；speed_139）。

## 7. 需要用户裁定的事项（选项、代价与实测依据；我的倾向单独标出）

### 7.1 D2：种子 2 共用 seed 1 的数据顺序（data_order_seed = 20261006）还是各自顺序（= 20261007）

| 选项 | 139 上的实测（B1，高负载下） | 研究含义 |
|---|---|---|
| A 共用顺序 | 根 0001 的读取是文件顺序：4 进程 101.3 样本/s | 三个种子的数据顺序完全相同（S5 诊断：manifest 与 seed 1 逐字节相同），种子只改变模型初始化等其他随机源（初始权重 `af7e8bbc…` ≠ `85e6b420…`）；"跨种子差异"不包含数据顺序带来的差异 |
| B 各自顺序 | 根内随机读：4 进程 41.8 样本/s（约为 A 的 41%） | 种子同时改变初始化与根内样本顺序（S4 诊断：根 0001 前 15,744 行与 seed 1 0/15,744 位置相同）；数据已按 seed 1 顺序重排（h5_trainorder），B 失去顺序读 |

- CL110 审查意见（`cl110_order_review\response_01\response.md` 第 79 行）：若 shuffle 由各训练种子驱动，后续种子会得到与重排所用不同的根内顺序，"连 A 方案也可能失去局部性"；应"冻结一个独立于模型随机性的数据顺序 manifest，或为每个种子的布局/顺序作出安排"，并"披露三种子实验到底改变了哪些随机性"。同文第 40–46 行：改变训练顺序会改变预测器，从而改变增益、oracle 余量乃至策略排序；同一预测器内的比较不受训练顺序混杂。
- 代价（【估计】，见 5.3）：在 139 上，按 B1 纯读盘界，100 个 epoch A 约 8.1 天、B 约 19.6 天（高负载下，未计计算）；B 接近 seed 1 的 `run_wait_s` 21 天。**主机已改为 241**：241 上 A 的实测为每步 0.151 s（CL121，100 epoch 约 1 天）；B 在 241 上没有实测，代价未知。
- **我的倾向（单独标明）**：主机改为 241 后，读盘代价不再是决定性因素（【推断】NVMe 上根内随机读的惩罚远小于机械盘，但需实测），D2 应主要按研究含义定。若希望"三种子"同时覆盖初始化与数据顺序的随机性，倾向 B，并按 CL110 意见在报告中写明三种子改变了哪些随机源；若只想比较初始化的影响、保持顺序固定，选 A 并照样披露。无论哪种，开跑前先在 241 上测一次种子 2 顺序的读盘/吞吐。

### 7.2 CPU 数值环境

| 选项 | 依据（实测） | 代价 |
|---|---|---|
| 不固定（null，rev11） | 139 不设变量即得到 243 的初始权重，S1 与 seed 1 前 123 步逐字节一致，S3 与 S1 一致 | 依赖"同型号 CPU + 同环境拷贝"；换主机时初始权重可能变化而无告警（241 即如此，只差 `pos_encoder.pe`） |
| 固定为某值（rev12，如 `{"ATEN_CPU_CAPABILITY": "avx512"}` 或 `avx2`） | 139 上 avx512 / avx2 / MKL_CBWR=COMPATIBLE 都得到 `85e6b420…`；`default` 会改变 58 个张量 | 需用 rev12（只在本地测过，正式前应先在 139 沙盒跑一次）；只能防"分派悄悄变化"，**不能**让 241 与 243 一致（`pos_encoder.pe` 的差异与分派无关） |
| 改为从带 SHA 的文件加载初始权重（本任务未实现） | 243 的 `85e6b420…` 文件已取回（`evidence\243_init\`）；种子 2 的初始权重可在 139/243 上生成并绑定 SHA | 需新的入口改动（rev13）与测试；跨主机最稳 |

- 主机改为 241 后的相关事实：241（Intel Core Ultra 7 270K Plus，torch 分派 AVX2）上**没有任何设置**得到 243/139 的初始权重；差别只在 `pos_encoder.pe`（147/2,688 个元素，最大 1.43e-6），且与 `ATEN_CPU_CAPABILITY`/`MKL_CBWR` 无关（W5、INIT_DIAG_CROSSHOST）。因此在 241 上"固定"只能锁定 241 自己的路径，不能与 243 对齐。
- **我的倾向（单独标明）**：在 241 上跑种子 2 时，若要求种子 2 的初始权重与 seed 1 走同一数值路径（`pos_encoder.pe` 与 243 一致），只能选"从带 SHA 的文件加载"（需另批入口改动；种子 2 的初始权重可在 243 或 139 上用同一代码生成，139 上 `af7e8bbc…` 已实测）；若接受 `pos_encoder.pe` 的微小差异，选"不固定"（rev11）即可，并在报告中披露。

### 7.3 主机与 GPU

- 139 只有一张卡：GPU0 `00000000:01:00.0`（驱动 580.105.08，与 243 相同）。本任务期间该卡自 10:43（服务器时钟）起被他人 `VLLM::EngineCore`（PID 3588573）占用 4–22 GB（D10）。seed-1 的 `decisions` 中 `wait.limit` = 86,400 s（等卡上限 24 h）、`run_wait_s` = 1,814,400 s（21 天，运行检查上限，不是强制结束）。
- 139 在测试时 loadavg 最高 518、IO 压力 some ≈ 92–99%（他人负载）；/home 98% 已用（本任务未写入）。
- 241：NVMe，读盘快一个数量级（CL119）。**用户已决定种子 2 改到 241。** 报告末节 #87（11:31）：/mnt/evo 可用 744,048,922,624 B，`/mnt/evo/thsxw` 占 41,409,775,652 B，`h5_trainorder` 下只有根 0001、0002 两个目录；GPU0 `00000000:02:00.0` 8,113 MiB、98%（他人 8 个 python 进程），GPU1 `00000000:04:00.0` 21 MiB、0%。241 上的 GPU 选择仍待裁定。243：seed 1 正在运行。

### 7.4 配额与下限

- 配额 4,294,967,296 B（= seed 1 预占）。【估计】100 个 epoch 的写入约 2.8 GB（100 个 checkpoint × 18.2 MB + 曝光/步记录/计时约 0.85 GB + manifest 0.14 GB），按 T8 一个 epoch 的文件大小外推。
- 下限 150,000,000,000 B（= CL118 下限）；/mnt/wd 当前可用 2,845,102,587,904 B（#88）。
- 主机改为 241 后：上述下限是 139 /mnt/wd 的值；241 /mnt/evo 上 CL117 用的是 50,000,000,000 B（CL116 守护阈值）。241 的配额与下限需重新裁定（可用 744 GB，数据 481 GB 尚未拷齐，见 7.3）。

### 7.5 其他必须裁定才能开跑的值

- `first_seed_lineage_sha256`：入口对种子 20261007 必填（"20261006 主链 RUN_LINEAGE 的 SHA"）。seed 1 仍在运行，RUN_LINEAGE 仍在增长：取 seed 1 结束后的最终文件，还是某个 epoch 时的快照，需要裁定（D04、D13）。
- `PYTHONHASHSEED`：工具按 seed 1"等于种子"的惯例填 `20261007`。
- `run_wait_s`（21 天）与 `others_on_card_policy`（continue_disclose）沿用 seed 1；若选 B 且在 139 上运行，【估计】的总时长可能接近或超过 21 天（5.3），需确认。
- 入口版本：null 默认 rev11；映射必须 rev12。

## 8. 139 上写入过的全部路径与总大小；无残留进程

最终读取 #88（服务器时钟 11:34:51，只读；原文 `evidence\final_139_state.txt`，含逐文件大小与路径）：

- 写入只发生在 `/mnt/wd/thsxw/cl123_sbx/` 之下（#3 创建）。共 **105 个文件、38 个目录，`du -sb` 130,889,668 B**（文件字节合计 130,734,020 B）：

| 目录 | 文件数 | 字节 | 内容 |
|---|---|---|---|
| `code_rev11/` | 20 | 3,634,646 | rev11 13 个入口文件（原样）+ seg_tool.py；`frozen/` 4 个；`configs/` S1、S3 各 1 个；`logs/` 空 |
| `tools/` | 3 | 9,121 | diag_init_v2.py、order_diag.py、param_sha_of_file.py |
| `payload/` | 5 | 1,015,808 | p_s1…p_s5_139.json（p_s2 未使用） |
| `runtime/s1/`、`runtime/s3/` | 16 + 16 | 27,695,396 + 27,695,384 | S1、S3 的运行根（checkpoint、run 记录、步记录、曝光、manifest、初始权重等）与 entry.stdout/stderr/pid |
| `diag/upload/` | 1 | 6,070,601 | 243 的初始权重文件副本 |
| `diag/init_01/` | 22 | 42,624,566 | 7 个变体与 file_243 的初始权重与 param_sha.json、各变体输出 |
| `diag/init_s20261007/` | 6 | 12,174,900 | 种子 20261007 的 entry、nocuda |
| `diag/order_01/` | 12 | 9,799,764 | s1_check、s4_order、s5_order 的 manifest、批下标、事件与输出 |
| `bench_01/` | 3 | 7,664 | bench_139.py、bench.out、bench.err |
| `speed_01/` | 1 | 6,170 | speed_139.py（四次运行全部跳过） |

- 没有删除任何东西；沙盒内容全部保留供审计。沙盒外没有写入（`/mnt/wd/thsxw` 下 `cl118_transfer` mtime 06:53、`unitraj_av2_v1` mtime 01:26，未变）；`/home` 未写入；没有复制任何 H5 或数据到沙盒；数据文件只做了读取、`fincore` 与只读描述符上的 `POSIX_FADV_DONTNEED`。
- **无残留进程**：#88 中本账号进程只有该次 SSH 的 `sshd` 与 `ps` 本身；匹配 `train_entry|entry_launcher|diag_init|order_diag|param_sha_of_file|bench_139|speed_139|seg_tool` 的进程：`none`。S1、S3 入口进程均已自行结束（退出码 0）。没有对他人进程发送任何信号。
- 本机：等卡循环（`tools\wait_gpu_loop.sh`）已停止，包括残留的 bash 进程（D16）。
- CL118 的 job 与文件未被触碰；243 只做了第三节列出的读取；241 上本执行者只做了第三节列出的读取（#8–#14、#74）。

## 9. 偏离与 DECISIONS 摘要

- S4、S5 未经入口运行（rev11 自身拒绝种子 20261007），改为不训练的诊断（D04、D08）。
- S2 未跑（W5 无设置得到 241 的初始权重，按 W7 条件）（D05）。
- B1 在高负载下测得，未等负载降低（D09）。
- B2：没有任何数据。开始时卡被他人占用，按规则等卡；手动查卡 #79–#83 间隔短于 10 分钟（只读）；其后因主机改为 241，用户决定放弃 B2，等卡循环已停止（D10、D16）。W8 的【估计】只能用 B1 的纯读盘界（5.3）。
- #86、#87（241）不是本执行者发出的（报告末节、D17）。
- rev12 启动器对缺失/pending 字段不拒绝、交给入口拒绝（D11）；`default` 映射保持 DEFAULT（D12）。
- 正式工具多一个必填输入 `first_seed_lineage_sha256`（D13）。
- 取回 241 与 139 的初始权重文件做元素级比较（D14，命令在允许范围内）。
- 其余见 `DECISIONS.md` D01–D17。

## 10. 未决事项

1. 第 7 节各项裁定（D2、CPU 数值环境、241 上的 GPU、配额与下限、first_seed_lineage_sha256、PYTHONHASHSEED、run_wait_s）。主机已由用户定为 241。
2. rev12 尚未在任何服务器上运行；若选"固定"，正式前应先在 241 沙盒用 rev12 跑一次 123 步分段。
3. 种子 2 的 123 步 loss 在 139 上没有实测（入口拒绝 server_test 下的种子 20261007）；如需在正式前看种子 2 的早期 loss，需另批（例如 formal 分支的短段或入口改动）。
4. `pos_encoder.pe` 在 241 与 243/139 之间的差异来源未定位（【推断】见 INIT_DIAG_CROSSHOST 第 5 节）。
5. 0.h5 的物理顺序与 seed 1 manifest 顺序有 73 个位置不同（15,699/15,772 相同），原因未查。
6. B2 未完成（用户决定放弃）；种子 2 顺序在 241 NVMe 上的读盘与训练吞吐没有实测。
7. `formal_139\` 的正式工具是按 139 写的（项目根 `/mnt/wd/…`、GPU `00000000:01:00.0`、下限 150 GB、H5 以 CL118 的 verify.txt 与 139 的 `h5_stat_139.txt` 为准）。改到 241 需要：241 的项目根与目标目录、GPU bus（`00000000:02:00.0` / `00000000:04:00.0`）、241 的下限、241 上完整的 20 个根（#87 时只有 0001、0002）及其校验记录；`job_formal_local.py` 与 rev12 本身与主机无关，可沿用。
8. 241 上的 20 个根尚未拷齐（#87：`h5_trainorder` 只有 0001、0002 两个目录），开跑前需另行传输并校验。

## 241 空间与 GPU 现状

用户补充授权（不改变 CL123 其他任何步骤）：经 `sandbox_tool\sandbox_ssh.py`（SHA256 `08732c4b995fd06791199570d1cd726df3f0ef6c9ce57bc45c9867dc03e7bc9a`，执行前已核）对 10.4.42.241 只读执行一次以下命令：

```
date -Is; nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total,utilization.gpu --format=csv; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv; lsblk -d -o NAME,ROTA,SIZE,MODEL; df -B1 /mnt/evo /home; du -sb /mnt/evo/thsxw; ls -la /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/
```

### 第 1 次（#86）：连接失败

包装器输出原文：

```
ssh: connect to host 10.4.42.241 port 22: Connection timed out

[sandbox_ssh] #86 host=10.4.42.241 rc=255 log=0086_10.4.42.241
[sandbox_ssh] rc=255: connection failed (VPN down or host unreachable?) - check VPN, do not loop retries
```

- `start` 2026-11-10T11:29:16+08:00，`end` 11:29:32，`rc` 255，stdout 0 字节，没有读到任何内容。前一条日志 #85（10.4.42.139，11:26:27）也是 `rc` 255。
- 未自行重试；用户重连 VPN 后批准"再跑一次"。

### 第 2 次（#87）：成功

- 同一命令（`request_sha256` `0d840c01…`，与 #86 相同），`start` 2026-11-10T11:31:04+08:00，`end` 11:31:06，`rc` 0，stderr 0 字节，`stdout_sha256` `9bf16d1a13e3e6159bf1f8f60679e214c5c7a51bf57db70963086b8081827724`。

stdout 原文：

```
2026-11-10T11:31:05+08:00
index, pci.bus_id, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, 00000000:02:00.0, 8113 MiB, 32607 MiB, 98 %
1, 00000000:04:00.0, 21 MiB, 32607 MiB, 0 %
gpu_uuid, pid, process_name, used_gpu_memory [MiB]
GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 1642265, /home/user/hw4-work/.venv/bin/python, 1006 MiB
GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 1642266, /home/user/hw4-work/.venv/bin/python, 1006 MiB
GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 1642262, /home/user/hw4-work/.venv/bin/python, 1006 MiB
GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 1642267, /home/user/hw4-work/.venv/bin/python, 1006 MiB
GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 1642268, /home/user/hw4-work/.venv/bin/python, 1006 MiB
GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 1642263, /home/user/hw4-work/.venv/bin/python, 1006 MiB
GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 1642269, /home/user/hw4-work/.venv/bin/python, 1006 MiB
GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 1642264, /home/user/hw4-work/.venv/bin/python, 1006 MiB
NAME    ROTA   SIZE MODEL
loop0      0     4K 
loop1      0  63.8M 
loop2      0    74M 
loop3      0  66.8M 
loop4      0    74M 
loop6      0 424.6M 
loop7      0  66.8M 
loop8      0  60.6M 
loop9      0 614.5M 
loop10     0   4.9M 
loop11     0 505.1M 
loop12     0 531.5M 
loop13     0   402M 
loop14     0   616M 
loop15     0 424.4M 
loop16     0  11.6M 
loop17     0  91.7M 
loop18     0  50.3M 
loop19     0   828K 
loop20     0  44.7M 
loop21     0   500K 
loop22     0 615.3M 
loop23     0 262.3M 
loop24     0    12M 
loop25     0 283.8M 
loop26     0  32.5M 
loop27     0  60.7M 
sda        1   5.5T TOSHIBA HDWG760UZSVA
sdb        1   7.3T ST8000VN002-2ZM188
nvme0n1    0   1.8T CT2000T710SSD8
nvme1n1    0   1.8T Samsung SSD 970 EVO Plus 2TB
Filesystem         1B-blocks          Used     Available Use% Mounted on
/dev/nvme1n1p1 1967846068224 1203776393216  744048922624  62% /mnt/evo
/dev/sdb1      7937302376448 2289664307200 5567605673984  30% /home
41409775652	/mnt/evo/thsxw
total 16
drwxr-xr-x 4 thsxw users 4096 Nov  9 23:50 .
drwxr-xr-x 3 thsxw users 4096 Nov  9 23:42 ..
drwxr-xr-x 2 thsxw users 4096 Nov  6 23:22 train-s02-batch-0001-autobot-full
drwxr-xr-x 2 thsxw users 4096 Nov 10 00:22 train-s02-batch-0002-autobot-full
```

### 证据副本

`evidence\241_space\attempt_01_n86\` 与 `evidence\241_space\attempt_02_n87\`（各含 `request.txt`、`stdout.txt`、`stderr.txt`、`meta.json`，与 `sandbox_log\0086_*`、`0087_*` 相同）：

| 文件 | SHA256 |
|---|---|
| attempt_01_n86\meta.json | `5443bfdf815b49ad6dbf570f3642f22ee7126828c38dc9ba5cccfbccfa957027` |
| attempt_01_n86\request.txt | `0d840c01cbeba88c73d6d2947962f44981befd617d3a8ca6de89165a6610f0aa` |
| attempt_01_n86\stderr.txt | `bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8` |
| attempt_01_n86\stdout.txt | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`（空） |
| attempt_02_n87\meta.json | `7e6609f2c49dc77b7021c66eb3fdc75263eda4d29f0e00f24b344827310cd9a3` |
| attempt_02_n87\request.txt | `0d840c01cbeba88c73d6d2947962f44981befd617d3a8ca6de89165a6610f0aa` |
| attempt_02_n87\stderr.txt | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`（空） |
| attempt_02_n87\stdout.txt | `9bf16d1a13e3e6159bf1f8f60679e214c5c7a51bf57db70963086b8081827724` |
