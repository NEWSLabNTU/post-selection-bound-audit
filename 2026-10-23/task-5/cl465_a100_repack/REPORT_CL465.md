# REPORT_CL465：142 上无损重新打包、双卡并行试跑、其余批次中转（含补充 01）

- 派发：`T5\cl465_a100_repack\PROMPT_CL465_a100_repack_and_transfer.md`，SHA `cc92c153…7e84e3`；补充 01：`PROMPT_CL465_SUPPLEMENT_01.md`，SHA `0e0beab0…b27c`。两份都在开工时核对过，一致。
- 时间：2026-11-21 17:36–18:18（UTC+08:00，本机时钟；243 的时钟慢约 3 分钟）。
- 未使用 workflow skill、子代理或多代理编排。
- 远程访问：
  - 142 只用密钥登录，经 `remote\ssh142.py`（沿用 CL464 的包装：拒绝 sudo/kill/docker，rm 只限 `/home/thsxw/cl464/`、`/tmp3/thsxw_wf/`）。本任务的编号为 #1–#13，日志在 `remote\ssh142_log\`。
  - 243 只读，经 `ssh_log.py`（#1126、#1129、#1158 及 r2）。读取数据一律用 `nice -n 19 ionice -c2 -n7`。
- 写入范围：142 上只写了 `/tmp3/thsxw_wf/`（data、repack、pilot2、tools、xfer），没有写 `/home/thsxw/cl464/`，也没有加装任何包（包清单仍与 241 逐行相同）。243 上没有写任何东西。没有 kill，没有用 sudo，没有碰 VPN。
- 241:22 可达性：开始 17:36:03、中间 18:00:04、结束 18:17:40，三次都可达（`raw\vpn_check_*.txt`）。
- 试跑种子用 1 和 2。**`/tmp3/thsxw_wf/pilot2/` 下的试跑产物只用于测量，不属于任何正式结果。**

## 结论

- **重新打包：** 用 h5py 自带的 `lzf`，每个非标量数据集一个块（即一个样本），标量数据集保持连续存放。第 0001 批 23,854,441,378 B → 3,339,282,543 B，压缩比 **7.14**，用时 375 s。逐数据集按字节比较：15,772 个组、346,984 个数据集、23,715,111,650 字节逻辑数据，**差异 0**。数据集名、dtype、shape、属性、组顺序都相同。用 `WayformerDataset` 读前 1,000 个样本，22 个字段全部相等。另有一个旁证：从重新打包文件训练 300 步（种子 1，GPU 1，fp32）得到的 checkpoint 与 CL464 从原文件训练的 checkpoint **字节相同**（SHA 都是 `54fa0987…`），loss 序列也相同（44,816.0078 → 99.8882）。lzf 的压缩比已经足以把全部数据放进页缓存，所以没有再试 gzip。
- **补充 01 的 bf16 配置触发了停止条件，已停下，等裁定：**
  - C1（`bf16-mixed`，batch 128）在第 0 步报错：`TypeError: Got unsupported ScalarType BFloat16`。出错位置在 **Wayformer 模型代码 `wayformer.py:156`**：`np.isnan(out_dists.detach().cpu().numpy())`。autocast 下 `out_dists` 是 bf16，numpy 不支持这种类型。要跑通就得改模型代码，这正是派发规定的停止情形，所以没有改，也没有绕过。
  - C2（`bf16-mixed`，batch 256）在走到同一行之前就在第 0 步的注意力 softmax 处 OOM：PyTorch 已分配 36.99 GiB，又申请 8.95 GiB，卡上总共 39.49 GiB。所以无论那一行改不改，batch 256 都放不下 38 GiB 的门限。
  - 因此 2a 没有测出可用的 bf16 结果，2b 也就没有"最快的 bf16 配置"可用。为了让第 3 项有实测依据，我按原派发第 2 项的设置（fp32 `32-true`、matmul `medium`、batch 128、4 个 worker，与 CL464 和 241 AutoBot 正式入口一致，不改任何代码）从重新打包文件做了双卡同时试跑。
- **双卡同时跑**（fp32，batch 128，4 个 worker，17:59:35–18:02:22）：
  - GPU 1（种子 1）：每步均值 **0.510 s**（计算 0.396 s + 等数据 0.114 s；中位数 0.473 s）。
  - GPU 0 的 MIG 实例（种子 2）：每步均值 **0.505 s**（计算 0.405 s + 等数据 0.100 s；中位数 0.477 s）。
  - 等数据超过 0.5 s 的步数：两边各 2 步，合计约 4.5 s，都发生在 epoch 开头（worker 重启）。
  - 显存峰值两边都是 27,923,547,136 B（allocated），`nvidia-smi` 分别为 33,067 MiB 和 33,020 MiB。loss 与梯度范数全部有限。
