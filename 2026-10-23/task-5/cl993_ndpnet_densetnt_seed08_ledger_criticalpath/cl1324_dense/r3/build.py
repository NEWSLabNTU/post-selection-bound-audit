"""PC. Create an immutable script from public administrative arguments, no remote calls."""
import sys,base64,json,hashlib,re
from pathlib import Path
D=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
kit=(D.parent/'KIT24.json').read_bytes()
assert sha(kit)=='226815e53afcc73f20b171b9be0e05a497e851afe078311e4958c9bce7835e0a'
files={n:(D/n).read_bytes() for n in ('driver.py','outer.sh')}
pins={n:sha(b) for n,b in files.items()}
if len(sys.argv)==1:
    print(sha(wire(pins)))
    with (D/'delta.json').open('xb') as f:f.write(wire(pins))
    sys.exit(0)
host,op,tag,pin=sys.argv[1:]
assert sha(wire(pins))==pin and host in ('118','241') and re.fullmatch('[a-z0-9_]+',tag)
assert op in ('stage','issue','publish','close','accept') and (op!='accept' or host=='241')
arg=json.loads((D.parent/(tag+host+'.json')).read_bytes())
payload={}
if op=='stage':
    assert set(arg)=={'review','disposition','pair_pins','delta'} and arg['delta']==pin
    assert set(arg['pair_pins'])=={'B3-source','B3-intake'}
    assert set(arg['pair_pins'].values())=={'a59295af704e99fd7f3d0b16ad7b0cf27c182ce315e209fc84c667aebd14f200'}
    assert all(re.fullmatch('[a-f0-9]{64}',arg[n]) for n in ('review','disposition'))
    payload={n:base64.b64encode(b).decode() for n,b in dict(files,permit=wire(arg)).items()}
if op=='publish':
    arg['binding']=sha(wire(dict(pair=arg['pair'],public={r:v['public'] for r,v in arg['records'].items()},records=arg['pins'])))
head='''set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
date -Is
/usr/bin/python3 -I -B - <<'PY'
import sys,os,hashlib,pwd,socket,stat,json,base64,subprocess
from pathlib import Path
'''
tail=r'''
source=host=='118'
assert socket.gethostname()==('newslab-118-server' if source else 'newslab-server-241')
assert os.getuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw'
r='B3-source' if source else 'B3-intake'
J=Path('/mnt/renegade/thsxw' if source else '/home/thsxw/womd_recv_v1')/'DenseTNT_CL1312_AB'
D=J/'admit24r3'
def folder(p):
    st=p.lstat()
    assert p.resolve(strict=True)==p and stat.S_ISDIR(st.st_mode) and st.st_uid==os.getuid() and stat.S_IMODE(st.st_mode)==0o700
def match(p,h):
    st=p.lstat()
    assert p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==os.getuid()
    assert hashlib.sha256(p.read_bytes()).hexdigest()==h
folder(J)
for n,h in kit.items():match(J/n,h)
names=set(os.listdir(J))
holds={n for n in names if n.startswith('hold24-')}
assert not names.intersection(('draft24','summary24','prepared24','go24','authorized24','halt24'))
assert ('closed24' in names)==(op in ('close','accept'))
assert 'DenseTNT-LAB-A-accepted' not in names
if source:
    assert holds=={'hold24-prepared'}
    match(J/'hold24-prepared','056e3841f7eb91839550bdf7ab7664124c9d2753cd2e4a9a15c78c6e4807e709')
else:assert not holds
if op in ('stage','issue'):
    assert not any(n.startswith('DenseTNT-LAB-'+r+'-') or n in ('DenseTNT-CL1312-'+r,'DenseTNT-LAB-A-accepted') for n in names)
if op=='stage':
    D.mkdir(mode=0o700)
    for n,v in payload.items():
        with (D/n).open('xb') as f:
            f.write(base64.b64decode(v,validate=True))
            f.flush();os.fsync(f.fileno())
    match(D/'permit',hashlib.sha256(raw.encode()).hexdigest())
folder(D)
for n,h in pins.items():match(D/n,h)
assert not any(p.name.startswith('fault-') for p in D.iterdir())
if op=='stage':
    argv=['/usr/bin/tmux','-S',str(D/'ctl'),'-f','/dev/null','new-session','-d','-P','-F','#{pane_id} #{pane_pid}',
          '-s','dense_admit24','-c',str(D),'/bin/bash','--noprofile','--norc',str(D/'outer.sh'),str(J),r]
    print('argv_sha',hashlib.sha256(b''.join(os.fsencode(v)+b'\0' for v in argv)).hexdigest(),flush=True)
    subprocess.run(argv,check=True,stdin=subprocess.DEVNULL)
    op='prepared'
sys.stdout.flush()
rc=subprocess.run(['/usr/bin/python3','-I','-B',str(D/'driver.py'),op,r,raw],stdin=subprocess.DEVNULL).returncode
if rc:
    print('HOLD',rc,sorted(p.name for p in D.iterdir() if p.name in ('outer.start','entered','assembled','prepared','outer.exited','authorized')))
    if (D/'outer.exited').is_dir():print('outer_rc',int((D/'outer.rc').read_text().split()[0]))
    if (D/'fault-admission').is_file():print('normalized',json.loads((D/'fault-admission').read_text()))
sys.exit(rc)
PY
date -Is
'''
blob=head+'host,op,kit,pins,payload,raw='+repr((host,op,json.loads(kit),pins,payload,wire(arg).decode()))+'\n'+tail
path=D.parent/(tag+host+'.sh')
with path.open('xb') as f:f.write(blob.encode())
print(path,sha(path.read_bytes()))
