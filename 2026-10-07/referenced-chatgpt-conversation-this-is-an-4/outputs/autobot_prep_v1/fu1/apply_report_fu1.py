"""Follow-up 1: write the supplement into report.md and update PROGRESS.md (run from the round directory, locally; the results are then copied to 48329).
The pre-supplement versions are kept as fu1/report.before_fu1.md and fu1/PROGRESS.before_fu1.md."""
import hashlib, io, shutil
def rd(p): return io.open(p, encoding='utf-8', newline='').read()
def wr(p, s):
    assert '\r' not in s
    with io.open(p, 'w', encoding='utf-8', newline='\n') as f: f.write(s)
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
assert sha('report.md') == '4995ba0d285374cbee4b93cfc36586ab60024f35b38811b13406cb1fea459fe8' and sha('PROGRESS.md') == 'd2a5c474be2a4df37f32374aec1d2face19fc48128c0b7ca5345d1b7e9f3b332'
shutil.copyfile('report.md', 'fu1/report.before_fu1.md'); shutil.copyfile('PROGRESS.md', 'fu1/PROGRESS.before_fu1.md')

s = rd('report.md')
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
rep("| 第 8 项 AutoBot 薄训练封装 | 待人工决定（已实现并通过冒烟；与 train.py 的差异中有两处需人工确认，见该节） |",
    "| 第 8 项 AutoBot 薄训练封装 | **通过**（补充后：样本次序改为与原生训练一致的每 epoch 重新打乱；显式循环在所测子集与 epoch 范围内与原生 Trainer 逐位等价；见文末“补充”） |")
rep("| 第 10 项 冒烟运行 | 通过（第三次冒烟为正式结果：三类模型的 A 对 C、A 对 B 全部逐位相同，无 NaN / Inf；第一次作废、第二次被取代，见该节） |",
    "| 第 10 项 冒烟运行 | **通过**（补充后：以冒烟重跑 `smoke_v2/` 为正式结果，三类模型的 A 对 C、A 对 B 全部逐位相同，无 NaN / Inf；原第三次冒烟标为“被取代”，见文末“补充”） |")
rep("状态核对时刻：2026-10-13 12:40（北京时间）。本轮没有启动正式训练，没有做 autobot_data_check_v1 的任何内容。",
    "状态核对时刻：2026-10-13 12:40（北京时间）；第 8、10 项的状态于 2026-10-13 15:40（北京时间）按补充更新。本轮没有启动正式训练，没有做 autobot_data_check_v1 的任何内容。\n\n"
    "**补充（2026-10-13 下午）已写在文末“补充”一节。** 正文中被补充取代的内容保留原文，并在原处加了“【补充】”标注：第 8 项关于“每个 epoch 的 batch 相同”的结论已作废；第三次冒烟已被冒烟重跑取代；正式训练应使用 `impl_v2/` 下的代码与文末的命令模板。")
rep("- 与 train.py **一致**、但需要确认是否接受的语义：样本次序只在加载时打乱一次（每个数据路径内部），各路径首尾相接，之后每个 epoch 的 batch 完全相同（train.py 的 DataLoader 没有 shuffle）。封装保持了这一点。",
    "- 【补充：本条结论已作废。原生训练经 Lightning 替换 sampler 后每个 epoch 重新打乱，封装已改为与之一致，见“补充”第二节。】与 train.py **一致**、但需要确认是否接受的语义：样本次序只在加载时打乱一次（每个数据路径内部），各路径首尾相接，之后每个 epoch 的 batch 完全相同（train.py 的 DataLoader 没有 shuffle）。封装保持了这一点。")
rep("- 与 train.py **不一致**、需要确认：用显式训练循环代替 `pl.Trainer`。冒烟证明封装自身逐位可复现、恢复完整；与 `pl.Trainer` 是否逐位一致没有对照，无法判定。",
    "- 【补充：已做 12 个 epoch 的对照，在所测子集与 epoch 范围内逐位等价，见“补充”第二节 (4)(5)。】与 train.py **不一致**、需要确认：用显式训练循环代替 `pl.Trainer`。冒烟证明封装自身逐位可复现、恢复完整；与 `pl.Trainer` 是否逐位一致没有对照，无法判定。")
