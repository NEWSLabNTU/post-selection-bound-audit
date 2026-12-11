"""CL436 supplement 10: assemble the stop report. Supersedes s06_assemble.sh, which was never run.

Why: the body cited S05 (cut at 170 characters) for "only read", omitted one awk among the read-only commands, and
named S07 as the final scan. The body file stays as written; the corrections below are applied on the way out, each
must match exactly once. Creates one new file; never overwrites.
"""
import hashlib
import pathlib

S = pathlib.Path(__file__).resolve().parent.parent
OUT = S.parent / 'STOP_REPORT_CL436_SUPPLEMENT_10_C02.md'
SCAN = S / 'records' / 'S10_scan_final.txt'
FIX = [
    ('`S04_scan_preview.txt`、`S07_scan_final.txt`', '`S04_scan_preview.txt`、`S07_scan_final.txt`、`S10_scan_final.txt`'),
    ('| 运行器 `check\\run_check.sh`',
     '| `check\\s08_window_commands.py` | `ee847a6ffd1dcfe3db9b80dbdbba8ad82dc88237736acb3bb5bb623618157057` | '
     '`S08_window_commands.txt` | 0 |\n| 运行器 `check\\run_check.sh`'),
    ('只读的 `grep` 与通读', '只读的 `grep`、`awk` 与通读'),
    ('未执行（S05 A 节）', '未执行（S08 列有 13:06 之前各命令的全文，S05 A 节列有全部命令的开头）'),
    ('用 `s10\\check\\s06_assemble.sh` 把本文',
     '用 `s10\\check\\s09_assemble_r2.py`（取代从未运行的 `s06_assemble.sh`，输出记入 `s10\\records\\S11_assemble.txt`）把本文'),
    ('`s10\\records\\S07_scan_final.txt`\n', '`s10\\records\\S10_scan_final.txt`\n'),
]
text = (S / 'report' / 'STOP_REPORT_BODY.md').read_text(encoding='utf-8')
for old, new in FIX:
    if text.count(old) != 1:
        raise SystemExit('STOP: expected one match for %r, found %d' % (old, text.count(old)))
    text = text.replace(old, new)
text += '~~~~text\n' + SCAN.read_text(encoding='utf-8', errors='replace') + '~~~~\n'
with open(OUT, 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print('corrections applied', len(FIX))
print(hashlib.sha256(OUT.read_bytes()).hexdigest(), OUT.name)
