"""CL436 supplement 10B: assemble the stop report from its body and the raw scan. Creates one new file; never overwrites."""
import hashlib
import pathlib

S = pathlib.Path(__file__).resolve().parent.parent
OUT = S.parent / 'STOP_REPORT_CL436_SUPPLEMENT_10B_BUILD.md'
text = (S / 'report' / 'STOP_REPORT_BODY_10B.md').read_text(encoding='utf-8')
text += '\n## 附：扫描原始输出（`s10\\records\\S17_scan_10B.txt`）\n\n~~~~text\n%s~~~~\n' % (
    (S / 'records' / 'S17_scan_10B.txt').read_text(encoding='utf-8', errors='replace'))
with open(str(OUT), 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print(hashlib.sha256(OUT.read_bytes()).hexdigest(), OUT.name)
