"""Item 4: detail of the "key set / order differs" findings of item4_compare.py (read-only on the two exports). CPU."""
import os, sys
sys.dont_write_bytecode = True
assert os.environ.get('PYTHONDONTWRITEBYTECODE') == '1' and os.environ.get('CUDA_VISIBLE_DEVICES') == ''
sys.argv = [sys.argv[0], 'none']
import json
from pathlib import Path
import item4_compare as ic
out = []
def walk(a, b, path, rows):
    """first level(s) at which two nested dicts differ in key set or key order"""
    if isinstance(a, dict) and isinstance(b, dict):
        ka, kb = list(a), list(b)
        if ka != kb:
            rows.append(dict(path=path, n_prod=len(ka), n_regen=len(kb), same_key_set=set(map(str, ka)) == set(map(str, kb)), only_prod=[str(k) for k in ka if k not in b][:6], only_regen=[str(k) for k in kb if k not in a][:6],
                             first_order_mismatch=next(((i, str(x), str(y)) for i, (x, y) in enumerate(zip(ka, kb)) if x != y), None), prod_sorted=ka == sorted(ka, key=str), regen_sorted=kb == sorted(kb, key=str)))
        for k in ka:
            if k in b: walk(a[k], b[k], f'{path}/{k}' if len(path) < 60 else path, rows)
for s in ic.S:
    ps, pr, pm = ic.load_prod(s); rs, rr, rm = ic.load_regen(s); rows = []
    for root, a, b in [('sn:', ps, rs), ('cache:', pr, rr), ('cachemeta:', pm, rm)]: walk(a, b, root, rows)
    la = [p for p, _ in ic.leaves(pm, 'cachemeta:')]; lb = [p for p, _ in ic.leaves(rm, 'cachemeta:')]
    out.append(dict(key=s['key'], dict_differences=rows, cachemeta_leaves_only_prod=[p for p in la if p not in lb], cachemeta_leaves_only_regen=[p for p in lb if p not in la]))
(ic.I / 'comparison_keyorder_detail.json').write_text(json.dumps(out, indent=1)); print(json.dumps(out)[:6000])
