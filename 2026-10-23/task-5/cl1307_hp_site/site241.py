"""HP07-a01 original-domain adapter. No CLI, transport, prelog or grant issuer.
Use from the original operator with already authenticated records. The base mount
recipe is deliberately incomplete for H and pair and cannot start the workload.
"""
import hashlib
import os
from pathlib import Path
import sys

OUTER='b0ce2af7fd8719d36a6dcfae3d094d513bd485910a29bb8a61e0426f92fea638'
BWRAP='bf6cf3d4456665f5d80c14eb79a76e0ce87b39a0883e614a161658b4ec33492c'
PYHASH='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
SMI='145cc0ce04286ca2cddc7f39eb63b2cfc1431609125604d3aafdf37631e8c0be'
ENV='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'
MODEL='/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
CODE='/home/thsxw/cl131/cl1005_multiobj/heldout/HP07-a01.code'
BASE='/home/thsxw/cl131/cl1005_multiobj/heldout/pair1303'
RUNTIME=('/usr','/etc/ld.so.cache','/etc/passwd','/etc/group','/etc/nsswitch.conf',
         '/etc/localtime','/sys',ENV,MODEL,CODE)
DEVICE=('/dev/nvidiactl','/dev/nvidia-uvm','/dev/nvidia0')
OPTIONAL=('/dev/nvidia-uvm-tools','/dev/nvidia-modeset')
def need(x):
    if not x: raise RuntimeError('HP07 HOLD')
def sha(data):
    return hashlib.sha256(data).hexdigest()

def base_mount_args(optional=()):
    """Pure argv builder for the authorized runtime layer. No data mounts or execution.
    A private PID namespace must be compatible with the reviewed NVML PID check.
    """
    need(set(optional)<=set(OPTIONAL) and len(optional)==len(set(optional)))
    a=['/usr/bin/bwrap','--unshare-net','--unshare-ipc','--unshare-pid',
       '--new-session','--die-with-parent','--cap-drop','ALL','--clearenv',
       '--proc','/proc','--dev','/dev','--perms','0700','--tmpfs','/tmp',
       '--chmod','0700','/tmp']
    for path in RUNTIME:
        a+=['--ro-bind',path,path]
    for name in ('lib','lib64','bin','sbin'):
        a+=['--symlink','usr/'+name,'/'+name]
    for path in DEVICE+tuple(optional):
        a+=['--dev-bind',path,path]
    a+=['--bind',BASE,BASE,'--chdir','/tmp','--setenv','HOME','/tmp',
        '--setenv','TMPDIR','/tmp','--setenv','LANG','C.UTF-8',
        '--setenv','PATH',ENV+'/bin:/usr/bin:/bin']
    return tuple(a)

