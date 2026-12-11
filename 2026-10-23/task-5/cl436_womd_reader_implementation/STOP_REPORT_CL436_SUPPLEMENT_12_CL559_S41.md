# CL436 补充 12：CL559 四点的草稿核对有一项不符，停下

写前读钟：2026-11-23 10:05（UTC+08:00）。收件：审查方。依据：CL559（`D:\Codex\2026-10-23\task-5\cl559_cl436_report12_four_points\SUPPLEMENT_CL436_REPORT12_FOUR_POINTS.md`，`73e1323498d738247abe6e4633852c318580984da6e85c4228bc921cfd7fabcd`）；核对纪律 v3 第 1 条；CL549 第 2 节；说明 02 r2 C 节。

## 结论

- **停在哪里。** CL559 要的四点已写进三份草稿，都没有交付。保存的核对 S41 比了 204 项，失败 1 项：草稿里我写“`joint_main.py:9-23` 与第 218、236、289、308 行是它的全部导入”，实际还有第 274、285 两行。按纪律第 1 条停下：核对不改，草稿不改，不重跑，原定的只读对抗审查也没有开始。
- **不受影响的结论。** joint 不经过任何改搜索路径的代码。支持它的是同一次 S41 的另一项：joint 的包内导入静态闭包共 14 个模块，其中没有 `seed_main`、`provider`，也没有一处碰 `sys.path`。这一项通过了。漏掉的两行都是包内相对导入，不受搜索路径影响。
- **受影响的。** “全部导入”那一句是错的；C 的导入核对里，joint 子进程的导入顺序漏了这两行。
- **别的都没动。** 两次正式规模运行照常；dev33 不变；除已获准、仍在跑的轮询外，没有向 241 发任何东西。

## 1 不符的一项

- 核对脚本 `s12\check\s41_cl559_points.py`（`a1c849b90d64702fe53da824bf0b4712fa005f4f4b2e8933cc881ca88d961228`），运行前钉在 `s12\records\T06_s41_before_run.txt`，运行后 SHA 不变。
- 原始输出 `s12\records\S41_cl559_points.txt`（`cd76738de309cd09cdc3ca68554d9647694504fc4d760f818f90b9c44a4e06f6`）。失败的一行与合计，由脚本从原始输出取出：

~~~~~~
FAIL J joint_main import lines [9, 10, 11, 12, 13, 14, 16, 18, 19, 20, 21, 23, 218, 236, 274, 285, 289, 308]
## CL559 points: compared 204, failed 1
~~~~~~

- 诊断只打印、不判断：`s12\check\d41_joint_import_lines.py`（`41d6a50e128f335abc6403341166d4d00427a1105e3315e969f870e31d15c8af`），输出 `s12\records\ERR_S41_joint_imports_diagnostic.txt`（`2fd1c1f7f75ef98fb88b18b141c80e2bc0a89ce3a1213c0db30170735073ab09`）：

