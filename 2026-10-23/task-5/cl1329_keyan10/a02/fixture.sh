set -eu
umask 077
date -Is
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
import os,tempfile,json,hashlib,socket
from pathlib import Path
assert socket.gethostname()=='newslab-server-241' and os.getuid()==1000090
root=tempfile.mkdtemp(dir='/home/thsxw',prefix='KEYAN10_blank_')
dirs=[root+'/'+str(i) for i in range(18)]
for p in dirs:os.mkdir(p,0o700)
"""Single lifetime, private socketpairs. No pathname listener or path request."""
from contextlib import ExitStack
import array,fcntl,hashlib,json,os,socket,stat,struct,subprocess,sys,time
from pathlib import Path

SEEDS=(20261006,20261007,20261008)
GPU='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
ENV='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'
PY=ENV+'/bin/python'
CODE,BASE,MODEL=dirs[:3]
obj=[['H','test',i] for i in dirs[3:]]+[['pair','stub','/absent_'+str(i)] for i in range(3)]
r={'objects':obj,'uid':1000090,'entry':CODE,'python_sha256':'181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'}
RUNTIME=('/usr','/etc/ld.so.cache','/etc/passwd','/etc/group','/etc/nsswitch.conf',
         '/etc/localtime','/sys',ENV,MODEL,CODE)
DEVICES=('/dev/nvidiactl','/dev/nvidia-uvm','/dev/nvidia0')
OPTIONAL=('/dev/nvidia-uvm-tools','/dev/nvidia-modeset')
PYHASH='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
BWRAP='bf6cf3d4456665f5d80c14eb79a76e0ce87b39a0883e614a161658b4ec33492c'
SMI='145cc0ce04286ca2cddc7f39eb63b2cfc1431609125604d3aafdf37631e8c0be'
OBJECTS='972992bd15dfe7d9ddc016853db5f8ec2da56fe6fcb0204076ff1c01e36642ef'
HELLO=struct.Struct('!IQQ32s32s')
AUTH=struct.Struct('!IIQ32s32s')
CRED=struct.Struct('3i')
LEVEL=socket.SOL_SOCKET
def need(ok):
    if not ok:raise RuntimeError('LOCK')
def h(x):return hashlib.sha256(x).digest()
def wire(x):return (json.dumps(x,separators=(',',':'))+'\n').encode()
def channel():
    host,peer=socket.socketpair(socket.AF_UNIX,socket.SOCK_SEQPACKET)
    host.setsockopt(LEVEL,socket.SO_PASSCRED,1)
    return host,peer
def receive(s,n):
    b,anc,flags,_=s.recvmsg(n+1,socket.CMSG_SPACE(CRED.size),socket.MSG_CMSG_CLOEXEC)
    for level,t,data in anc:
        if (level,t)==(LEVEL,socket.SCM_RIGHTS):
            a=array.array('i');a.frombytes(data)
            for f in a:os.close(f)
    need(len(b)==n and not flags&(socket.MSG_TRUNC|socket.MSG_CTRUNC))
    need(len(anc)==1 and anc[0][:2]==(LEVEL,socket.SCM_CREDENTIALS))
    pid,uid,gid=CRED.unpack(anc[0][2])
    need(pid>1 and uid==os.geteuid()!=0 and gid==os.getegid())
    return pid,b
def history(r):
    need(len(r['objects'])==18 and r['objects']==obj)
    items=[x[2] for x in r['objects'] if x[0]=='H']
    need(len(items)==len(set(items))==15)
    return items

# Original outer operator, after external admission. This builds no weight mount.
def sandbox(r,env,argv):
    for name,d in ((PY,PYHASH),('/usr/bin/bwrap',BWRAP),('/usr/bin/nvidia-smi',SMI)):
        need(h(Path(name).read_bytes()).hex()==d)
    need(sys.executable==PY and r['python_sha256']==PYHASH)
    args=['/usr/bin/bwrap','--unshare-net','--unshare-ipc','--unshare-pid','--new-session',
          '--die-with-parent','--cap-drop','ALL','--clearenv','--proc','/proc','--dev','/dev',
          '--perms','0700','--tmpfs','/tmp','--chmod','0700','/tmp']
    for p in (*RUNTIME,*history(r)):
        args+=['--ro-bind',p,p]
    for name in ('lib','lib64','bin','sbin'):
        args+=['--symlink','usr/'+name,'/'+name]
    for p in DEVICES+OPTIONAL:
        if p in DEVICES or os.path.exists(p):args+=['--dev-bind',p,p]
    for key,val in env.items():args+=['--setenv',key,val]
    return args+['--bind',BASE,BASE,'--chdir','/tmp','--',*argv]

