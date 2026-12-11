"""CL436 supplement 12: revision 2 of the rule 13 report's body and of its assembler, before anything was assembled.

Why: the line range of make_release ends one line early (the read is at 931); a recursive search piped to head need not
read every file, so the report must say "searched", not "read"; C042 printed no name; the scan statement was absent.
"""
import difflib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent.parent


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def sub(text, old, new):
    need(text.count(old) == 1, 'anchor %r' % old[:50])
    return text.replace(old, new)


src = (S / 'src/STOP_BODY_12_RULE13.md').read_text(encoding='utf-8')
body = sub(src, '`standin/cohort.py:925-930`', '`standin/cohort.py:925-931`')
body = sub(body, '其中 8 条递归读了整个任务根目录。', '其中 8 条是以整个任务根目录为范围的递归内容检索或读取。')
body = sub(body, 'A001、A080 打开根下所有 `.md`；A067 所有 `.json`；', 'A001、A080 检索根下所有 `.md`；A067 所有 `.json`；')
body = sub(body, 'A119（22:55，本补充内）读了 `cl250_womd_eval_ledger_forward` 的全部文件；A106 读了五个 WOMD 任务目录的全部文件',
           'A119（22:55，本补充内）检索范围是 `cl250_womd_eval_ledger_forward` 的全部文件；A106 是五个 WOMD 任务目录的全部文件。接了 `head` 的检索是否读完，不知道')
body = sub(body, 'A056、A086、C042 在 241 上列过评估侧账本目录的文件名',
           'A056、A086 在 241 上列过评估侧账本目录的文件名；C042 按名字查找过 `womd_eval` 路径，没有输出')
body = sub(body, '## 5 尚未完成', '''## 5 破坏性命令扫描（第 12 条）

- 范围：23:00:30（上次交付之前）到本报告生成之前，本会话的全部工具调用，与这段时间命令里点名的本补充脚本正文（附四）。
- 直接执行的删除、移动、终止进程、覆盖写：0 处。重定向写的都是新文件，`MEMORY.md` 是追加。`Write` 均为新建。
- 脚本正文里的一处 OVERWRITE 命中，是上一份报告改稿脚本里引用的说明文字。
- 此前交付与点名固定的 5 个文件重算，差异 0（只比这 5 个）。
- 运行中的序列按已部署的脚本继续写它自己的新目录。扫描之后只有：独占新建本报告、计算 SHA、新增一个记忆文件并追加索引、发送。

## 6 尚未完成''')
asm = (S / 'check/s15_assemble_rule13.py').read_text(encoding='utf-8')
asm = sub(asm, "'src/STOP_BODY_12_RULE13.md'", "'src/STOP_BODY_12_RULE13_r2.md'")
asm = sub(asm, "'S14_scan_final.txt'", "'S14_scan_final_r2.txt'")

out = [(S / 'src/STOP_BODY_12_RULE13_r2.md', body), (S / 'check/s15_assemble_rule13_r2.py', asm)]
need(not any(p.exists() for p, _ in out), 'output exists')
for p, text in out:
    with open(str(p), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
sys.stdout.writelines(difflib.unified_diff(src.splitlines(True), body.splitlines(True), 'body', 'body r2', n=0))