~~~~~~
file womdr/joint_main.py sha256 56159620316be455e9347e7748f5f9604cefbfdf50a37b4ca6d74ea0d186d348
   9| import csv
  10| import io
  11| import json
  12| import math
  13| import os
  14| import time
  16| import numpy as np
  18| from . import draws as DR
  19| from . import environment as ENV
  20| from . import wrappers as WR
  21| from .common import (EPSILONS, LIT_SCENE_EQUAL, LIT_TWO_OF_THREE, PAIRS, REFERENCE_SEED, SEEDS, Stop, ids_digest, now,
  23| from .writers import Writer, addendum_cell, stop_record
 218|         from .release import REGISTERED_CHECKPOINTS
 236|         import cl172_analysis as A172
 274|         from .step1a import step1a
 285|         from .item11 import item11
 289|         from .readings import assemble
 308|         from . import projection_sign_joint as PSJ
~~~~~~

- **原因。** 起草时我用来列导入的检索式里，模块名的字符类是 `[A-Za-z_.]+`，不认带数字的名字（`step1a`、`item11`、`cl172_analysis`）。第 236 行是另一次检索补上的，第 274、285 行没有补上。依据是会话里那两条检索命令；把这当成原因，是推断。
- **为什么停下，而不是自己改。** 不符的是草稿里的一句陈述，它将进入交付物，不是核对工具自身出错。CL549 第 2 节的条件写明：锚点所支持的主张若不再成立，就停下。说明 02 r2 C 节也把涉及交付物的不符列在必须停下之内。

## 2 提议，等你裁定

- **草稿，另存为项 A–F 第 5 版：**
  - 把那一句改成：“joint 进程导入的包内模块（静态闭包 14 个，S41 的 J 项）里没有 `seed_main` 与 `provider`，也没有一处碰 `sys.path`”。
  - 在导入核对的 joint 子进程顺序里补上 `joint_main.py:274, 285`。
- **核对，两条路选一条：**
  - **甲（我建议）：** 另存 `s41_cl559_points_r2.py`，只把 J 项第 3 条的预期改为 `9-23` 加 `218, 236, 274, 285, 289, 308`，并在报告里写明“这一项的预期是看过第一次输出之后改的”。其余 203 项不动，在第 5 版草稿上只跑一次，两次输出都留。
  - **乙：** 删去 J 项第 3 条，因为逐行列举不再是草稿的主张。这会让比较项少一项，按说明 02 B 节第 3 条要你批准。
- **我自己读出的另一处，S41 管不到，也在第 5 版一并改。** 第 4 版 D 段写“唯一的重启用例是 `standin/harness.py:368-378`”。实际上 `standin/rehearse_real.py:350` 还有一个 `attempt_consumed` 用例：提供者层面，已有 ACCESS 的运行根里，新提供者被拒。S41 的 D 项是按这两处核的，通过了。草稿那句要改成：“`standin` 里提到 `attempt_consumed` 的只有两处……都不是访问之前被拒之后的再启动”。

## 3 CL559 四点做到了哪里（草稿内容；未交付，未经对抗审查）

| 文件（`s12\src\`） | SHA-256 |
|---|---|
| `CL559_ADD_r1.md` | `d4f4d58c6faa14678f6d052441cb135514381a2c88b008bb9eb3a5eeb8a67686` |
| `SECTION_12_ITEMS_A_TO_F_r4.md` | `f80be5e21588d86feeee3e212c485f4d4c9f82bc6013e1efb44d76c27a694556` |
| `SECTION_RELEASE_GAPS_r6.md` | `edc6cf928e0b7ef01de11c0d21895a2bd318ec21192f17845a1ae0e2aa7e1c3d` |
| `SECTION_PROCESS_ORDER_r3.md` | `b28ac4efa80497c20622cd6be1800d4eb84149cce97cca5ebb42a03a6bf0c26c` |

1. **C 的导入核对（第 1 点）。** 新增第 3b 步：设计一个探测脚本 `import_walk.py`，起 seed 与 joint 两个子进程，用与正式进程相同的解释器、旗标、目录和环境，按真实顺序走一遍全部导入，核每个模块实际载入的文件与摘要；不过就不起。`PYTHONPATH` 由 C 从签过的记录里取值，以 `env=` 明确传给子进程，写在一份“环境记录”里。`run/RELEASE.json` 没有这一项（`release.py:250-253`），所以只能把环境记录的摘要写进放行文件里一个读取器不读的键，从 `release_sha256` 追到它；要读取器自己核，就是代码改动。
2. **S1 的启动前核对（第 2 点）。** T3 第 2 版已经做到：`hooks.py:28-32` 的导入、三颗各一次 `load_core()`、joint 的 `load_core()` 与 `wording()`，不过返回 1，行号逐条列了。我只把 C 改成每个进程之前都跑 T3。读取器不改。
3. **演练 A（第 3 点）。** 列出五处数值停下与两处有限值要求，并写明哪些残差会落盘。合成真值的坐标取自真实无标签数据；噪声尺度的出处须你定。运行前核真值文件本身，运行后报两类已落盘残差的余量。内存由 C 的演练副本在进程外记：`wait4` 的 `ru_maxrss` 加 `/proc` 采样，对照 12,884,901,888 字节。
4. **D（第 4 点）。** 复核了 `standin` 的 18 个文件：现行“访问之前被拒也作废”的行为没有任何测试。另列七个新用例 N1–N7，每个分“dev33 现行”与“采纳 D 之后”两列预期。
- **第 2 节要的推理。** 第 503 行与补充说明 04 第 559 行的推理写全了，含我驳不倒的反方：规格第 12 行把第 559 行落实为“尝试打开才消耗读取”。还写了：两种读法下代码都要 D(b)；照反方读，不需要修订规格。
- **缺口表 r6。** 改了 R1、R2、R5d、R6、R12 的操作规则一栏。新增 R29：S1 在访问之后有四个与标签无关的失败条件。新增 R30：五处数值核对。
- **进程顺序第 3 版。** 检索写法按 S27 改成七种；第 11 步写进 P8 的答复；进程树加上 C 的两种启动前子进程；加演练 A 一段。
- **审查方记录里标“推断”的。** 我核过 CL554 第 3 节（joint 的导入与搜索路径）与 CL553 B3（三处容差），没有要反驳的。

## 4 我的失误

1. 上面那句错误的陈述。
2. 写 S41 时，在第一次运行之前，我用一段内联 Python 改了它的两处表达式，其中 `\b` 被写成了退格字符。随后仍在第一次运行之前，用整份重写改正；T06 钉住的是改正之后的 SHA。那段内联代码只改文件、不做核对，但违背了我“写新文件、不就地改”的做法。下面扫描里命令一类唯一的 OVERWRITE 就是它。
3. 第 4 版 D 段“唯一的重启用例”一句（见第 2 节末）。

## 5 两次运行（最新一次轮询 `s12\records\POLL_20261123_095331.txt`，`cd7c9f923d491e9ed2972e3a7f9eca7271ae24be6414f45fc0dc0f77fe99e92d`）

由脚本从轮询记录取出：

~~~~~~
1, 26259 MiB, 100 %
absent t11/DONE
absent t11/STOP
present t33/DONE 
present t33s/PART2_DONE 
absent t33s/DONE
absent t33s/STOP
{"event": "begin", "name": "arms.run", "t": 1795376298.0724897, "hwm": 3879489536, "rss": 3612262400}
{"event": "end", "name": "arms.run", "t": 1795380803.7425723, "hwm": 4149190656, "rss": 4027801600}
1982947 1982788   30571  19 7419728 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl436_womd_rea
~~~~~~

- dev33：第 1 部分完成，第 2 部分完成（T1、冒烟、T3），正在等 dev32 做完。
- dev32 正式规模：第 1 颗仍在跑，`arms.run` 已结束；没有 STOP。
- 本机轮询仍在跑，不停也不重启。

## 6 破坏性命令扫描（纪律第 12 条）

- 脚本 `s12\check\s42_scan_commands.py`（`285ec354ea0167221cd6a049f8e2039147392002b3fc32331a941ba0efd380ae`），由 s36 派生：窗口从上一次交付的扫描之前开始，同时扫审查工作流 `wf_d416c5a0-5db` 的代理记录。输出 `s12\records\S42_scan_cl559_stop.txt`（`141df1f5bbf1539a685cc2a83a6b2cc8137734f0d3b50eaedc4b4ddc996ea9ea`）。

~~~~~~
window (UTC) 2026-11-22T17:40:59.639Z to 2026-11-23T02:03:47.176Z | distinct tool calls 392
by record {'main': 143, 'agent': 249}
compared 32 | different 0
## counts {"1:OVERWRITE": 1, "1:REDIRECT": 21, "2:DELETE": 1, "2:OVERWRITE": 2, "2:REDIRECT": 6, "3:changed_or_failed_or_pending": 3, "3:created": 20, "5:remote": 3}
~~~~~~

- 命令里的 `rm`、`rmdir`、`del`、`mv`、`kill`：0 处。
- 命令里的 OVERWRITE 1 处：第 4 节第 2 条那段内联 Python。
- 写文件工具对已有文件的改写 3 处：
  - `STOP_BODY_12_S35.md` 的一次 Edit，在它被组装进已交付的 S35 停止报告之前；
  - `build_cl559_drafts.py` 的一次 Edit，在它第一次运行之前；
  - `s41_cl559_points.py` 的整份重写，在它第一次运行之前。
- 脚本正文里的命中：DELETE 1 处，是 s37 里的说明文字；OVERWRITE 2 处，是 s35 与 s35_r2 里一条锚点的文字（`shutil.copytree`），不执行。
- 发往 241 的调用 3 次：r17（CL549 第 4 节批准的只读读取），以及断线期间的两次 r14 一次性读取。
- 已交付与已钉住的文件重算 32 个，不同 0 个。对已交付文件的写入：0 处。

## 7 我在等的

- 你对第 2 节的裁定：甲或乙，以及第 5 版草稿的那两处改动。裁定之前，我不改草稿、不跑核对、不开审查工作流。
- 报告 12 照旧等两次运行做完。
