"""CL436 supplement 12: revision 2 of the stop report's body and of its assembler, as new files.

Why: STOP_REPORT_CL436_SUPPLEMENT_12_ITEM_J.md (be48f034..., assembled, not sent) says that the scan has one OVERWRITE
match in section 1. Its own appendix has two: the second is a search of mine whose search text holds the copy command.
Changed: that statement, the line that says which report this is, one line in section 5, and the list of steps after
the scan. Nothing else. The scan script is run again unchanged, into a new record, so that the window covers this step.
"""
import difflib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent.parent
OLD_SHA = 'be48f03454c332b844aec56b7cc513af62034a4d84514e1ce9b1ae2e3a8a57c5'


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def sub(text, old, new):
    need(text.count(old) == 1, 'anchor %r' % old[:60])
    return text.replace(old, new)


src = (S / 'src/STOP_BODY_12_ITEM_J.md').read_text(encoding='utf-8')
body = sub(src, '本文件不是 `REPORT',
           '**本文件取代 `STOP_REPORT_CL436_SUPPLEMENT_12_ITEM_J.md`（`%s`，已生成、未发送，原样保留）：** '
           '只更正其中对扫描 OVERWRITE 命中数的说明，并相应补记经过。\n\n本文件不是 `REPORT' % OLD_SHA)
line = [x for x in src.split('\n') if x.startswith('  - 第 1 节那一处 OVERWRITE')]
need(len(line) == 1, 'scan sentence')
body = sub(body, line[0],
           '  - 第 1 节的 OVERWRITE 命中有 2 处：22:33:52 用 `cp -n` 新建 `s12\\check\\run_check.sh`（目标目录是新的，不覆盖）；'
           '22:59:13 是一条检索命令，检索词里含有这条复制命令的文字，只读。重定向写的是新文件，`MEMORY.md` 是追加。')
body = sub(body, '- 有 5 条命令含内联 Python',
           '- 本停止报告第一次生成时把扫描的 OVERWRITE 命中写成 1 处，而它自己的附录是 2 处。发送前发现，另存本版，未改原件。\n'
           '- 有 5 条命令含内联 Python')
body = sub(body, '脚本正文里的命中：标记与输出的重定向', '脚本正文里的命中：说明文字、标记与输出的重定向')

asm = (S / 'check/s06_assemble_stop.py').read_text(encoding='utf-8')
asm = sub(asm, "'STOP_REPORT_CL436_SUPPLEMENT_12_ITEM_J.md'", "'STOP_REPORT_CL436_SUPPLEMENT_12_ITEM_J_r2.md'")
asm = sub(asm, "'src/STOP_BODY_12_ITEM_J.md'", "'src/STOP_BODY_12_ITEM_J_r2.md'")
asm = sub(asm, "'S05_scan_final.txt'", "'S05_scan_final_r2.txt'")
asm = sub(asm, 'create the stop report at the task root', 'create revision 2 of the stop report at the task root')

out = [(S / 'src/STOP_BODY_12_ITEM_J_r2.md', body), (S / 'check/s06_assemble_stop_r2.py', asm)]
need(not any(p.exists() for p, _ in out), 'output exists')
for p, text in out:
    with open(str(p), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
sys.stdout.writelines(difflib.unified_diff(src.splitlines(True), body.splitlines(True), 'body', 'body r2', n=0))
