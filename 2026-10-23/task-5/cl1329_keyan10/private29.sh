set -eu
umask 077
/usr/bin/python3 -I -B - <<'PY'
import struct,os,stat,socket,subprocess,hashlib,json,tempfile
from pathlib import Path
assert socket.gethostname()=='newslab-server-241' and os.getuid()==1000090
env='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'
py=env+'/bin/python'
assert hashlib.sha256(Path(py).read_bytes()).hexdigest()=='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
assert hashlib.sha256(Path('/usr/bin/bwrap').read_bytes()).hexdigest()=='bf6cf3d4456665f5d80c14eb79a76e0ce87b39a0883e614a161658b4ec33492c'
# Empty synthetic directories only. No GPU mounts, study paths, ticket or release.
s=tempfile.mkdtemp(prefix='KEYAN10_empty29_',dir='/home/thsxw')
guest=r'''
import os,sys,socket,stat,json,hashlib
from pathlib import Path
t=socket.socket(fileno=os.dup(0))
code,base,fixture,py=sys.argv[1:]
def check(label,v):print(label,bool(v),flush=True)
check('identity',os.geteuid()==1000090 and sys.executable==py)
check('socket',t.type==socket.SOCK_SEQPACKET and t.family==socket.AF_UNIX)
for n,path in [('code',code),('output',base),('tmp','/tmp')]:
 st=os.stat(path,follow_symlinks=False)
 print(n,oct(stat.S_IMODE(st.st_mode)),st.st_uid)
check('ro',all(os.statvfs(x).f_flag&os.ST_RDONLY for x in (py,code,fixture)))
check('exe',hashlib.sha256(Path('/proc/self/exe').read_bytes()).hexdigest()=='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')
raw=Path('/proc/self/mountinfo').read_bytes()
known={'/','/proc','/tmp','/dev','/sys','/dev/shm','/dev/pts','/usr','/dev/tty','/dev/null','/dev/zero','/dev/full','/dev/random','/dev/urandom',os.path.dirname(os.path.dirname(py)),code,base,fixture,'/etc/ld.so.cache','/etc/passwd','/etc/group','/etc/nsswitch.conf','/etc/localtime'}
master=actual=0;rows={};bad=[];dupe=shared=0
for line in raw.decode().splitlines():
 left,right=line.split(' - ',1)
 parts=left.split()
 path=parts[4]
 dupe+=int(path in rows)
 master+=int(any(x.startswith('master:') for x in parts[6:]))
 actual+=int(any(x.startswith('shared:') for x in parts[6:]))
 shared+=int(any(x.startswith(('shared:','master:')) for x in parts[6:]))
 opts=parts[5].split(',')
 rows[path]=(parts[2],parts[3],right.split()[0],opts)
 if path not in known and not(path.startswith(('/proc/','/sys/','/usr/')) and 'ro' in opts):
  bad.append([path if path.startswith(('/proc/','/dev/','/sys/','/etc/')) else 'other',right.split()[0]])
print('mounts',len(rows),'duplicate',dupe,'combined',shared,'master',master,'shared',actual,'unexpected',bad[:12])
print('fs',[(p,rows[p][2],rows[p][3][0]) for p in ('/','/dev','/proc','/tmp')])
check('origin',all(rows[p][0]==rows[code][0] and rows[p][1]==p[len('/home'):] for p in [base,code,fixture]))
check('known_runtime',known.difference(rows.keys()).issubset({'/dev/pts','/dev/shm'}))
t.settimeout(6)
t.send(json.dumps([os.getpid(),hashlib.sha256(raw).hexdigest(),Path('/proc/self/stat').read_text().rsplit(')',1)[1].split()[19]]).encode())
check('peer',t.recv(1)==b'Y')
'''
try:
 a=['/usr/bin/bwrap','--unshare-net','--unshare-ipc','--unshare-pid','--new-session','--die-with-parent','--cap-drop','ALL','--clearenv','--proc','/proc','--dev','/dev','--perms','0700','--tmpfs','/tmp','--chmod','0700','/tmp']
 for p in ('/usr','/etc/ld.so.cache','/etc/passwd','/etc/group','/etc/nsswitch.conf','/etc/localtime','/sys',env): a+=['--ro-bind',p,p]
 code=s; base=tempfile.mkdtemp(prefix='KEYAN10_out29_',dir='/home/thsxw'); fixture=tempfile.mkdtemp(prefix='KEYAN10_fixture29_',dir='/home/thsxw')
 for n in (code,fixture):a+=['--ro-bind',n,n]
 for n in ('lib','lib64','bin','sbin'): a+=['--symlink','usr/'+n,'/'+n]
 a+=['--setenv','PATH','/usr/bin:/bin','--setenv','HOME','/tmp','--bind',base,base,'--chdir','/tmp','--',py,'-I','-B','-c',guest,code,base,fixture,py]
 u='/usr/bin/unshare'
 print('util',hashlib.sha256(Path(u).read_bytes()).hexdigest(),os.getuid(),os.getgid())
 for tag,pre in [('original',[]),('private',[u,'--user','--map-current-user','--mount','--propagation','private','--'])]:
  host,peer=socket.socketpair(socket.AF_UNIX,socket.SOCK_SEQPACKET)
  host.setsockopt(socket.SOL_SOCKET,socket.SO_PASSCRED,1)
  with host,peer,subprocess.Popen(pre+a,stdin=peer,stdout=subprocess.PIPE,stderr=subprocess.PIPE,cwd='/',env={'PATH':'/usr/bin:/bin','LANG':'C.UTF-8'}) as w:
   peer.close()
   host.settimeout(9)
   try:
    msg,anc,flags,_=host.recvmsg(512,socket.CMSG_SPACE(12))
    if msg:
     pid,uid,gid=struct.unpack('3i',anc[0][2])
     assert uid==os.getuid() and gid==os.getgid() and pid>1
     local,h,t=json.loads(msg)
     p=Path('/proc')/str(pid)
     fields=dict(x.split(':',1) for x in (p/'status').read_text().splitlines() if ':' in x)
     ids=list(map(int,fields['NSpid'].split()))
     print(tag,'caps',all(int(fields[k],16)==0 for k in ('CapEff','CapPrm','CapAmb')),'uid',p.stat().st_uid==uid,'pid',ids[0]==pid and ids[-1]==local and len(ids)>1,'birth',t==(p/'stat').read_text().rsplit(')',1)[1].split()[19])
     print('exe',os.path.samefile(p/'exe',py),'ns',all(os.readlink(p/'ns'/n)!=os.readlink('/proc/self/ns/'+n) for n in ('net','pid','mnt','ipc')),'mountinfo',hashlib.sha256((p/'mountinfo').read_bytes()).hexdigest()==h)
     host.send(b'Y')
   except Exception as exc: print(tag,'peer_check_error',type(exc).__name__)
   out,err=w.communicate(timeout=12)
   print(tag,w.returncode,out.decode(),[x[:120] for x in err.decode().splitlines()[-2:]])
finally:
 for x in (s,base,fixture):os.rmdir(x)
PY
