# Q6-CL1330-a01. Single operator observation only. No desktop or study operations.
# One use in the coordinated 241 slot. No independent sampling of K6, MTR or users.
(
set -eu
export LC_ALL=C PATH=/usr/bin:/bin
/usr/bin/python3 -IBS - <<'PY'
import ctypes,datetime,errno,hashlib,json,os,resource,socket,stat,subprocess,sys,time
from pathlib import Path as P
def need(ok,key):
    if not ok: raise SystemExit('Q6 administrative HOLD '+key)
def cmd(*args):
    return subprocess.check_output(args,stdin=subprocess.DEVNULL,timeout=8).decode('ascii').strip()
def clock():
    t=datetime.datetime.now().astimezone()
    need(t.utcoffset()==datetime.timedelta(hours=8),'timezone')
    return [t.isoformat(timespec='microseconds'),time.time_ns(),time.monotonic_ns()]
def absent(p):
    try:p.lstat()
    except FileNotFoundError:return True
    return False
def original_dir(p):
    st=p.lstat()
    need(stat.S_ISDIR(st.st_mode) and st.st_uid==uid and p.resolve(strict=True)==p,'directory identity')
    return st
def private(p):
    st=original_dir(p)
    need(stat.S_IMODE(st.st_mode)==0o700 and os.access(p,os.W_OK|os.X_OK),'private directory')
def cold_index(p):
    fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
    with os.fdopen(fd,'rb') as f:
        st=os.fstat(fd)
        need(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==uid
             and stat.S_IMODE(st.st_mode)==0o400 and st.st_size==4683,'index identity')
        b=f.read(4684)
    digest=hashlib.sha256(b).hexdigest()
    need(digest=='e433193255384957efcea51ad05428a6e27fc107963561f094be51a85553e57c','cold index')
    return digest
out=dict(start=clock(),scope='Q6-CL1330-a01/observation-only')
uid=1000090
boot=P('/proc/sys/kernel/random/boot_id').read_text().strip()
need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==uid
     and os.getgid()==os.getegid() and boot=='a11acd87-d3ec-4314-b818-3d5377592b66','origin')
need(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode,'observer interpreter')
out.update(host=socket.gethostname(),boot=boot,uid=uid,gid=os.getgid(),kernel=os.uname().release)
w=P('/home/thsxw/cl131/cl1005_multiobj/heldout')
s=w/'q6_cl1330_a01'
env=P('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128')
private(w)
private(s)
original_dir(s/'outer')
peer=s/'reader_env/lib/python3.10/site-packages/custody30'
original_dir(peer)
need(os.access(peer,os.W_OK|os.X_OK),'peer parent')
link=s/'reader_env/bin/python'
target=env/'bin/python'
need(link.parent.resolve(strict=True)==link.parent and link.is_symlink()
     and os.readlink(link)==str(target) and link.samefile(target) and os.access(target,os.X_OK),'cold link')
out.update(cold_index=cold_index(s/'pins.json'),reader_link='original')
pkg='lib/python3.10/site-packages/custody30/peer.json'
previous={'label_ac.json':'1b81ef948f6bc2c8ed00b3fcbc2010f5eb892a71fc6795f59a694773eaf7f36b',
          'RELEASE':'dcc2bd3aedb27bc064319097a8b984156cb2558f758840a8d4a287bd67a95abc',
          'RELEASE.start_line':'7bf7bd3a511c2a28b12da748003f5368914811882cd90d36202318e4236829e5',
          'reader_env/'+pkg:'03cbde44c318a0585ececc36309e58900d27bd6399eba1bc8949a6c9087cd436'}
