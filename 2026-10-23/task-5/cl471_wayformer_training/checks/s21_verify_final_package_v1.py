"""Verify FINAL_PACKAGE_CL471_20261123T143521.md.  Fixed before its run; named files only.
A  every row `path` | `64-hex` : the digest is the SHA-256 of that file now
B  every command of a remote/ script equals that script's own header line `#   python remote/ssh142.py ...`
C  the six launch rows say 相符 and their digests occur in the CL583 ruling
D  no bracketed optional argument and no --once in any command of the list"""
import hashlib
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
text = (H / 'FINAL_PACKAGE_CL471_20261123T143521.md').read_text(encoding='utf-8')
ruling = (H.parent / 'cl583_cl471_r5_final' / 'RULING_CL471_R5_FINAL_NO_R6.md').read_text(encoding='utf-8')
bad, n = [], {'A': 0, 'B': 0, 'C': 0, 'D': 0}


def check(kind, ok, what):
    n[kind] += 1
    print('%s %s %s' % ('OK  ' if ok else 'DIFF', kind, what))
    if not ok:
        bad.append(what)


for line in text.splitlines():
    cells = [c.strip() for c in line.split('|')]
    paths = [c for c in cells if re.fullmatch(r'`[^`]+\\[^`]+`', c)]
    hexes = [c for c in cells if re.fullmatch(r'`[0-9a-f]{64}`', c)]
    if paths and hexes:
        rel = paths[0].strip('`')
        p = (H / pathlib.PureWindowsPath(rel).as_posix()).resolve()
        check('A', p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == hexes[0].strip('`'), rel)
        cmds = [c.strip('`') for c in cells if c.startswith('`python ')]
        for c in cmds:
            check('D', '[' not in c and '--once' not in c, c[:80])
        if rel.startswith('remote\\') and rel.endswith('.sh') and cmds:
            m = re.search(r'^#\s+(python remote/ssh142\.py .*)$', p.read_text(encoding='utf-8'), re.M)
            check('B', bool(m) and cmds[0] == m.group(1), rel)
launch = [l for l in text.split('## 1 ')[0].splitlines() if l.startswith('| ') and l.count('`') >= 4]
for l in launch:
    h = re.findall(r'`([0-9a-f]{64})`', l)
    check('C', l.rstrip().endswith('| 相符 |') and bool(h) and h[0] in ruling, l[:40])
check('C', len(launch) == 6, 'six launch rows: %d' % len(launch))
print('VERIFY_FINAL_PACKAGE A=%d B=%d C=%d D=%d differences=%d %s' % (n['A'], n['B'], n['C'], n['D'], len(bad), bad))
sys.exit(1 if bad else 0)
