# REPORT CL151：种子 2 的 dev 全量打分

- 派发 `PROMPT_CL151_seed2_dev_scoring.md`，SHA 实测 `c6404a1bb699ae4b54ea257b8d280a8454309777c4e0fbbb17dfde8280883d5c`，与用户消息一致。2026-11-13，+08:00。
- 只运行了 `cl131.scoring` 一次，做了派发要求的核对。只报告 §4 白名单里的数；没有对 `actions.csv` 做任何探索，没有写新的分析代码（计数和对账只用了派发要求核对所需的最少几行脚本，见 §2）。

## 1. 允许报告的内容（派发 §4）

**计数**

| 项 | 值 |
|---|---|
| 窗口数 | 2,915 |
| 可评分窗口数 | 2,915 |
| 动作数 | 1,688,922 |
| L_w = 0（零扩展）的窗口份额 | 0.15780（460 / 2,915） |

**自检**

| 项 | 值 |
|---|---|
| 全部窗口上 T6 残差的最大绝对值 | 2.27e-13 mm |
| 第 4 步对账的最大差：`J_S0_mm` 对 CL149 `model_top1_ade` | 0.0 mm |
| 第 4 步对账的最大差：`minADE_S0_mm` 对 CL149 `model_min_ade6` | 0.0 mm |

**`SUMMARY.json` 里的三个日等权汇总**（窗口 → recording → vehicle-day）

| 量 | 值（mm） | vehicle-day | recording | 窗口 |
|---|---|---|---|---|
| S0 Top-1 ADE（`J_S0_mm`） | 324.95 | 40 | 146 | 2,915 |
| S0 minADE@6（`minADE_S0_mm`） | 123.84 | 40 | 146 | 2,915 |
| oracle headroom（`H_w_mm`；L_w = 0 的窗口记 0） | 63.99 | 40 | 146 | 2,915 |

**由 `windows.csv` 直接数出**

| 项 | 值 |
|---|---|
| H_w > 0 的窗口数 | 2,454 |
| L_w ≥ 1 的窗口数 | 2,455 |

## 2. 过程与核对

**前提**（本机核对）：
- 冻结稿 `9bc95cf8…fd`；CL149 报告 `64de5d73…b639`；CL135 报告 `0f5ac15a…`；CL143 报告 `6a2ae48c…`；
- `ego_scorer.py` `2c422b83…c7bb5`；`reference_predictors.py` `c742eae5…d9bb`；CL149 的 `GATE_PER_WINDOW_S0.csv` `c4f3fc93…`。

**输入**（241 上核对，ssh_log #61，11:57:33）：
- 账本 `HEADER.json` `26583fe3…192e`；cache_v2 `HEADER.json` `b3beef9b…d002`；新 dev H5 全文 `ab698b23…34fa`；
- 冻结稿副本（`/home/thsxw/cl131/cl149_gate/`）`9bc95cf8…`；工具包 `tools_sha256 914a27ae…`；
- 评分函数副本（`/home/thsxw/cl131/cl151_scoring/cl100_f3_scorer/`）的两个文件 SHA 与登记一致；`cl131.scoring` 运行时也会核对。
- `nvidia-smi`：GPU0 上是种子 3（PID 1086229）和另一个进程，GPU1 空闲。本任务只用 CPU，没有碰 GPU，没有连接 243。

**解锁**：只生成了 `unlock_scoring.json`（`b41769c9…`），`purpose scoring`，phrase 与登记 SHA 按派发 §2，`registration_path` 指向 CL149 复制的冻结稿副本。

**运行**（一次）：
- `nohup setsid sh run.sh`（`27fcea20…`），其中执行 `/usr/bin/time -v nice -n 19 env CUDA_VISIBLE_DEVICES= python -m cl131.scoring --ledger … --cache cache_v2 --h5 … --scorer-dir … --out … --dev-unlock-json unlock_scoring.json`。
- 11:58:43 启动；`scoring.rc` 为 `rc=0`；`time -v` 记录用时 10:01.22，内存峰值 1,779,496 kB，`Exit status: 0`；stderr 0 字节。**没有抛出 `InvariantFailed`。**
- stdout（工具打印的汇总）重定向到 `scoring.stdout`，没有显示；汇总只在第 3、4 步通过后从 `SUMMARY.json` 读取。
- 运行期间有两次状态读取没连上 241（#62、#63，SSH 超时，rc=255）。网络恢复后（#64，13:19:19）进程已正常结束。打分进程脱离 SSH 运行，不受影响。

