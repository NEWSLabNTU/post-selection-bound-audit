"""CL436 supplement 10: second versions of the two undelivered drafts, as new files; the first versions stay as written.

Why, found on re-reading the drafts against the code and the raw records before delivery:
  1 point A proposed a release condition that the existing pre-access rehearsal cannot give: real_preaccess.py:104 calls
    only the noise hook's prepare, never the S1 hook's. Say so, and propose one that needs no code change.
  2 point E did not say that the integer zeros kept at zero support are more than addendum_cell keeps.
  3 the S26 sentence omitted /mnt/evo in environment.py (free-space check only).
  4 the gate row called an upper limit of exactly 0 an NA.
  5 the scan paragraph did not cover the other kinds of hit that section 6 of the scan prints.
  6 the extrema of the registered distributions are single action values; say so.
  7 names of the final scan and assembler.
Each replacement must match exactly once. Both outputs are created exclusively.
"""
import hashlib
import pathlib

S = pathlib.Path(__file__).resolve().parent.parent / 'report'
REPORT = [
    ("""导入路径错误不会被放行时的摘要核对发现。建议把"最终演练中每颗种子 S1 `status` 为 complete"列为放行前条件，不必改代码。""",
     """核心模块导入失败也不会被放行时的摘要核对发现：那里核的是磁盘上的文件。现有的访问前演练同样发现不了：`standin/real_preaccess.py:104` 只调用噪声挂钩的 `prepare`。建议把两项列为放行前条件，都不必改生产代码：
   1. 用最终部署包与正式启动环境跑一次替身全入口，每颗种子与跨种子的 S1 `status` 均为 `complete`；
   2. 访问之前，用正式配置与环境另跑一个审过的脚本，确认 S1 挂钩的 `prepare` 返回核心、没有失败类别（不碰真值）。"""),
    ("""v0.3 的规则没有要求互补压制。另外，支持为 0 时 `actions` 按实现规格留整数 0。""",
     """v0.3 的规则没有要求互补压制。另外，支持为 0 时主表各计数与伴随表的 `actions` 按实现规格第 31 行留整数 0。`addendum_cell` 会连这个 0 也去掉，所以**这一处比宿主宽**：写出的只能是 0，与同时写出的支持数 0 等价。修订第 3 节已写明；若要一律去掉，需要改修订并重建。"""),
    ("""真实路径只由两个已跳过的步骤和未调用的模块使用，读代码所得""",
     """真实数据路径只由两个已跳过的步骤和未调用的模块使用；`womdr` 里唯一的绝对路径 `/mnt/evo` 只用来查剩余空间。读代码所得"""),
    ("""| 门为 NA（6 种写法，含恰为 0） | 不通过 | 相同 |""",
     """| 门为 NA（5 种写法）或上限恰为 0 | 不通过；上限略小于 0 时通过 | 相同 |"""),
    ("""它们的目标是运行自己的新目录。这一条是读代码所得。""",
     """它们的目标是运行自己的新目录。第 6 节其余命中是 Python 的 `del`、变量名与文字，或捆入但本次入口不调用的运行脚本。这一条是读代码所得，没有逐一跟踪执行。
- **扫描第 2 节的命中：** `s10\\remote` 里是写入新文件的重定向与被内嵌的测试脚本文字；`exec\\remote` 里的旧脚本只被读过、未执行；`ssh_log.py` 写的是它自己的调用日志。"""),
    ("""G. **1,000 × 5 个复制值按 G 类留在 241 的种子文件里**，供跨进程算站点区间；不进跨种子文件。""",
     """G. **1,000 × 5 个复制值按 G 类留在 241 的种子文件里**，供跨进程算站点区间；不进跨种子文件。登记要求的分布项 min、max 与最大超界量本身是单个动作的值，只在支持超过 4 个场景时写出，不带任何标识。"""),
    ("""`check\\s27_scan_commands.py`（按 `s04` 扩展""", """`check\\s27_scan_commands.py`（最终一次输出 `records\\S32_scan_10_final.txt`；按 `s04` 扩展"""),
    ("""`check\\s29_assemble_10.py` 独占新建四个交付文件（输出 `records\\S29_assemble_10.txt`）""",
     """`check\\s29_assemble_10_r2.py`（取代从未运行的 `s29_assemble_10.py`）独占新建四个交付文件（输出 `records\\S33_assemble_10.txt`）"""),
]
CANDIDATE = [
    ("""例如正式部署时核心模块导入路径不对，`prepare` 只记下失败，读取照常进行，S1 就此失败且不能重读。建议在放行前的最终演练里，要求每颗种子的 S1 `status` 为 `complete`。""",
     """例如正式部署时核心模块导入失败，`prepare` 只记下失败，读取照常进行，S1 就此失败且不能重读。现有 `standin/real_preaccess.py:104` 只演练噪声挂钩的 `prepare`，发现不了这种错误。建议两项放行前条件：用最终包与正式环境跑替身全入口且 S1 均为 `complete`；访问前另跑一个审过的脚本，确认 S1 的 `prepare` 在正式配置与环境下没有失败。"""),
]
for src, dst, fixes in (('REPORT_BODY_10.md', 'REPORT_BODY_10_r2.md', REPORT),
                        ('FREEZE_CANDIDATE_BODY_dev32.md', 'FREEZE_CANDIDATE_BODY_dev32_r2.md', CANDIDATE)):
    text = (S / src).read_text(encoding='utf-8')
    for old, new in fixes:
        if text.count(old) != 1:
            raise SystemExit('STOP: expected one match for %r, found %d' % (old[:50], text.count(old)))
        text = text.replace(old, new)
    if (S / dst).exists():
        raise SystemExit('STOP: exists ' + dst)
    with open(str(S / dst), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print(len(fixes), 'replacements', hashlib.sha256((S / dst).read_bytes()).hexdigest(), dst)
