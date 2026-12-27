"""Derives the second version of my own files (new names) from the first by exact, once-only replacements."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
Q = "'''"
JOBS = {
 ('fields30.py', 'fields31.py'): [
  ('"""MTR WOMD (241), CL1334 section B. CANDIDATE, not installed, issues nothing.\n',
   '"""MTR WOMD (241), CL1334 section B. CANDIDATE, not installed, issues nothing. Supersedes fields30.py (kept).\n'),
  ('''def small(cell, count='n'):
    return isinstance(cell, dict) and count in cell and cell[count] <= SMALL
''', '''def small(cell, count='n'):
    return isinstance(cell, dict) and count in cell and cell[count] <= SMALL


def mean(cells):
    """Mean of the per-seed ratios, unless a seed's own ratio is held back: it could be subtracted out again."""
    return None if any(small(c, 'used') for c in cells['per'].values()) else plain(cells['mean_of_ratios'])
'''),
  ("mean_of_ratios=plain(v['mean_of_ratios']))", "mean_of_ratios=mean(v))"),
  ("native_top1=plain(i.get('native27')), certificate_failed=plain(result.certificate_failed),\n",
   "native_top1=plain(i.get('native27')),\n                    certificate_received=sorted(int(s) for s in getattr(result, 'frozen_C', None) or {}),\n"
   "                    certificate_failed=plain(getattr(result, 'certificate_failed', None)),\n"),
  ('''def missing(body):
    """What the supplement asks for and the record does not hold, and the cells held back for size."""
    absent, held = [], []
    gates = body.get('gates') or {}
    for s in SEEDS:
        t = gates.get(str(s))
        if not t:
            absent.append((s, 'whole table'))
            continue
''', '''def missing(body, names):
    """What must be there and is not, and the cells held back for size. names: every name of the whole table."""
    absent, held = [], []
    gates = body.get('gates') or {}
    more = body.get('beside_the_tables') or {}
    seen = []
    for s in SEEDS:
        t = gates.get(str(s))
        if not t:
            absent.append((s, 'whole table'))
            continue
        if t in seen:
            absent.append((s, 'own table: it is the table of another seed'))
        seen.append(t)
        absent += [(s, k) for k in names if k not in t and k not in KEYS]
        absent += [(s, k + ': value beside a count of four or fewer') for k, c in t.items()
                   if k not in KEYS and small(c) and set(c) != {'n'}]
'''),
  ('''                        absent.append((s, k + '.' + q))
''', '''                        absent.append((s, k + '.' + q))
    passers = more.get('passers')
    if not isinstance(passers, list):
        absent.append(('beside the tables', 'passers'))
    elif passers:
        absent += [('beside the tables', k) for k in ('threshold', 'item_12a', 'native_top1') if not more.get(k)]
        if more.get('certificate_received') and not more.get('certificate_pairs'):
            absent.append(('beside the tables', 'certificate_pairs, although C was received'))
'''),
 ],
 ('check_statistics30.py', 'check_statistics31.py'): [
  ('''"""Acceptance of the private aggregate: are the 19 shared fields there for all three seeds, each with its six
quantities? Prints names and counts, never a value. Usage: check_statistics30.py MTR_F_STATISTICS_PRIVATE.json
''', '''"""Acceptance of the private aggregate. Supersedes check_statistics30.py (kept). For all three seeds: every name
of the whole table (TABLE_NAMES31.txt), the 19 shared fields each with its six quantities, no value beside a count
of four or fewer; and beside the tables what the joint step returned. Prints names and counts, never a value.
Usage: check_statistics31.py MTR_F_STATISTICS_PRIVATE.json
'''),
  ('import fields30\n', '''import fields31

NAMES = tuple((Path(__file__).resolve().parent / 'TABLE_NAMES31.txt').read_text('utf-8').split())
'''),
  ("fields30.missing(json.loads(path.read_bytes()))", "fields31.missing(json.loads(path.read_bytes()), NAMES)"),
  ('''    print('fields expected: %d seeds x %d fields x %d quantities' % (
        len(fields30.SEEDS), len(fields30.KEYS), len(fields30.QUANTITIES)))
''', '''    print('expected: %d seeds x %d names, %d of them with %d quantities' % (
        len(fields31.SEEDS), len(NAMES), len(fields31.KEYS), len(fields31.QUANTITIES)))
'''),
 ],
 ('make30.py', 'make31.py'): [
  ('"""Builds mtr_sink30.py and staged_r2.py from the two unchanged originals by exact replacements, and\nwrites the differences. Each old text must occur exactly once. Usage: make30.py (no arguments)."""',
   '"""Builds mtr_sink31.py and staged_r3.py from the two unchanged originals by exact replacements, and\nwrites the differences. Each old text must occur exactly once. Supersedes make30.py. Usage: make31.py (no arguments)."""'),
  ('Supersedes mtr_sink29_r2.py (db8c0dec, kept). New:', 'Supersedes mtr_sink30.py and mtr_sink29_r2.py (db8c0dec), both kept. New:'),
  ('import hashlib\nimport json\n\nimport fields30\n', 'import hashlib\nimport json\n\nimport fields31\n'),
  ('wire(fields30.record(result, paired))', 'wire(fields31.record(result, paired))'),
  ('"""MTR WOMD (241), CL1334. Supersedes staged.py (167e690a, kept).', '"""MTR WOMD (241), CL1334. Supersedes staged_r2.py and staged.py (167e690a), both kept.'),
  ('''A failed record is noted in unrecorded, with no effect on F or C and no further read. restore() rebuilds a seed
from its sealed records for a later joint process. No per-window placebo value, truth or error vector is written.
''', '''A failed record is noted in unrecorded and changes neither F nor C. For F_statistics and C_product that costs the
statistics or the C comparison of this seed. F_product is different: without it the later joint process has no main
table for any seed, so it is written a second time under the name F_product_2 if the first write fails. If both
fail, it exists only in this process: the parent must not end the process, mends the storage and calls keep() again.
The parent stores handed(out) of each seed. restore() rebuilds a seed from that and its sealed records in a later
joint process, with the state of C as it was. No per-window placebo value, truth or error vector is written.
failed() ends one arm only: begin_exclusive for another arm may follow it.
'''),
  ('from fit29.native import need, finite\nimport fields30\n', 'from fit29.native import need, finite\nimport fields31\n'),
  ('gate=fields30.gate(g.gate))', 'gate=fields31.gate(g.gate))'),
  ('native27=fields30.plain(out.native27),executed=fields30.plain(out.executed)', 'native27=fields31.plain(out.native27),executed=fields31.plain(out.executed)'),
  ("fields30.ratio(joint.placebo(", "fields31.ratio(joint.placebo("),
  ('gate=fields30.gate(out.product.gate),\n              table=fields30.table(out.gate))', 'gate=fields31.gate(out.product.gate),\n              table=fields31.table(out.gate))'),
  ('choices=fields30.plain(z.fit.per_fold)', 'choices=fields31.plain(z.fit.per_fold)'),
  ('''def restore(seed,receipts,read,index):
    """For a later joint process. read(arm) returns the bytes of one sealed record; nothing else is opened."""
    h,v=unpack(read('F_product'),receipts['F_product'],seed,'F_product')
''', '''def handed(out):
    """What the parent stores for the joint process: digests and states of one seed, no value of any result."""
    return dict(seed=out.seed,index=out.index,receipts=dict(out.receipts),failure=out.failure,
                record_error=out.record_error,unrecorded=dict(out.unrecorded))

def restore(state,read,index):
    """For a later joint process. read(arm) returns the bytes of one sealed record; nothing else is opened."""
    seed,receipts,failure=state['seed'],state['receipts'],state['failure']
    arm='F_product' if 'F_product' in receipts else 'F_product_2'
    need(arm in receipts and state['index']==index and not (failure and 'C_product' in receipts))
    h,v=unpack(read(arm),receipts[arm],seed,arm)
'''),
  ("product=NS(gate=h['gate']),\n           native27=None,executed=None,C=None,failure=None,unrecorded={},item_12a=None)",
   "product=NS(gate=h['gate']),\n           native27=None,executed=None,C=None,failure=failure,unrecorded=dict(state['unrecorded']),item_12a=None)"),
  ("out.native27=fields30.back(h['native27']);out.executed=fields30.back(h['executed'])",
   "out.native27=fields31.back(h['native27']);out.executed=fields31.back(h['executed'])"),
  ("out.item_12a={tuple(k.split('|')):fields30.back(c)", "out.item_12a={tuple(k.split('|')):fields31.back(c)"),
  ("out.gate=fields30.back(g['table'])", "out.gate=fields31.back(g['table'])"),
  ("        out.C=NS(locked=w['locked'],transfer=w['transfer'],native=w['native'])\n    return out\n",
   "        out.C=NS(locked=w['locked'],transfer=w['transfer'])\n    elif 'C' in receipts:\n"
   "        # C was read and its journal is sealed; only the series for the joint step are not there.\n"
   "        out.failure='C_product '+state['unrecorded'].get('C_product','absent')\n    return out\n"),
  ("record_error=None,unrecorded={})\n    keep(out,private,'F_product',lambda:product_record(out,draws))\n",
   "record_error=None,unrecorded={})\n    keep(out,private,'F_product',lambda:product_record(out,draws))\n"
   "    if 'F_product' not in receipts:keep(out,private,'F_product_2',lambda:product_record(out,draws))\n"),
  ("dict(locked=out.C.locked,transfer=out.C.transfer,native=out.C.native)))", "dict(locked=out.C.locked,transfer=out.C.transfer)))"),
  ("build('mtr_sink29_r2.py', 'mtr_sink30.py', SINK)\nbuild('staged.py', 'staged_r2.py', STAGED)\nprint('fields30.py', hashlib.sha256((HERE / 'fields30.py')",
   "build('mtr_sink29_r2.py', 'mtr_sink31.py', SINK)\nbuild('staged.py', 'staged_r3.py', STAGED)\nprint('fields31.py', hashlib.sha256((HERE / 'fields31.py')"),
 ],
}
for (a, b), changes in JOBS.items():
    t = (F / a).read_bytes().decode('utf-8')
    assert '\r' not in t, a
    for old, new in changes:
        assert t.count(old) == 1, (a, t.count(old), old[:90])
        t = t.replace(old, new)
    for left in ('fields30', 'staged_r2.py\'', 'mtr_sink30.py\''):
        if left in t:
            print(b, 'still names', left, [l for l in t.splitlines() if left in l][:4])
    assert not (F / b).exists(), b
    with (F / b).open('xb') as f:
        f.write(t.encode('utf-8'))
    print(b, len(t.splitlines()), 'lines')
