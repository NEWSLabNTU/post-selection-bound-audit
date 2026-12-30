"""Embedded before the first application instruction. Closed, reviewed CPython tree only."""
import atexit
import json
import os
import select
import stat
import sys
import threading

BLOCK = frozenset(('os.system','os.fork','os.forkpty','os.posix_spawn','os.exec',
    'subprocess.Popen','os.spawn','os.chdir','os.chroot','os.kill','os.killpg',
    'os.remove','os.rename','os.mkdir','os.link','os.symlink','os.rmdir',
    'os.chmod','os.chown','os.truncate','os.putenv','os.unsetenv','pty.spawn',
    'sys.addaudithook','mmap.__new__'))
CONTROL = ('p12.label','p12.truth','p12.reserve','p12.usage')

def event(name,args):
    meter=False
    if name in ('open','os.listdir','os.scandir'):
        frame=sys._getframe(1)
        try:
            while frame:
                if frame.f_globals.get('__name__','') in ('psutil','psutil._pslinux','psutil._common'):
                    meter=True
                    break
                frame=frame.f_back
        finally:
            del frame
    if name=='open':
        path,mode,flags=args
        if type(path) is int:
            return 'fd',path,flags
        return ('meter-open' if meter else 'open'),os.fsdecode(path),flags
    if name in ('os.listdir','os.scandir'):
        path=args[0]
        return ('meter-list' if meter and path in ('/proc',b'/proc') else 'list'),os.fsdecode(path) if isinstance(path,(str,bytes)) else '',0
    if name.startswith(CONTROL):
        return 'control',name[:80],0
    if name in BLOCK or name.startswith(('socket.','os.exec','os.fork','os.spawn')):
        return 'block',name[:80],0
    if name=='p12.ready':
        return 'ready',os.getppid(),0
    return None

def endpoint(path,flags):
    f=os.open(path,flags|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC)
    st=os.fstat(f)
    if not (stat.S_ISFIFO(st.st_mode) and st.st_nlink==1 and st.st_uid==os.geteuid()
            and stat.S_IMODE(st.st_mode)==0o600):
        raise PermissionError('audit-domain')
    return f

def install(request,answer):
    send=endpoint(request,os.O_WRONLY)
    recv=endpoint(answer,os.O_RDONLY)
    lock=threading.Lock()
    pid=os.getpid()
    seq=0
    broken=False
    def transact(kind,value,flags):
        nonlocal seq,broken
        with lock:
            if broken or os.getpid()!=pid:
                raise PermissionError('audit-unavailable')
            broken=True
            seq+=1
            row=json.dumps([seq,pid,kind,value,flags],ensure_ascii=True,
                           separators=(',',':')).encode('ascii')+b'\n'
            if (len(row)>4096 or os.write(send,row)!=len(row) or
                not select.select([recv],[],[],30)[0] or
                os.read(recv,64)!=str(seq).encode('ascii')+b'+'):
                raise PermissionError('audit-refused')
            broken=False
    def check(name,args):
        msg=event(name,args)
        if msg is not None:
            transact(*msg)
    def finish():
        try:
            transact('end',os.getppid(),0)
        finally:
            os.close(send)
            os.close(recv)
    sys.addaudithook(check)
    sys.audit('p12.ready')
    if seq!=1 or broken:
        raise PermissionError('audit-missing')
    atexit.register(finish)

if __name__=='_nd_guard_q3':
    install(*CHANNELS)
