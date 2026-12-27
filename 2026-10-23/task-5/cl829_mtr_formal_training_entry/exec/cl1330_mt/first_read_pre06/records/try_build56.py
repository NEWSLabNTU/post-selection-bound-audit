"""Tries make_delivery56.py on the small pair's reading (READ_SMALL_PAIR_1.txt), before the numbers of 241 are there. Its output is thrown-away text in scratch.
Cases: as it is -> built; an interval typed inward -> refused; a missing record line -> named in the table."""
import json
import re
import subprocess
import sys
from pathlib import Path
X = Path(__file__).resolve().parents[1]
N = X.parent / 'scratch_1224/pre06' / sys.argv[1]
N.mkdir()
text = (X / 'records/READ_SMALL_PAIR_1.txt').read_text('utf-8').replace('peak see the step MB', 'peak 5335 MB')
num = {}
for k, p in (('planted', text.split('== planted')[1].split('== blank')[0]), ('blank', text.split('== blank')[1])):
    f = lambda pat: float(re.search(pat, p).group(1))
    num[k] = dict(band={w: [float(v) for v in re.search(w + r' (\S+) mm, band (\S+) to (\S+)', p).groups()] for w in ('W4', 'W2', 'W1')},
                  gain_at_choice=f(r'compared \d+ \| largest difference (\S+) mm'), gain_all=f(r'replacements \d+ \| largest difference (\S+) mm'), gain_ceval=0.)
draft = (X / 'draft_pre06.md').read_text('utf-8')
cases = dict(as_it_is=(draft, text), inward=(draft.replace('[0.708, 1.462]', '[0.709, 1.461]'), text), fault=(draft, text.replace('NOT AS ASKED 0 []', "NOT AS ASKED 1 ['blank: W4']")), no_record=(draft, text.replace("  ok   the two records are there, at the first try", "  BAD  the two records are there, at the first try", 1)))
for name, (d, t) in cases.items():
    q = N / name
    q.mkdir()
    (q / 'READ.txt').write_text(t, 'utf-8')
    (q / 'NUMBERS.json').write_text(json.dumps(num), 'utf-8')
    (q / 'APART.txt').write_text('one line\n', 'utf-8')
    (q / 'console.txt').write_text('2026-12-26 00:07:41 run.sh pid 143300\n', 'utf-8')
    (q / 'draft.md').write_text(d, 'utf-8')
    r = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(X / 'make_delivery56.py'), str(q / 'draft.md'), str(q), str(q / 'OUT.md')], capture_output=True, encoding='utf-8')
    print('==', name, 'exit', r.returncode, '| expected', 1 if name in ('inward', 'fault') else 0)
    print(r.stdout[-900:], r.stderr[-600:])
    if (q / 'OUT.md').exists() and name != 'inward':
        o = (q / 'OUT.md').read_text('utf-8')
        print(o[o.index('## 三'):o.index('- 带用另一种')], o[o.index('## 一'):o.index('## 二')])