- **全部 20 批打包后的大小、页缓存、三颗种子的总墙钟：**
  - 打包后约 1,067,539,137,560 / 7.144 ≈ **149.4 GB**，小于当前可用的 504,877,563,904 B（约 505 GB），**能整份放进页缓存**。
  - 两颗种子并行时，每颗约 827,250 步 × 0.510 s ≈ **117 小时**。
  - 第三颗随后单独跑，按 CL464 单卡 0.483 s/步约 111 小时。三颗总墙钟约 117 + 111 ≈ **228 小时（约 9.5 天）**；如果第三颗也按 0.510 s/步算，约 234 小时。
  - 距离"每颗约 2 天"差很远。2 天要求每步 ≤ 0.209 s，而 fp32 的纯计算就要约 0.40 s/步。
- **已传到 142 并按回执核过的批次：** 0001（CL464）、**0002、0003**（本任务）。0002、0003 的回执里没有单独的 `0.h5` 摘要，所以按回执的 `manifest_sha256` 核对：这是 CL447 对整个产物目录（含 `0.h5` 全部字节）算出的摘要，在 142 上用同一定义重算后与回执一致。回执里那 4 个文件的单独摘要也一致。**未传、待下一任务：0004–0020**（截至 18:07，CL447 正在建 0004、0005，0006–0020 排队，都还没有回执）。
- **推荐配置**（只在不改模型代码的范围内）：精度 `32-true` + `float32_matmul_precision='medium'`（TF32 开），batch 128，4 个 worker，数据读 lzf 重新打包文件。一颗种子约 **117 小时**（两颗并行时）。要接近 2 天/颗必须改精度，而 bf16 需要先裁定 `wayformer.py:156` 这一行（见第 3 节）。

## 1. 重新打包第 0001 批

- 原文件结构（`raw\e2_inspect.txt`）：15,772 个组（按名字排序迭代；没有开启链接创建顺序跟踪），每组 22 个数据集，全部是连续存放、不压缩。主要体积来自 `map_polylines`，每个 float32 (384,30,29)，1,336,320 B。
- 脚本：`remote\repack_h5.py`（142 上 SHA `cea427f3…`）。按原顺序逐组复制，组和数据集的属性原样复制。非标量数据集用 `chunks=原 shape` + `compression='lzf'`；110,404 个标量数据集 HDF5 无法分块，保持连续存放。输出 `/tmp3/thsxw_wf/repack/lzf/train-s02-batch-0001-wayformer-full-a2/0.h5`（SHA `71385a5b…`）。`file_list.pkl` 原样复制（`c19fa662…`，与回执一致）。原文件没有改动（重新打包后 SHA 仍为 `a60b7cca…`）。
- 校验脚本：`remote\verify_repack.py`（`e091cd6c…`）。逐项比较根、组、数据集的属性，组名与顺序，数据集名与顺序，dtype，shape，以及每个数据集数据的 `tobytes()`（字节相等即逐元素相等，NaN 也算相等）；浮点数组另外用 `np.array_equal(equal_nan=True)` 再比一次。结果：`differences: 0`，用时 370.5 s。
- 数据集类比较：`remote\ds_compare.py`（`55cca927…`）。用 route 方式导入 `WayformerDataset`，两份数据各建一次（`np.random.seed(1)`），确认键顺序相同，再比较前 1,000 个 `__getitem__` 记录的 22 个字段（类型、shape、字节）：差异 0（`raw\e4_dscompare.txt`）。
- 记录：新文件 3,339,282,543 B；压缩比 7.1436；重新打包 375.2 s（约 63.6 MB/s，单进程）。输出见 `raw\e3_run_lzf.txt`。机器当时的 load average 是 52–55。
- 外推：20 批单进程重新打包约 1.0675 TB ÷ 63.6 MB/s ≈ 4.7 h，校验再加约 4.6 h；可以按批并行。

## 2. 试跑

驱动 `remote\pilot_wf2.py`（142 上 SHA `9b958a58…`），由 CL464 的 `pilot_wf.py` 改出，只增加了几个参数：`--precision`、`--batch`（写入 `method.train_batch_size`，计划 :319、:414 规定启动前锁定）、`--workers`；另加每步预裁剪的梯度范数及其是否有限，以及等数据超过 0.5 s 的统计。其余与 CL464 相同：route 导入、确定性、TF32 由 `medium` 打开、不传验证集。

### 2a. 单卡比较（GPU 1，从 lzf 文件读，8 个 worker）——停在停止条件上

