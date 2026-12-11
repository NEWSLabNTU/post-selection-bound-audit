"""CL436 supplement 10A: assemble the stop report from its body, the dev31-vs-dev30 diff and the raw scan.

Creates one new file; never overwrites.
"""
import hashlib
import pathlib

S = pathlib.Path(__file__).resolve().parent.parent
OUT = S.parent / 'STOP_REPORT_CL436_SUPPLEMENT_10A_C02.md'
PARTS = (('附一：dev31 对 dev30 的 diff（`s10\\stage\\dev31_vs_dev30.diff`）', S / 'stage' / 'dev31_vs_dev30.diff', 'diff'),
         ('附二：扫描原始输出（`s10\\records\\S13_scan_10A.txt`）', S / 'records' / 'S13_scan_10A.txt', 'text'))
text = (S / 'report' / 'STOP_REPORT_BODY_10A.md').read_text(encoding='utf-8')
for title, path, kind in PARTS:
    text += '\n## %s\n\n~~~~%s\n%s~~~~\n' % (title, kind, path.read_text(encoding='utf-8', errors='replace'))
with open(str(OUT), 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print(hashlib.sha256(OUT.read_bytes()).hexdigest(), OUT.name)
