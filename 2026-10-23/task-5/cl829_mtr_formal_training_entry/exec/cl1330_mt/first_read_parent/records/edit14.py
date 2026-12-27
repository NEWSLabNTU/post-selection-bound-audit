"""Cases for what edit10 to edit13 refuse. Usage: edit14.py <folder with rehearsal/>"""
import os, sys
from pathlib import Path
Q = Path(sys.argv[1])
def edit(name, *pairs):
    p = Q / name
    t = p.read_text('utf-8')
    for a, b, *n in pairs:
        assert t.count(a) == (n[0] if n else 1), (name, t.count(a), a)
        t = t.replace(a, b)
    q = p.with_suffix('.new')
    q.write_text(t, 'utf-8', newline='\n')
    os.replace(q, p)
edit('rehearsal/hooks41.py',
 ("  lasting              the endpoint table", "  numbers              the annotations name objects by number, always\n  types                the stage list says TYPE_VEHICLE where it says VEHICLE\n  lasting              the endpoint table"),
 ("        return self.inner.get(path, pin)\n", "        data = self.inner.get(path, pin)\n        return data.replace(b'\"VEHICLE\"', b'\"TYPE_VEHICLE\"') if 'types' in self.faults and str(path) == self.doc['inputs']['stage']['path'] else data\n"),
 ("            elif name == 'lasting':\n", "            elif name == 'numbers':\n                kind, named = labels41.MadeUp, labels41.MadeUp.annotations\n"
  "                kind.annotations = lambda self, ids, named=named: {k: dict(v, selected={hash(x) for x in v['selected']}) for k, v in named(self, ids).items()}\n            elif name == 'lasting':\n"))
edit('rehearsal/run41.py',
 ("    'archive': (", "    'numbers': ('ppp', {'seed_20261006': ['numbers']}, {'20261006': ['stage', 'end']}, 20, None, [2, 0, 0], None, None),\n    'archive': ("),
 ("(1 if name == 'spent' else 6,) * 2 + (list(SEEDS[:1]) if name == 'spent' else list(SEEDS),))\n", "({'spent': 1, 'numbers': 2}.get(name, 6),) * 2 + (list(SEEDS) if accepted else list(SEEDS[:1]),))\n"),
 ("    if name == 'spent':\n        check('no later", "    if not accepted:\n        print('       held for', [J(p)['fault'].get('category') for p in sorted((root / 'admin').glob('HOLD_*'))])\n        check('no later"),
 ("    if good:\n        return\n    import shutil\n",
  "    was = J(base / 'generated.json') if good else 'none'\n    hooks = HERE / 'hooks41.py'\n"
  "    for label, faults, tolerance, where in (('the stage list has other words for the kinds of objects', {'prelabel_%s' % s: ['types'] for s in SEEDS}, 1e-8, 'stage_object_types'),\n"
  "                                            ('a tolerance the two fits do not meet', {}, 1e-13, 'compare_fold')):\n"
  "        here = home / where\n        here.mkdir(mode=0o700)\n        root = here / 'root'\n        half = here / 'root.making_1'\n        half.mkdir()                                     # as a start that was broken off would leave it\n"
  "        release, sha = issue41.issue(here / 'issue', Q / 'code', parts, run='refuse', root=str(root), science=lambda x: dict(x, tolerance=[tolerance, 1e-9]), rehearsal=dict(\n"
  "            root=str(base), files='generated' if good else 'disk', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())), args=dict(faults=faults, generated=was, note=str(here / 'opened_labels.txt'))))\n"
  "        rc, said, _ = call(release, sha, 'all')\n        texts = [p.read_text() for p in sorted((root / 'admin').glob('prelabel*.out'))]\n"
  "        check(label + ': all three label-free passes say so, no seed is started', (rc, [where in x for x in texts], [p.name for p in (root / 'admin').glob('START_2026*')], (here / 'opened_labels.txt').exists()), (10, [True] * 3, [], False))\n"
  "        os.rename(root, here / 'root_kept')\n        rc, said, _ = call(release, sha, 'all')\n"
  "        check('the root was moved away: this release makes no second one', (rc, said[-1].get('category'), root.exists()), (10, 'root_was_made_before', False))\n"
  "    if good:\n        return\n    import shutil\n"))
print('ok')