rep("**(4) 第 10 项：冒烟的逐位比较** —— **通过**（以第三次冒烟为准）。",
    "**(4) 第 10 项：冒烟的逐位比较** —— 【补充：第三次冒烟已被取代，正式结果为冒烟重跑，同样全部逐位相同，见“补充”第五节。】**通过**（以第三次冒烟为准）。")
rep("## 第 8 项 AutoBot 薄训练封装 —— 已实现（尚未在 GPU 上运行）\n",
    "## 第 8 项 AutoBot 薄训练封装 —— 已实现（尚未在 GPU 上运行）\n\n"
    "> 【补充】本项补充后的状态为**通过**。本节中关于样本次序的结论已作废：差异表第 11 行、(3) 读取链路的 c 条、其后“由 b 与 c 得到的一条事实”一段、“需要人工确认的差异”第 2 条，以及 (4)(5) 中“sampler 没有需要保存的状态”的说法（修订后的 sampler 以 epoch 序号为状态，已写入 checkpoint）。显式循环与 `pl.Trainer` 的对照已做。命令模板以“补充”第四节为准。修订后的代码在 `P:impl_v2/`，本节所列 `P:impl/` 的代码是第三次冒烟所用的旧版。\n")
rep("## 第 10 项 冒烟运行 —— 通过（以第三次冒烟为准）\n",
    "## 第 10 项 冒烟运行 —— 通过（以第三次冒烟为准）\n\n"
    "> 【补充】本项补充后的状态为**通过**，以冒烟重跑（`P:smoke_v2/`）为正式结果。本节记录的第三次冒烟标为“被取代：sampler 改为与原生训练一致，简单模型损失改为按有效位计算，结果仅供参照”。见“补充”第五节。\n")
rep("## 需要人工决定的事项\n",
    "## 需要人工决定的事项\n\n> 【补充】以下 10 条已由人工逐条决定，原文见“补充”第一节。补充之后新增的待决定事项见“补充”第七节。\n")
rep("## 未完成或无法判定的项目\n",
    "## 未完成或无法判定的项目\n\n> 【补充】其中“封装的显式循环与 `pl.Trainer` 是否逐位一致”一条已有有限对照的结果，见“补充”第二节。\n")
supp = rd('fu1/report_supplement.md').replace('\r\n', '\n')
s = s.rstrip('\n') + '\n' + supp
wr('report.md', s)

# ---------------- PROGRESS.md
s = rd('PROGRESS.md')
rep("最后核对时刻：2026-10-13 12:45（北京时间）= 04:45 UTC。各条均按实际状态核对（`ps`、磁盘文件、两端哈希）。",
    "最后核对时刻：2026-10-13 15:40（北京时间）= 07:40 UTC（补充 follow-up 1 完成后）。各条均按实际状态核对（`ps`、磁盘文件、两端哈希）。主体部分的上一次核对时刻为 12:45（北京时间）。\n\n"
    "**补充（follow-up 1）已完成，见本文件第 8 节与 `report.md` 文末“补充”一节。恢复顺序中另加两份要读的文件：`PROMPT_FOLLOWUP1.txt`、`PROMPT_ADDENDA.md` 第 8 条。**")
rep("| 8 AutoBot 薄训练封装 | 待人工决定（显式循环代替 pl.Trainer；无 shuffle 的样本次序语义） |",
    "| 8 AutoBot 薄训练封装 | **通过**（补充后；修订版代码在 `impl_v2/`） |")
rep("| 10 冒烟运行 | 通过（第三次为正式结果；第一次作废：恢复失败；第二次被取代） |",
    "| 10 冒烟运行 | **通过**（补充后：冒烟重跑 `smoke_v2/` 为正式结果；第一次作废；第二、三次被取代） |")
s = s.rstrip('\n') + '''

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
'''
wr('PROGRESS.md', s)
print('report', sha('report.md'), 'PROGRESS', sha('PROGRESS.md'))
