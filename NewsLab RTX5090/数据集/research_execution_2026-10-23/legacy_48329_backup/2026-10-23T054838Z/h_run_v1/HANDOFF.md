# h_run_v1 交接记录

写于 UTC 2026-10-14T03:33（状态取自 03:33:04Z 的一次只读查询）。本文件之后不再有人轮询；正式运行在服务器上自行继续。

## 1. 当前阶段

- 第 0–5 步已完成；第 6 步（正式运行）进行中：SF 正在跑，WF 尚未开始。第 7 步（分析）、第 8 步（收尾）、报告都还没做。
- 没有触发任何停止条件；没有失败、中断或重做的尝试。
- SF 正式运行：03:27:48Z 启动；03:33:02Z 时已完成 70 / 474 个窗口、22,700 / 153,586 次前向，数值全部有限。速度约 74 次前向/秒，估计 04:03Z 前后结束。
- WF 正式运行：由同一个驱动脚本在 SF 正常结束后自动启动，估计 04:38Z 前后结束。SF 若失败，驱动脚本停止，WF 不会启动。
- 以上结束时间都是估计。

## 2. 进程是否已脱离 SSH 会话

已脱离，用的是 `nohup`，没有用 `setsid`。

- 启动命令：`nohup bash code/run_stage.sh formal > logs/run_stage_formal_1.out 2>&1 < /dev/null &`（经一次 SSH 命令发出）。
- 03:33:04Z 查到的事实：
  - 驱动脚本 53099 的父进程是 1（发起它的 SSH 会话早已结束，进程被 init 收养）。
  - 三个进程都没有控制终端（TTY 为 `?`），stdin 是 `/dev/null`，stdout/stderr 写到日志文件。
  - 三个进程都忽略 SIGHUP（`/proc/PID/status` 的 SigIgn 第 1 位均为 1）。
  - 启动之后已有多次独立的 SSH 连接建立又断开，进程一直在跑。
- 没有 `setsid`：三个进程仍在原 SSH 命令留下的会话与进程组 53091 里，会话首进程已退出。这不影响运行。
- 不要重启。H 只正式运行一次；重跑与否由人工决定。

## 3. PID

正在运行（均为本轮启动）：

| PID | 进程 | 说明 |
|---:|---|---|
| 53099 | `bash code/run_stage.sh formal` | 驱动脚本；SF 结束后由它启动 WF |
| 53109 | `bash code/reg.sh formal_SF_20261014T032748Z.log …` | 启动并登记 PID 的包装脚本 |
| 53110 | `python code/h_forward.py SF formal` | SF 正式运行，占 GPU 568 MiB |

- WF 正式运行的 PID 还不存在；启动时会自动追加到 `pids.tsv`。
- 已结束的 GPU 进程：52768（SF 核验，03:25:01Z–03:25:37Z，退出码 0）、52817（WF 核验，03:25:38Z–03:26:12Z，退出码 0）。
- 其余 CPU 进程（第 0–5 步）都已结束，逐条登记在 `/root/autodl-tmp/h_run_v1/pids.tsv`。
- 只按登记的 PID 结束自己的进程；不用 pkill、killall。
- 未登记的只有一次：建立登记脚本之前的一条内联命令 `python -B -c …`（约 02:53Z，只读 plan.json 与 teacher_manifest.json 的键名，已自行结束）。它用了 `-B` 而不是环境变量，报告里要记为偏离。

## 4. 输出文件路径（均在 `/root/autodl-tmp/h_run_v1/` 下）

| 内容 | 路径 |
|---|---|
| 注册与提示词原件 | `source/REGISTER_AS_RECEIVED.md`（SHA256 4e38ef3d…115b，已核对）、`source/PROMPT_AS_RECEIVED.txt` |
| 第 0 步 | `logs/nvidia_smi_before.txt`、`env/env_check.json`、`env/pip_freeze.txt`、`env/conda_list.txt` |
| 第 1 步 | `inputs_manifest.json`（6,781 个文件）、`step1_summary.json`、`vendor_copies/`、`a_part/topm_64_p5_{SF,WF}.npz` |
| 第 2 步 | `structure/structure_{SF,WF}.json`、`structure/action_map_{SF,WF}.npz` |
| 第 3 步 | `tables/shift_table_{SF,WF}.npz`、`tables/shuffle_table_{SF,WF}.npz`、`tables/TABLES_SHA256.json`（已冻结，只读） |
| 第 4 步 | `analysis_code/`（已冻结，只读） |
| 第 5 步 | `verify/verify_{SF,WF}.json`、`verify/a_baseline_*.csv`、`verify/d_shuffle_*.csv`、`VERIFY_SUMMARY.json`、`report_sections/07_verify.md` |
| 第 6 步（进行中） | `formal/progress_SF.json`、`formal/records_SF.csv.partial_53110` |
| 第 6 步（完成后才出现） | `formal/records_{SF,WF}.csv`、`formal/COMPLETE_{SF,WF}.json` |
| 阶段状态 | `logs/stage_status.txt`、`logs/formal_{SF,WF}_*.log`、`logs/nvidia_smi_{before,after}_formal_*.txt` |
| 前向尝试记录 | `ledger_attempts/*.json`（`ledger.json` 还没生成） |
| 快照 | `snapshots/before/`（`snapshots/after/` 还没做） |
| 代码 | `code/`（`h_forward.py`、`h_data.py`、`hcommon.py`、`run_stage.sh`、`reg.sh`、`ledger.py`、`snapshot_after.sh` 等） |

