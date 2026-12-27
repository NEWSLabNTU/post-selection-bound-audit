"""Every finished run of one base folder against the run of the same name another version left: the same records with the same bytes, and beside them F_gain and F_pick and
nothing else; the files of the joint step with the same bytes but the time in the exit record. Supersedes with_without46.py (kept) for the change of 2026-12-25.
--spoiled: the supplement of the joint step could not be worked out in the new run: the main table and all else as in the other version, the supplement and the exit record not.
A run whose seeds were not all handed over is compared as far as it went. Test only, reads both, writes nothing.
Usage: with_without49.py [--spoiled] <base folder> <base folder of the other version> <run folder>[=<run folder there>] [...]"""
import json
import re
import sys
from pathlib import Path

J = lambda p: json.loads(Path(p).read_bytes())
NEW = re.compile(r'F_(gain|pick)(_\d+)?')


def records(root):
    got = {}
    for p in sorted((root / 'admin').glob('HANDED_*.json')):
        for f in J(p)['folders']:
            got.update({(p.name[7:15], Path(f).name, x.name): x.read_bytes() for x in Path(f).iterdir() if '.' not in x.name})
    return got


def joint(root):
    """The files of the last joint step, the time taken out of the exit record."""
    steps = sorted((root / 'admin').glob('JOINT_step_*.json'))
    if not steps:
        return {}
    got = {p.name: p.read_bytes() for p in Path(J(steps[-1])['folder']).iterdir()}
    x = json.loads(got.pop('MTR_F_EXIT.json'))
    assert x.pop('at_ns') > 0
    return dict(got, exit=x)


spoiled = sys.argv[1] == '--spoiled'
new, old, *runs = sys.argv[1 + spoiled:]
assert runs
bad = seen = 0
for run in runs:
    run, _, there = run.partition('=')
    a, b = records(Path(new) / run / 'root'), records(Path(old) / (there or run) / 'root')
    more = sorted({n for *_, n in set(a) - set(b)})
    differ = sorted(k for k in set(a) & set(b) if a[k] != b[k])
    x, y = joint(Path(new) / run / 'root'), joint(Path(old) / (there or run) / 'root')
    off = sorted(k for k in set(x) | set(y) if x.get(k) != y.get(k))
    ok = bool(b) and set(b) <= set(a) and bool(more) and all(NEW.fullmatch(n) for n in more) and not differ and off == (['MTR_F_SUPPLEMENT_PRIVATE.tsv', 'exit'] if spoiled else [])
    seen, bad = seen + 1, bad + (not ok)
    print('ok  ' if ok else 'FAIL', run, '| records', len(a), len(b), '| only here', more, '| gone', sorted(set(b) - set(a)), '| other bytes', differ, '| joint files', len(x), 'other', off, flush=True)
print('checks=%d failed=%d' % (seen, bad))
sys.exit(bool(bad))
