"""Does remote/read_ratio08_a0002.sh compute the ratio and the two triggers of CL1102?  Its own python part, on made-up timing files with known paces.
usage: python -B test_ratio_a0002.py NEW_DIR"""
import json
import subprocess
import sys
from pathlib import Path

work, src = Path(sys.argv[1]).resolve(), (Path(__file__).resolve().parents[1] / 'remote/read_ratio08_a0002.sh').read_text(encoding='utf-8')
code = src.split("<<'PY'\n")[1].split('\nPY\n')[0]
ROOT = '/tmp3/thsxw_mtr_formal/runs/'
assert code.count(ROOT) == 1
work.mkdir()
ok = []


def case(name, pace, n, want, skip=False):
    d = work / name
    for tag, rows in (('20261006-a0002', [(1, i, i * 1.0) for i in range(11029)] + [(2, i, 20000 + i * 1.0) for i in range(11029)] + [(3, 0, 40000.0)]),
                      ('20261008-a0002', [(2, i, 500 + (i + (skip and i > 50)) * pace) for i in range(n)])):
        p = d / ('cl829-mtr-nuplan-s' + tag) / 'runs/x'
        p.mkdir(parents=True)
        (p / 'timing_rank0.jsonl').write_text(''.join(json.dumps({'epoch': e, 'batch_idx': i + (skip and tag.startswith('20261008') and i > 50), 'end_s': t}) + '\n' for e, i, t in rows))
    r = subprocess.run([sys.executable, '-B', '-c', code.replace(ROOT, d.as_posix() + '/')], capture_output=True, text=True)
    out = r.stdout + r.stderr
    good = all(w in out for w in want)
    print('%s  %-14s %s' % ('PASS' if good else 'FAIL', name, out.strip().splitlines()[-1]))
    ok.append(good)


case('slow', 1.5, 900, ['file  1 batches     0-  246: 08 1.500 06 1.000 ratio 1.50\n', 'file  2 ', 'ratio 1.50  above 1.3: True'])
case('fast', 1.2, 300, ['ratio 1.20  above 1.3: False'])
case('very_slow_file', 1.9, 300, ['ratio 1.90  >= 1.8', 'above 1.3: True'])
case('too_early', 1.5, 150, ['not there yet, 50 batches to go'])
case('missing_batch', 1.5, 300, ['batch numbers of epoch 2 are not 0, 1, 2'], skip=True)
print('RESULT: %s (%d rows)' % ('PASS' if all(ok) else 'FAIL', len(ok)))
sys.exit(not all(ok))
