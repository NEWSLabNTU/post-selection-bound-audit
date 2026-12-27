"""Changes of sealed made-up records, each on a fresh copy in my folder, judged by check_records40.verdict. Usage: probe_records.py <new folder> <seed folder> <other seed folder>"""
import sys, json, shutil
from pathlib import Path
F = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'
sys.path.insert(0, F)
import made40 as d
import numpy as np
import check_records40 as K
from staged_r10 import wire
out, folder, cross = map(Path, sys.argv[1:4])
out.mkdir(parents=True)
flags = K.record((folder / 'F_acted').read_bytes())[1]
names = [k for k in flags if k != 'replaceable']
fold = np.array([K.features.scenario_fold(x) for x in d.ids])
def recount(h, v):
    can = v['replaceable'] == 1
    return dict(h, counts={k: dict(acted=int((v[k] == 1).sum()), abstained=int((can & ~(v[k] == 1)).sum()), not_replaceable=int((~can).sum())) for k in names})
pack = lambda h, v: wire(dict(h, arrays=[[k, list(x.shape)] for k, x in v.items()])) + b''.join(x.astype('<f8').tobytes() for x in v.values())
def acts(change, follow=True):
    def inner(b):
        h, v = K.record(b)
        v = {k: x.copy() for k, x in v.items()}
        change(v)
        return pack(recount(h, v) if follow else h, v)
    return inner
def arrays(change):
    def inner(b):
        h, v = K.record(b)
        v = {k: x.copy() for k, x in v.items()}
        change(v, h)
        return pack(h, v)
    return inner
def document(change):
    def inner(b):
        x = json.loads(b)
        change(x['document'])
        return wire(x)
    return inner
def head(change):
    def inner(b):
        line, _, rest = b.partition(b'\n')
        x = json.loads(line)
        change(x)
        return wire(x) + rest
    return inner
count = [0]
def probe(name, changes, drop=()):
    count[0] += 1
    f = out / ('%03d' % count[0])
    shutil.copytree(folder, f, ignore=shutil.ignore_patterns('later*', *drop))
    for arm, change in changes.items():
        b = (f / arm).read_bytes()
        n = change(b)
        assert n != b, name
        (f / arm).write_bytes(n)
    code, bad, state, of_C, *_ = K.verdict(f)
    print('%-9s %s | %s %s %s' % ('ACCEPTED' if code in (0, 3) and not bad and state != 'refused' else 'refused', name, code, bad[:3], of_C[:2] if state == 'refused' else ''))
probe('nothing changed but one act of S told away (control)', {'F_acted': acts(lambda v: v['S|F0'].__setitem__(int(np.flatnonzero(v['S|F0'] == 1)[0]), 0.))})
print('--- an abstention told as an act, the counts follow')
st = K.record((folder / 'F_statistics').read_bytes())
tau = {k: {r['outer_fold']: K.fields31.back(r['chosen'])['tau'] for r in x} for k, x in st[0]['choices'].items() if k != 'C|F0'}
for k in names:
    if k == 'C|F0':
        continue
    free = [i for i in range(d.n) if flags['replaceable'][i] == 1 and flags[k][i] == 0]
    seen = None
    for i in free:
        f = out / 'try'
        shutil.copytree(folder, f, ignore=shutil.ignore_patterns('later*'), dirs_exist_ok=True)
        (f / 'F_acted').write_bytes(acts(lambda v: v[k].__setitem__(i, 1.))((folder / 'F_acted').read_bytes()))
        r = K.verdict(f)
        seen = [] if seen is None else seen
        seen.append(r[0] == 0 and not r[1])
    print('   %-10s windows where it abstained %d, told as an act and accepted %d' % (k, len(free), sum(seen or [])))
both = 0
free = [i for i in range(d.n) if flags['replaceable'][i] == 1 and flags['N6|F0'][i] == 0]
for i in free:
    f = out / 'try'
    (f / 'F_acted').write_bytes(acts(lambda v: (v['N6|F0'].__setitem__(i, 1.), v['M1'].__setitem__(i, 1.)))((folder / 'F_acted').read_bytes()))
    r = K.verdict(f)
    both += r[0] == 0 and not r[1]
print('   N6 and M1 together: windows where they abstained %d, told as acts and accepted %d' % (len(free), both))
print('--- a flag that is missing')
def gone(v): v['N1|F0'][int(np.flatnonzero(v['N1|F0'] == 1)[0]) if (v['N1|F0'] == 1).any() else 0] = np.nan
probe('one flag not a number, counted as abstained', {'F_acted': acts(gone)})
def gone(v): v['S|F0'][int(np.flatnonzero((v['S|F0'] == 0) & (v['replaceable'] == 1))[0])] = np.nan
probe('one flag of S not a number where it abstained', {'F_acted': acts(gone)})
print('--- an arm whose act is lost in both records')
for k in names:
    on = np.flatnonzero(flags[k] == 1)
    if k == 'C|F0' or not len(on):
        continue
    i = int(on[0])
    probe('%s: window %d, total = C-eval and flag 0, counts follow' % (k, i), {'F_acted': acts(lambda v: v[k].__setitem__(i, 0.)),
          'F_statistics': arrays(lambda v, h: v[k].__setitem__(i, v['baseline'][i]))})
