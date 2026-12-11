"""CL739 supp 13 own tool (inventory, not a check): for every backticked line reference in the r2 record, print the
line it points to in the version tree named by its section, and where the same text sits in final2.
File of a bare `:N` = last file named earlier on the same record line, except the overrides below.
usage: python -I -B show_ref_lines.py RECORD DISPATCH_DIR FINAL2_CODE"""
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
REF = re.compile(r'`((?:[\w./-]+\.py)?):(\d+)`')
rec, base, f2 = sys.argv[1:4]
# record line ranges -> version tree of run_planted.py / supp07.py named in that section
SECTIONS = [((22, 22), 'v1_3_r2'), ((24, 24), None), ((38, 48), 'v1_3'), ((72, 72), 'v1_3_r2'),
            ((83, 90), 'v1_3_r3'), ((102, 110), 'v1_3_r4'), ((119, 156), 'v1_3_r5')]
OVERRIDE_FILE = {(41, 106): 'run_planted.py', (133, 24): 's07_watchdog.py', (22, 446): 'run_planted.py'}
L24_TREES = {401: 'v1_3_r2', 439: 'v1_3_r2', 452: 'v1_3_r2', 522: 'v1_3', 534: 'v1_3_r2'}


def lines(tree, fn):
    p = os.path.join(base, tree, 'code', 'cl162', fn) if tree else os.path.join(f2, 'cl162', fn)
    return open(p, encoding='utf-8').read().split('\n')


for i, line in enumerate(open(rec, encoding='utf-8').read().split('\n'), 1):
    last = None
    for m in REF.finditer(line):
        fn = (m.group(1) or '').split('/')[-1] or None
        if fn:
            last = fn
        fn = OVERRIDE_FILE.get((i, m.start()), fn or last)
        if fn is None and i in range(100, 157):
            fn = 'run_planted.py'
        tree = None
        for (a, b), t in SECTIONS:
            if a <= i <= b:
                tree = t
        if i == 24:
            tree = L24_TREES[m.start()]
        n = int(m.group(2))
        src = lines(tree, fn)
        txt = src[n - 1].strip() if n <= len(src) else '<beyond end>'
        fin = lines(None, fn)
        same = [k + 1 for k, x in enumerate(fin) if x.strip() == txt]
        print('L%d c%d\t%s:%d @%s\t| %s\t| final2 same-text at %s; final2[%d]=%s'
              % (i, m.start(), fn, n, tree, txt[:90], same, n, fin[n - 1].strip()[:60] if n <= len(fin) else '-'))
