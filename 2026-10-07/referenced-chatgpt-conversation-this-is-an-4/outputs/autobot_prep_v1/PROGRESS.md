# autobot_prep_v1 交接记录（PROGRESS.md）

最后核对时刻：2026-10-13 15:40（北京时间）= 07:40 UTC（补充 follow-up 1 完成后）。各条均按实际状态核对（`ps`、磁盘文件、两端哈希）。主体部分的上一次核对时刻为 12:45（北京时间）。

**补充（follow-up 1）已完成，见本文件第 8 节与 `report.md` 文末“补充”一节。恢复顺序中另加两份要读的文件：`PROMPT_FOLLOWUP1.txt`、`PROMPT_ADDENDA.md` 第 8 条。**

**会话被压缩后的恢复顺序：先读 `PROMPT.txt`，再读本文件，再读 `report.md`，然后继续。约束一律以 `PROMPT.txt` 原文为准；用户在对话中追加的指示原文在 `PROMPT_ADDENDA.md`（第 7 条是“本轮剩余工作的完整要求”，覆盖此前零散补充）。**

## 0. 位置与主机

| 代号 | 主机名（每条命令前断言） | 连接 | 本轮可写位置 |
|---|---|---|---|
| 48329 | `autodl-container-cf62499659-e84c6e05` | `ssh -p 48329 -o BatchMode=yes root@connect.bjb1.seetacloud.com` | `/root/autodl-tmp/autobot_prep_v1/`（`P:`）；例外：冒烟数据 `/root/autodl-tmp/autobot_prepare_v1/cache/` |
| 52950 | `autodl-container-3qpgehnrj1-d02e8493` | `ssh -p 52950 -o BatchMode=yes root@connect.bjb2.seetacloud.com` | 只读；导出只写 `/root/autodl-tmp/autobot_prep_v1_export/`（`X:`）；命令一律 `nice -n 19` |
| 本机 | Windows + Git Bash（无 rsync） | — | `C:\Users\12254\Documents\Codex\2026-10-07\referenced-chatgpt-conversation-this-is-an-4\outputs\autobot_prep_v1\`（`L:`） |

`PROMPT.txt` 三处 SHA256 相同（`ad715b50…f377876`）。

## 1. 各项状态（全部工作已完成；本轮没有待续步骤）

| 项 | 状态 |
|---|---|
| 1 环境、代码与依赖记录 | 通过 |
| 2 mini 来源绑定 | 通过 |
| 3 唯一修订的可执行性 | 通过（核查完成，含 (2)(5) 实测） |
| 4 跨机核验样本 | 部分完成：4 个已核验样本“逐位相同”；6 个训练名额推迟到 autobot_data_check_v1 |
| 5 质量集城市证据清点 | 通过 |
| 6 简单模型、无 agent 参照、常速 | 通过 |
| 7 评估指标与 checkpoint 选择 | 通过 |
| 8 AutoBot 薄训练封装 | **通过**（补充后；修订版代码在 `impl_v2/`） |
| 9 单元测试 | 通过，13 / 13（`test_all.py` 10 个 + `test_checkpoint_roundtrip.py` 3 个） |
| 10 冒烟运行 | **通过**（补充后：冒烟重跑 `smoke_v2/` 为正式结果；第一次作废；第二、三次被取代） |

没有启动正式训练；没有做 autobot_data_check_v1 的任何内容。

## 2. 后台进程（04:36 UTC 实测）

- 48329：本轮登记的 59 个进程（`P:logs/pids.csv`）全部已结束；GPU 占用 1 MiB、无计算进程。
- 52950：本轮无后台进程；生产转换（PID 2862 等）仍在运行，未触碰。
- 本机：全部上传进程已结束。单路 DB 上传（本机 PID 856）在分段并行上传完成并核对后按 PID 终止；两路分段上传驱动（本机 PID 1269、1311，`nohup` 启动）已自行结束；冒烟缓存上传任务（`bo9dng7c1`）已结束。

## 3. 传输核对（两端 SHA256，全部相同）

| 内容 | 文件数 | 记录 |
|---|---:|---|
| 52950 环境与代码导出 → `P:item1/env52950/` | 14 | `L:relay/verify_52950_final.txt`、`verify_48329_final.txt` |
| 入选名单 → `P:smoke/lists/` | 24 | 同上 |
| 生产清单与账本 → `P:item4/prod_manifests/` | 6 | 同上 |
| 第 4 项生产导出 → `P:item4/prod_export/` | 9 | `P:item4/prod_export_48329.sha256`、`L:relay/item4_prod_export_local.sha256` |
| 冒烟缓存 → 48329 `/root/autodl-tmp/autobot_prepare_v1/cache/` | 18 | `P:smoke/smoke_cache_sha256.txt` 对 `cache_sha256_48329_before.txt`；冒烟后 `_after.txt` 相同 |
| 4 个 DB 分片 → `P:item4/in/raw/nuplan-v1.1/mini/` | 4 | `P:item4/db_sha256_48329.txt`、`regen_inputs_check.json` |
| 代码文件 本机 ↔ 48329 | — | 见 §5 |

## 4. 已做的决定及理由

1. `scp -p` 加 SHA256 核对代替 `rsync`（本机没有 rsync，不安装）。2 个 DB 分片用分段并行 `scp` 后拼接（单连接约 0.1 MB/s）。
2. 52950 → 48329 的数据经本机中转（两台服务器之间没有密钥通道，不得新建）。
3. 单元完成判定用四条判据的只读账本（`PREPARATION_RESULT.json` 是整轮一份）。
4. 跨机核验样本先固定再比较；6 个名额因单元未完成而推迟，不改取其他候选。验证窗口键按 `anchor_token`（我的读法，已列入人工决定）。
5. 冒烟子集先固定；冒烟缓存放在与 52950 相同的绝对路径（提示词写明的例外），拷入后 `chmod -R a-w`。
6. 字段分类表第一版（两个 `set` 字段归 g）在任何比较之前替换为现行版（归 c），SHA256 `4bd728e5…81e4df`。
7. 封装用显式训练循环（列入人工决定）。
8. `MultiStepLR` 的 `verbose`：按用户指示做“版本兼容性适配”（仍调用原 `configure_optimizers`，只在该次构造去掉 `verbose`）。
9. 第一次冒烟恢复失败（封装加载 checkpoint 时 `map_location=cuda`，随机数状态被搬到 GPU）→ 改为加载到 CPU；按用户要求把保存、加载、恢复抽成函数并加往返测试；全部测试通过后冻结代码、记录 SHA256，再跑第三次冒烟作为正式结果。
10. 第 4 项再生成：地图用本轮目录内的拷贝而不是链接（避免 devkit 向现有目录写锁文件与缓存）；第一次完成的再生成没有设 `PYTHONHASHSEED`，字段内容逐位相同但字典键次序不同；按生产启动器的环境（`PYTHONHASHSEED=20261013`、单线程）重做后键次序与文件字节也相同。两次的输出都保留。
11. 第 4 项比较脚本在第一次结果之后改了两处（补记再生成侧 `h5_dtypes`；键次序与键集合分开报告），已在报告中写明并列入人工决定；字段分类表与容差未动。
12. AutoBot 输入无有效折线时报错：只记录，不改原生模型。

## 5. 最终代码与结果文件的 SHA256（48329，实测；本机副本相同）

| 文件 | SHA256 |
|---|---|
| `impl/train_wrapper.py` | `cefc483e5c71cacb36bf0190247e2ad6bbe2f03ca85411916b958c5eda3ed53f` |
| `impl/simple_models.py` | `f3c83b69d1e4435b48e75f3e7ab3ae9592ec18615e29e6a040f15b0dcfa3a0b3` |
| `impl/metrics.py` | `e622c84aea17e08a38c57cc2bc7edbcd1a0e0b0b1bdccb641a91474b4b546753` |
| `impl/autobot_optim_compat.py` | `0dbfa2861a057878b097964facc650c741138bd1b0ba0a889b3d9977c3ca9136` |
| `smoke/compare_runs.py` | `af0485f85d6a2e5b46cfe840eb76b481b069f925bc1ff894b3d04126516152cd` |
| `smoke/run_smoke.sh` | `ac0973c1d679f3f86581c6e3bdda053ec4e426978e403d5048cb56d94c69d936` |
| `smoke/smoke_spec.json` | `20fb146a0bc01a87141d9c332e480f7b5292c0a9aef52722e895796d211f449b` |
| `tests/test_all.py` | `ab38acc4bab4b7a155073c0490b78611f58266a992117b5c192cf49b0fe7df01` |
| `tests/test_checkpoint_roundtrip.py` | `ebf6832430add07ec5ef6522f87eee9fcfd9541b728993a89e644fec3b2b1e03` |
| `item4/crossmachine_samples.json` | `ecfef9911eff263188d2147e4c2eea870b7dad695c248d1c712b7cb5e3e343d2` |
| `item4/field_classification.csv` | `4bd728e5511e2d00df3c8457ffdf4474cc621c0156fa2127fddda1213081e4df` |

## 6. 留给下一轮或人工的事项（不属于本轮待续步骤）

- 报告“需要人工决定的事项”10 条。
- 第 4 项推迟的 6 个训练名额，由 autobot_data_check_v1 补做。
- 冒烟缓存（18 个文件）是正式数据的逐字节副本，按提示词保留在 48329，下一轮按清单核对。
- 本轮目录约 3.2 GB（含 4 个 DB 分片约 1.0 GB、地图拷贝约 1.3 GB、三次冒烟的 checkpoint）；是否清理由人工决定。

## 7. 始终有效的硬约束提示（原文见 PROMPT.txt）

- 不读任何研究结果；不读开发集与封存集 DB；DB 一律 `mode=ro`。
- 不改任何 conda 环境、不装包；不改 UniTraj / ScenarioNet / nuplan-devkit 源码、冻结名单与配置。注意：`git status` 会刷新 `.git/index`，本轮已因此留下一处偏离，之后不要再对这些仓库运行会写索引的 git 命令。
- 52950 只读，不碰正在运行的转换进程与其目录。
- GPU 只用于冒烟。只按记录的 PID 终止进程，禁止 pkill / killall。
- 计算只在服务器上做；本机只落盘文件与中转。
- 只报告事实，不提修复建议，不做 headroom 判断。

## 8. 补充（follow-up 1，2026-10-13 14:50–15:40 北京时间）

依据 `PROMPT_FOLLOWUP1.txt`（SHA256 `c630c8f8…a9df963`）。全部工作已完成，没有待续步骤，没有遇到停止条件。没有启动正式训练。

### 8.1 状态

| 补充项 | 状态 |
|---|---|
| 1 (1)–(3) 原生 sampler 核对与复现 | 通过：原生为 `DistributedSampler(shuffle=True, seed=20261013, num_replicas=1, rank=0, drop_last=False)`，每个 epoch 以已完成的 epoch 数调用 `set_epoch`；封装精确复现 |
| 1 (4)(5) 有限的更新与调度核对 | 通过，判定 a：AutoBot、256 个样本、12 个 epoch，每步损失、每 epoch 学习率、每 epoch 末参数与优化器状态逐位相同 |
| 2 简单模型损失按有效位计算 | 通过 |
| 3 命令与环境（`PYTHONHASHSEED=20261013`；模板 100 个 epoch） | 通过 |
| 4 冒烟重跑 | 通过：三类模型 A 对 C、A 对 B 全部逐位相同，次序核对成立 |

### 8.2 新增目录（旧目录未改一个字节）

`impl_v2/`（正式训练用的代码）、`tests_v2/`、`smoke_v2/`、`fu1/`；新文件 `PROMPT_FOLLOWUP1.txt`、`item1/dependency_manifest_addendum_fu1.json`、`snapshots/*fu1*`。`impl/`、`tests/`、`smoke/` 是第三次冒烟所用的旧版，保留不动——autobot_data_check_v1 正在并行使用 `impl/` 的副本。

### 8.3 已做的决定及理由

1. v2 代码放在新目录而不是就地改写：不覆盖已核对的结果；不让并行的 autobot_data_check_v1 的核对对象中途变化。
2. v2 文件由旧版经逐处字符串替换生成（`fu1/make_v2_*.py`），替换前断言旧文件的 SHA256，便于复核改动范围。
3. 原生实测用“训练即将开始时抛出专用异常”的方式终止，Trainer 的其余参数与 12 个 epoch 对照完全相同；训练步数为 0。
4. 12 个 epoch 对照中封装原样运行（含 epoch 5、10 的评估），只加测试开关 `--keep-epoch-states`。
5. 损失用“有效步上求和再除以有效步数”；没有有效步的样本在一切计算之前剔除；无效步的真值先置 0。
6. 冒烟重跑只核对 18 个冒烟缓存文件（SHA256、大小、mtime），不比对整个缓存目录——另一轮正在向该目录传入文件。
7. 人工决定第 9 条后半句写成依赖清单的附加文件，不改已核对的清单；其中的 SHA256 取自核验记录，没有重算。

### 8.4 进程与 GPU（07:35 UTC 实测）

- 48329：本补充登记的 27 个进程（`logs/pids.csv` 中以 `fu1` / `smoke_v2` 标注；冒烟驱动 PID 18616，`nohup setsid` 启动，独立于会话）全部已结束；GPU 占用 1 MiB、无计算进程。
- 52950：只连接一次，只读查看 `ENVIRONMENT_RECEIPT.json` 与一个文件的大小；没有写入，没有启动后台进程。
- 本机：没有后台进程。
- 并行的 autobot_data_check_v1 在 48329 上有传输进程（rsync 等）在运行，不属于本轮，未触碰。

### 8.5 冻结的代码（48329 实测；本机副本相同）

| 文件 | SHA256 |
|---|---|
| `impl_v2/train_wrapper.py` | `94e929464fbe0698f2a772747525bf8d13a01633045581299c56cd77a78ae486` |
| `impl_v2/simple_models.py` | `2838649e984b19422f83dc7edcd547b257ccddb1da19e36883223ba4e63df8b4` |
| `impl_v2/metrics.py` | `e622c84aea17e08a38c57cc2bc7edbcd1a0e0b0b1bdccb641a91474b4b546753` |
| `impl_v2/autobot_optim_compat.py` | `0dbfa2861a057878b097964facc650c741138bd1b0ba0a889b3d9977c3ca9136` |
| `smoke_v2/compare_runs.py` | `c49f86a5db4867e57d7f511fa049438d419b7c10ff6c7fb7588950ffc5e3d612` |
| `smoke_v2/run_smoke.sh` | `ed74a4f56d1282aa78b7f1bcc980c9e3bae0ba20f397134065322345362f2673` |
| `tests_v2/test_all.py` | `bdefe1925f3c4e09d5f77330da808c2e22a0d4bd6fc954c657fb7313f8e7659a` |
| `tests_v2/test_checkpoint_roundtrip.py` | `5cdc5507f1f39257523c3fbba21c640ef79a28d22a6ac4dd8afa5581f7b48465` |
| `tests_v2/test_followup1.py` | `71c8605f339409301c8c74ef6e8d19b62580d7ab726c07aaeb3b5ddd6b55dc1f` |
| `fu1/native_ref.py` | `601b184f144dc92794141554ff601ac8ae4fa9a10a200628bcec75c17f655ecb` |

完整清单：`smoke_v2/frozen_code_sha256.txt`。

### 8.6 留给人工的事项（详见 report.md“补充”第七节）

1. 人工决定第 9 条后半句以附加文件落实，是否并入清单正文。
2. autobot_data_check_v1 手里的封装副本是 `impl/` 旧版，是否改用 `impl_v2/`。
3. 原生 Trainer 在 DDP 建立时调用 `reset_seed()`，封装没有；所测范围内结果逐位相同，是否需要对齐。
4. 新旧损失实现在 GPU 上是否逐位相同没有测。
5. 有限核对的范围：AutoBot、256 个样本、12 个 epoch、单卡、不带验证。

### 8.7 补充后新增的硬约束提示

- 每个进程启动前设置 `PYTHONHASHSEED=20261013`（封装在导入时断言）。
- 核对仓库状态一律用 `git --no-optional-locks status`。
- 正式训练用 `impl_v2/`，命令模板见 report.md“补充”第四节。
- 数据盘收尾时剩余约 9 GB，另一轮仍在传入缓存。
