"""Derives the second version of my test scripts from the first by exact, once-only replacements."""
import json
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
R = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff1/refA/gates_whole.json')
g = json.loads(R.read_bytes())
names = sorted(set.intersection(*(set(v) for v in g.values())))
assert all(set(v) == set(names) for v in g.values())
NEW = {
 'TABLE_NAMES31.txt': '\n'.join(names) + '\n',
 'made31.py': '''"""made30.py (unchanged) and one fault: a once-only stream that breaks after a given number of records."""
from made30 import *


def broken(stream, after=10):
    for i, x in enumerate(stream):
        if i == after:
            raise ValueError('made-up stream fault')
        yield x
''',
}
JOBS = {
 ('run_seed30.py', 'run_seed31.py'): [
  ('Usage: run_seed30.py <seed> <new folder> <large windows> <good|bad gate> [names whose write must fail ...]"""',
   'Usage: run_seed31.py <seed> <new folder> <large windows> <good|bad gate> [names whose write must fail ...]\nThe name C_breaks makes the C stream raise after ten windows."""'),
  ('import made30 as d\nimport staged_r2 as staged\n', 'import made31 as d\nimport staged_r3 as staged\n'),
  ('sink = d.Folder(folder, refuse)\n', "if 'C_breaks' in refuse:\n    cert.stream = d.broken(cert.stream)\nsink = d.Folder(folder, refuse)\n"),
  ('''    seed=seed, receipts=z.receipts, unrecorded=z.unrecorded, C_failure=z.failure, passed=bool(z.product.gate['pass']),
    reads=reads, log=sink.log)''', '''    handed=staged.handed(z), passed=bool(z.product.gate['pass']), reads=reads, log=sink.log)'''),
 ],
 ('run_memory30.py', 'run_memory31.py'): [
  ('Usage: run_memory30.py <new folder> <large06> <gate06> <large07> <gate07> <large08> <gate08>"""',
   'Usage: run_memory31.py <new folder> <large06> <gate06> <large07> <gate07> <large08> <gate08> [C_breaks: seed 06]"""'),
  ('import made30 as d\nimport fields30\n', 'import made31 as d\nimport fields31\n'),
  ('    parts[seed] = staged.seed_stage(', "    if 'C_breaks' in args and not j:\n        cert.stream = d.broken(cert.stream)\n    parts[seed] = staged.seed_stage("),
  ('staged.wire(fields30.record(r, p))', 'staged.wire(fields31.record(r, p))'),
  ('staged.wire(fields30.plain({', 'staged.wire(fields31.plain({'),
 ],
 ('run_joint30.py', 'run_joint31.py'): [
  ('Usage: run_joint30.py', 'Usage: run_joint31.py'),
  ('import made30 as d\nimport check_statistics30\nimport fields30\nimport staged_r2 as staged\nimport mtr_sink30 as sink\n',
   'import made31 as d\nimport check_statistics31\nimport fields31\nimport staged_r3 as staged\nimport mtr_sink31 as sink\n'),
  ("rec = [J(f / 'receipts.json') for f in folders]\n", "rec = [J(f / 'receipts.json') for f in folders]\nrec = [dict(x, **x['handed']) for x in rec]\n"),
  ("(set(x['receipts']), x['unrecorded'], x['C_failure'])", "(set(x['receipts']), x['unrecorded'], x['failure'])"),
  ("parts = {x['seed']: staged.restore(x['seed'], x['receipts'], reader(f), d.index) for x, f in zip(rec, folders)}",
   "parts = {x['seed']: staged.restore(x['handed'], reader(f), d.index) for x, f in zip(rec, folders)}"),
  ('code, absent, held = check_statistics30.verdict(', 'code, absent, held = check_statistics31.verdict('),
  ("want_held = [] if large08 > 4 else [(d.SEEDS[2], k, large08) for k in fields30.KEYS", "want_held = [] if large08 > 4 else [(d.SEEDS[2], k, large08) for k in fields31.KEYS"),
  ("for k in fields30.KEYS if k.startswith('alignment_')\n              for q in ('mean', 'median', 'q25', 'q75')]",
   "for k in fields31.KEYS if k.startswith('alignment_')\n              for q in ('mean', 'median', 'q25', 'q75')]"),
 ],
 ('run_collect30.py', 'run_collect31.py'): [
  ('Added after the plan: the writer takes the result of either route, so both are run once.\nUsage: run_collect30.py',
   'The writer takes the result of either route, so both are run once. This route computes no F-C pairs, so the\nacceptance check must name that and nothing else.\nUsage: run_collect31.py'),
  ('import made30 as d\nimport check_statistics30\nimport mtr_sink30 as sink\n', 'import made31 as d\nimport check_statistics31\nimport mtr_sink31 as sink\n'),
  ("         check_statistics30.verdict(origin.root / N['statistics'])[0], r.certificate_failed), (0, True, True, True, 0, {}))",
   "         check_statistics31.verdict(origin.root / N['statistics']), r.certificate_failed),\n        (0, True, True, True, (1, [('beside the tables', 'certificate_pairs, although C was received')], []), {}))"),
 ],
 ('check_code30.py', 'check_code31.py'): [
  ('import made30 as d', 'import made31 as d'),
  ("('staged.py', 'staged_r2.py', 2), ('mtr_sink29_r2.py', 'mtr_sink30.py', 5)", "('staged.py', 'staged_r3.py', 2), ('mtr_sink29_r2.py', 'mtr_sink31.py', 5)"),
 ],
 ('run_cases30.py', 'run_cases31.py'): [
  ('''Usage: run_cases30.py <new folder> <06> <07> <08 folders, all passing> <06 folder whose F_statistics write failed>
       <07 folder with the gate refused> <reference folder>"""''',
   '''Usage: run_cases31.py <new folder> <06> <07> <08 folders, all passing> <06 folder whose F_statistics write failed>
       <07 folder with the gate refused> <reference folder> <reference folder with the C stream of 06 broken>
       <06 folders: C stream broken, C_product write failed, first F_product write failed, both failed>"""'''),
  ('import made30 as d\nimport check_statistics30\nimport fields30\nimport staged_r2 as staged\nimport mtr_sink30 as sink\n',
   'import made31 as d\nimport check_statistics31\nimport fields31\nimport staged_r3 as staged\nimport mtr_sink31 as sink\n'),
  ('*map(Path, sys.argv[5:8])\n', '*map(Path, sys.argv[5:8])\nrefC, broke, noseries, second, neither = map(Path, sys.argv[8:13])\n'),
  ('''    x = J(folder / 'receipts.json')
    return staged.restore(x['seed'], x['receipts'], lambda''', '''    return staged.restore(J(folder / 'receipts.json')['handed'], lambda'''),
  ("verdict = lambda root: check_statistics30.verdict(root / N['statistics'])[0]", "verdict = lambda root: check_statistics31.verdict(root / N['statistics'])[0]"),
  ('''                     ('one value not finite', lambda b: b['gates']['20261006']['W'].update(mean={'nonfinite': 'nan'}))):
''', '''                     ('one value not finite', lambda b: b['gates']['20261006']['W'].update(mean={'nonfinite': 'nan'})),
                     ('one name outside the 19', lambda b: b['gates']['20261007'].pop('Hcomb')),
                     ('results beside the tables', lambda b: b['beside_the_tables'].update(
                         {'absent': 'KeyError'}) or b['beside_the_tables'].pop('passers')),
                     ('item 12a', lambda b: b['beside_the_tables'].pop('item_12a')),
                     ('the F-C pairs', lambda b: b['beside_the_tables'].update(certificate_pairs=None)),
                     ('a cell of three with values, outside the 19', lambda b: b['gates']['20261006']['Hdel'].update(n=3)),
                     ('one seed, another in its place', lambda b: b['gates'].update(
                         {'20261007': b['gates']['20261006']}))):
'''),
  ("    code, absent, held = check_statistics30.verdict(f)\n", "    code, absent, held = check_statistics31.verdict(f)\n"),
  ("d.check('1 no file at all: refused', check_statistics30.verdict(", "d.check('1 no file at all: refused', check_statistics31.verdict("),
  ('''        (sorted(x['receipts']), x['unrecorded'], x['C_failure'], x['reads']),''',
   '''        (sorted(x['handed']['receipts']), x['handed']['unrecorded'], x['handed']['failure'], x['reads']),'''),
  ("         check_statistics30.verdict(root / N['statistics'])[1]),\n", "         check_statistics31.verdict(root / N['statistics'])[1]),\n"),
  ('''# 4. a seed that does not pass its gate
''', '''# 3. the state of C and of the joint inputs after a fault inside a seed's process
q, t = joint([broke] + good[1:])
rc, root, e = write('3 C stream broken', q, t)
own = lambda folder, k: (folder / 'aggregate' / N[k]).read_bytes()
d.check('3 C stream broken after ten windows: tables, C status and statistics the same bytes as the in-memory route',
        [rc] + [(root / N[k]).read_bytes() == own(refC, k) for k in ('primary', 'supplement', 'certificate')]
        + [(root / N['statistics']).read_bytes() == (refC / 'in_memory.json').read_bytes(), verdict(root)],
        [0, True, True, True, True, 0])
d.check('3 and its C status says failed', J(root / N['certificate'])['seeds']['20261006'],
        dict(state='failed', error='ValueError'))
q, t = joint([noseries] + good[1:])
rc, root, e = write('3 C series not written', q, t)
c = J(root / N['certificate'])['seeds']
d.check('3 C read and sealed, its series for the joint step not written: tables kept, status names it, no joint pair',
        (rc, tables(root) == main, c['20261006'], c['20261007']['state'], sorted(map(str, t)), verdict(root)),
        (0, True, dict(state='failed', error='C_product OSError'), 'received', ['20261007', '20261008'], 0))
q, t = joint([second] + good[1:])
rc, root, e = write('3 second write held', q, t)
x = J(second / 'receipts.json')['handed']
d.check('3 first write of the joint inputs failed, second held: same tables, C status and statistics',
        [x['unrecorded'], rc] + [(root / N[k]).read_bytes() == own(ref, k) for k in ('primary', 'supplement', 'certificate')]
        + [(root / N['statistics']).read_bytes() == (ref / 'in_memory.json').read_bytes()],
        [{'F_product': 'OSError'}, 0, True, True, True, True])
x = J(neither / 'receipts.json')
try:
    part(neither)
    got = 'accepted'
except ValueError:
    got = 'refused'
d.check('3 both writes failed: the seed names both, F and C are sealed, the joint step refuses it',
        (sorted(x['handed']['unrecorded']), sorted(x['handed']['receipts']), got),
        (['F_product', 'F_product_2'], ['C', 'C_product', 'F', 'F_statistics'], 'refused'))
x = J(broke / 'receipts.json')['handed']
x['receipts']['C_product'] = 'f' * 64
try:
    staged.restore(x, lambda arm: (broke / arm).read_bytes(), d.index)
    got = 'accepted'
except ValueError:
    got = 'refused'
d.check('3 a state that says C failed and names a C series: refused', got, 'refused')

# 4. a seed that does not pass its gate
'''),
  ('''# extra: a changed byte in a sealed record is refused
''', '''# extra: a ratio held back for size cannot be worked out from the mean
few = copy.copy(r)
few.internal = copy.deepcopy(r.internal)
few.internal['ratio']['swap', 'donor']['per'][d.SEEDS[1]].update(used=3, empty=d.n - 3)
rc, root, e = write('7 three usable windows', few, p)
h = J(root / N['statistics'])['beside_the_tables']['item_12a']
d.check('7 item 12a with three usable windows: counts only, and no mean of the ratios',
        (h['swap|donor']['per']['20261007'], h['swap|donor']['mean_of_ratios'], h['swap|sign']['mean_of_ratios'] is None),
        (dict(n=d.n, used=3, empty=d.n - 3), None, False))

# extra: a changed byte in a sealed record is refused
'''),
  ('''x = J(good[0] / 'receipts.json')
try:
    staged.restore(x['seed'], x['receipts'], lambda arm''', '''x = J(good[0] / 'receipts.json')['handed']
try:
    staged.restore(x, lambda arm'''),
 ],
}
for (a, b), changes in JOBS.items():
    t = (F / a).read_bytes().decode('utf-8')
    for old, new in changes:
        assert t.count(old) == 1, (a, t.count(old), old[:90])
        t = t.replace(old, new)
    for left in ('fields30', 'check_statistics30', 'staged_r2', 'mtr_sink30', 'made30'):
        if left in t:
            print(b, 'still names', left, [l for l in t.splitlines() if left in l][:4])
    NEW[b] = t
for b, t in NEW.items():
    with (F / b).open('xb') as f:
        f.write(t.encode('utf-8'))
    print(b, len(t.splitlines()), 'lines')
