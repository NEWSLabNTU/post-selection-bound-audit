"""CL436 supplement 12: create revision 2 of the stop report at the task root, exclusively; never overwrites.

The appendices are the saved records, byte for byte as text.
"""
import hashlib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent.parent
OUT = S.parent / 'STOP_REPORT_CL436_SUPPLEMENT_12_ITEM_J_r2.md'
FENCE = '~~~~~~'
PARTS = [('附一：失败核对的第一次原始输出', 'S01_item_J.txt'),
         ('附二：失败项的上下文（只列示，不判断）', 'S03_failed_item_context.txt'),
         ('附三：停下时 241 上的状态', 'SSH_r09_state_at_stop.txt'),
         ('附四：脚本与产物的 SHA', 'S04_stop_state.txt'),
         ('附五：破坏性命令扫描原始输出', 'S05_scan_final_r2.txt')]


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


need(not OUT.exists(), 'output exists')
text = (S / 'src/STOP_BODY_12_ITEM_J_r2.md').read_text(encoding='utf-8').rstrip('\n') + '\n\n---\n'
for title, name in PARTS:
    raw = (S / 'records' / name).read_bytes()
    body = raw.decode('utf-8', 'replace').replace('\r\n', '\n').rstrip('\n')
    need(FENCE not in body, 'fence inside ' + name)
    text += '\n## %s（`s12\\records\\%s`，`%s`）\n\n%stext\n%s\n%s\n' % (
        title, name, hashlib.sha256(raw).hexdigest(), FENCE, body, FENCE)
data = text.encode('utf-8')
with open(str(OUT), 'xb') as f:
    f.write(data)
need(OUT.read_bytes() == data, 'written bytes differ')
print(hashlib.sha256(data).hexdigest(), len(data), OUT.name)
