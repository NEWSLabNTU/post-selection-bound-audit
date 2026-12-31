"""Independent wall-clock estimate. PC aggregate timing only. No experiment or caller entry."""
from pathlib import Path
import ast,hashlib,os,time,math
from fractions import Fraction as Q
from math import lcm,isqrt
from operator import mul
from types import SimpleNamespace
for a in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ[a]='1'
import numpy as np
src=Path('cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/fast30p/w8/t5/cl1329_keyan11/primary_29a/p12_29h')
for fname,names in [('paired_h.py',{'_root_ticks','lengths'}),('paired_pool.py',{'q025'}),('band_k.py',{'make_band'})]:
    raw=(src/fname).read_bytes()
    print('measured PC methods',fname,hashlib.sha256(raw).hexdigest(),flush=True)
    tree=ast.parse(raw)
    tree.body=[a for a in tree.body if isinstance(a,ast.FunctionDef) and a.name in names]
    exec(compile(tree, fname, 'exec'))
# PC ETA only, r2 supersedes the partial first timing. The isolated q025 missed
# check=plane.require from blocks_29g. Restore it, same inputs and calculations.
def check(ok, reason):
    if not ok:
        raise ValueError(reason)

N=2000
# Coordinator synthetic CPU bench, successful six-worker exec-8d60a820-e0f8-4345-a27b-bbf6600cdbd4. 12 cold and 84 warm per block.
log="workers 6 setup 0.5941876\r\n288 False 12 prep 0.71 point 1.33 scatter 1.491 s/draw 0.12428 over 4 path Counter({'inverse': 24}) rssmaxMiB 60.8\r\n288 False 84 prep 0.71 point 1.33 scatter 1.758 s/draw 0.02093 over 29 path Counter({'inverse': 168}) rssmaxMiB 62.4\r\n145 True 12 prep 0.54 point 1.03 scatter 1.113 s/draw 0.09279 over 5 path Counter({'inverse': 24}) rssmaxMiB 55.8\r\n145 True 84 prep 0.54 point 1.03 scatter 1.042 s/draw 0.0124 over 30 path Counter({'inverse': 168}) rssmaxMiB 55.9\r\n1792 False 12 prep 4.92 point 8.53 scatter 10.176 s/draw 0.84797 over 6 path Counter({'inverse': 24}) rssmaxMiB 232.7\r\n1792 False 84 prep 4.92 point 8.53 scatter 21.403 s/draw 0.2548 over 44 path Counter({'inverse': 168}) rssmaxMiB 233.0\r\n1175 True 12 prep 4.67 point 8.81 scatter 10.505 s/draw 0.87543 over 7 path Counter({'inverse': 24}) rssmaxMiB 243.8\r\n1175 True 84 prep 4.67 point 8.81 scatter 22.719 s/draw 0.27046 over 50 path Counter({'inverse': 168}) rssmaxMiB 243.6\r\nreturned 101.76\r\n"
print(log)
a=[x.split() for x in log.splitlines() if 's/draw' in x]
ref=sum(int(x[0]) for x in a[1::2])
avg=sum(float(x[x.index("scatter")+1]) for x in a[1::2])/84
cold=sum(float(x[x.index("prep")+1])+float(x[x.index("point")+1])+float(x[x.index("scatter")+1]) for x in a[::2])
print('template windows',ref,'steady 6 hours',avg*N*12/3600,'cold + warm hours',(cold+(N-12)*avg)*12/3600,flush=True)
# Serial right endpoint. Use literal W8 pure functions above on fictitious integers.
r=np.random.default_rng(301231)
n=600
p=2**64
col=lambda: (tuple(map(int,r.integers(-2**62,2**62,n*60))),p)
y=col()
columns=tuple(col() for _ in range(10))
dur=[]
for k in (2,5,7,10):
    B=SimpleNamespace(columns=range(k))
    w=tuple(map(Q,r.normal(size=k).tolist()))
    t=time.perf_counter()
    vec=lengths(B,w,1,lifted=(y,columns))
    # Include V subtraction and accumulation by scene as in evaluate().
    s=[Q(0)]*n
    for i,v in enumerate(vec): s[i]+=v-vec[n-1-i]
    dur.append((time.perf_counter()-t)/n)
    print('PC seconds/window for',k,'columns',dur[-1],flush=True)
for model,width in [('Wayformer',3247),('AutoBot',4972)]:
    freqs=[tuple(np.bincount(r.integers(0,5858,size=5858),minlength=5858)[:width].tolist()) for _ in range(N)]
    band=make_band(freqs,q025)
    v=tuple(s[i%n] for i in range(width))
    t=time.perf_counter()
    for _ in range(2): band(v)
    quantile=(time.perf_counter()-t)/2
    del freqs,band
    print(model,'per fixed quantile',quantile,flush=True)
    # 61 choices by 7 metrics by 4 worlds. Ignore any cache wins. on/off each half.
    # 2 full-axis equivalents per step 2,3 respectively, B1 only on recomputes lengths.
    right=(quantile*7+width*3*(1.5*dur[1]+dur[0]+dur[2]+dur[3]))*61*4/3600
    print(model,'serial fixed component hours',right)
    for scaling in [0.75,1.0]:
        prof=(N*avg*scaling+max(cold-12*avg,0))*width/ref*12/3600
        print(model,'seconds multiplier',scaling,'parallel hours',prof,'sum hours',prof+right,flush=True)
print('Excludes original fit, remaining stages, fallback, station differences. Neither a deadline nor a gate.')
