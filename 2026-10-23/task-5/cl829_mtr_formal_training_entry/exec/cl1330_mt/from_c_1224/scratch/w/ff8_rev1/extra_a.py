"""check_extra38 on folders whose joint step failed in a way that repeats. The same fault stands in the joint step and in the check,
as both run the same registered programs. Usage: extra_a.py"""
import json, sys, time
from pathlib import Path
import made35 as d
import check_extra38 as X, check_records38 as R, staged_r8 as staged, mtr_sink34 as sink, mtr_parent29, paper29, fields31
import run_sink_r1 as base
from fit29 import dual
runs = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff8')
out = Path(__file__).resolve().parent / 'runs' / ('extra_a_%d' % time.time())
out.mkdir(parents=True)
J = lambda p: json.loads(Path(p).read_bytes())
N = sink.NAMES
good = [runs / x for x in ('s06', 's07', 's08')]
def joint(folders, change=lambda f, arm, b: b):
    parts = {}
    for f in folders:
        x = staged.restore(J(f / 'receipts.json')['handed'], lambda arm: change(f, arm, (f / arm).read_bytes()), d.index)
        parts[x.seed] = x
    r = staged.combined(parts, d.ids, d.draws, d.index)
    staged.beside(r, parts, d.ids)
    return r, staged.paired(r, parts, d.draws)
def case(name, folders=good, offered=d.SEEDS, during=lambda: None, after=lambda: None, prepare=None):
    during()
    r, p = joint(folders)
    if prepare: prepare(r)
    origin = base.Origin(out / name)
    rc = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, origin, base.Store(), lambda: 7, offered=offered, paired=p)
    code, bad, held = X.verdict(origin.root, [(J(f / 'receipts.json')['handed'], [f]) for f in folders])
    after()
    e = J(origin.root / N['exit'])
    print('\n' + name, '\n   exit record: status', e['status'], '|', e['note'], '| C status:', e['certificate_note'], '| statistics:', e['statistics_note'],
          '\n   files:', sorted(x.name for x in origin.root.iterdir()),
          '\n   check_extra38: code', code, '| refused for:', bad, '| held lines:', len(held), flush=True)
def stop(*a, **k): raise ValueError('made-up')
def swap(m, k, f):
    keep = getattr(m, k)
    return (lambda: setattr(m, k, f)), (lambda: setattr(m, k, keep))
case('unchanged')
a, b = swap(paper29, 'mtr_f', stop); case('supplement fails', during=a, after=b)
a, b = swap(mtr_parent29, 'main_table', stop); case('main table fails', during=a, after=b)
a, b = swap(fields31, 'record', stop); case('statistics fail', during=a, after=b)
a, b = swap(sink, 'certificate_state', stop); case('C status fails', during=a, after=b)
case('offered forgotten', offered=())
case('no C for 06', folders=[runs / 's06_no_C'] + good[1:])
case('C stream of 06 broke', folders=[runs / 's06_C_breaks'] + good[1:])
