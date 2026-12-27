"""PC builder only. 241 B4, after the original joint administrative reconciliation."""
import sys,json,hashlib,base64
from pathlib import Path
D=Path(__file__).resolve().parent
X=D.parent
C=X.parents[1]/'cl1324_keyan10/work'
def wire(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def checked(p,h):
    b=p.read_bytes()
    assert sha(b)==h
    return b
assert __debug__
kit=json.loads(checked(X/'KIT24.json','226815e53afcc73f20b171b9be0e05a497e851afe078311e4958c9bce7835e0a'))
files={n:(D/n).read_bytes() for n in ('caller.py','outer.sh')}
files['b4site24.py']=checked(X/'b4site24.py','7e2aa65c2cf497acdc293836e4ecb65ec5da45f7888b43557b3a5c243af5b89c')
pins={n:sha(b) for n,b in files.items()}
fp=sha(wire(pins))
if len(sys.argv)==1:
    print(fp)
    with (D/'manifest.json').open('xb') as f:f.write(wire(pins))
    sys.exit(0)
op,arg=sys.argv[1:]
assert op in ('prepare','issue','terminal')
assert pins==json.loads((D/'manifest.json').read_bytes()) and len(arg)==64 and bytes.fromhex(arg).hex()==arg
config=json.loads(checked(D/'permit.json',arg))
assert config['caller']==fp
checked(C/'B4_SCOPE.txt',config['scope'])
checked(C/'rv15_24.txt',config['adapter_review'])
assert any(sha(p.read_bytes())==config['review'] for p in C.glob('*.txt'))
assert set(config)=={'scope','adapter_review','caller','review','accepted','resolution','issue_by','expiry'}
assert 0<config['issue_by']<config['expiry']
payload={}
summary=''
if op=='prepare':
    payload={n:base64.b64encode(b).decode() for n,b in dict(files,permit=wire(config)).items()}
if op=='issue':
    summary=(D/'summary.pin').read_text(encoding='ascii').strip()
    assert len(summary)==64 and bytes.fromhex(summary).hex()==summary
head='''set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
date -Is
/usr/bin/python3 -I -B - <<'PY'
import os,sys,base64,hashlib,json,socket,stat,pwd,subprocess,time
from pathlib import Path
'''
tail=r'''
assert __debug__ and socket.gethostname()=='newslab-server-241' and os.getuid()==1000090
assert pwd.getpwuid(os.getuid()).pw_name=='thsxw'
J=Path('/home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB')
D=J/'b4admit24'
py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
def folder(p):
    a=p.lstat()
    assert p.resolve(strict=True)==p and a.st_uid==os.getuid() and stat.S_ISDIR(a.st_mode) and stat.S_IMODE(a.st_mode)==0o700
def match(p,h):
    a=p.lstat()
    assert p.resolve(strict=True)==p and stat.S_ISREG(a.st_mode) and a.st_uid==os.getuid() and a.st_nlink==1
    assert hashlib.sha256(p.read_bytes()).hexdigest()==h
folder(J)
for n,h in kit.items():match(J/n,h)
match(J/'resolution24-once',cfg['resolution'])
match(J/'DenseTNT-LAB-A-accepted',cfg['accepted'])
assert {n.name for n in (J/'admit24r3').iterdir() if n.name.startswith('fault-')}=={'fault-accept'}
match(J/'admit24r3/fault-accept','079dcc40140e581f575d73c33cee33436d58273beeadfa190d18d9a6aedeb4e2')
assert not any(p.name.startswith('hold24-') for p in J.iterdir())
if op!='terminal':
    assert time.time()<cfg['issue_by']<cfg['expiry']<=time.time()+86400
    assert not any(p.name.startswith('DenseTNT-LAB-B4-') or p.name in ('DenseTNT-CL1312-B4','B4-accepted24') for p in J.iterdir())
if op=='prepare':
    assert not any(p.name.startswith('B4-') for p in J.iterdir())
    D.mkdir(mode=0o700)
    for n,v in payload.items():
        with (D/n).open('xb') as f:
            f.write(base64.b64decode(v,validate=True));f.flush();os.fsync(f.fileno())
folder(D)
for n,h in pins.items():match(D/n,h)
match(D/'permit',hashlib.sha256(json.dumps(cfg,ensure_ascii=False,sort_keys=True,allow_nan=False).encode()).hexdigest())
assert not any(p.name.startswith('fault-') for p in D.iterdir())
if op=='prepare':
    a=['/usr/bin/tmux','-S',str(D/'ctl'),'-f','/dev/null','new-session','-d','-P','-F','#{pane_id} #{pane_pid}',
        '-s','dense_b4_24','-c',str(D),'/bin/bash','--noprofile','--norc',str(D/'outer.sh')]
    subprocess.run(a,check=True,stdin=subprocess.DEVNULL)
    op='prepared'
rc=subprocess.run([py,'-I','-B',str(D/'caller.py'),op,summary],stdin=subprocess.DEVNULL).returncode
if rc:
    print('HOLD',rc)
    if (D/'outer.exited').is_dir():print('outer_rc',int((D/'outer.rc').read_text().split()[0]))
    if (D/'fault-admit').is_file():print('normalized',json.loads((D/'fault-admit').read_text()))
sys.exit(rc)
PY
date -Is
'''
path=D/(op+'.sh')
with path.open('xb') as f:f.write((head+'op,cfg,summary,kit,pins,payload='+repr((op,config,summary,kit,pins,payload))+'\n'+tail).encode())
print(path,sha(path.read_bytes()))
