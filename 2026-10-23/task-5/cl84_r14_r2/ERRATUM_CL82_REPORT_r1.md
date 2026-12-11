# 勘误附记 r1：`CL82_REPORT.md` 两处描述（CL v0.84 P4）

状态：勘误附记，**只新增，原件不改**。

被勘误文件：`T5\cl82_dev_v1_evidence\CL82_REPORT.md`，SHA-256 `3d4675ab972272ac3e14f8a01e8da6b619fe47d6aec06398ca6dbab7ef5be656`（本机实算）。

本附记放在 CL v0.84 交付目录。提示没有指定 P4 附记的位置，这样也不在 CL82 已交付目录里新增文件。

## 1. §3.1 第 91 行：进程分类修改不是"更严"

**原文**（第 91 行）：

> 处理：分类改为**更严**的规则，而不是删名单：……

**更正为**：

> 处理：纠正账本守护进程误分类，改用明确例外名单（只允许自身 shell 与账本守护）。

两条规则之间不是单向包含关系。新规则在一些情况下更严，在另一些情况下更宽，不能概括为"更严"。

| 进程（命令行含项目根） | 旧规则：命中观察名单即为作业 | 新规则：例外名单之外一律为作业 |
|---|---|---|
| 账本守护 `…/production_entry.py --config <cfg> serve` | 作业，停止（命中名单中我自行加入的 `production_entry`） | 不是作业 |
| 本脚本父进程 `sh -c <python> -B -` | 不是作业（不命中名单） | 不是作业（例外 a） |
| 其他项目进程，命令行不含任何名单词 | 不是作业 | 作业，停止 |
| 其他项目进程，命令行含名单词 | 作业 | 作业 |

**依据**

- 新规则：最终版 `scripts\remote_cl82.py`（`7db6fda469a2009c1a6bb9dbd874c570921a9d4819bd488ca2dc27cddf2921b5`）第 199–227 行 `proc_scan`。
- 旧规则的判定逻辑：
  - 阶段 B 的 `cl81_b0_supplement\stage_b\remote_stage_b_b0.py`（`4a0932ffedfe85f59ce2b8464cbae0f961238f3d959ac53538de1e8bd7913f66`）第 117–132 行：命令行同时含名单词与项目根，即判为作业；
  - CL82 PREFLIGHT 第 1 次的 `PAYLOAD.json` `watch_names`：12 个名单词，含 `production_entry`、`corrected_target_gate`、`run_dynamic_autobot_sample`、`train.py`；
  - 同次 `stdout.jsonl`：pid 893054 的 `watch_hits` 为 `["production_entry"]`，被列为问题；本脚本父外壳 pid 2240894 的 `watch_hits` 为 `[]`，没有被列为问题。

**限制**：PREFLIGHT 第 1 次实际送出的脚本（`f666f7a9bcc04eb5497be2fbed70a429fc6b3dc0748f5b7344f11bacb137fa7f`）没有在本地保留，只留下了它的 SHA。上表"旧规则"一列，是根据阶段 B 脚本、CL82 §3.1 与该次 stdout 记录所示的行为写的，不是对该文件本身的复核。

## 2. §3.2 第 113 行：Unpickler 放行名单实际新增的内建类型

**更正**：不写"补了 int"。R2 第 2 次之前，放行名单**新增 8 个内建类型**，逐一列名：

1. `builtins.int`
2. `builtins.float`
3. `builtins.str`
4. `builtins.bool`
5. `builtins.bytes`
6. `builtins.list`
7. `builtins.dict`
8. `builtins.tuple`

**依据与可核范围**

- 新增项的名单取自 CL82 报告 §3.2 第 113 行原文。修改前的脚本（`25eb3ba5f57528a4b467d396d5048bffbae942a4349c0ab4dd9d8104639c6a28`）没有在本地保留，所以"哪些是新增"无法用文件差异独立复核；可独立核对的是最终名单。
- 最终版 `remote_cl82.py`（`7db6fda4…`）第 114–117 行，名单全文如下：
  - 内建 15 个：`set` `frozenset` `complex` `slice` `bytearray` `range` `object` `int` `float` `str` `bool` `bytes` `list` `dict` `tuple`；
  - 另有 `collections.OrderedDict`、`collections.defaultdict`、`copyreg._reconstructor`、`_codecs.encode`；
  - 外加 `numpy` 与 `numpy.*` 的全部全局名（第 129 行）。
- 实际出现的全局名：
  - R2 第 1 次（拒绝前记录，CL82 §3.2 第 112 行）：`builtins.int`、`collections.defaultdict`、`numpy.dtype`、`numpy.core.numeric._frombuffer`；
  - R2 第 2 次（`R2_SUMMARY.json` 第 9547 行 `unpickle_globals`）：上述 4 个，加上 `numpy.core.multiarray.scalar`。
  - 新增的 8 个内建类型中，只有 `int` 实际出现过；其余 7 个是预先放行的，没有被观测到。

**声明**：这次放宽只针对那一次读取。它不构成今后遇到拒绝就放宽名单的授权；以后任何放宽都须单独说明并获批准。