本机 `outputs/h_run_v1/` 目前只有本文件，以及我在本机起草后上传的 `code/`、`analysis_code/`、`report_sections/`。服务器上的版本为准；第 8 步要整体回拷并核对 SHA256。

## 5. 两本账（截至 03:33:02Z）

| 项 | SF | WF |
|---|---:|---:|
| 核验（最终版本，已通过）| 1,108 | 1,078 |
| 核验注册数 | 1,108 | 1,078 |
| 正式运行（进行中 / 未开始）| 22,700 | 0 |
| 正式运行注册数 | 153,586 | 148,860 |

- 最终账目前只有两次核验：2,186 次，与注册数相符。正式运行完成后应为 304,632 次（2,186 + 153,586 + 148,860）。
- 累计账：24,886 次（1,108 + 1,078 + 22,700），随 SF 运行继续增加。
- 两本账之差：除在跑的这一次之外为 0。失败 0 次、中断 0 次、重做 0 次。
- 分析代码冻结之前的前向数：0。
- 核验与正式运行的代码版本相同：`c2a0b7b72e6429b029a1175c1142e093693bb47af5f028929373d68d441cdffb`。
- `ledger_attempts/20261014T032748Z_SF_formal_53110.json` 里的计数每 10 个窗口才存一次，会比 `formal/progress_SF.json` 略旧。

## 6. 分析代码冻结（UTC 2026-10-14T03:24:49Z，先于任何前向）

```text
19a4bf11b6cdb6505fdb8be836680b75d8bbed878009a21edf26f315f433d0a9  hstats.py
ad9fc91f4dc74d15d5aeb15f5bcd803fd01e63e504acad387f20036dff830614  hrecords.py
5867c67ed2eb7b7d3f8ae4a861bf8e34ff720de232bef62a66587a40ad51d632  analyze.py
ede6ac8e94c4dfe9adfe26f905918e77989ef7996a805ae12a861609bfb5f67f  test_hstats.py
2e9647bc9ca1498961d609bcf45105382652b06fe39cda66afa0d144b7e6295b  test_output.txt
```

- 人工数据测试 10 项全部通过（`analysis_code/test_output.txt`）。
- 百分位取法：`numpy.quantile(…, [0.025, 0.975], method='linear')`，B = 10,000。
- 冻结后发现缺陷：先停止并报告，不自行修改。

## 7. 已完成的步骤

1. 第 0 步：nvidia-smi（02:50:39Z，1 MiB、无计算进程）；数据盘可用 4.5 GB；环境与标签生成记录一致（torch 2.7.1+cu118、RTX 4090、TF32 关闭）；`sys.dont_write_bytecode` 为 True。两处目标目录运行前都不存在。
2. 第 1 步：输入清单与哈希；两个 checkpoint 的 SHA256 与 teacher_manifest、h_precount_v1 记录一致。存盘基线核实为 `complete.json` 的 `J0`（WF 的 minADE@6 为 `baseline_metrics.minADE`），批大小 1。A 部分的窗口–seed 数与各窗口的 m 与 lc_supplement_v1 一致。
3. 第 2 步：SF 474 个窗口 / 59 个 recordings，WF 459 / 58，全部完整配对；ΣM_w 为 28,916 / 27,936；S0 各 agent 的 20 帧全部有效。动作映射从 `data.py` 第 100–104 行的枚举循环恢复，各项核对与交叉核对全部相符。
4. 第 3 步：两张抽样表已生成并冻结。
5. 第 4 步：分析代码已冻结。
6. 第 5 步：核验 a–h 两个模型都一次通过，没有工程修复。基线复现差为 0；空扰动 50 / 50 逐位相同；槽位打乱最大差 SF 5.126e-6 m、WF 1.288e-6 m（判据 2e-5 m）。

## 8. 剩余步骤

以下命令都在服务器上、`cd /root/autodl-tmp/h_run_v1` 之后执行；`PY=/root/autodl-tmp/envs/confirmation/bin/python`。

1. 等正式运行结束：`logs/stage_status.txt` 出现 `STAGE formal DONE`。
   - 若出现 `STAGE formal STOPPED`，或进程不在了而没有 `COMPLETE_*.json`：停止并报告，不要重启。
2. 核对计数与有限值：
   - `formal/COMPLETE_SF.json` 的 `forwards_total` 应为 153,586，`COMPLETE_WF.json` 应为 148,860，`all_finite` 为 true。
   - 生成账本：`PYTHONDONTWRITEBYTECODE=1 bash code/reg.sh ledger.log $PY code/ledger.py`，`final_book.equals_registered` 与 `difference.fully_explained` 都应为 true。
