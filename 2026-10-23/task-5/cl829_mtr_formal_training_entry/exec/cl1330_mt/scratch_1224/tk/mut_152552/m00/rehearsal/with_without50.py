"""Every finished run of one base folder against the run of the same name another version left: the same records with the same bytes, and beside them F_gain and F_pick and
nothing else; the files of the joint step with the same bytes but the time in the exit record. Supersedes with_without49.py (kept), which did not ask for both of them in every seed.
--but: which of them a seed is known not to have, as 20261007:F_gain,20261008:F_pick; that it has none of these is asked too.
--spoiled: the supplement of the joint step could not be worked out in the new run: the main table and all else as in the other version, the supplement and the exit record not.
A run whose seeds were not all handed over is compared as far as it went. Test only, reads both, writes nothing.
Usage: with_without50.py [--spoiled] [--but <seed>:<record>,...] <base folder> <base folder of the other version> <run folder>[=<run folder there>] [...]"""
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


given = sys.argv[1:]
spoiled = given[0] == '--spoiled'
given = given[spoiled:]
lacking = set()
if given[0] == '--but':
    lacking, given = {tuple(x.split(':')) for x in given[1].split(',')}, given[2:]
new, old, *runs = given
assert runs
bad = seen = 0
for run in runs:
    run, _, there = run.partition('=')
    a, b = records(Path(new) / run / 'root'), records(Path(old) / (there or run) / 'root')
    more = sorted({n for *_, n in set(a) - set(b)})
    both = {(s, NEW.fullmatch(n)[1]) for s, _, n in set(a) - set(b) if NEW.fullmatch(n)} == {(s, k) for s, *_ in b for k in ('gain', 'pick') if (s, 'F_' + k) not in lacking}
    differ = sorted(k for k in set(a) & set(b) if a[k] != b[k])
    x, y = joint(Path(new) / run / 'root'), joint(Path(old) / (there or run) / 'root')
    off = sorted(k for k in set(x) | set(y) if x.get(k) != y.get(k))
    ok = bool(b) and set(b) <= set(a) and bool(more) and both and all(NEW.fullmatch(n) for n in more) and not differ and off == (['MTR_F_SUPPLEMENT_PRIVATE.tsv', 'exit'] if spoiled else [])
    seen, bad = seen + 1, bad + (not ok)
    print('ok  ' if ok else 'FAIL', run, '| records', len(a), len(b), '| only here', more, '| gone', sorted(set(b) - set(a)), '| other bytes', differ, '| joint files', len(x), 'other', off, flush=True)
print('checks=%d failed=%d' % (seen, bad))
sys.exit(bool(bad))
