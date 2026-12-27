"""One static installation. No candidate import or execution, job or transfer."""
from pathlib import Path
import io,tarfile,subprocess,hashlib,datetime,json,shlex
here=Path(__file__).resolve().parent
root=here.parents[3]
inventory=here.parent/'custody139'/'INPUTS_R2.tsv'
def sha(data):return hashlib.sha256(data).hexdigest()
def write(name,data):
    with (here/name).open('xb') as f:f.write(data)
def wire(obj):return (json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()
def now():return datetime.datetime.now().astimezone().isoformat()
def need(v):
    if not v:raise ValueError('hold')
manifest=inventory.read_bytes()
pin='4a60f91ad305c8a47a6019e355efaceb4c631d4d240335b30b1c9f8adbd4e3df'
need(sha(manifest)==pin)
expected={}
buf=io.BytesIO()
with tarfile.open(fileobj=buf,mode='w') as tar:
    for row in manifest.decode('ascii').splitlines():
        h,dest,src=row.split('\t')
        p=root/src
        need(p.resolve(strict=True)==p and root in p.parents)
        data=p.read_bytes()
        need(sha(data)==h and dest not in expected)
        expected[dest]=h
        m=tarfile.TarInfo(dest)
        m.mode=0o400
        m.size=len(data)
        tar.addfile(m,io.BytesIO(data))
need(len(expected)==38)
remote="""import sys,os,pwd,stat,tarfile,socket,datetime,json,hashlib,re,shutil
from pathlib import Path
def need(v):
    if not v:raise ValueError('installation held')
def sha(data):return hashlib.sha256(data).hexdigest()
def sync(p):
    fd=os.open(p,os.O_DIRECTORY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
os.umask(0o077)
home=Path('/home/thsxw')
base=home/'MT139-CL1311-07-a01.CL1324'
need(socket.gethostname()=='newslab-server139' and os.getuid()==os.geteuid()==pwd.getpwnam('thsxw').pw_uid)
need(home.resolve(strict=True)==home and home.stat().st_uid==os.getuid())
need(not os.path.lexists(base) and not os.path.lexists(home/'MT139-CL1311-07-a01.CL1323'))
need(len(expected)==38 and all(re.fullmatch(r'(auto139|reviews|source)/[A-Za-z0-9_][A-Za-z0-9_.-]*',k) for k in expected))
payload={}
with tarfile.open(mode='r|',fileobj=sys.stdin.buffer) as tar:
    for m in tar:
        need(m.isfile() and m.name in expected and m.name not in payload)
        data=tar.extractfile(m).read()
        need(len(data)==m.size and sha(data)==expected[m.name])
        payload[m.name]=data
sys.stdin.buffer.read()
need(set(payload)==set(expected))
total=sum(map(len,payload.values()))
need(shutil.disk_usage(home).free>total+1048576 and os.statvfs(home).f_favail>42)
base.mkdir(mode=0o700)
dirs=[base/d for d in ('source','reviews','auto139')]
for d in dirs:d.mkdir(mode=0o700)
for k,data in payload.items():
    with (base/k).open('xb') as f:
        f.write(data)
        f.flush()
        os.fchmod(f.fileno(),0o400)
        os.fsync(f.fileno())
for d in dirs:
    d.chmod(0o500)
    sync(d)
sync(base)
sync(home)
need(set(base.iterdir())==set(dirs) and stat.S_IMODE(base.stat().st_mode)==0o700)
need({str(p.relative_to(base)) for d in dirs for p in d.iterdir()}==set(expected))
observed={}
for k in expected:
    p=base/k
    s=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(s.st_mode) and s.st_uid==os.getuid() and s.st_nlink==1 and stat.S_IMODE(s.st_mode)==0o400)
    observed[k]=sha(p.read_bytes())
need(observed==expected and all(stat.S_IMODE(d.stat().st_mode)==0o500 for d in dirs))
print(json.dumps(dict(at=datetime.datetime.now().astimezone().isoformat(),host=socket.gethostname(),base=str(base),state='STATIC_ONLY',files=observed,bytes=total,mode='0700/0500/0400',map_sha=pin),sort_keys=True,separators=(',',':')))
"""
command='/usr/bin/python3 -IBS -c '+shlex.quote('expected='+repr(expected)+'\npin='+repr(pin)+'\n'+remote)
data=buf.getvalue()
start=now()
write('install.command',wire(dict(start=start,command=command,stdin_sha=sha(data))))
r=subprocess.run(['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=18','-o','UpdateHostKeys=no','-o','ServerAliveInterval=15','thsxw@10.4.42.139',command],input=data,capture_output=True,timeout=400)
write('install.out',r.stdout)
write('install.err',r.stderr)
st=dict(start=start,end=now(),rc=r.returncode,stdout=sha(r.stdout),stderr=sha(r.stderr))
write('install.status',wire(st))
print(st)
need(r.returncode==0 and not r.stderr)
z=json.loads(r.stdout)
need(z['files']==expected and z['state']=='STATIC_ONLY' and z['map_sha']==pin)
print(len(expected),{k:v for k,v in z.items() if k!='files'})
