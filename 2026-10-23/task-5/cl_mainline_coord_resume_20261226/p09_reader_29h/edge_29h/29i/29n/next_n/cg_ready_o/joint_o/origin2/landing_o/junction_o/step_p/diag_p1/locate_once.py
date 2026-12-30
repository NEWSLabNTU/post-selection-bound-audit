"""One original transfer, bound observation only. No message strings or argument dumps."""
import sys,os,json,traceback,time,secrets
from pathlib import Path
from multiprocessing.connection import wait
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
import verify29p as v
out=here/'records'


def event(f,stage,**values):
    f.write(json.dumps(dict(stage=stage,**values),sort_keys=True)+'\n')
    f.flush()
    os.fsync(f.fileno())


def error(e):
    return dict(kind=type(e).__name__,errno=getattr(e,'errno',None),
                winerror=getattr(e,'winerror',None),
                at=[[Path(fr.filename).name,fr.name,fr.lineno]
                    for fr in traceback.extract_tb(e.__traceback__)])


def child(role,args):
    with (out/(role+'.jsonl')).open('x',encoding='utf8') as log:
        event(log,'start',pid=os.getpid())
        def trace(frame,what,arg):
            code=frame.f_code
            name=Path(code.co_filename).name
            if name not in ('local29p.py','verify29p.py','connection.py'):
                return None
            if what in ('call','return','exception'):
                data=dict(file=name,line=frame.f_lineno,fn=code.co_name)
                if what=='exception':
                    exc=arg[1]
                    data.update(kind=type(exc).__name__,errno=getattr(exc,'errno',None),
                                winerror=getattr(exc,'winerror',None))
                event(log,what,**data)
            return trace
        try:
            sys.settrace(trace)
            try:
                (v.send if role=='sender' else v.receive)(*args)
            finally:
                sys.settrace(None)
        except BaseException as e:
            event(log,'exception-end',**error(e))
            raise SystemExit(1) from None
        event(log,'finished')


def folder(role):
    path=out/role
    path.mkdir()
    st=path.stat()
    return v.s.Root(str(path),st.st_dev,st.st_ino)


def watch(log):
    processes={}
    sender_root,receiver_root=folder('source'),folder('child')
    pid=v.ctx.Value('Q',0)
    ready,go=v.ctx.Event(),v.ctx.Event()
    token,key=secrets.token_hex(32),secrets.token_bytes(32)
    r,w=v.ctx.Pipe(duplex=False)
    try:
        def launch(role,args):
            p=v.ctx.Process(target=child,args=(role,args))
            p.start()
            processes[role]=(p,p.pid,p.sentinel)
            event(log,'started',role=role,pid=p.pid)
            return p.pid
        source=launch('sender',(sender_root,pid,go,ready,token,key,False,w))
        w.close()
        pid.value=launch('receiver',(receiver_root,source,ready,token,key,False,r))
        r.close()
        go.set()
        deadline=time.monotonic()+35
        remaining=set(processes)
        while remaining:
            handles=wait([processes[k][2] for k in remaining],max(0,deadline-time.monotonic()))
            if not handles:
                event(log,'timeout',pending=sorted(remaining))
                break
            for role in tuple(remaining):
                p,original,handle=processes[role]
                if handle in handles:
                    p.join(1)
                    remaining.remove(role)
                    event(log,'exit',role=role,pid=original,observed=p.exitcode,expected=0)
                    if p.exitcode!=0:
                        deadline=min(deadline,time.monotonic()+3)
        return 1 if remaining or any(p.exitcode!=0 for p,_,_ in processes.values()) else 0
    finally:
        w.close()
        r.close()
        for role,(p,original,handle) in processes.items():
            if p.pid!=original or p.sentinel!=handle:
                raise RuntimeError('identity')
            if p.is_alive():
                event(log,'bounded cleanup of owned process',role=role,pid=original)
                p.terminate()
            p.join(3)
            event(log,'reaped',role=role,pid=original,exit=p.exitcode,alive=p.is_alive())
            if not p.is_alive():
                p.close()


if __name__=='__main__':
    with (out/'observer.jsonl').open('x',encoding='utf8') as stream:
        try:
            code=watch(stream)
        except BaseException as exc:
            event(stream,'exception-end',**error(exc))
            code=2
        event(stream,'finished',observed=code,expected=0)
    raise SystemExit(code)
