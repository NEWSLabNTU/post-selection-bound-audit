"""Every finished run of one base folder against the run of the same name another version left: all records with the same bytes but F_statistics, which has the one
column more and one sentence more in its header, and the files of the joint step with the same bytes but the time in the exit record. Supersedes
with_without44.py (kept): a record written again under a name with a number, F_statistics_3, is the same record. A run whose seeds were not all handed over is compared as far as it went. Test only, reads both, writes nothing.
Usage: with_without45.py <base folder> <base folder of the other version> <run folder> [...]"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / 'code')]
import check_records42 as K
from store41 import need

J = lambda p: json.loads(Path(p).read_bytes())
NEW, bad, seen = 'Sdonor_choice', 0, 0


def records(root):
    got = {}
    for p in sorted((root / 'admin').glob('HANDED_*.json')):
        for f in J(p)['folders']:
            for x in Path(f).iterdir():
                if '.' not in x.name:
                    key = (p.name[7:15], re.sub(r'_\d+$', '', x.name))
                    need(key not in got, 'a_record_twice')
                    got[key] = x
    return got


def joint(root):
    """The files of the last joint step, the time taken out of the exit record."""
    steps = sorted((root / 'admin').glob('JOINT_step_*.json'))
    if not steps:
        return None
    got = {p.name: p.read_bytes() for p in Path(J(steps[-1])['folder']).iterdir()}
    x = json.loads(got.pop('MTR_F_EXIT.json'))
    need(x.pop('at_ns') > 0, 'exit_record')
    return dict(got, exit=x)


new, old, *runs = sys.argv[1:]
need(runs, 'no_run_named')
for run in runs:
    a, b = records(Path(new) / run / 'root'), records(Path(old) / run / 'root')
    differ = sorted({n for _, n in set(a) & set(b) if any((s, n) in a and (s, n) in b and a[s, n].read_bytes() != b[s, n].read_bytes() for s in ('20261006', '20261007', '20261008'))})
    more, same_head = [], []
    for s in ('20261006', '20261007', '20261008'):
        if (s, 'F_statistics') in a and (s, 'F_statistics') in b:
            (h, v), (g, w) = (K.record(x[s, 'F_statistics'].read_bytes()) for x in (a, b))
            if not g['gate']['pass']:                    # nothing of the policies is stored then, with or without the column
                same_head.append(a[s, 'F_statistics'].read_bytes() == b[s, 'F_statistics'].read_bytes())
                continue
            more.append((sorted(k for k in set(h) | set(g) if h.get(k) != g.get(k)), [k for k in v if k not in w], [k for k in w if k not in v or v[k].tobytes() != w[k].tobytes()], h['arrays'][:-1] == g['arrays'] and h['arms'].startswith(g['arms'] + '; Sdonor_choice = ')))
    ok = bool(a) and set(a) == set(b) and differ == ['F_statistics'] * bool(more) and all(m == (['arms', 'arrays'], [NEW], [], True) for m in more) and all(same_head)
    x, y = joint(Path(new) / run / 'root'), joint(Path(old) / run / 'root')
    ok = ok and x == y
    seen, bad = seen + 1, bad + (not ok)
    print('ok  ' if ok else 'FAIL', run, 'records', len(a), len(b), 'the same names', set(a) == set(b), '| other bytes in', differ, '| F_statistics', len(more), 'times', more[:1], '| seeds that did not pass', same_head, '| joint files', len(x or {}), 'the same', x == y, flush=True)
print('checks=%d failed=%d' % (seen, bad))
sys.exit(bool(bad))
