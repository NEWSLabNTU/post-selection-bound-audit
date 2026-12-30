from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[9]
O=W.parents[4]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    # Only originals, types and paths. Never arm, read site files, or execute an extension.
    from importlib.machinery import ExtensionFileLoader as Ext
    from types import ModuleType,SimpleNamespace
    from pathlib import PurePosixPath as PP
    p={
     "C9826": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/accept_paths_iso.py",
      "4a992f8b43553c42ba3f750e2f31c96dd5ee151bd4504186e2967089b8fe931d"
     ],
     "C9830": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/accept_paths_iso.txt",
      "69d3613bc54e1995545c49e8711122fd0598973eac5aeeb9b6fdbf09390b0e2f"
     ],
     "C9814": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/runtime_q4.py",
      "a0f8636851eeb88217120ada228e99c394478c45b9ae0247918a83865d595bf6"
     ],
     "C9818": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/CURRENT_Q4.in.json",
      "a259afbfe0cef5a65b530d69ca520dd69f0dab819125d940c906f4d9bb905da2"
     ]
    }
    v={k:pin(T/n,h) for k,(n,h) in p.items()}
    for k,span in [('C9826',(298,404)),('C9814',(57,83)),('C9830',(1,500))]:
        for i,r in enumerate(v[k].decode().splitlines(),1):
            if span[0]<=i<=span[1] and (k!='C9830' or r.startswith(('POS ','NEG ','Traceback','ValueError','  File','script after'))):
                log(k,i,r[:210])
    ref=json.loads(v['C9818'])
    root=PP(ref['runtime']['python']['path']).parent.parent/'lib/python3.10/site-packages'
    paths={'numpy._core._multiarray_umath':ref['native']['numpy._core._multiarray_umath']['path'],
           'h5py.h5':str(root/'h5py/h5.cpython-310-x86_64-linux-gnu.so')}
    log('platform',sys.platform,sys.version,'cwd',Path.cwd())
    for k,pth in paths.items():
        obj=ModuleType(k)
        obj.__file__=pth
        obj.__spec__=SimpleNamespace(name=k,origin=pth)
        obj.__loader__=Ext(k,pth)
        obj.__spec__.loader=obj.__loader__
        log('RAW',repr(k),repr(pth),'module',type(obj),'spec',repr(obj.__spec__.origin),'object',repr(obj.__file__),
            'loader',type(obj.__loader__),repr(obj.__loader__.name),repr(obj.__loader__.path),
            'loader_id',id(obj.__loader__),'spec_loader_id',id(obj.__spec__.loader))
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
