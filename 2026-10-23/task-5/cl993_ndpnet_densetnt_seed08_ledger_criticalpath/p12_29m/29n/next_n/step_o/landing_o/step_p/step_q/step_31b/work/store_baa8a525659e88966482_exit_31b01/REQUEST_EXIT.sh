nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
printf '%s  %s\n' 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python | sha256sum -c --status -
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'DT31B1_EXIT'
"""Single same-lease post-exit administrative check. No control or process inspection."""
import os, sys, stat, json, re, resource, pwd, socket, time
from contextlib import ExitStack
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
ENTRY='/home/thsxw/P12_DT_31B01/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py'
LABEL='P12_DT_31B01_EXIT'
def need(ok):
    if not ok:raise ValueError
def pin(h):
    return type(h) is str and re.fullmatch('[0-9a-f]{64}',h) and h!='0'*64
def raw(obj):
    return json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
_PHASES=('read','metadata','budget','fetch','axis','assembly','shared-axis','headers','product','read-setup','open-audit')
_CATEGORIES=["input-limit","disk-limit","affinity","time","coverage","axis","schema","identity","guard","binding","scope","memory","os","structure","unknown"]
NAMES=('opened','returned','failed','incomplete','administrative')
def inspect_exit(control):
    need(pin(control))
    uid=os.getuid()
    need(uid==os.geteuid()==1000090 and pwd.getpwuid(uid).pw_name=='thsxw')
    need(socket.gethostname()=='newslab-server-241' and sys.platform=='linux')
    need(sys.executable==PY and sys.implementation.name=='cpython' and sys.version_info[:2]>=(3,10))
    need(sys.dont_write_bytecode and sys.flags.isolated and sys.flags.no_site and __debug__)
    need(resource.getrlimit(resource.RLIMIT_CORE)[0]==0 and os.environ.get('CUDA_VISIBLE_DEVICES')==''
         and os.environ.get('NVIDIA_VISIBLE_DEVICES')=='void')
    program=os.path.dirname(ENTRY)
    place=program+'/once'
    need(os.path.realpath(place,strict=True)==place)
    def directory(st):
        need(st.st_uid==uid and stat.S_ISDIR(st.st_mode) and stat.S_IMODE(st.st_mode)==0o700)
        return st.st_dev,st.st_ino
    def item(st):
        need(st.st_uid==uid and stat.S_ISREG(st.st_mode) and stat.S_IMODE(st.st_mode)==0o600
             and st.st_nlink==1 and 0<st.st_size<1048576)
        return st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns
    outer=directory(os.lstat(program))
    slot=directory(os.lstat(place))
    with ExitStack() as guard:
        parent_fd=os.open(program,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY)
        guard.callback(os.close,parent_fd)
        need(directory(os.fstat(parent_fd))==outer)
        slot_fd=os.open('once',os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY,dir_fd=parent_fd)
        guard.callback(os.close,slot_fd)
        need(directory(os.fstat(slot_fd))==slot)
        def metadata(name):
            try:st=os.stat(name,dir_fd=slot_fd,follow_symlinks=False)
            except FileNotFoundError:return None
            return item(st)
        def record(name,identity):
            need(name in ('wait','failed') and identity is not None)
            descriptor=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=slot_fd)
            guard.callback(os.close,descriptor)
            need(item(os.fstat(descriptor))==identity)
            data=os.read(descriptor,identity[2]+1)
            need(len(data)==identity[2] and item(os.fstat(descriptor))==identity)
            obj=json.loads(data)
            need(type(obj) is dict and raw(obj)==data and obj['lease']==control)
            return obj
        before={n:metadata(n) for n in ('wait',*NAMES)}
        present={n:before[n] is not None for n in NAMES}
        rc=elapsed=category=None
        if before['wait'] is not None:
            w=record('wait',before['wait'])
            need(set(w)=={'lease','exit','elapsed_ns','child_peak_kib','user_s','system_s'})
            rc=w['exit']
            elapsed=w['elapsed_ns']
            need((rc is None or type(rc) is int) and type(elapsed) is int and elapsed>=0)
        if present['failed']:
            f=record('failed',before['failed'])
            need(set(f)=={'lease','phase','category'} and f['phase'] in _PHASES and f['category'] in _CATEGORIES)
            category=f['category']
        need(all(metadata(n)==v for n,v in before.items()))
        need(directory(os.lstat(place))==slot and directory(os.lstat(program))==outer
             and os.path.realpath(place,strict=True)==place)
    return raw(dict(wait=before['wait'] is not None,exit=rc,elapsed_ns=elapsed,
                    present=present,category=category))+b'\n'

def once(control):
    try:
        data=inspect_exit(control)
        sys.stdout.buffer.write(data)
        sys.stdout.buffer.flush()
        return 0
    except BaseException:return 1

raise SystemExit(once('c4a2a07c1b9f3966a4159c5666fe5e827d9d42449c6ede7147957fb6b762785b'))
DT31B1_EXIT
