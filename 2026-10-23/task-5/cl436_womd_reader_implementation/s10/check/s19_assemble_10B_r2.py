"""CL436 supplement 10B: assemble the stop report. Supersedes s18_assemble_10B.py, which was never run.

Why: the body gave the sub call as lines 93-97 (it is 93-96, seen when printing it), and did not explain the hits that
old remote scripts add to the scan by being read. The body file stays as written; each correction must match exactly
once. Creates one new file; never overwrites.
"""
import hashlib
import pathlib

S = pathlib.Path(__file__).resolve().parent.parent
OUT = S.parent / 'STOP_REPORT_CL436_SUPPLEMENT_10B_BUILD.md'
FIX = [
    ('第 93–97 行这一个', '第 93–96 行这一个'),
    ('- 18:52 之前的命中已在前两份报告说明。',
     '- 18:52 之前的命中已在前两份报告说明。18:57 以来新增的脚本正文命中来自旧的远端部署脚本：它们只被读出来参考，未执行。'
     '第 5 节里新增的两处 `ssh_log` 命中也都是本地命令（读包装器源码与旧脚本；本次扫描命令里检索这个词）。'),
    ('用' if False else '`s10\\check\\s18_assemble_10B.py` 拼成新文件（输出记入 `S18_assemble_10B.txt`）',
     '`s10\\check\\s19_assemble_10B_r2.py`（取代从未运行的 `s18_assemble_10B.py`）拼成新文件（输出记入 `S21_assemble_10B.txt`）'),
]
text = (S / 'report' / 'STOP_REPORT_BODY_10B.md').read_text(encoding='utf-8')
for old, new in FIX:
    if text.count(old) != 1:
        raise SystemExit('STOP: expected one match for %r, found %d' % (old, text.count(old)))
    text = text.replace(old, new)
text += '\n## 附：扫描原始输出（`s10\\records\\S20_scan_10B_final.txt`）\n\n~~~~text\n%s~~~~\n' % (
    (S / 'records' / 'S20_scan_10B_final.txt').read_text(encoding='utf-8', errors='replace'))
with open(str(OUT), 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print('corrections applied', len(FIX))
print(hashlib.sha256(OUT.read_bytes()).hexdigest(), OUT.name)
