"""Copies of the sealed folder of faults_1/plain with F_decision altered; the whole verdict of each. sign2.py <new folder>"""
import json, shutil, sys
from pathlib import Path
import numpy as np
A = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(A / 'pkg/code')]
import check_records42 as K
OUT = Path(sys.argv[1]).resolve(); OUT.mkdir(parents=True)
src = A / 'faults_1/plain'
def write(p, h, v):
    p.write_bytes(json.dumps(h, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode() + b'\n' + b''.join(np.asarray(v[k], '<f8').tobytes() for k, _ in h['arrays']))
def case(name, change):
    d = OUT / name; shutil.copytree(src, d)
    h, v = K.record((d / 'F_decision').read_bytes()); v = {k: np.array(x) for k, x in v.items()}
    same = (d / 'F_decision').read_bytes()
    change(h, v); write(d / 'F_decision', h, v)
    r = K.verdict(d); print('%-22s bytes as before %s | rc %s F %s' % (name, (d / 'F_decision').read_bytes() == same, r[0], r[1]))
case('as_is', lambda h, v: None)
def f(h, v): v['projection'] *= -1
case('all_signs_turned', f)
def f(h, v): v['projection'][:] = abs(v['projection'])
case('no_signs', f)
def f(h, v): v['projection'][3] *= -1
case('one_sign', f)
def f(h, v): v['projection'] /= 30
case('mean_not_sum', f)
def f(h, v): v['residual_S_mm'] *= 1.0001
case('S_residual_scaled', f)
def f(h, v): v['residual_N6_mm'] *= 1.0001
case('N6_residual_scaled', f)
def f(h, v):
    on = abs(v['projection']) > np.array([K.fields31.back(r)['tau'] for r in h['chosen']['N6']])[v['fold'].astype(int)]
    v['projection'] = np.where(on, v['projection'], v['projection'] / 2)
case('small_ones_halved', f)