new={'outer/dispatch_resume30.py': '81b8916dba3df2b9d6d38c95afb1aab7ba26448738294ac29a618fc86a439c10', 'outer/station_resume30.py': 'e81a0e28cc5cae298adaa83596077e551e39214f60a0a2650a4f30159bf641dc', 'OWNER_RESUME_10189.md': '88d7bd6f24161380b26907b984fe86cde62211c5bfaff4f0e7c113a80e6da298', 'RESUME_10189.md': 'ee0f964aae52cda813870e15202c57a4bf5be4adb36ba6f52ebb7dd14b0f9fd7', 'reader_resume30/lib/python3.10/site-packages/custody30/__init__.py': 'e6444c10df8e2168854c35374ca8cdc0e38d16147197264d32193ce22907252e', 'reader_resume30/lib/python3.10/site-packages/custody30/base.py': '82e929960494a57e1cbe11ab7ec4953db3056f9c3980218ecf0f6a85ed772eb9', 'reader_resume30/lib/python3.10/site-packages/custody30/channel.py': 'c5309cb51d32ccf3a57305ad911a15891eb383fab5206301b96f95d04cc73ae6', 'reader_resume30/lib/python3.10/site-packages/custody30/local30.py': '45475e2c8095243c850f60fd6de05a7a7798ec84b72036de5d0a93e34b6f8505', 'reader_resume30/lib/python3.10/site-packages/custody30/verify.py': 'abb9ac5ac0dce57afe802a80e43d720c10bae5d477b55b2c1e4e45ec07c05605', 'reader_resume30/pyvenv.cfg': 'e5186d12c6b4b3706ec276869c139510b4c1d50bb496cb802a13bc38dcb9ec9a'}
def read_one(n,pin,mode=0o400):
    path=s/n
    need(path.resolve(strict=True)==path,'direct path')
    with os.fdopen(os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        z=os.fstat(f.fileno())
        need(stat.S_ISREG(z.st_mode) and z.st_uid==uid and z.st_nlink==1 and stat.S_IMODE(z.st_mode)==mode and 0<z.st_size<=1048576,'file identity')
        raw=f.read(z.st_size+1)
        need(len(raw)==z.st_size and os.fstat(f.fileno()).st_ctime_ns==z.st_ctime_ns and hashlib.sha256(raw).hexdigest()==pin,'administrative pin')
        return raw
def checked_before():
    for n,h in previous.items():read_one(n,h,0o600)
    need(absent(w/'formal') and absent(w/'formal_launch') and absent(w/'q6_retained_CL1330_a01'),'existing run or leaf')
    need(absent(s/'continuation30.json') and absent(s/'reader_resume30'/pkg),'existing continuation')
def checked_new():
    for n,h in new.items():read_one(n,h)
    link=s/'reader_resume30/bin/python'
    need(link.parent.resolve(strict=True)==link.parent and link.is_symlink() and os.readlink(link)==str(target) and link.samefile(target),'new executable')
    peer=(s/'reader_resume30'/pkg).parent
    for path in (peer,s/'reader_resume30',link.parent):
        st=path.lstat()
        need(stat.S_ISDIR(st.st_mode) and st.st_uid==uid and stat.S_IMODE(st.st_mode)==0o700,'private resume parent')
    need(os.access(peer,os.W_OK|os.X_OK),'new peer parent')
checked_before()
checked_new()
tmp=w/'tmp'
if not absent(tmp):
    need(original_dir(tmp).st_dev==w.stat().st_dev and os.access(tmp,os.W_OK|os.X_OK),'tmp')
q=ctypes.CDLL(None,use_errno=True).quotactl
q.argtypes=(ctypes.c_int,ctypes.c_char_p,ctypes.c_int,ctypes.c_void_p)
q.restype=ctypes.c_int
def volume(p,mount,dev):
    m,d,fs,opts=cmd('/usr/bin/findmnt','-n','-T',str(p),'-o','TARGET,SOURCE,FSTYPE,OPTIONS').split()
    v=os.statvfs(p)
    need((m,d,fs)==(mount,dev,'ext4') and p.stat().st_dev==P(m).stat().st_dev
         and 'rw' in opts.split(',') and not (v.f_flag&os.ST_RDONLY),'volume '+mount)
    need(not any('quota' in o and o!='noquota' for o in opts.split(',')),'quota flags '+mount)
    fmt={}
    for i,k in enumerate(('user','group','project')):
        buf=ctypes.c_int()
        ctypes.set_errno(0)
        rc=q((0x800004<<8)|i,d.encode(),0,ctypes.byref(buf))
        err=ctypes.get_errno()
        need(rc==-1 and err==errno.ESRCH,'quota reassessment '+mount+' '+k)
        fmt[k]='ESRCH'
    need(0<v.f_bavail<=v.f_blocks and 0<v.f_favail<=v.f_files,'space or inodes '+mount)
    return dict(mount=m,device=d,fs=fs,format=fmt,bavail_bytes=v.f_bavail*v.f_frsize,
                available_inodes=v.f_favail)
out['home']=volume(w,'/home','/dev/sdb1')
out['evo']=volume(env,'/mnt/evo','/dev/nvme1n1p1')
out['limits']={k:resource.getrlimit(getattr(resource,'RLIMIT_'+k)) for k in ('NOFILE','NPROC','AS','DATA','FSIZE')}
out['system_file_nr']=list(map(int,P('/proc/sys/fs/file-nr').read_text().split()))
out['cpu_affinity']=len(os.sched_getaffinity(0))
out['load']=os.getloadavg()
# Second vmstat row is the one-second interval, not since boot. No workload or PID queries.
lines=cmd('/usr/bin/vmstat','1','2').splitlines()
v=dict(zip(lines[1].split(),map(int,lines[-1].split())))
out['interval']={k:v[k] for k in ('r','b','si','so','bi','bo','id','wa')}
out['sample']=clock()
fields=cmd('/usr/bin/nvidia-smi','-i','0','--query-gpu=uuid,driver_version,memory.total,memory.free,memory.used,compute_mode,utilization.gpu','--format=csv,noheader,nounits').split(', ')
need(len(fields)==7 and fields[0]=='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
     and fields[1]=='610.57.04' and fields[5]=='Default','GPU identity')
out['gpu0']=dict(uuid=fields[0],driver=fields[1],total_mib=int(fields[2]),free_mib=int(fields[3]),
                 used_mib=int(fields[4]),mode=fields[5],util_pct=int(fields[6]))
mem={k:int(v.split()[0])*1024 for k,_,v in (s.partition(':') for s in P('/proc/meminfo').read_text().splitlines())
     if k in ('MemTotal','MemAvailable','SwapFree')}
out['memory_bytes']=mem
room=mem['MemAvailable']
root=P('/sys/fs/cgroup')
rows=[r[4:] for r in P('/proc/self/cgroup').read_text().splitlines() if r.startswith('0::/')]
need(len(rows)==1 and '..' not in P(rows[0]).parts and not P(rows[0]).is_absolute(),'cgroup')
cg=root/rows[0]
out['ancestors']=[]
while cg!=root:
    row={}
    for name in ('memory.current','memory.high','memory.max','pids.current','pids.max','cpu.max','io.max'):
        try:row[name]=(cg/name).read_text().strip()
        except FileNotFoundError:continue
    for name in ('memory.max','memory.high'):
        if row.get(name,'max')!='max':room=min(room,int(row[name])-int(row['memory.current']))
    out['ancestors'].append(row)
    cg=cg.parent
out['before_commitments_bytes']=room
out['absent']=dict(formal=True,root=True,server_log=True,formal_launch=True,retention_name=True,
                   continuation=True,new_peer=True)
out['original_matches']=dict(label_ac=True,release=True,start_line=True,peer=True)
out['resume_pins_sha']=hashlib.sha256(json.dumps(new,sort_keys=True,separators=(',',':')).encode()).hexdigest()
out['origin_unused']='No continuation marker or formal root at observation. Prior ticket preserved. PC counter verified separately.'
out['end']=clock()
print('Q6_ADMIN_ONLY',json.dumps(out,sort_keys=True,separators=(',',':')))
PY
)
