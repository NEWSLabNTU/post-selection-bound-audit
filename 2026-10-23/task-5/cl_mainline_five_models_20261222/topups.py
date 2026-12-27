"""Bound extra gain on abstentions of a fixed first policy. No new readings.
Run from project root: python -IB -X utf8 cl_mainline_five_models_20261222/topups.py
"""
import contextlib,hashlib,io,runpy
from pathlib import Path
source=Path(__file__).resolve().with_name('compare.py')
assert hashlib.sha256(source.read_bytes()).hexdigest()=='c2f822a5c1b6825e7245b781215e31540761fd963990ab0662c98736fdf61a40'
with contextlib.redirect_stdout(io.StringIO()):
    g=runpy.run_path(str(source))
print('cell fit W4 W1 sum | N_after_S_oracle_cap(exact_if_AB) S_after_N_cap | max_Sfirst max_Nfirst | deficit_Sfirst_at_least deficit_Nfirst_at_least | max_both_always_choose_higher_gain | Sfirst_cap_over_W4')
for key in g['keys']:
    for row in g['fits'](key)+[g['pool'](key)]:
        w,s,p,q,ca=[row[k] for k in ['w','s','p','q','ca']]
        u=row.get('u',ca)
        assert w>0 and s>0 and 0<=u<=ca+1e-6
        oracle=w+p+q
        assert abs(oracle-(w+s+row['GD'])/2)<1e-8
        assert max(s+u,w+p)<=oracle+1e-6
        if 'da' in row:
            assert abs(s+u-(w+row['da']+row['v']))<1e-7
        print(key,row.get('k','pooled'),*(f'{n:.9f}' for n in [w,s,w+s,u,p,s+u,w+p,w-u,s-p,oracle,u/w]))
print('Synthetic example for the same recorded Y=1 and X=2. Coordinates are repeated at every step.')
C,truth,S=0.,5.,2.
def gain(x):return abs(C-truth)-abs(x-truth)
for N in [1.,9.]:
    print('N X Y sum_of_separate stacked',N,gain(S),gain(N),gain(S)+gain(N),gain(S+N-C))
    assert gain(N)==1 and gain(S)==2