| 编号 | 结果 | 证据 |
|---|---|---|
| C1 `bf16-mixed` / 128 | 第 0 步 `TypeError: Got unsupported ScalarType BFloat16`，出自 `wayformer.py:156` 的 `np.isnan(out_dists.detach().cpu().numpy())`；0 步完成。出错前 `nvidia-smi` 最高 19,491 MiB | `raw\e5_c1_traceback.txt`、`raw\pilot2\run_2a.log` |
| C2 `bf16-mixed` / 256 | 第 0 步在 `wayformer_utils.py:255` 的 `attn.softmax` 处 OOM（已分配 36.99 GiB，再申请 8.95 GiB，总量 39.49 GiB）；0 步完成 | 同上 |

C1、C2 结束时存下的 checkpoint（`1b3f868d…`，两者相同）是 0 步时的初始状态，没有意义。worker 16 档没有试，因为两个配置都没跑到能看出等数据情况的地步。

### 2b. 双卡同时跑（fp32 / batch 128 / 4 个 worker，按原派发第 2 项）

| | D1：GPU 1，种子 1 | D2：GPU 0 MIG，种子 2 |
|---|---|---|
| `max_memory_allocated` / reserved | 27,923,547,136 / 34,078,720,000 B | 27,923,547,136 / 34,078,720,000 B |
| `nvidia-smi` 峰值 | 33,067 MiB | 33,020 MiB |
| 去掉前 20 步后的每步均值（中位数） | **0.510 s**（0.473） | **0.505 s**（0.477） |
| 其中计算 / 等数据 | 0.396 / 0.114 s | 0.405 / 0.100 s |
| 等数据 > 0.5 s 的步数及合计 | 2 步，4.47 s | 2 步，4.45 s |
| loss / 梯度 | 全部有限；44,816.0 → 99.89 | 全部有限；38,036.1 → 138.85 |
| GPU 利用率均值 | 69.2% | MIG 下为 N/A |
| checkpoint | `54fa0987…`（与 CL464 GPU 1 种子 1 从原文件训练的结果**字节相同**） | `deea2b62…` |

- 机器负载（`raw\pilot2\monitor_dual.log`，每 30 s 一次 `uptime` 加 `top -b -n 1` 前 20 行）：load average 在 9.1–17.0 之间。其他用户：aeon 的 `git` 进程一度占 552% CPU，gnome-shell（allen08…）约 10%，其余是 root 的 kube 和 containerd。我们 8 个 `pt_data_worker` 各占约 95–130% CPU，说明数据 worker 主要在算（lzf 解压加 h5py 对象开销）。对比：17:41 重新打包时 load 是 52–55，`raw\e3_run_lzf.txt`。
- 当时数据完全在页缓存中（`fincore` 显示 3.1G/3.1G）。
- 原始数据：`raw\pilot2\run_D1_*`、`run_D2_*`（`summary.json`、`steps.jsonl`、`nvidia_smi_samples.csv`、`events.jsonl`），汇总见 `raw\e6_dual_summary.txt`。

## 3. 外推（按 2b 实测）

- 打包后总量：1,067,539,137,560 B ÷ 7.1436 ≈ 149.4 GB，小于 `free -b` 的 available 504,877,563,904 B（18:03 读，`raw\pilot2\ckpt_sha_and_free.txt`），能整份放进页缓存。第一遍冷读约 149.4 GB ÷ 256 MB/s ≈ 10 分钟，之后按缓存命中计。前提是其他用户不占用大量页缓存，这一点不在我们的控制之内。
- 一颗种子（两颗并行时）：150 × 5,515 = 827,250 步，× 0.510 s ≈ 421,900 s ≈ **117.2 h**（MIG 那张卡 × 0.505 s ≈ 116.1 h）。epoch 切换造成的卡顿约 2.2 s × 150 ≈ 5.5 分钟，可以忽略。
- 三颗种子总墙钟（两颗并行，第三颗随后单卡）：117.2 h + 827,250 × 0.483 s（CL464 单卡）≈ 117.2 + 111.0 ≈ **228 h（约 9.5 天）**；保守按 0.510 s 算为 117.2 + 117.2 ≈ 234 h。
- **离 2 天/颗明显还远。** 我看到的瓶颈和还能用的工程手段如下，**都没有执行，都要先裁定**：
  1. **计算（主瓶颈）**：fp32/TF32 每步纯计算约 0.40 s，单这一项就是 2 天目标（0.209 s）的约 2 倍。
     - bf16 被 `wayformer.py:156` 那一行挡住；batch 256 在 40 GB 卡上放不下。
     - 可选一：裁定是否允许对这一行做最小改动（在 `.numpy()` 前转成 float32，只影响这条 NaN 检查），之后再测 C1。
     - 可选二：`16-mixed`（fp16 + GradScaler）。numpy 支持 float16，可能不用改代码就能通过这一行，但没有测过，而且有溢出风险；补充 01 没有列这个选项，所以没有自行试。
  2. **数据加载**：等数据约 0.10–0.11 s/步，worker CPU 占满。把 worker 加到 8 估计可以基本消掉这部分（未测），每步降到约 0.40 s，一颗约 92 h。
  3. **CPU 争用**：其他用户的负载变化很大（load 9–55）。重负载时 worker 会跟不上（CL464 的 GPU 1 那次就是这样）。
  4. **确定性设置**：沿用 AutoBot 正式入口的严格确定性（`deterministic=True`、`benchmark=False`），可能有一定开销，未测。它是正式入口设置，改动需要裁定。
  5. 每步还有一次强制同步：`wayformer.py:156` 把 `out_dists` 拷到 CPU，属于模型代码，不动。

