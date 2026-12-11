"""Terminate inside original I/O. All targets are local disposable fixture paths."""
import builtins
import io
import json
import os
from pathlib import Path
from unittest.mock import patch


def install(scenario, control):
    if scenario not in ('r02_marker', 'r02_staging', 'r02_copy', 'r02_promote'):
        return
    raw_open, raw_io, raw_path, raw_rename = builtins.open, io.open, Path.open, os.rename
    descriptors = {}

    def crash(path, operation, count):
        with raw_io(control/'crashed', 'w') as stream:
            json.dump(dict(path=str(path), operation=operation, partial_bytes=count,
                           pid=os.getpid(), original_io_executed=True), stream)
            stream.flush();os.fsync(stream.fileno())
        os._exit(78)

    def target(path):
        p = Path(path)
        return (scenario == 'r02_marker' and p.name == 'A1.opened.json' or
                scenario == 'r02_staging' and 'staging' in p.parts or
                scenario == 'r02_copy' and 'authorized-out' in p.parts)

    class Writer:
        def __init__(self, stream, path):self.stream,self.path=stream,Path(path)
        def __getattr__(self, name):return getattr(self.stream,name)
        def __enter__(self):return self
        def __exit__(self,*args):return self.stream.__exit__(*args)
        def write(self, body):
            if body and not (control/'crashed').exists():
                n=max(1,len(body)//2);self.stream.write(body[:n]);self.stream.flush();os.fsync(self.stream.fileno())
                crash(self.path,'original stream.write',self.path.stat().st_size)
            return self.stream.write(body)

    def opened(original, path, mode='r', *args, **kwargs):
        stream=original(path,mode,*args,**kwargs)
        if isinstance(path,(str,bytes,os.PathLike)) and any(c in mode for c in 'wxa') and target(path) and not (control/'crashed').exists():
            descriptors[stream.fileno()]=Path(path)
            return Writer(stream,path)
        return stream

    builtins.open=lambda p,mode='r',*a,**k:opened(raw_open,p,mode,*a,**k)
    io.open=lambda p,mode='r',*a,**k:opened(raw_io,p,mode,*a,**k)
    Path.open=lambda p,mode='r',*a,**k:opened(raw_path,p,mode,*a,**k)
    if hasattr(os,'sendfile'):
        raw_sendfile=os.sendfile
        def sendfile(outfd,infd,offset,count):
            if outfd in descriptors and not (control/'crashed').exists():
                n=raw_sendfile(outfd,infd,offset,min(17,count));os.fsync(outfd)
                if n:crash(descriptors[outfd],'original os.sendfile',n)
                return n
            return raw_sendfile(outfd,infd,offset,count)
        os.sendfile=sendfile

    def rename(src,dst,*args,**kwargs):
        result=raw_rename(src,dst,*args,**kwargs)
        if scenario=='r02_promote' and Path(src).name=='authorized-out' and Path(dst).name=='out' and not (control/'crashed').exists():
            crash(dst,'original os.rename completed',None)
        return result
    os.rename=rename


class ProcReads:
    """Replace only /proc reads/stat/listing; production ownership functions run unchanged."""
    def __init__(self, rows, enumerated=None, enumeration_error=False):
        self.rows=rows;self.enumerated=list(rows) if enumerated is None else enumerated
        self.enumeration_error=enumeration_error;self.reads=[];self.patches=[]
    def __enter__(self):
        raw_stat,raw_text,raw_bytes,raw_iter=Path.stat,Path.read_text,Path.read_bytes,Path.iterdir
        def key(p):
            words=p.parts
            return int(words[2]) if len(words)>2 and words[1]=='proc' and words[2].isdigit() else None
        def stat(p,*a,**k):
            pid=key(p)
            if pid is None:return raw_stat(p,*a,**k)
            self.reads.append([pid,'uid'])
            if pid not in self.rows:raise FileNotFoundError(str(p))
            from types import SimpleNamespace
            return SimpleNamespace(st_uid=self.rows[pid].get('uid',os.getuid()))
        def text(p,*a,**k):
            if str(p)=='/proc/sys/kernel/random/boot_id':return 'synthetic-boot'
            if str(p)=='/proc/stat':return 'btime 1\n'
            pid=key(p)
            if pid is None:return raw_text(p,*a,**k)
            self.reads.append([pid,p.name])
            row=self.rows.get(pid)
            if row is None:raise FileNotFoundError(str(p))
            if p.name=='stat':
                if row.get('deny_stat'):raise PermissionError('synthetic basic identity denied')
                fields=['S','1',str(row.get('session',pid)),str(row.get('session',pid))]+['0']*15+[str(row.get('ticks',101))]
                return str(pid)+' (synthetic process) '+' '.join(fields)
            return raw_text(p,*a,**k)
        def read(p,*a,**k):
            pid=key(p)
            if pid is None:return raw_bytes(p,*a,**k)
            self.reads.append([pid,p.name]);row=self.rows.get(pid)
            if row is None:raise FileNotFoundError(str(p))
            value=row.get(p.name,b'')
            if value=='denied':raise PermissionError('synthetic '+p.name+' denied')
            return value
        def iterdir(p):
            if str(p)!='/proc':return raw_iter(p)
            self.reads.append(['proc','enumerate'])
            if self.enumeration_error:raise PermissionError('synthetic proc enumeration denied')
            return iter(Path('/proc',str(pid)) for pid in self.enumerated)
        for name,call in [('stat',stat),('read_text',text),('read_bytes',read),('iterdir',iterdir)]:
            item=patch.object(Path,name,call);item.start();self.patches.append(item)
        return self
    def __exit__(self,*args):
        for item in reversed(self.patches):item.stop()
