"""CL560 approved P7 read whitelist, file sizes and timing; no numeric changes."""
from pathlib import Path
import ast,json,os,sys,time
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT.parent/'cl558_p2_01'
WRITE_FLAGS=os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND
ALLOWED={}
def set_bindings(binding):
    ALLOWED.clear()
    for key,item in binding['files'].items():
        ALLOWED.setdefault(os.path.abspath(item['path']),[]).append(key)
set_bindings(json.loads((SOURCE/'fixture_bindings.json').read_bytes()))
def record(name,value):
    with (ROOT/name).open('x',encoding='utf-8') as f:json.dump(value,f,indent=2)
def guard(event,args):
    if event!='open' or not args or not isinstance(args[0],(str,bytes)):return
    original=os.fsdecode(args[0]);p=Path(original);absolute=os.path.abspath(original)
    writing=bool(args[2]&WRITE_FLAGS);reason=None
    if p.suffix.lower() in ('.h5','.hdf5') or p.name=='DEV_TRUTH_ACCESS_LOG.md':
        reason='HDF5 or formal journal prohibited even if listed'
    elif writing and not p.resolve().is_relative_to(ROOT.resolve()):
        reason='write outside current fixture root'
    elif p.suffix.lower()=='.npz' or p.name=='LEDGER.jsonl':
        if writing or absolute not in ALLOWED:reason='protected data not an exact read-only binding member'
    if reason:
        print('CL560_DENIED '+json.dumps(dict(path=original,absolute=absolute,writing=writing,reason=reason)),file=sys.stderr,flush=True)
        raise RuntimeError('P7 refused '+original+': '+reason)
    if not writing and absolute in ALLOWED:
        entry=dict(path=absolute,binding_keys=ALLOWED[absolute],size_bytes=Path(absolute).stat().st_size,at=time.time(),measurement='file size at open, not instrumented stream read count')
        with (ROOT/'P7_ALLOWED_READS.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(entry)+'\n');f.flush()
def inventory_before_tail(binding):
    set_bindings(binding)
    rows=[dict(key=key,path=item['path'],size_bytes=Path(item['path']).stat().st_size,sha256_expected=item['sha256']) for key,item in binding['files'].items()]
    unique={r['path']:r['size_bytes'] for r in rows}
    value=dict(at=time.time(),entries=len(rows),total_entry_bytes=sum(r['size_bytes'] for r in rows),unique_paths=len(unique),total_unique_bytes=sum(unique.values()),files=rows,phase='after unchanged scalar expansion, before identity verification and reporting')
    record('P7_BINDING_INVENTORY.json',value)
    print('CL560_P7_BINDING_INVENTORY '+json.dumps(value),flush=True)
def timed_tail(function,tail,*args):
    tree=ast.parse(tail.read_text(encoding='utf-8'));body=tree.body[0].body
    first_loop=next(i for i,n in enumerate(body) if isinstance(n,ast.For))
    boundary=body[first_loop+1].lineno
    started=time.monotonic();identity_end=None;oldtrace=sys.gettrace();completed=False
    if oldtrace is not None:raise RuntimeError('unexpected existing trace function')
    def trace(frame,event,arg):
        nonlocal identity_end
        if frame.f_code is function.__code__:
            if event=='line' and frame.f_lineno==boundary and identity_end is None:
                identity_end=time.monotonic();sys.settrace(None)
                return None
            return trace
        return None
    sys.settrace(trace)
    try:
        value=function(*args);completed=True;return value
    finally:
        ended=time.monotonic();sys.settrace(oldtrace)
        result=dict(completed=completed,identity_completed=identity_end is not None,identity_seconds=None if identity_end is None else identity_end-started,summary_tail_seconds=None if identity_end is None else ended-identity_end,total_seconds=ended-started,identity_boundary_line=boundary,method='original unmodified tail: first binding-files loop, then remaining original statements; trace disabled at first summary line')
        record('P7_TIMING.json',result);print('CL560_P7_TIMING '+json.dumps(result),flush=True)