def operator(site,outer_bytes):
    """Load the authenticated outer bytes without falling back to import search."""
    import types
    need(sha(outer_bytes)==OUTER and site['python_sha256']==PYHASH)
    need(sys.platform=='linux' and sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(sys.executable==ENV+'/bin/python')
    need(Path('/proc/self/exe').resolve(strict=True)==Path(ENV+'/bin/python3.10'))
    need(sha(Path('/proc/self/exe').read_bytes())==PYHASH)
    need(sha(Path('/usr/bin/bwrap').read_bytes())==BWRAP)
    need(sha(Path('/usr/bin/nvidia-smi').read_bytes())==SMI)
    outer=types.ModuleType('origin_outer')
    exec(compile(outer_bytes,'origin_outer.py','exec',dont_inherit=True),outer.__dict__)
    need(str(outer.CODE)==CODE and str(outer.BASE)==BASE)
    outer.current(site)
    return outer

def place(outer_bytes,blob,raw,site):
    """After actual activation, outside the confined view, under original custody."""
    outer=operator(site,outer_bytes)
    return outer.stage(blob,raw,site)

def mount_table(buf):
    out={}
    for row in buf.decode('utf8').splitlines():
        left,right=row.split(' - ',1)
        f=left.split()
        dev,root,target,flags=f[2:6]
        need(target not in out and not any(x.startswith(('shared:','master:')) for x in f[6:]))
        out[target]=(dev,root,set(flags.split(',')),right.split()[0])
    return out

def inspect_view(outer,raw,site,basis):
    """Compare actual namespace metadata with an existing authenticated site record.
    No access to source paths, mount sources, checkpoint paths or object contents.
    """
    need(sha(basis)==site['domain_basis'])
    doc=outer.decode(basis)
    need(doc['run']==outer.RUN and doc['manifest']==outer.MANIFEST)
    need(doc['boot']==site['boot'] and doc['uid']==site['uid'] and doc['host']==site['host'])
    need(doc['objects_sha256']==outer.OBJECTS)
    # Evidence must describe an actual working route. A base bwrap invocation
    # provides no such proof. Never infer these references from the mount table.
    for name in ('late_weight_route','gpu_pid_binding','source_exclusion','exit_control'):
        outer.digest(doc[name])
    need(doc['source_exclusion']==site['evidence']['readonly_exclusion'])
    status=dict(x.split(':',1) for x in Path('/proc/self/status').read_text().splitlines() if ':' in x)
    need(all(int(status[x],16)==0 for x in ('CapEff','CapPrm','CapAmb')))
    need(os.geteuid()==os.getuid()==site['uid']!=0 and os.getpid()==int(status['Pid']))
    need(int(status['NSpid'].split()[-1])==os.getpid())
    for name in ('mnt','net','ipc','pid'):
        need(os.readlink('/proc/self/ns/'+name)!=doc['original_namespace'][name])
    need(os.stat('/proc/self').st_ino==os.stat('/proc/'+str(os.getpid())).st_ino)
    data=Path('/proc/self/mountinfo').read_bytes()
    table=mount_table(data)
    need(table['/'][3]=='tmpfs' and table['/proc'][3]=='proc' and table['/dev'][3]=='tmpfs')
    need(table['/tmp'][3]=='tmpfs' and 'rw' in table['/tmp'][2])
    outer.private(Path('/tmp'))
    outer.private(Path(BASE))
    outer.private(Path(CODE))
    # Derive names from the exact prebound objects. Never walk those paths.
    rows=outer.decode(raw)['objects']
    need(sha(outer.wire(rows))==outer.OBJECTS)
    history={x[2] for x in rows if x[0]=='H'}
    weights={x[2] for x in rows if x[0]=='pair'}
    need(len(history)==15 and len(weights)==3)
    gpu=set(doc['devices'])
    need(set(DEVICE)<=gpu<=set(DEVICE+OPTIONAL))
    ro=set(RUNTIME)|history
    exact=ro|gpu|{BASE}
    need(set(doc['mount_sources'])==exact)
    for path in exact:
        dev,root,flags,fs=table[path]
        need([dev,root]==doc['mount_sources'][path])
        if path in ro:need('ro' in flags and 'rw' not in flags)
        if path==BASE:need('rw' in flags)
    for target,(_,root,flags,fs) in table.items():
        if target=='/':continue
        need(not any(target==w or w.startswith(target+'/') or target.startswith(w+'/') for w in weights))
        if target in exact|{'/tmp','/proc','/dev','/dev/pts','/dev/shm'}:continue
        need(target.startswith(('/proc/','/sys/','/usr/')) and 'ro' in flags)
    # Dynamic mount IDs differ between namespaces. Authenticate the semantic
    # match first, then seal this exact byte snapshot for outer.live.
    pin=sha(data)
    if 'mountinfo_sha256' in site:need(site['mountinfo_sha256']==pin)
    return dict(site,mountinfo_sha256=pin)

def in_domain(outer_bytes,raw,site,basis):
    """Original operator in a verified view. No direct entry or fallback path."""
    outer=operator(site,outer_bytes)
    outer.binding(raw,site)
    pinned=inspect_view(outer,raw,site,basis)
    result=outer.invoke(raw,pinned)
    need(set(result)=={'run','exit','status','proof'} and result['run']==outer.RUN)
    code=result['exit']
    need(type(code) is int)
    if code==0 and result['status']=='PENDING_PC':
        outer.digest(result['proof'])
        return (outer.RUN+' PENDING_PC '+result['proof']+' 0\n').encode('ascii')
    return (outer.RUN+' LOCK '+str(code)+'\n').encode('ascii')
