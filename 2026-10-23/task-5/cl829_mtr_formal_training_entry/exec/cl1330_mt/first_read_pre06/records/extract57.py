"""The lines of the trials the delivery cites, copied from what 241 printed, without the sizes of the model's own displacements (', B .. mm' and the 'push' lines): before the first read
those go to mainline only (ruling of 12-25, records of first_read_s_donor). Usage: extract57.py <new file>"""
import re
import sys
from hashlib import sha256
from pathlib import Path
X = Path(__file__).resolve().parents[1]
out = ['试算和零信号的结果，从 241 打印的原样抄出；去掉了模型自己位移大小的那几个数（首读前只交主线总表（二））。']
for f in ('records/site/a09_2.txt', 'records/site/b12_1.txt', 'records/site/b03_1.txt'):
    b = (X / f).read_bytes()
    out.append('== %s %s' % (Path(f).name, sha256(b).hexdigest()))
    seen = set()
    for l in b.decode('utf-8', 'replace').replace('\r', '').split('\n'):
        if re.match(r'(cal1|null\d\d|before06),', l) and l not in seen:
            seen.add(l)
            cut, n = re.subn(r'(\| S0 \d+ mm, noise \d+), B \d+ (\|)', r'\1 \2', l)
            assert n == 1, l
            out.append(cut)
b = (X / 'records/DESIGN_ORDER_2.txt').read_bytes()
out.append('== DESIGN_ORDER_2.txt %s，只抄次序和时刻' % sha256(b).hexdigest())
t = b.decode('utf-8').replace('\r', '').split('\n')
out += [l for l in t if re.match(r'2026-|\d  across|第二批|取第', l)]
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print(len(out), 'lines', sha256(Path(sys.argv[1]).read_bytes()).hexdigest())
