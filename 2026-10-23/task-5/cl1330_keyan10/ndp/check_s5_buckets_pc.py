"""PC only. Use two single-threaded interpreters on the same invented 25-window inputs."""
from pathlib import Path
import sys, os, time, json, multiprocessing as mp, concurrent.futures as futures
sys.path.insert(0,str(Path(__file__).resolve().parent))
from s5_serial_fixture import require,source,signature,load_mini
from s5_buckets_pc import partition,run_bucket,reduce_buckets,ordered

def prepare():
    require(source()=='58253d6a5b9a18c1e904d874358affdf99393678c9d9733e7950dcd60bd012fb')
    m=load_mini()
    from retained107 import engine
    return m,engine

def lane(keys,stop):
    started=time.monotonic()
    m,e=prepare()
    blocks=partition(e)
    packets=[]
    j0=None
    def make(g):
        require(not stop.is_set())
        f=m.Fixture(g)
        return f,f.cfg
    try:
        for j in keys:
            s=e.Series(m.M,m.B,m.ordered,m.dbs,eps=1e-6)
            packet=run_bucket(e,s,j,make)
            require(tuple(packet[1])==blocks[j])
            packets.append(packet)
            if j==0:j0=s
            print('PC draw',j,len(packet[1]),round(time.monotonic()-started,2),flush=True)
        require(not stop.is_set())
        return packets,j0
    except BaseException:
        stop.set()
        raise

def init(flag):
    global cancel
    cancel=flag

def second(keys):
    packets,j0=lane(keys,cancel)
    require(j0 is None)
    return packets

def main():
    # j0, including all fault witnesses, stays in the reducing process.
    other=(1,3,*range(4,11))
    local=(2,0,*range(11,20))
    require(set(local).isdisjoint(other) and sorted(local+other)==list(range(20)))
    ctx=mp.get_context('spawn')
    flag=ctx.Event()
    print('Synthetic only, 2 CPU processes, 20 distinct draws, no server contact',flush=True)
    with futures.ProcessPoolExecutor(max_workers=1,mp_context=ctx,initializer=init,initargs=(flag,)) as pool:
        job=pool.submit(second,other)
        try:
            local_rows,j0=lane(local,flag)
            rows=local_rows+job.result()
        except BaseException:
            flag.set()
            raise
    m,e=prepare()
    desc={s:p.desc for s,p in j0.plants.items()}
    # The collector must reject omission, replay, within-draw permutation and changed input.
    j,r,d=rows[0]
    wrong=(rows[:-1],rows+[rows[0]],[(j,dict(reversed(tuple(r.items()))),d)]+rows[1:],
           [(j,r,{})]+rows[1:])
    for case in wrong:
        try:ordered(e,case,desc)
        except ValueError:pass
        else:raise ValueError('invalid draw accepted')
    result,summary=reduce_buckets(e,rows,j0)
    require(tuple(result)==tuple(m.groups()))
    print('four negative cases refused; serial comparison pending separate reference',flush=True)
    print(json.dumps(signature(result,summary),sort_keys=True),flush=True)

if __name__=='__main__':main()
