set -eu -o pipefail
test "$(id -un)" = thsxw
/usr/bin/python3 -IB - <<'PY'
import os,sys,time,subprocess,json,hashlib,stat,ctypes,errno
from pathlib import Path as P
home=P('/home/thsxw')
base=home/'MT139-CL1311-07-a01'
assert base.resolve()==base and base.stat().st_uid==os.getuid()
assert hashlib.sha256((base/'START.json').read_bytes()).hexdigest()=='fca9daf26d9824be43e7d87598a971c0d6309364ae7c9d4d24c97700b2e806bf'
def cmd(*args):return subprocess.check_output(args,text=True,timeout=6).strip()
def pidfile(k):
    f=base/k
    if f.exists() and f.resolve()==f:
        v=json.loads(f.read_bytes())
        assert type(v)==int and v>1
        return v
def sample():
    print('TIME_NS',time.time_ns(),'CLK',os.sysconf('SC_CLK_TCK'))
    print('GPU0',cmd('nvidia-smi','-i','0','--query-gpu=uuid,driver_version,memory.used,memory.free,utilization.gpu','--format=csv,noheader,nounits'))
    gpu=cmd('nvidia-smi','-i','0','--query-compute-apps=pid,used_gpu_memory','--format=csv,noheader,nounits').splitlines()
    parent=pidfile('PARENT')
    assert parent==2496744
    for k in ('PARENT','formal_produce','formal_original_readback','certificate_produce','certificate_original_readback'):
        if k!='PARENT' and (base/(k+'.exit')).exists():continue
        pid=pidfile(k if k=='PARENT' else k+'.pid')
        if pid is None:continue
        p=P('/proc')/str(pid)
        try:
            assert p.stat().st_uid==os.getuid()
            s=(p/'stat').read_text().rsplit(')',1)[1].split()
            assert k=='PARENT' or int(s[1])==parent
            io=dict(line.split(': ') for line in (p/'io').read_text().splitlines())
            print('PROC',k,pid,s[0],s[1],s[19],s[11],s[12],s[39],(p/'wchan').read_text().strip(),io['read_bytes'],io['write_bytes'],'GPU_MiB',[v.split(',')[1].strip() for v in gpu if v.split(',')[0].strip()==str(pid)])
        except (ProcessLookupError,FileNotFoundError):print('TRANSITION_OR_ABSENT',k,pid)
    print('GPU_COMPUTE_PID_COUNT',len(gpu))
    print('SYSTEM',P('/proc/stat').read_text().splitlines()[0])
    for dev in ('nvme0n1p2','sda1'):
        print('DISK',dev,(P('/sys/class/block')/dev/'stat').read_text().strip())
    print('END_NS',time.time_ns(),flush=True)
sample()
lib=ctypes.CDLL(None,use_errno=True)
for p in [P('/var/tmp'),home,P('/mnt/wd/thsxw')]:
    dev,fs,opts=cmd('findmnt','-no','SOURCE,FSTYPE,OPTIONS','-T',str(p)).split()
    q=[]
    for k,who in enumerate([os.getuid(),os.getgid()]):
        rc=lib.quotactl((0x800007<<8)|k,dev.encode(),who,ctypes.create_string_buffer(256))
        q.append(errno.errorcode.get(ctypes.get_errno()) if rc else 'enabled')
    st=os.statvfs(p)
    print('SPACE',p,dev,fs,opts,st.f_bavail*st.f_frsize,st.f_favail,q,os.access(p,os.W_OK|os.X_OK))
    print('08_EXISTS',p,os.path.lexists(p/'MT139-CL1311-08-a01'))
    for f in sorted(p.iterdir()):
        if not f.name.lower().startswith(('thsxw_mtr','mt139-','cl1254_mtr','cl1266_mtr','mtr_womd')):continue
        st=f.lstat()
        if st.st_uid!=os.getuid():continue
        print('OWN_MTR',p,f.name,oct(st.st_mode),st.st_dev,st.st_blocks*512)
for name in ('thsxw_mtr_womd07_139_20261210','thsxw_mtr_womd08_139_20261212'):
    p=P('/var/tmp')/name
    assert p.resolve()==p and p.stat().st_uid==os.getuid()
    for f in sorted(p.iterdir()):
        st=f.lstat()
        if st.st_uid!=os.getuid():continue
        if stat.S_ISDIR(st.st_mode) or stat.S_ISLNK(st.st_mode) or st.st_blocks*512>=100000000:
            print('BRANCH',name,f.name,oct(st.st_mode),st.st_dev,st.st_blocks*512)
time.sleep(2)
sample()
PY
