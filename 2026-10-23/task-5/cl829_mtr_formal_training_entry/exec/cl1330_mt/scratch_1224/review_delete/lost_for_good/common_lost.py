import os, time
from pathlib import Path
H = Path(__file__).resolve().parent
R = str(H.parents[2])
S = r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad'
listed = [eval(l.strip().rstrip(','))[0] for l in (H.parent / 'real_list.txt').read_text('utf-8').splitlines() if l.strip()]
low = {x.lower() for x in listed}
T0 = time.mktime((2026, 12, 24, 1, 17, 0, 0, 0, -1))
def ent(p):
    q = p[len(S) + 1:].split('\\')
    for i in range(1, min(len(q), 4) + 1):
        if (S + '\\' + '\\'.join(q[:i])).lower() in low: return '\\'.join(q[:i])
def rows(n):
    r = []
    for x in (H / n).read_text('utf-8', 'surrogatepass').split('\n'):
        q = x.split('\t')
        if len(q) == 4 and q[1] != 'LINK': r.append((q[0], int(q[1]), float(q[2]), float(q[3])))
    return r
def L(p): return p if p.startswith('\\\\?\\') else '\\\\?\\' + p
