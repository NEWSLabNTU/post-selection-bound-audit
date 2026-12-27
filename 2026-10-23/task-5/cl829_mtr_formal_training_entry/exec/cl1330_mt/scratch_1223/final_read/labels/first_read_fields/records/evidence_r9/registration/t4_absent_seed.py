"""(c) seed record: the four written as 0 (or false, "", [], {}) where a reason or a value could stand; check_records39 on a copy."""
import copy, json, shutil
from pathlib import Path
import check_records39 as R, projection39 as P, made35 as d
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
src, f = W / 'ff9_t4/s06', W / 'ff9_rev1/seed_try'
f.mkdir(exist_ok=True)
for p in src.iterdir():
    if p.suffix != '.json': (f / p.name).write_bytes(p.read_bytes())
line, _, rest = (src / 'F_projection').read_bytes().partition(b'\n')
head = json.loads(line)
bad = []
def ask(name, change):
    h = copy.deepcopy(head); change(h['document'], h)
    (f / 'F_projection').write_bytes(json.dumps(h, sort_keys=True, separators=(',', ':')).encode() + b'\n' + rest)
    v = R.verdict(f)
    if v[0] != 1: bad.append(name)
    print('%-64s -> %d %s' % (name, v[0], v[1][:1]))
print('unchanged', (lambda: ((f / 'F_projection').write_bytes((src / 'F_projection').read_bytes()), R.verdict(f)[:3]))()[1])
for k in P.ABSENT:
    for z in (0, 0.0, False, '', [], {}, None):
        ask('absent.%s = %r' % (k, z), lambda x, h: x['absent'].update({k: z}))
    ask('absent.%s gone' % k, lambda x, h: x['absent'].pop(k))
ask('absent gone', lambda x, h: x.pop('absent'))
for q in ('magnitude_motion', 'sign_motion'):
    for m in ('top1', 'min6'):
        for g in ('delete', 'legal_delete'):
            for z in (0, 0.0, False, [], {}):
                ask('companion %s %s %s = %r' % (m, g, q, z), lambda x, h: x['companion'][m][g].update({q: z}))
            ask('companion %s %s %s gone' % (m, g, q), lambda x, h: x['companion'][m][g].pop(q))
ask('companion fixed6 = 0', lambda x, h: x['companion'].update(fixed6=0))
ask('companion fixed6 = null', lambda x, h: x['companion'].update(fixed6=None))
ask('companion fixed6 = copy of min6', lambda x, h: x['companion'].update(fixed6=x['companion']['min6']))
ask('companion min6 replace = 0', lambda x, h: x['companion']['min6'].update(replace=0))
ask('companion min6 replace = null', lambda x, h: x['companion']['min6'].update(replace=None))
ask('point.variants.fixed6 = 0', lambda x, h: x['point']['variants'].update(fixed6=0))
ask('support.companion.fixed6 = 0', lambda x, h: x['support']['companion'].update(fixed6=0))
ask('support.companion.min6.replace = 0', lambda x, h: x['support']['companion']['min6'].update(replace=0))
ask('document.fixed6 = 0', lambda x, h: x.update(fixed6=0))
ask('raw_id.fixed6 = 0', lambda x, h: x['raw_id'].update(fixed6=0))
ask('suppressed companion/fixed6/delete = 0', lambda x, h: x['suppressed'].update({'companion/fixed6/delete': 0}))
ask('header fixed6 = 0', lambda x, h: h.update(fixed6=0))
print('NOT REFUSED:', bad)