## 4. 其余批次中转

- 方法：`remote\xfer_batch.sh`（由 CL464 的 `xfer_0001.sh` 参数化而来：每块 1 GiB、zstd -3、可续传、逐块两端 SHA；远端命令包在 `bash -c` 里），由 `remote\xfer_queue.sh` 依次执行。
- 核对：`remote\manifest142.py`（`8876db2a…`）按 CL447 `d_parent.py:32` 的定义（相对路径 + NUL + 字节，按路径排序）重算整个产物目录的 manifest，同时给出各文件的 SHA。先用第 0001 批验证这个方法，重算得到 `68d5506b…`，与回执一致（`raw\e1_manifest0001.txt`）。
- 过程：第一个队列在 0002 完成后就退出了，因为循环里的 ssh 吃掉了队列文件的 stdin，0003 没有开始。给每批加上 `< /dev/null` 后，0003 单独重跑。没有块失败。

| 批 | 原始字节 | 压缩后 | 比值 | 墙钟 / 速度 | 回执 manifest | 142 重算 | 4 个文件摘要 | 142 上 `0.h5` SHA |
|---|---|---|---|---|---|---|---|---|
| 0001 | 23,854,441,378 | 1,508,517,223 | 15.81 | 361 s（CL464） | `68d5506b…` | 一致 | 一致 | `a60b7cca…`（= 回执） |
| 0002 | 56,403,701,464 | 3,741,789,056 | 15.07 | 1,019 s / 55.4 MB/s | `a919a83d…` | **一致** | 一致 | `95ef250f…` |
| 0003 | 56,255,469,603 | 3,785,625,641 | 14.86 | 909 s / 61.9 MB/s | `90353864…` | **一致** | 一致 | `1c171627…` |

- 位置：`/tmp3/thsxw_wf/data/<product>/`。按指示，这些原文件没有重新打包。
- **留给下一任务的清单**：train-s02-batch-0004 至 0020，共 17 批。截至 18:07（243 时钟），0004、0005 正在构建（产物目录已有，还没有 `BATCH_RECEIPT.json`），0006–0020 排队（`raw\r3_cl447_progress.txt`）。CL447 的驱动（PID 3994125）在运行。传输时 243 的 load 是 46–58，主要不是我们造成的：我们的读取都是 nice 19 / ionice c2 n7。

## 文件

- `remote\`：`ssh142.py`、`ssh142_log\`、`known_hosts_142`、`manifest142.py`、`repack_h5.py`、`verify_repack.py`、`ds_compare.py`、`pilot_wf2.py`、`xfer_batch.sh`、`xfer_queue.sh`、`queue_1.txt`、`queue_2.txt`；142 上执行的脚本 `s_e1_manifest0001.sh`–`s_e6_dual.sh`、`s_up_pilot2.sh`；243 上的只读脚本 `s_r1_receipts.sh`、`s_r2_keys.sh`
- `raw\`：`vpn_check_*.txt`、`r1_receipts.txt`、`r2_receipt_keys_0002.txt`、`r3_cl447_progress.txt`、`e1_manifest0001.txt`、`e2_inspect.txt`、`e3_run_lzf.txt`、`e4_dscompare.txt`、`e5_c1_traceback.txt`、`e6_dual_summary.txt`、`xfer_queue_1.log`、`xfer_queue_2.log`、`xfer_<product>\`（ledger、逐块记录、`manifest_142.json`）、`pilot2\`（2a 与 2b 的日志、监控、步表，不含 checkpoint；checkpoint 的 SHA 和 `free` 输出在 `ckpt_sha_and_free.txt`）
