nvidia-smi --query-gpu=index,name,memory.used,utilization.gpu --format=csv,noheader,nounits || exit $?
set -eu
ulimit -c 0
export CUDA_VISIBLE_DEVICES=""
exec /usr/bin/python3 -IBS - <<'CARD27'
import os, socket, stat, sys
from contextlib import ExitStack

# Fixed 241 only. Nothing here opens a seal, enumerates a directory or runs research code.
BASE = (
    (20261006, 'evo',  1),
    (20261007, 'evo',  0),
    (20261008, 'home', 0),
)
VOLUMES = {'evo': ('mnt','evo'), 'home': ('home',)}
PREFIX = {'evo': ('thsxw','womd_eval','wf_p7_cl1020','sets'),
          'home': ('thsxw','wf_p7_cl1020','sets')}
# Exact later-chain order. Positive amplitudes in metres by CL286 AMPS.
ORDER = ('zero_gates','N1_a0','N1b_a0','N2_a0','N2_a1','N1_a1',
         'N1b_a1','N1_a2','N1b_a2','N1_a3','N1b_a3')
FLAGS = os.O_PATH | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC

def require(ok):
    if not ok:
        raise ValueError()

def same(a,b):
    return (a.st_dev,a.st_ino,a.st_mode)==(b.st_dev,b.st_ino,b.st_mode)

def presence(parent,root,parts,at,name):
    state='MISSING_PARENT'
    if parent is not None:
        try:
            leaf=os.stat(name,dir_fd=parent,follow_symlinks=False)
        except FileNotFoundError:
            state='MISSING_FILE'
        else:
            require(stat.S_ISREG(leaf.st_mode))
            state='PRESENT'
    again=at(root,parts)
    require((parent is None)==(again is None))
    if parent is not None:
        require(same(os.fstat(parent),os.fstat(again)))
        try:
            now=os.stat(name,dir_fd=again,follow_symlinks=False)
        except FileNotFoundError:
            require(state=='MISSING_FILE')
        else:
            require(state=='PRESENT' and same(leaf,now))
    return state

def probe():
    require(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    rows=[]
    with ExitStack() as stack:
        def at(fd,parts):
            for name in parts:
                try:
                    sub=os.open(name,FLAGS,dir_fd=fd)
                except FileNotFoundError:
                    return None
                stack.callback(os.close,sub)
                fd=sub
            return fd
        root=os.open('/',FLAGS)
        stack.callback(os.close,root)
        disks={}
        for label,parts in VOLUMES.items():
            disk=at(root,parts)
            require(disk is not None)
            disks[label]=disk
            fs=os.fstatvfs(disk)
            require(fs.f_bavail>=0 and fs.f_frsize>0 and fs.f_favail>=0)
            rows.append(('VOL',label,fs.f_bavail*fs.f_frsize,fs.f_favail))
        require(os.fstat(disks['evo']).st_dev!=os.fstat(disks['home']).st_dev)
        for seed,label,start in BASE:
            for offset,suffix in enumerate(ORDER):
                parts=PREFIX[label]+('s%02d_%s'%(seed%100,suffix),)
                parent=at(disks[label],parts)
                state=presence(parent,root,VOLUMES[label]+parts,at,'SEAL.json')
                if state=='MISSING_FILE':
                    state='MISSING_MARKER'
                rows.append(('WF',seed,start+offset,suffix,state))
                # Real zero-gate output has a fixed leaf. Positive predictions do not.
                if suffix=='zero_gates':
                    rows.append(('ZERO_ROWS',seed,start,presence(parent,root,VOLUMES[label]+parts,at,'WINDOWS.jsonl')))
        for label,disk in disks.items():
            again=at(root,VOLUMES[label])
            require(again is not None and same(os.fstat(disk),os.fstat(again)))
        return rows

try:
    observed=probe()
except Exception:
    print('CARD27 HOLD',flush=True)
    sys.exit(2)
for row in observed:
    print(*row)
print('CARD27 END',flush=True)
CARD27
