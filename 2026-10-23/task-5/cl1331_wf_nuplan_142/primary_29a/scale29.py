"""One synthetic action per seed per window. Capture only. No scoring."""
import contextlib
import gc
from hashlib import sha256
from pathlib import Path
import sys
import time
import traceback
import tracemalloc
from types import ModuleType, SimpleNamespace as NS
import numpy as np

D = Path(__file__).resolve().parent
N = 4817
SEEDS = (20261006,20261007,20261008)


def eq(label, seen, expected):
    print(label,'observed',seen,'expected',expected,flush=True)
    if seen != expected:
        raise AssertionError(label)


def load(name, path, pin):
    src = path.read_bytes()
    eq(path.name, sha256(src).hexdigest(), pin)
    mod = sys.modules[name] = ModuleType(name)
    mod.__file__ = str(path)
    exec(compile(src,str(path),'exec'),mod.__dict__)
    return mod


def cells(row, records):
    yield row['target_xy']
    yield row['mask30']
    for s in SEEDS:
        yield from row['predictions_by_seed'][s]
    for e in records:
        yield e[3]


def main():
    f = load('file29',D/'file29.py','a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205')
    link = load('connect29',D/'connect29.py','60170290a8ee6080e64b887a62488619043ba5ff7a8e16e3628c8cb1d96ab623')
    post = load('toy_post',D.parents[1]/'cl1330_keyan10/wf/approval22/supplement_pc01/post.py',
                'be57e17ac04a14159acb7268e653cbe0b0663753a2eb3ddb0bde07fcc717d9d7')
    tracemalloc.start()
    start = time.perf_counter_ns()
    h = NS(main=NS(keys=tuple('pc%05d'%i for i in range(N)),next=0,
                   issues={s:[None]*N for s in SEEDS}),s3=NS())
    cap = post.Capture(NS(P7=lambda *args:lambda *a:None))
    take = cap.P7(None,None)
    y,mask = np.zeros((30,2),np.float64), np.ones(30,bool)
    blocks = {s:(np.zeros((1,6,30,2),np.float32),np.full((1,6),1/6,np.float32),
                 np.zeros(1,np.int16)) for s in SEEDS}
    metric = np.zeros((1,3), np.float64)
    def producer(key,by_seed,target,ok,*,mask30,reason):
        for s in by_seed:
            take(s,h.main.next,key,post.frozen(metric),None)
        h.main.next += 1
    h.push = producer
    seen = 0
    for i,key in enumerate(h.main.keys):
        y.fill(i)
        for s in SEEDS:
            blocks[s][0].fill(i)
        metric.fill(i)
        cap.push(h,key,blocks,y,True,mask30=mask)
        if cap.errors:
            raise AssertionError(cap.errors)
        if i==0:
            first = link.First(cells(cap.rows[0],cap.metrics[:3]))
        seen += sum(x.nbytes for x in cells(cap.rows[i],cap.metrics[-3:]))
    eq('stream coverage',(h.main.next,len(cap.rows),len(cap.metrics),len(first.values)),(N,N,3*N,14))
    expected = N*(3*(6*30*2*4 + 6*4 + 2 + 3*8) + 30*2*8 + 30)
    eq('logical bytes',seen,expected)
    first.check()
    eq('retained first, last',(int(cap.rows[0]['target_xy'][0,0]), int(cap.rows[-1]['target_xy'][0,0])),(0,N-1))
    print('capture only, synthetic actions per window per seed 1',
          'traced current/peak B',tracemalloc.get_traced_memory(),'elapsed ns',time.perf_counter_ns()-start)
    cap.rows.clear()
    cap.metrics.clear()
    gc.collect()
    eq('live first references after clear',sum(w() is not None for w,_ in first.values),0)
    try:
        first.check()
    except f.Stop as exc:
        eq('post release rejection',str(exc),'first expired')
    else:
        raise AssertionError('expired row accepted')
    tracemalloc.stop()
    print('RESULT: PASS')


if __name__=='__main__':
    with (D/'records/scale29.txt').open('x', encoding='utf8') as f, \
          contextlib.redirect_stdout(f), contextlib.redirect_stderr(f):
        try:
            main()
        except BaseException:
            traceback.print_exc()
            raise
