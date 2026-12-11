# PROMPT CL214：种子 1（243）正式运行 v3 第 8 次状态读取

用户已于 2026-11-15 15:12（+08:00）批准本次读取。原话："现在可以批准一次seed1的状态读取。"

## 0. 范围

- 只读。工具与第 7 次（CL184）完全相同，不改任何代码，不新增功能。
- 工作目录：`D:\Codex\2026-10-23\task-5\cl107_formal_v3\`
- 证据写到：`evidence\formal\status_read_08\attempt_01\`；报告写到：`evidence\formal\status_read_08\STATUS_READ_08_REPORT_FORMAL.md`。runner 固定会在 `evidence\local_scan\` 写一份本机扫描文件，这一处也允许。除这三处外，本机不写任何文件。
- 243 上只发一次 SSH（runner 自己发的那一次）。不登录交互终端，不向任何已存在的终端发送输入，不终止、不修改任何进程（包括 job 3510470、训练进程 3510478、账本守护进程 2830719、其他账号的一切进程）。
- 不碰 241、139。

## 1. 先核 SHA（任何一项不符即停下报告）

| 文件 | 应为 |
|---|---|
| `run_formal_v3_status.py` | `840e471048be3c7b7c62204fbfa1d14f77a1e484b027c6942cfcc2f2fc025767` |
| `remote_formal_v3_status.py` | `b714c7f652eeb284963a1e51117c91a96510c789a73ebded18ba631a89f00026` |
| `runner_common_cl98.py`（runner 实际 import 的那份） | `651a01377a6fa9b584f564a1fcefbcf8d6ce5c83481d07f80c04d11949bf8303` |
| `FINAL_SHA_CL107.txt` | `901eaa65c469a0c256c96f7b470e990a97bbc78077a7f592286a19be4163045d` |
| `evidence\formal\status_read_07\attempt_01\PAYLOAD.json` | `37b1d3f390a069667a0d6b0a1fe8facbcd25d0e539695fcfce300fdbbbf832f4` |
| `evidence\formal\status_read_07\STATUS_READ_07_REPORT_FORMAL.md` | `0dc762db642d6acf56d20e5af36be86026bfa1e1e40382225b57bdbafb7c2c4f` |

## 2. 生成 payload，交用户核对（此步不发 SSH）

1. 运行 `python run_formal_v3_status.py 8 "批准 CL107：正式运行 v3 第 8 次状态读取"`（不带 `--confirmed`），得到 stdin SHA-256。
2. 把本次 `payload_fields` 与第 7 次的逐字段比较。**唯一允许的差异是 `read_no` 7 → 8。** 出现任何其他差异（含 `remote_script_sha256`、`ledger_pid`、`run_ids`、路径、caps）即停下报告，不发送。
3. 把以下内容发给用户，然后**停下等待**：
   - stdin SHA-256 全文；
   - 逐字段比较结果（一行说明"仅 read_no 7→8"或列出差异）；
   - 用户需要回复的确认原文：`批准 CL107：正式运行 v3 第 8 次状态读取 / Correct, send read 8`。

## 3. 发送（只在用户回复上述确认原文之后）

1. 发送前再算一次 stdin SHA，必须与第 2 步给用户的相同；不同即停下。
2. 运行 `python run_formal_v3_status.py 8 "批准 CL107：正式运行 v3 第 8 次状态读取" --confirmed "<用户回复的原文>"`，一次。
3. SSH 非 0 退出、超时、输出 mismatch ≠ 0 或最后一行不是 done：**不重试**，保存已有输出，停下报告。重试需要用户另行批准（用 `--retry 1`、批准行与 stdin 不变）。

## 4. 报告（中文，章节顺序沿用第 7 次报告）

1. **epoch / step 与吞吐**：job 与训练进程是否在运行（lstart 是否同启动记录）、有无 terminal.json（有则原文列出其全部字段）；当前 epoch 与 global_step；接续第 7 次表格，列 epoch 80 起每个已完成 epoch 的结束时刻、耗时、samples/s、step 中位、等待中位、等待 p95；最近 30 分钟吞吐。
2. **学习率**：只报读到的值（十六进制原文 + 十进制）；相邻两步 lr 变化则给出所在 epoch/步号与前后值；没读到就写"没读到"，不推算。
3. **checkpoint 与预算**：个数、大小、与 RUN_LINEAGE 的对应关系、prev 链是否连续、`sha_readback`；列出 epoch 80 起新增 checkpoint 的 SHA 全文；若 epoch 100 已完成，单列其 checkpoint 的路径、字节数与 SHA 全文；budget_log 三类事件条数与是否全部 passed；已用、剩余预占、全局剩余。另给本次读回的 RUN_LINEAGE.jsonl 的 SHA 全文、字节数、行数。
4. **loss**：接续第 7 次表格，epoch 80 起每个 epoch 读到的步数范围、均值、末步（float32 小端解码）。
5. **stderr**：行数变化；新增行若全是 `weights_only` 警告，写一句即可；出现 error / Traceback 则原文列出。
6. **/proc 两次采样**：沿用第 7 次的表格，新增"第 8 次"一列（进程已退出则写明）。
7. **exposure**：读回范围，每行 indices 是否为 batch_idx×128 起连续 128 个数。
8. **thsxw 账号在 GPU 上的进程**：只列第 7 次之后新出现或状态变化的；读取时刻 nvidia-smi 概况（已用/总显存、GPU-Util、功率、各计算进程的账号与显存；其他账号只计数和显存，不描述命令行）。
9. **证据**：各文件 SHA-256 表。

报告里不解释吞吐变化的原因。若尚未完成，完成时间只给机械推算，单列一节：剩余 epoch 数 ×（最近 5 个已完成 epoch 的耗时中位数，以及其中最短、最长两个值），从最后一个已完成 epoch 的结束时刻起算，给出三个时刻（+08:00）；写明这是按近期耗时外推，不是预测。最后给出证据目录与报告本身的 SHA-256。

## 5. 停下报告的条件（汇总）

第 1 步任何 SHA 不符；第 2 步 payload 出现 read_no 以外的差异；用户未回复确认原文；两次 stdin SHA 不同；SSH 失败或输出不完整；需要写入第 0 节允许范围以外的任何位置；需要修改任何工具代码。
