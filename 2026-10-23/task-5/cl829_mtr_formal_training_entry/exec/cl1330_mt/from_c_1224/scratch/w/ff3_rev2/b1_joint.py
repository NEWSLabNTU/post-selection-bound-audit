"""B: restore() and beside() with records missing or changed, and what the final files say about the cause."""
import copy, json, sys
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
sys.path.insert(0, str(F))
import made32 as d
import check_extra32, projection32, profile32, staged_r4 as staged, mtr_sink32 as sink
import mtr_parent29, paper29, run_sink_r1 as base
from fit29 import dual
ff3 = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff3')
out = Path(__file__).resolve().parent / 'joint'; out.mkdir()
J = lambda p: json.loads(Path(p).read_bytes())
def parts_of(bad=None, how=None):
    parts = {}
    for f in ('s06', 's07', 's08'):
        def read(arm, f=f):
            if f == 's06' and arm == bad:
                if how == 'gone': raise FileNotFoundError(arm)
                b = (ff3 / f / arm).read_bytes(); return b[:-3] + bytes([b[-3] ^ 1]) + b[-2:]
            return (ff3 / f / arm).read_bytes()
        z = staged.restore(J(ff3 / f / 'receipts.json')['handed'], read, d.index); parts[z.seed] = z
    return parts
def run(name, parts, hook=None):
    r = staged.combined(parts, d.ids, d.draws, d.index)
    if hook: hook()
    try: staged.beside(r, parts, d.ids); b = 'returned'
    except Exception as e: b = 'RAISED ' + type(e).__name__
    p = staged.paired(r, parts, d.draws)
    ticks = iter(range(1000, 2000)); o = base.Origin(out / name)
    rc = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, o, base.Store(), lambda: next(ticks), offered=d.SEEDS, paired=p)[0]
    same = [(o.root / sink.NAMES[k]).read_bytes() == (ff3 / 'jointA/aggregate' / sink.NAMES[k]).read_bytes() for k in ('primary', 'supplement', 'certificate', 'statistics')]
    e = J(o.root / sink.NAMES['exit'])
    print('%s | beside %s | writer %s | four tables same %s | order %s\n   notes %s %s | verdict %s' % (name, b, rc, same, [x.split('_')[-2] + '_' + x.split('_')[-1] if x.endswith('E.json') else x for x, _ in o.bound][-3:], e['projection_note'], e['profile_note'], check_extra32.verdict(o.root, d.n)[:2]))
for arm in ('F_projection', 'F_profile', 'F_statistics', 'F_product', 'C_product'):
    for how in ('gone', 'changed'):
        try:
            z = parts_of(arm, how)
            print(arm, how, '-> restored; unrecorded', z[d.SEEDS[0]].unrecorded, 'C state', z[d.SEEDS[0]].failure)
            if arm.startswith('F_pro') and arm != 'F_product': run('%s %s' % (arm, how), z)
        except Exception as e: print(arm, how, '-> restore RAISED', type(e).__name__)
keep = profile32.together
def bad(*a): raise ValueError('made up')
def hook(): profile32.together = bad
run('beside breaks in the second document', parts_of(), hook)
profile32.together = keep
# the program file differs by one comment between the seed process and the joint process
real = projection32.C.sha256_file
projection32.C.sha256_file = lambda p, *a: 'e' * 64 if str(p).endswith('projection32.py') else real(p, *a)
run('projection32 edited after the read', parts_of())
projection32.C.sha256_file = real
