"""P12 foreground glue. Original custodian entry only. No dispatcher or input loader.
The reviewed caller has authenticated the independent grant, the colocated reservation
and the owner software. Never accept these from command-line, environment or data.
"""
from pathlib import Path
from hashlib import sha256
import importlib.util
import json
import math
import os
import sys
import time

D=Path(__file__).resolve().parent
THREADS=('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS',
         'NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS','VECLIB_MAXIMUM_THREADS')
CELLS=('NDPNet','DenseTNT')
STAGES=('total','read','project-and-draw')+tuple(
    w+'/'+s for w in ('AB','none','A','B') for s in ('generate','fit-combine','fixed','profile'))
FIELDS={'terminal','worker_exit','stages','sample_misses','failed_stages','unmeasured'}

def check(ok,msg):
    if not ok:raise ValueError(msg)

def _budget():
    p=D.parent/'runtime'/'joint_budget.py'
    check(sha256(p.read_bytes()).hexdigest()=='7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6','budget-version')
    spec=importlib.util.spec_from_file_location('_p12_existing_joint_budget',p)
    b=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(b)
    return b

budget=_budget()

def row_for(name,sample,scope,chosen,now_ns,mode='29K',applied=None):
    # chosen is the single cell or the already allocated group, never two
    # independent single-cell offers against one generation of capacity.
    rows=budget.proposal(sample,scope,chosen,now_ns)
    check(name in CELLS and name in {r[0] for r in rows},'assignment')
    row=next(r for r in rows if r[0]==name)
    check(mode in ('29K','hard') and (mode=='hard' or applied is None),'mode')
    if mode=='hard':budget.owner_args(row,applied,now_ns)
    return row

def environment(e,core):
    check(core==0 and e.get('CUDA_VISIBLE_DEVICES')=='' and e.get('NVIDIA_VISIBLE_DEVICES')=='void'
          and e.get('CUDA_CACHE_DISABLE')=='1' and e.get('XDG_CACHE_HOME')=='/dev/null','isolation')
    check(all(e.get(k)=='1' for k in THREADS),'threads')

def _runtime():
    import resource
    check(sys.platform=='linux' and os.getuid()==os.geteuid()!=0 and
          os.uname().nodename.split('.')[0]=='newslab-server-241' and
          sys.flags.isolated and sys.dont_write_bytecode,'runtime')
    environment(os.environ,resource.getrlimit(resource.RLIMIT_CORE)[0])
    return resource

def _validate(r):
    check(type(r) is dict and set(r)==FIELDS,'response')
    check(r['terminal']=='ok' and type(r['worker_exit']) is int and r['worker_exit']==0,'exit')
    check(type(r['sample_misses']) is int and r['sample_misses']==0 and
          r['unmeasured']==[] and r['failed_stages']==[],'coverage')
    check(type(r['stages']) is dict and set(r['stages'])==set(STAGES),'stages')
    for s in r['stages'].values():
        check(type(s) is dict and set(s)=={'seconds','tree_peak_rss_bytes','misses','status'},'fields')
        sec=s['seconds']
        check(s['status']=='ok' and type(sec) in (float,int) and math.isfinite(sec) and sec>=0 and
              type(s['tree_peak_rss_bytes']) is int and s['tree_peak_rss_bytes']>0 and
              type(s['misses']) is int and s['misses']==0,'meter')
    return r

def _which(name,owner):
    check(name in CELLS,'cell')
    # Module path and digest come from the independent deployment, not from the module.
    api,path,h=owner
    p=Path(path)
    check(p.is_absolute() and p.resolve()==p and Path(api.__file__).resolve()==p
          and p.suffix=='.py' and sha256(p.read_bytes()).hexdigest()==h,'owner-version')
    return api

def _parent(name,api,args):
    check(type(args) is tuple and len(args)==(2 if name=='NDPNet' else 1),'parent-args')
    return api.supervise(*args)

def _child(name,api,handle,row):
    check(name in CELLS and type(row) is tuple and len(row)==5 and row[0]==name and
          all(type(x) is int and x>0 for x in row[1:]) and row[3]<row[4],'worker-cell')
    if name=='NDPNet':
        return api.worker(handle,api.Budget(*row[:3]))
    return api.worker(handle)

def worker(name,owner,handle,row):
    """Invoked in the original child. handle is acquire or keeper. Use SystemExit(returned_code)."""
    _runtime()
    check(sys.argv[1:]==['--p12-meter-worker',name],'worker-argv')
    return _child(name,_which(name,owner),handle,row)

def _save(folder,label,info):
    data=json.dumps(info,ensure_ascii=True,allow_nan=False,separators=(',',':')).encode('ascii')
    with (folder/(label+'.json')).open('xb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())

def _reserve(folder,name,clock):
    check(type(clock) is int and clock>0 and name in CELLS and folder.is_absolute()
          and folder.resolve()==folder and folder.parent.is_dir(),'attempt')
    folder.mkdir(mode=0o700,exist_ok=False)
    _save(folder,'reserved',dict(cell=name,pid=os.getpid(),at_ns=clock))

def foreground(name,owner,args,folder,sample,scope,chosen,confirmed_row,mode='29K',applied=None):
    """Call once inside the original authenticated parent, after atomic allocation.
    folder is a fresh, preapproved administrative subdirectory of the fixed owner root.
    No second wait, launch shell, artificial exit, implicit retry or business persistence.
    """
    resource=_runtime()
    api=_which(name,owner)
    row=row_for(name,sample,scope,chosen,time.time_ns(),mode,applied)
    check(type(confirmed_row) is tuple and confirmed_row==row and
          all(type(v) is int for v in confirmed_row[1:]),'allocation')
    return _lifecycle(name,api,args,folder,row,resource)

def _lifecycle(name,api,args,folder,row,resource):
    _reserve(Path(folder),name,time.time_ns())
    result=None
    folder=Path(folder)
    try:
        start=time.time_ns()
        check(row[3]<=start<row[4],'stale')
        clk=time.monotonic_ns()
        old=resource.getrusage(resource.RUSAGE_CHILDREN)
        check(old.ru_maxrss==0,'fresh-parent')
        _save(folder,'began',dict(start_ns=start,parent_pid=os.getpid()))
        result=_parent(name,api,args)
        _validate(result)
        elapsed=time.monotonic_ns()-clk
        end=time.time_ns()
        used=resource.getrusage(resource.RUSAGE_CHILDREN)
        check(used.ru_maxrss>0 and elapsed>0 and end>=start,'usage')
        _save(folder,'end',dict(start_ns=start,end_ns=end,elapsed_ns=elapsed,
              child_cpu_seconds=used.ru_utime+used.ru_stime-old.ru_utime-old.ru_stime,
              max_child_rss_bytes=int(used.ru_maxrss)*1024,report=result))
        return result
    except BaseException:
        rc=result.get('worker_exit') if type(result) is dict else None
        _save(folder,'hold',dict(at_ns=time.time_ns(),
              worker_exit=rc if type(rc) is int and -255<=rc<=255 else None))
        raise
