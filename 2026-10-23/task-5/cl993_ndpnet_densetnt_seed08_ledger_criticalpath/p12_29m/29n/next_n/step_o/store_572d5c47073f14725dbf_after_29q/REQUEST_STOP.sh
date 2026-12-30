nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
printf '%s  %s\n' 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python | sha256sum -c --status -
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'DT29Q_STOP'
"""One read-only post-return administrative check. All arguments are bound by
the original holder. No source tree loads, work files, directory scans or processes.
"""
import os,sys,stat,json,pwd,socket,resource,hashlib
from contextlib import ExitStack
def need(ok):
    if not ok:raise ValueError
def raw(obj):
    return json.dumps(obj,sort_keys=True,allow_nan=False,separators=(',',':')).encode('ascii')
def regular(s,dev,uid):
    need(s.st_dev==dev and s.st_uid==uid and stat.S_ISREG(s.st_mode) and
         stat.S_IMODE(s.st_mode)==0o600 and s.st_nlink==1 and 0<=s.st_size<=1048576)
    return (s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns)
def folder(s,uid):
    need(s.st_uid==uid and stat.S_ISDIR(s.st_mode) and stat.S_IMODE(s.st_mode)==0o700)
    return (s.st_dev,s.st_ino,s.st_mtime_ns,s.st_ctime_ns)
def inspect(python,root,lease,nbytes,generation):
    need(sys.platform=='linux' and sys.executable==python and sys.implementation.name=='cpython' and
         sys.version_info[:2]>=(3,10) and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode and __debug__)
    uid=os.geteuid()
    need(os.getuid()==uid==1000090 and pwd.getpwuid(uid).pw_name=='thsxw' and socket.gethostname()=='newslab-server-241'
         and resource.getrlimit(resource.RLIMIT_CORE)[0]==0 and os.environ.get('CUDA_VISIBLE_DEVICES')==''
         and os.environ.get('NVIDIA_VISIBLE_DEVICES')=='void')
    need(os.path.realpath(root,strict=True)==root)
    with ExitStack() as keep:
        def directory(name,parent):
            d=os.open(name,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=parent)
            keep.callback(os.close,d)
            return d
        def slot(name,fd):
            try:return os.stat(name,dir_fd=fd,follow_symlinks=False)
            except FileNotFoundError:return None
        base=directory(root,None)
        ident=folder(os.fstat(base),uid)
        dev=ident[0]
        need(ident==folder(os.lstat(root),uid))
        def stamp(d,k):
            s=slot(k,d)
            return None if s is None else regular(s,dev,uid)
        def content(d,k,seen):
            fd=os.open(k,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=d)
            keep.callback(os.close,fd)
            need(regular(os.fstat(fd),dev,uid)==seen)
            b=os.read(fd,seen[2]+1)
            need(len(b)==seen[2] and not os.read(fd,1) and regular(os.fstat(fd),dev,uid)==seen==stamp(d,k))
            return b
        control=stamp(base,'CONTROL.json')
        place=slot('once',base)
        tag=None if place is None else folder(place,uid)
        state=dict(operation='P12_DT_29P01_STOP',control='absent',once=tag is not None,
                   present=None,start=False,claim=False,wait='unknown')
        if control is not None:
            state['control']='different'
            if control[2]==nbytes and hashlib.sha256(content(base,'CONTROL.json',control)).hexdigest()==lease:
                state['control']='exact'
        if tag is not None and state['control']=='exact':
            d=directory('once',base)
            need(tag[0]==dev and tag[1]!=ident[1] and tag==folder(os.fstat(d),uid))
            keys=('start','claim','opened','returned','wait','failed','incomplete','administrative')
            marks={k:stamp(d,k) for k in keys}
            state['present']={k:v is not None for k,v in marks.items()}
            def load(k,fields):
                need(0<marks[k][2]<4096)
                b=content(d,k,marks[k])
                obj=json.loads(b)
                need(type(obj) is dict and set(obj)==set(fields.split()) and raw(obj)==b and obj['lease']==lease)
                return obj
            if marks['start']:
                s=load('start','pid start lease generation')
                need(s['generation']==generation and type(s['pid']) is int and s['pid']>1 and type(s['start']) is int and s['start']>0)
                state['start']=True
                if marks['claim']:
                    c=load('claim','lease generation pid ppid')
                    need(c['generation']==generation and type(c['ppid']) is int and c['ppid']==s['pid'] and
                         type(c['pid']) is int and c['pid']>1 and c['pid']!=s['pid'])
                    state['claim']=True
                if marks['wait']:
                    w=load('wait','lease exit elapsed_ns child_peak_kib user_s system_s')
                    need(type(w['exit']) is int)
                    state['wait']='nonzero' if w['exit'] else 'zero'
            need(all(stamp(d,k)==marks[k] for k in keys) and folder(os.fstat(d),uid)==tag)
        after=slot('once',base)
        need((None if after is None else folder(after,uid))==tag and control==stamp(base,'CONTROL.json'))
        need(ident==folder(os.fstat(base),uid)==folder(os.lstat(root),uid) and os.path.realpath(root,strict=True)==root)
        return raw(state)+b'\n'
def once(*args):
    try:
        packet=inspect(*args)
        sys.stdout.buffer.write(packet)
        return 0
    except BaseException:return 1
raise SystemExit(once(*('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python', '/home/thsxw/P12_DT_29O01/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n', 'c94388e82b298e27ff96f9e5ecb088c7ee0192babbe2a8b69b20231abb2e255c', 1225, 'ccf5d2563fcd54808d88863a0e2f5299f10ffc33f086bb50b222bada9ecf9b94')))
DT29Q_STOP
