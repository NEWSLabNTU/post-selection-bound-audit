"""Use only inside the original custodian's authenticated process, with the reviewed sibling modules.
No research, transport, signature or credential discovery. Only the issuer can approve an order.
"""
import json,os,socket,stat,sys,time
from pathlib import Path
from step_30h_origin import order_h, request_h
from step_30h_origin.contract_h import sha,need,pin

ROLE='06'
HOME=Path('/home/thsxw/WF_W06_30H')
HOST='newslab-server-241'
UID=1000090
SHELL='d5fbaf34d6d85386d66a896fdf6b9edab2de8e7633504f4a12749fdfb712eeba'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
EXE='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'

def public_state(disposition):
    states=('READY_IN_DOMAIN','NO_CONFIRMED_HOLDING','USE_NOT_VERIFIED','UNUSED_NOT_VERIFIED')
    return disposition if type(disposition) is str and disposition in states else 'HOLD'

def keeper06(*,verified_disposition,sources,checks,gates,seals,program_bytes,mode,first):
    """Internal only. The holder verifies the legal response before calling; this is not a verifier of authority."""
    need(public_state(verified_disposition)=='READY_IN_DOMAIN')
    return order_h.keeper_candidate(ROLE,program_bytes=program_bytes,checks=checks,gates=gates,
             seals=seals,sources=sources,mode=mode,first=first)

def order06(*,custody,start,until,controls):
    """The coordinator may serialize a proposal only. This function supplies no facts."""
    return order_h.order_candidate(ROLE,custody=custody,start=start,until=until,controls=controls)

def _dir(p):
    s=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISDIR(s.st_mode) and
         stat.S_IMODE(s.st_mode)==0o700 and s.st_uid==UID)
    return s.st_dev,s.st_ino

def _binary(p,h):
    s=p.lstat()
    need(stat.S_ISREG(s.st_mode) and s.st_uid==UID and s.st_nlink==1 and
         s.st_mode&0o022==0 and p.resolve(strict=True)==p)
    b=p.read_bytes()
    need(sha(b)==h)
    return b

def _put(d,leaf,b):
    # Exclusive creation, private permissions and exact same-object readback. Nothing is cleaned up on failure.
    fd=os.open(d,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC)
    try:
        d0=os.fstat(fd)
        need((d0.st_dev,d0.st_ino)==_dir(d))
        f=os.open(leaf,os.O_RDWR|os.O_CREAT|os.O_EXCL|os.O_CLOEXEC|os.O_NOFOLLOW,0o600,dir_fd=fd)
        with os.fdopen(f,'w+b') as out:
            need(out.write(b)==len(b))
            out.flush()
            os.fsync(out.fileno())
            out.seek(0)
            need(out.read()==b)
            s=os.fstat(out.fileno())
            t=os.stat(leaf,dir_fd=fd,follow_symlinks=False)
            need((s.st_dev,s.st_ino)==(t.st_dev,t.st_ino) and s.st_uid==UID and
                 s.st_nlink==1 and stat.S_IMODE(s.st_mode)==0o600)
        os.fsync(fd)
    finally:os.close(fd)

def stage06(*,keeper_bytes,order_bytes,approved_sha256):
    """After independent 06 handover only. Caller retains actual custody and sole-use control.
    No pair, target, ledger or predictions are opened. Private approval digest is published last.
    """
    try:
        need(sys.platform=='linux' and socket.gethostname()==HOST and os.getuid()==os.geteuid()==UID)
        need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize
             and sys.executable==PY and sha(Path(PY).read_bytes())==EXE)
        need(type(keeper_bytes) is bytes and type(order_bytes) is bytes and pin(approved_sha256))
        need(sha(order_bytes)==approved_sha256)
        order=json.loads(order_bytes)
        need(order['custody']==sha(keeper_bytes) and order['role']==ROLE)
        roots=(HOME,HOME/'keeper',HOME/'orders',HOME/'once')
        seen=tuple(map(_dir,roots))
        for p in (HOME/'once'/'W06-06',HOME/'once'/'W06-06.outer',HOME/'orders'/'06.approved',
                  HOME/'orders'/'06.json',HOME/'keeper'/'06.json'):
            try:p.lstat()
            except FileNotFoundError:continue
            raise ValueError('occupied')
        program=_binary(HOME/'w06.pyz',order_h.PROGRAM)
        _binary(HOME/'seed_h.sh',SHELL)
        shell=_binary(HOME/'launch_h.sh',request_h.LAUNCHER)
        request_h.request_candidate(ROLE,order_bytes=order_bytes,approved_sha256=approved_sha256,launcher_bytes=shell)
        v=json.loads(keeper_bytes)
        kb,kh=order_h.keeper_candidate(ROLE,program_bytes=program,checks=v['checks'],gates=v['gates'],
                       seals=v['seals'],sources=v['sources'],mode=v['mode'],first=v['first'])
        need(kb==keeper_bytes and kh==order['custody'])
        need(order['start']<=time.time_ns()<order['until'] and seen==tuple(map(_dir,roots)))
        _put(roots[1],'06.json',kb)
        _put(roots[2],'06.json',order_bytes)
        need(seen==tuple(map(_dir,roots)) and order['start']<=time.time_ns()<order['until'])
        _put(roots[2],'06.approved',approved_sha256.encode('ascii')+b'\n')
        need(seen==tuple(map(_dir,roots)))
        return 'CONTROL_READY'
    except BaseException:
        return 'HOLD'
