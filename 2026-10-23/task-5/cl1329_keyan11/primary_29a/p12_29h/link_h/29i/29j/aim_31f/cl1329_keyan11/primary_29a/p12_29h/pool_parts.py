"""PC-only. One fresh, bounded pair of workers for a single prepared world."""
from fractions import Fraction
from multiprocessing import get_context
from multiprocessing.connection import wait
from time import monotonic
import os
import numpy as np
from blocks_29g import check
import reduce_29g as reduce

THREADS=('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS',
         'VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS')

def _small(obj):
    # No problems, proofs, directions, exceptions, or arbitrary containers.
    if type(obj) is reduce.Part:
        return all(_small(v) for v in vars(obj).values())
    if type(obj) is tuple:
        return all(_small(v) for v in obj)
    return obj is None or type(obj) in (int,str,bool,Fraction)

def _part(f,n,counts,point,*,original=None):
    check(len(counts)==len(f.positions) and all(type(t) is int and t>=0 for t in counts),'local-count')
    full=[0]*n
    for k,t in zip(f.positions,counts):
        full[k]=t
    full=tuple(full)
    # frozen.draw is called independently a second time inside consume.
    b2,b3,vector=f.draw(full)
    check(vector==counts,'position')
    x=reduce.execute(b2,False)
    y=reduce.execute(b3,True)
    if point is None:
        check(counts==(1,)*len(f.positions),'point-first')
        point=(x.weights,y.weights)
    part=reduce.consume(f,full,x,y,point)
    paths=tuple(e.proof.path if e.proof is not None else 'missing'
                for e in (x,y) if e is not None)
    if original is not None:
        original(f,x,y)
    return part,paths

def _worker(ch,layout):
    try:
        check(all(os.environ.get(t)=='1' for t in THREADS),'threads')
        while True:
            msg=ch.recv()
            if msg is None:
                return
            key,point=msg
            i,local=key
            part,paths=_part(layout.blocks[i],len(layout.scenes),local,point)
            packet=(key,part,paths)
            check(_small(packet),'outbound-type')
            ch.send(packet)
    except BaseException:
        # No exception payload or frame is ever sent. An EOF also aborts the parent.
        try:
            ch.send(None)
        except (EOFError,OSError):
            pass
        raise SystemExit(2) from None
    finally:
        ch.close()

def _receive(layout,expected,packet,answers):
    check(type(packet) is tuple and len(packet)==3,'worker-failed')
    key,part,paths=packet
    check(key==expected and key not in answers,'reply-key')
    i,local=key
    check(type(part) is reduce.Part and part.key==layout.blocks[i].key
          and part.mass==sum(local) and _small(packet),'reply-part')
    check(type(paths) is tuple and len(paths)==(2 if part.mass else 0),'reply-paths')
    answers[key]=(part,paths)

def _complete(answers,keys):
    check(len(answers)==len(keys) and answers.keys()==keys,'incomplete')

def resolve(layout,cell,ids,full,meter=None):
    """Point barrier, then one outstanding local vector per worker. No persistent cache."""
    check(all(os.environ.get(t)=='1' for t in THREADS),'threads')
    check(len(ids)==2000 and full==(1,)*len(layout.scenes),'schedule')
    B=len(layout.blocks)
    check(0<B<=12 and len(cell.keys)<=32,'pc-limit')
    jobs=get_context('spawn')
    workers={}
    replies={}
    seen=set()
    deadline=monotonic()+48
    counts={}
    def phase(source,w0):
        pending={}
        done=False
        while True:
            for ch in workers:
                if done or ch in pending:
                    continue
                key=next(source,None)
                if key is None:
                    done=True
                    break
                check(key not in seen,'duplicate-job')
                seen.add(key)
                pending[ch]=key
                ch.send((key,None if w0 is None else w0[key[0]]))
            if not pending:
                break
            ready=wait(tuple(pending),timeout=max(0,deadline-monotonic()))
            check(bool(ready) and monotonic()<=deadline,'pc-time')
            for ch in ready:
                _receive(layout,pending.pop(ch),ch.recv(),replies)
                counts[workers[ch].pid]+=1
        _complete(replies,seen)
    def needed():
        for sampled in ids:
            a=np.bincount(sampled,minlength=len(cell.keys))
            c=tuple(int(a[k]) for k in cell.live)
            for i,f in enumerate(layout.blocks):
                key=(i,tuple(c[j] for j in f.positions))
                if key not in seen:
                    yield key
    try:
        for _ in range(2):
            parent,child=jobs.Pipe()
            p=jobs.Process(target=_worker,args=(child,layout))
            p.start()
            child.close()
            workers[parent]=p
            counts[p.pid]=0
        points=tuple((i,(1,)*len(f.positions)) for i,f in enumerate(layout.blocks))
        phase(iter(points),None)
        weights=tuple(replies[key][0].point_weights for key in points)
        phase(needed(),weights)
        for ch in workers:
            ch.send(None)
        for p in workers.values():
            p.join(timeout=max(0,deadline-monotonic()))
            check(p.exitcode==0,'worker-exit')
        if meter is not None:
            meter.update(workers=counts,unique=len(replies),requests=B*(1+len(ids)),
                         point_keys=len(points),exitcodes=tuple(p.exitcode for p in workers.values()))
        return replies
    finally:
        for ch in workers:
            ch.close()
        for p in workers.values():
            p.join(timeout=0.25)
            if p.is_alive():
                p.terminate()
                p.join()
            p.close()
