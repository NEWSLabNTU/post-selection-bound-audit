"""Observation wrappers call the saved operation once, return or re-raise unchanged."""
import os,sys,json,hashlib,contextlib
from pathlib import Path
from unittest.mock import patch
D=Path(__file__).resolve().parent
C=D.parent.parent/'amendment04_revision12_candidate/amendment04'
def save(name,value):
    with (D/name).open('x',encoding='utf-8') as f:json.dump(value,f,indent=2,ensure_ascii=False)
def install_scope():
    read_roots=[str(D).lower(),str(C).lower(),str(Path(sys.base_prefix)).lower()]
    read_roots += [os.path.abspath(p).lower() for p in sys.path if p and 'site-packages' in p]
    write_root=str(D).lower()
    def within(p, roots):
        value=os.path.abspath(os.fsdecode(p)).lower()
        return any(value==r or value.startswith(r+os.sep) for r in roots)
    def audit(event,args):
        if event=='open' and isinstance(args[0],(str,bytes)):
            writing=args[2] & (os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND)
            if not within(args[0],[write_root] if writing else read_roots):
                raise PermissionError('S3 scope denied: '+os.fsdecode(args[0]))
        if event in ('os.link','os.rename'):
            for p in args[:2]:
                if not within(p,[write_root]):raise PermissionError('S3 mutation scope denied: '+str(p))
        if event in ('os.remove','os.mkdir','os.rmdir') and not within(args[0],[write_root]):
            raise PermissionError('S3 mutation scope denied: '+str(args[0]))
    sys.addaudithook(audit)
def record_identity(*modules):
    save('loaded.json',dict(executable=sys.executable,version=sys.version,modules=[dict(name=m.__name__,path=m.__file__,sha256=hashlib.sha256(Path(m.__file__).read_bytes()).hexdigest()) for m in modules]))
def record_receipt(receipt, case):
    print('COMPLETE_IPC_RECEIPT '+json.dumps(receipt,ensure_ascii=False,sort_keys=True),flush=True)
    save('ipc_'+case+'.json',receipt)
@contextlib.contextmanager
def operations():
    events=[]
    def wrap(name,original):
        def call(*args,**kwargs):
            row=dict(operation='os.'+name,args=[str(a) for a in args],kwargs={k:str(v) for k,v in kwargs.items()})
            try:
                result=original(*args,**kwargs)
            except BaseException as exc:
                row.update(outcome='raised',exception=type(exc).__name__,message=str(exc),errno=getattr(exc,'errno',None),winerror=getattr(exc,'winerror',None),filename=getattr(exc,'filename',None),filename2=getattr(exc,'filename2',None))
                events.append(row)
                print('OPERATION_ERROR '+json.dumps(row,ensure_ascii=False),flush=True)
                raise
            else:
                row.update(outcome='returned',value=str(result));events.append(row)
                return result
        return call
    try:
        with contextlib.ExitStack() as stack:
            for name in ('open','fsync','close','link','replace','unlink'):
                stack.enter_context(patch.object(os,name,wrap(name,getattr(os,name))))
            yield
    finally:save('operations.json',events)
