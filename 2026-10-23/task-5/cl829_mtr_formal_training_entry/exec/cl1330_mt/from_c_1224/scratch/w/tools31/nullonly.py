"""Places that are blank in every made-up seed, and the texts, to see what real data could still bring."""
import json, sys
from pathlib import Path
F = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'
sys.path.insert(0, F)
import check_records38 as K
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff8_try')
known = {tuple(x.split('\t')[:2]) for x in K.SHAPES}
star = lambda kind, at, k: (kind == 'F_statistics' and at in ('table', 'choices') and k != 'resampling') or at in ('item_12a', 'document/cells', 'document/C_minus_F')
def nulls(kind, x, at=''):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from nulls(kind, v, (at + '/' if at else '') + ('*' if star(kind, at, k) else k))
    elif isinstance(x, list):
        for v in x:
            yield from nulls(kind, v, at + '[]')
    elif x is None:
        yield at
seen, new = {}, set()
for f in sorted(W.glob('s0*')):
    for arm in ('F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint', 'C_product', 'C_profile'):
        if (f / arm).exists() and 'write' not in f.name:
            h = json.loads((f / arm).read_bytes().partition(b'\n')[0])
            if (h.get('document') or {}).get('status', 'complete') != 'complete' and (h['document'].get('failure') or {}).get('category') != 'usability_gate':
                continue
            for at in nulls(arm, h):
                if (arm, at) not in known:
                    seen.setdefault((arm, at), set()).add(f.name)
            for at, what in K.shape(arm, h):
                if '\t'.join((arm, at, what)) not in K.SHAPES and not (at == 'arrays[][]' and what.startswith('list')) and at != 'arm':
                    new.add((arm, at, what, f.name))
print('blank in all:', len(seen))
for k, v in sorted(seen.items()):
    print(' ', *k, len(v))
print('not in SHAPES:', len(new))
for x in sorted(new)[:40]:
    print(' ', x)
print('texts:')
for x in sorted(K.SHAPES):
    if '\ttext' in x or '\tword' in x:
        print(' ', x[:190])