**第 3 步：只看计数**（#65；只读 `windows.csv` 的 `window_id`、`scorable` 两列和 `actions.csv` 的 `window_id` 列）

| 核对 | 结果 |
|---|---|
| `windows.csv` 行数 | 2,915，窗口不重复 |
| `scorable` 不为真的行数 | **0** |
| `actions.csv` 行数 | **1,688,922**，覆盖 2,915 个窗口 |
| 逐窗行数 = 账本索引 `n_actions` | 2,915 / 2,915 相同，不一致的 0 个；账本合计 1,688,922 |

**第 4 步：与 CL149 对账**（本机，两条独立代码路径）：CL149 的 795 个 matched 窗口在 `windows.csv` 中全部找到；`J_S0_mm` 对 `model_top1_ade`、`minADE_S0_mm` 对 `model_min_ade6` 逐窗的最大绝对差都是 **0.0 mm**，不超过 1e-6 mm。

**第 5 步**：第 3、4 步都通过后，才读取 `SUMMARY.json`，只取 §1 所列各项；H_w > 0 与 L_w ≥ 1 的窗口数由 `windows.csv` 的 `H_w_mm`、`L_w` 两列直接计数。

**第 6 步**：真值访问已追加为 `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md` 的第 2 条，写明"首次查看种子 2 的 dev oracle 层汇总"及查看的内容清单。该文件因此在 CL149 的 SHA 清单之后有了改动；新版本的 SHA 记在本任务的 `SHA256SUMS_CL151.txt` 中，CL149 的清单没有改动。

## 3. 文件

- `actions.csv` 留在 241（`/home/thsxw/cl131/cl151_scoring/out/actions.csv`）：SHA-256 `c7aebaa936e33dbaf972a3464220352baceb02d7ecba6b30000a2729304c67be`，473,660,475 字节，1,688,923 行（含表头，数据 1,688,922 行）。
- 取回本机的文件（`results/`）：

| 文件 | SHA-256 |
|---|---|
| `windows.csv` | `01cc14acddc494b29b006857d6d8549e2058cbd2f60698bd09f44dd30133bcfe` |
| `out/SUMMARY.json` | `2b388be6e84d961c38f7e260d25c67c8d362ccb0141ccb1a2206f3132b9130f2` |
| `scoring.time`（`time -v` 输出） | `8dae530b315b8b39061afdfcfd41aea5916be9541c2ef6cfbb5cd6108e461714` |
| `scoring.rc` | `93ff7811a209e2a8479230bbb9b6bc19f7f311d3af383ec350c1db2a7e7d5494` |
| `run.sh` | `27fcea20b68999d6fd7e548659b8664b8e418b77d9efb0ae3963ddd2e6cac7c3` |
| `unlock_scoring.json` | `b41769c98334c0a73707f99d38161bae481ea50a3a3f74a7fd78dbe8224cd653` |

- 本机运行脚本：`s_launch.sh`、`s_status.sh`、`s_counts.sh`，部署包 `deploy_cl151.tar`（`cb3811dc…`）。全部文件的 SHA 见 `SHA256SUMS_CL151.txt`，含 ssh_log #61–#67。

## 4. 约束遵守情况

- 只用 CPU，`nice -n 19`；没有碰 GPU0 上的种子 3，没有连接 243。
- 只运行了 `cl131.scoring` 一次，没有重跑，没有调任何参数；没有运行 `cl131.predictor_quality`；没有拟合或评估任何策略。
- 只为 `scoring` 生成了解锁文件。
- 账本、缓存、H5、checkpoint 和工具都只读。新文件只在 241 的 `/home/thsxw/cl131/cl151_scoring/`（新目录）和本机 `T5\cl151_seed2_dev_scoring\`，另外按派发第 6 步追加了 CL149 的访问记录。
- 没有 kill 或修改任何进程，没有用 sudo，没有删除任何文件，没有向已有终端发送输入；SSH 用密钥加 `BatchMode=yes`。没有读或列出 confirmation 和 sealed。
- 没有报告白名单以外的任何量。