3. 第 7 步分析（只在正式运行完整结束后）：
   - 先核对冻结哈希：`(cd analysis_code && sha256sum -c SHA256SUMS.txt)`。
   - `PYTHONDONTWRITEBYTECODE=1 bash code/reg.sh analysis_SF.log $PY analysis_code/analyze.py SF`，再对 WF 做一次。
   - 输出在 `analysis/`：`results_{SF,WF}.json`、`cells_*.csv`、`rank_*.csv`、`bootstrap_table_*.npz`、`inputs_sha256_*.json`、`section12_{SF,WF}.md`（报告第 12 节直接用它）。
4. 第 8 步收尾：
   - 运行后的 nvidia-smi 存到 `logs/nvidia_smi_after.txt`，确认 `pids.tsv` 里的进程都已结束。
   - `bash code/snapshot_after.sh`，看 `snapshots/compare.txt` 的 `TOTAL_DIFFERING_LINES` 是否为 0。
   - 为全部输出生成 SHA256 清单；把整个目录回拷到本机 `outputs/h_run_v1/` 并核对 SHA256。
5. 报告 `report.md`（中文，按提示词第十三节的 12 个小节）。第 7 节已有草稿；生成报告的脚本还没写。

## 9. 查看进度的只读命令

```bash
ssh -p 48329 -o BatchMode=yes root@connect.bjb1.seetacloud.com 'cd /root/autodl-tmp/h_run_v1; date -u; cat logs/stage_status.txt; cat formal/progress_SF.json formal/progress_WF.json 2>/dev/null; tail -3 pids.tsv; ls -la formal'
```

```bash
ssh -p 48329 -o BatchMode=yes root@connect.bjb1.seetacloud.com 'ps -o pid,ppid,etimes,stat,cmd -p 53099,53109,53110; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader'
```

进度文件只有窗口数、前向数与是否有限，不含任何结果数值。正式运行结束之前不要打开 `records_*.csv`。

## 10. 报告里要写的事项（还没写进报告）

需要人工知悉或处理：

1. C7 的结束后 GPU 记录：用的是你指定的本机文件 `outputs/autobot_train_v1/completed_BC/evidence/logs/gpu_after_C4_noagent_lr3e-4_40300.json`（SHA256 b05d4db9…d94b；1 MiB，无进程）。文件名写的是 C4_noagent_lr3e-4_40300，我没有读 autobot_train_v1 的其他文件去核对它与 C7 的对应关系。
2. 前四项旧记录的完整输出：已在服务器上核实四个目录都在，本轮用到的文件都列入了 `inputs_manifest.json`。本机那 11 份报告与脚本的 SHA256 与服务器原件逐一相同。
3. 标签生成的运行记录没有写环境路径。路径 `/root/autodl-tmp/envs/confirmation`（指向 `envs/skillformer`）取自 h_precount_v1 报告；torch 版本、GPU 名与 cpython-39 字节码标签三项与运行记录一致。
4. A 部分的 top-m 动作清单没有现成文件。我按 `swap_gap_diagnostic_v1/run.py` 第 47–48 行的规则，从存盘的重建分数（30 个文件）导出，m 与 Top-1 逐个窗口–seed 与 `window_seed_rows.csv` 相同。该输入只存行号、没有身份记录，交叉核对记为不适用。
5. 注册没有写死、已随分析代码冻结的实现口径：
   - 名次描述表在格内把全部事件等权合并。
   - 相对值按“同一组窗口上该量之和 ÷ J_1(S0) 之和”计算，自助样本里分子分母一起重算。
   - 核验 d 项的逐模态轨迹差记了两种对齐方式。
   - WF 的“模态概率”取 decoder 的 16 个模态分数（logit），核验时用只读 hook 读取，正式运行不挂。
6. `adapters.py` 只存了一份逐字节相同的副本，运行时导入的是原文件（它依赖包内相对导入），并断言两者 SHA256 相同。`h_forward.py` 沿用 `swap_repro.py` 的运行框架，不是在其副本上逐行改出来的。

偏离与披露：

1. 上面第 3 节那一次 `python -B` 调用。
2. 查看 `lc_supplement_v1/window_seed_rows.csv` 表头时用 `head` 打出了前两行，里面有一个窗口（SF，20 组，p = 1%）两个 seed 的 A 部分旧数值。它们是此前已分析过的结果，不是 H 的前向输出；发生在分析代码冻结之前。之后只读该文件的 model、size、p、seed、scene_id、fold、n、m、a1 九列。
3. 分析代码冻结前跑过一次测试（10 / 10 通过）和一次合成数据渲染预览，之后把记录格式拆到 `hrecords.py`、给“未定义”格的文字加了单位，再全部测试通过后才冻结。冻结后没有改动。
4. `conda list` 在 `/root/miniconda3` 下运行（带 `PYTHONDONTWRITEBYTECODE=1`），该目录没有做快照。
5. 本机：应用把一个后台等待任务的输出写在了它自己的临时目录，不在 `outputs/h_run_v1/` 下；该任务已停止。
