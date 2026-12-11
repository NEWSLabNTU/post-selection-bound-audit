# CL153：种子 3 第 3 次状态读取（证据序号 4）

- **PROMPT**：`..\cl153_seed3_status_read_03\PROMPT_CL153_seed3_status_read_03.md`，SHA256 实测 `f9460e46…f5`，与用户给的值一致。
- **序号为什么是 4**：
  - 按 PROMPT 用 `run_formal_status_241.py 3` 运行时，runner 在发 SSH 之前就退出了（`FileExistsError`）。原因是 `evidence\status_03\` 已经存在：那里是 2026-11-12 20:11 的一次读取，rc=255、没有结束标记，不是本任务做的。
  - 这次没有改动那个目录。用户在聊天中同意改用 K=4，所以本次证据写到 `evidence\status_04\`，报告就是本文件。
- **读取方式**：
  - 先核对 `status_241.sh` 的 SHA 为 `13aa68ef…e8d`，与 runner 中写死的值一致；runner SHA `1db5cfbb…7e87`。代码没有任何改动。
  - `run_formal_status_241.py 4` 只连了 1 次 SSH，rc=0，有结束标记。
  - 本机 14:37:59 发起，14:38:13 结束；远端读取时刻 **2026-11-13 14:38:00**（+08:00）。
  - 远端第一条命令是 `nvidia-smi`。
- **只读范围**：没有写入 241 上的任何文件，没有向任何进程发信号，没有操作 GPU1 和 243。

## 1. 进程与 terminal.json

- job **1086080**（Ss，elapsed 2-04:07:16）在运行；entry **1086229**（Rsl，elapsed 2-04:07:16）在运行。
- 另有 4 个 DataLoader worker：3798939–3798942，elapsed 04:26。
- `terminal.json`：**不存在**。

## 2. 当前位置

| epoch | batch_idx | global_step（= 步记录行数） |
|---|---|---|
| **76** | **734** | **414,360** |

## 3. 与第 2 次读取比较

第 2 次读取的时刻是 2026-11-11 18:01:50，当时 global_step 为 75,287。

| 间隔 | 完成步数 | 平均每步 | steps/s |
|---|---|---|---|
| 160,570 s（44 小时 36 分 10 秒） | 339,073 | **0.4736 s** | **2.112** |

samples/s 按每步 128 个样本计算（取步记录中的 `indices_count`），为 270.3。

## 4. 剩余与结束时刻【推算】

- **剩余步数**：551,500 − 414,360 = **137,140 步**。
- **算法**：剩余步数 × 第 3 节的平均每步时间 0.4736 s，约 64,950 s ≈ 18.0 小时，从 14:38:00 往后加。
- **推算结束时刻：约 2026-11-14 08:40**（+08:00）。

这是用过去 44.6 小时的平均速度做的推算，没有计入速度的变化。

## 5. checkpoint 与 lineage

- **checkpoint**：状态脚本的文件列表只显示按路径排序后的最后 40 个文件。
  - 列表中能看到 32 个 checkpoint：`epoch=044` 到 `epoch=075`，每个都是 18,228,519 B。
  - **总个数这次读不到**，因为更早的 checkpoint 不在这 40 个里。
  - 列表中最新的是 **`epoch=075-b64f61b32ff894cdf.ckpt`，18,228,519 B**。
- **RUN_LINEAGE.jsonl**：
  - 行数 **76**；
  - SHA256 **`ae4b8b01d032a2b6ef1cd805ec71b1e86c55b63553983ce895646ceae0c2b2af`**；
  - **字节数这次读不到**，原因同上：它的列表行不在最后 40 个文件里。

## 6. stderr

- 本次 SSH 的 stderr：**0 行**。
- 远端的 `job.err` 尾部为空，状态输出里没有 `error` 或 `Traceback`。

## 7. 两张卡（14:38:00）

```
0, 00000000:02:00.0, 17673 MiB, 32607 MiB, 97 %
1, 00000000:04:00.0, 19 MiB, 32607 MiB, 0 %
```

- **GPU0**：
  - 种子 3 的 entry 1086229 占 10,258 MiB。
  - 另有 **1 个其他进程**：3779434，7,382 MiB，路径 `/home/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python`。它的属主这次没有读。
  - job 从启动起累计记录到 2,777 个不同的他人进程（`others_on_card distinct=2777`）。本进程的显存采样共 37,003 次，峰值 10,258 MiB。
- **GPU1**：19 MiB，利用率 0%，没有计算进程。

## 证据

`evidence\status_04\`：`run_record.json`、`stdout.txt`、`stderr.txt`（空）。PROMPT 规定本机只写证据和报告，所以没有另建 SHA 清单文件，SHA 在回复中给出。