# Exact Linux character nodes provided by bwrap --dev. Both ends lstat
# their own names. A separately bound node must be the same host inode.
STANDARD={'/dev/null':(1,3),'/dev/zero':(1,5),'/dev/full':(1,7),
          '/dev/random':(1,8),'/dev/urandom':(1,9),'/dev/tty':(5,0)}

def mounts(r,raw):
    table={}
    origins={}
    nodes=[]
    for line in raw.decode().splitlines():
        left,right=line.split(' - ',1)
        parts=left.split()
        path=parts[4]
        need(path not in table and not any(x.startswith(('shared:','master:')) for x in parts[6:]))
        table[path]=(set(parts[5].split(',')),right.split()[0])
        origins[path]=(parts[2],parts[3])
    need(table['/'][1]=='tmpfs' and table['/tmp'][1]=='tmpfs' and table['/dev'][1]=='tmpfs')
    need(table['/proc'][1]=='proc' and 'rw' in table[BASE][0] and 'rw' in table['/tmp'][0])
    # Guest path checks alone cannot validate the host side of --ro-bind.
    # Anchor on the already canonical CODE and BASE under the original home.
    # Compare the kernel filesystem device and actual root, including leaf.
    device,root=origins[CODE]
    prefix='/home' if root==CODE[len('/home'):] else ''
    need(root==CODE[len(prefix):])
    for name in (BASE,*history(r)):
        need(name.startswith('/home/thsxw/'))
        need(origins[name]==(device,name[len(prefix):]))
    ro=set(RUNTIME)|set(history(r))
    for path in ro:need('ro' in table[path][0] and 'rw' not in table[path][0])
    need(set(DEVICES)<=set(table))
    special={'/','/tmp','/dev','/dev/pts','/dev/shm','/proc',BASE,*DEVICES,*OPTIONAL}
    weights=[x[2] for x in r['objects'] if x[0]=='pair']
    for path,(opts,fs) in table.items():
        if path=='/':continue
        need(all(path!=w and not path.startswith(w+'/') and not w.startswith(path+'/') for w in weights))
        if path in STANDARD:
            st=os.lstat(path)
            need(stat.S_ISCHR(st.st_mode) and (os.major(st.st_rdev),os.minor(st.st_rdev))==STANDARD[path])
            nodes.append((path,st.st_dev,st.st_ino,st.st_rdev))
            continue
        if path in special or path in ro:continue
        need(path.startswith(('/proc/','/sys/','/usr/')) and 'ro' in opts)
    return h(raw+b'\0'+wire(nodes))

def born(p):
    f=(p/'stat').read_text().rsplit(')',1)[1].split()
    need(f[0]!='Z')
    return int(f[1]),int(f[19])
def endpoint(pid,local,birth,ppid=None):
    p=Path('/proc')/str(pid)
    parent,t=born(p)
    fields=dict(x.split(':',1) for x in (p/'status').read_text().splitlines() if ':' in x)
    need(t==birth and p.stat().st_uid==os.geteuid() and (ppid is None or ppid==parent))
    ids=list(map(int,fields['NSpid'].split()))
    need(ids[0]==pid and ids[-1]==local and len(ids)>1)
    need(os.stat(p/'exe')==os.stat(PY) or os.path.samefile(p/'exe',PY))
    need(all(int(fields[k],16)==0 for k in ('CapEff','CapPrm','CapAmb')))
    for ns in ('net','pid','mnt','ipc'):
        node=p/'ns'/ns
        need(os.readlink(node)!=os.readlink('/proc/self/ns/'+ns))
        if ppid is not None:need(os.readlink(node)==os.readlink('/proc/%d/ns/%s'%(ppid,ns)))
    return p

# Guest parent. fd 0 was a dedicated socket, saved before redirecting stdio.
def attach(fd,r,admission):
    global control
    control=socket.socket(fileno=fd)
    need(control.type==socket.SOCK_SEQPACKET and control.family==socket.AF_UNIX)
    os.register_at_fork(after_in_child=control.close)
    need(r['entry']==CODE and sys.executable==PY and os.getuid()==os.geteuid()==r['uid']!=0)
    for name in (CODE,BASE,'/tmp'):
        st=os.stat(name,follow_symlinks=False)
        need(stat.S_ISDIR(st.st_mode) and stat.S_IMODE(st.st_mode)==0o700 and st.st_uid==os.getuid())
    for p in (PY,CODE,MODEL):need(os.statvfs(p).f_flag&os.ST_RDONLY)
    need(h(Path('/proc/self/exe').read_bytes()).hex()==PYHASH)
    view=mounts(r,Path('/proc/self/mountinfo').read_bytes())
    b=HELLO.pack(os.getpid(),born(Path('/proc/self'))[1],os.getuid(),view,bytes.fromhex(admission))
    need(control.send(b)==len(b) and control.recv(33)==h(b))

ad=h(wire(r)).hex()

guest='import sys,json\ndirs=json.loads(sys.argv[1])\n"""Single lifetime, private socketpairs. No pathname listener or path request."""\nfrom contextlib import ExitStack\nimport array,fcntl,hashlib,json,os,socket,stat,struct,subprocess,sys,time\nfrom pathlib import Path\n\nSEEDS=(20261006,20261007,20261008)\nGPU=\'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f\'\nENV=\'/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128\'\nPY=ENV+\'/bin/python\'\nCODE,BASE,MODEL=dirs[:3]\nobj=[[\'H\',\'test\',i] for i in dirs[3:]]+[[\'pair\',\'stub\',\'/absent_\'+str(i)] for i in range(3)]\nr={\'objects\':obj,\'uid\':1000090,\'entry\':CODE,\'python_sha256\':\'181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8\'}\nRUNTIME=(\'/usr\',\'/etc/ld.so.cache\',\'/etc/passwd\',\'/etc/group\',\'/etc/nsswitch.conf\',\n         \'/etc/localtime\',\'/sys\',ENV,MODEL,CODE)\nDEVICES=(\'/dev/nvidiactl\',\'/dev/nvidia-uvm\',\'/dev/nvidia0\')\nOPTIONAL=(\'/dev/nvidia-uvm-tools\',\'/dev/nvidia-modeset\')\nPYHASH=\'181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8\'\nBWRAP=\'bf6cf3d4456665f5d80c14eb79a76e0ce87b39a0883e614a161658b4ec33492c\'\nSMI=\'145cc0ce04286ca2cddc7f39eb63b2cfc1431609125604d3aafdf37631e8c0be\'\nOBJECTS=\'972992bd15dfe7d9ddc016853db5f8ec2da56fe6fcb0204076ff1c01e36642ef\'\nHELLO=struct.Struct(\'!IQQ32s32s\')\nAUTH=struct.Struct(\'!IIQ32s32s\')\nCRED=struct.Struct(\'3i\')\nLEVEL=socket.SOL_SOCKET\ndef need(ok):\n    if not ok:raise RuntimeError(\'LOCK\')\ndef h(x):return hashlib.sha256(x).digest()\ndef wire(x):return (json.dumps(x,separators=(\',\',\':\'))+\'\\n\').encode()\ndef channel():\n    host,peer=socket.socketpair(socket.AF_UNIX,socket.SOCK_SEQPACKET)\n    host.setsockopt(LEVEL,socket.SO_PASSCRED,1)\n    return host,peer\ndef receive(s,n):\n    b,anc,flags,_=s.recvmsg(n+1,socket.CMSG_SPACE(CRED.size),socket.MSG_CMSG_CLOEXEC)\n    for level,t,data in anc:\n        if (level,t)==(LEVEL,socket.SCM_RIGHTS):\n            a=array.array(\'i\');a.frombytes(data)\n            for f in a:os.close(f)\n    need(len(b)==n and not flags&(socket.MSG_TRUNC|socket.MSG_CTRUNC))\n    need(len(anc)==1 and anc[0][:2]==(LEVEL,socket.SCM_CREDENTIALS))\n    pid,uid,gid=CRED.unpack(anc[0][2])\n    need(pid>1 and uid==os.geteuid()!=0 and gid==os.getegid())\n    return pid,b\ndef history(r):\n    need(len(r[\'objects\'])==18 and r[\'objects\']==obj)\n    items=[x[2] for x in r[\'objects\'] if x[0]==\'H\']\n    need(len(items)==len(set(items))==15)\n    return items\n\n# Original outer operator, after external admission. This builds no weight mount.\ndef sandbox(r,env,argv):\n    for name,d in ((PY,PYHASH),(\'/usr/bin/bwrap\',BWRAP),(\'/usr/bin/nvidia-smi\',SMI)):\n        need(h(Path(name).read_bytes()).hex()==d)\n    need(sys.executable==PY and r[\'python_sha256\']==PYHASH)\n    args=[\'/usr/bin/bwrap\',\'--unshare-net\',\'--unshare-ipc\',\'--unshare-pid\',\'--new-session\',\n          \'--die-with-parent\',\'--cap-drop\',\'ALL\',\'--clearenv\',\'--proc\',\'/proc\',\'--dev\',\'/dev\',\n          \'--perms\',\'0700\',\'--tmpfs\',\'/tmp\',\'--chmod\',\'0700\',\'/tmp\']\n    for p in (*RUNTIME,*history(r)):\n        args+=[\'--ro-bind\',p,p]\n    for name in (\'lib\',\'lib64\',\'bin\',\'sbin\'):\n        args+=[\'--symlink\',\'usr/\'+name,\'/\'+name]\n    for p in DEVICES+OPTIONAL:\n        if p in DEVICES or os.path.exists(p):args+=[\'--dev-bind\',p,p]\n    for key,val in env.items():args+=[\'--setenv\',key,val]\n    return args+[\'--bind\',BASE,BASE,\'--chdir\',\'/tmp\',\'--\',*argv]\n\n# Exact Linux character nodes provided by bwrap --dev. Both ends lstat\n# their own names. A separately bound node must be the same host inode.\nSTANDARD={\'/dev/null\':(1,3),\'/dev/zero\':(1,5),\'/dev/full\':(1,7),\n          \'/dev/random\':(1,8),\'/dev/urandom\':(1,9),\'/dev/tty\':(5,0)}\n\ndef mounts(r,raw):\n    table={}\n    origins={}\n    nodes=[]\n    for line in raw.decode().splitlines():\n        left,right=line.split(\' - \',1)\n        parts=left.split()\n        path=parts[4]\n        need(path not in table and not any(x.startswith((\'shared:\',\'master:\')) for x in parts[6:]))\n        table[path]=(set(parts[5].split(\',\')),right.split()[0])\n        origins[path]=(parts[2],parts[3])\n    need(table[\'/\'][1]==\'tmpfs\' and table[\'/tmp\'][1]==\'tmpfs\' and table[\'/dev\'][1]==\'tmpfs\')\n    need(table[\'/proc\'][1]==\'proc\' and \'rw\' in table[BASE][0] and \'rw\' in table[\'/tmp\'][0])\n    # Guest path checks alone cannot validate the host side of --ro-bind.\n    # Anchor on the already canonical CODE and BASE under the original home.\n    # Compare the kernel filesystem device and actual root, including leaf.\n    device,root=origins[CODE]\n    prefix=\'/home\' if root==CODE[len(\'/home\'):] else \'\'\n    need(root==CODE[len(prefix):])\n    for name in (BASE,*history(r)):\n        need(name.startswith(\'/home/thsxw/\'))\n        need(origins[name]==(device,name[len(prefix):]))\n    ro=set(RUNTIME)|set(history(r))\n    for path in ro:need(\'ro\' in table[path][0] and \'rw\' not in table[path][0])\n    need(set(DEVICES)<=set(table))\n    special={\'/\',\'/tmp\',\'/dev\',\'/dev/pts\',\'/dev/shm\',\'/proc\',BASE,*DEVICES,*OPTIONAL}\n    weights=[x[2] for x in r[\'objects\'] if x[0]==\'pair\']\n    for path,(opts,fs) in table.items():\n        if path==\'/\':continue\n        need(all(path!=w and not path.startswith(w+\'/\') and not w.startswith(path+\'/\') for w in weights))\n        if path in STANDARD:\n            st=os.lstat(path)\n            need(stat.S_ISCHR(st.st_mode) and (os.major(st.st_rdev),os.minor(st.st_rdev))==STANDARD[path])\n            nodes.append((path,st.st_dev,st.st_ino,st.st_rdev))\n            continue\n        if path in special or path in ro:continue\n        need(path.startswith((\'/proc/\',\'/sys/\',\'/usr/\')) and \'ro\' in opts)\n    return h(raw+b\'\\0\'+wire(nodes))\n\ndef born(p):\n    f=(p/\'stat\').read_text().rsplit(\')\',1)[1].split()\n    need(f[0]!=\'Z\')\n    return int(f[1]),int(f[19])\ndef endpoint(pid,local,birth,ppid=None):\n    p=Path(\'/proc\')/str(pid)\n    parent,t=born(p)\n    fields=dict(x.split(\':\',1) for x in (p/\'status\').read_text().splitlines() if \':\' in x)\n    need(t==birth and p.stat().st_uid==os.geteuid() and (ppid is None or ppid==parent))\n    ids=list(map(int,fields[\'NSpid\'].split()))\n    need(ids[0]==pid and ids[-1]==local and len(ids)>1)\n    need(os.stat(p/\'exe\')==os.stat(PY) or os.path.samefile(p/\'exe\',PY))\n    need(all(int(fields[k],16)==0 for k in (\'CapEff\',\'CapPrm\',\'CapAmb\')))\n    for ns in (\'net\',\'pid\',\'mnt\',\'ipc\'):\n        node=p/\'ns\'/ns\n        need(os.readlink(node)!=os.readlink(\'/proc/self/ns/\'+ns))\n        if ppid is not None:need(os.readlink(node)==os.readlink(\'/proc/%d/ns/%s\'%(ppid,ns)))\n    return p\n\n# Guest parent. fd 0 was a dedicated socket, saved before redirecting stdio.\ndef attach(fd,r,admission):\n    global control\n    control=socket.socket(fileno=fd)\n    need(control.type==socket.SOCK_SEQPACKET and control.family==socket.AF_UNIX)\n    os.register_at_fork(after_in_child=control.close)\n    need(r[\'entry\']==CODE and sys.executable==PY and os.getuid()==os.geteuid()==r[\'uid\']!=0)\n    for name in (CODE,BASE,\'/tmp\'):\n        st=os.stat(name,follow_symlinks=False)\n        need(stat.S_ISDIR(st.st_mode) and stat.S_IMODE(st.st_mode)==0o700 and st.st_uid==os.getuid())\n    for p in (PY,CODE,MODEL):need(os.statvfs(p).f_flag&os.ST_RDONLY)\n    need(h(Path(\'/proc/self/exe\').read_bytes()).hex()==PYHASH)\n    view=mounts(r,Path(\'/proc/self/mountinfo\').read_bytes())\n    b=HELLO.pack(os.getpid(),born(Path(\'/proc/self\'))[1],os.getuid(),view,bytes.fromhex(admission))\n    need(control.send(b)==len(b) and control.recv(33)==h(b))\n\nad=h(wire(r)).hex()\n\nattach(os.dup(0),r,ad)\nprint(\'guest hello ack ok\')\n'
u='/usr/bin/unshare'
need(h(Path(u).read_bytes()).hex()=='9f41a192393e7a05b843ae51bd187a76e09482392d37275d796f8881db97dde6')
args=[u,'--user','--map-current-user','--mount','--propagation','private','--']+sandbox(r,{'PATH':'/usr/bin:/bin','HOME':'/tmp'},[PY,'-I','-B','-c',guest,json.dumps(dirs)])
try:
 host,peer=channel()
 with host,peer,subprocess.Popen(args,stdin=peer,stdout=subprocess.PIPE,stderr=subprocess.PIPE,cwd='/',env={'PATH':'/usr/bin:/bin','LANG':'C.UTF-8'},close_fds=True,shell=False,umask=0o077) as proc:
    peer.close()
    host.settimeout(10)
    try:
        parent,b=receive(host,HELLO.size)
        local,birth,uid,view,digest=HELLO.unpack(b)
        need(digest.hex()==ad and uid==os.geteuid()==r['uid'])
        pp=endpoint(parent,local,birth)
        raw=(pp/'mountinfo').read_bytes()
        need(mounts(r,raw)==view)
        need(host.send(h(b))==32)
        print('host credential / device / mounts / digest match',len(raw.splitlines()),'dirs',len(dirs))
    finally:
        host.close()
        out,err=proc.communicate(timeout=12)
        print(proc.returncode,out.decode()[:32],[x[:96] for x in err.decode().splitlines()[-5:]])
        need(proc.returncode==0)
finally:
 for p in dirs:os.rmdir(p)
 os.rmdir(root)
PY
date -Is
