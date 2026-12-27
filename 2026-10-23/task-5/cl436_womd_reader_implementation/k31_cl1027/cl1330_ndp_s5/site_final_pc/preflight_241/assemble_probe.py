from pathlib import Path
import json,hashlib,zlib,base64,sys,ast
D=Path(__file__).resolve().parent
C=Path(sys.argv[1]).resolve()
SHA='675fae1a05745577963c82565d634a4daf966d55d3a83017ede4cb7d257c1c55'
raw=(C/'FILES.json').read_bytes()
h=lambda b:hashlib.sha256(b).hexdigest()
assert h(raw)==SHA
m=json.loads(raw)
assert len(m)==98
enc=lambda v:base64.b64encode(v).decode('ascii')
payload={k:enc((C/k).read_bytes()) for k in [*m,'FILES.json']}
assert all(h(base64.b64decode(payload[k]))==v for k,v in m.items())
probe=(D/'probe.py').read_bytes()
ast.parse(probe,feature_version=(3,9))
prefix="""set -euo pipefail
umask 077
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
date -Ins
export CUDA_VISIBLE_DEVICES='' MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
nice -n 19 ionice -c3 "$py" -IBS -u - <<'INSTALL'
"""
body="""import base64,json,zlib,hashlib,os,sys,subprocess,tempfile,ctypes
from pathlib import Path
home=Path('/home/thsxw')
root=home/'cl1330_ndp_s5_E9-S5-125705-a01'
def h(x):return hashlib.sha256(x).hexdigest()
assert not os.path.lexists(root)
disk=os.statvfs(home)
free=disk.f_bavail*disk.f_frsize
print('prewrite home_free',free,'inodes',disk.f_favail,'unused',True)
assert free>=2**31 and disk.f_favail>=100000
assert h(Path(sys.executable).read_bytes())=='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
assert ctypes.CDLL(None).syscall(444,0,0,1)>=4
assert Path('/proc/sys/kernel/random/boot_id').read_text().strip()=='a11acd87-d3ec-4314-b818-3d5377592b66'
payload=json.loads(zlib.decompress(base64.b64decode('PAYLOAD')))
files={k:base64.b64decode(v) for k,v in payload.items()}
assert h(files['FILES.json'])=='MANIFEST'
m=json.loads(files['FILES.json'])
assert set(m)==set(files)-{'FILES.json'} and len(m)==98
assert all(h(files[k])==v for k,v in m.items())
assert all(not Path(k).is_absolute() and '..' not in Path(k).parts and k==Path(k).as_posix() for k in files)
root.mkdir(mode=0o700)
for k in ['admin','restricted','code']:(root/k).mkdir(mode=0o700)
for k,b in files.items():
    p=root/'code'/k
    p.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
    with p.open('xb') as f:
        f.write(b)
        f.flush()
        os.fsync(f.fileno())
    p.chmod(0o400)
    assert p.read_bytes()==b
print('installed_verified',len(m),h(files['FILES.json']))
probe=base64.b64decode('PROBEFILE')
assert h(probe)=='PROBESHA'
with tempfile.TemporaryDirectory(dir=home,prefix='cl1330_noinput_') as tmp:
    t=Path(tmp)
    script=t/'probe.py'
    with script.open('xb') as f:f.write(probe)
    assert script.read_bytes()==probe
    print('no_input_tool',h(probe))
    rc=subprocess.run([sys.executable,'-IB','-u',str(script)],cwd=t,stdin=subprocess.DEVNULL,
        env=dict(os.environ,TMPDIR=str(t))).returncode
print('new_root_members',sorted(x.name for x in root.iterdir()),'admin_empty',not any((root/'admin').iterdir()),'restricted_empty',not any((root/'restricted').iterdir()),'check_rc',rc)
sys.exit(rc)
""".replace('PAYLOAD',enc(zlib.compress(json.dumps(payload).encode(),9))).replace('MANIFEST',SHA).replace('PROBEFILE',enc(probe)).replace('PROBESHA',h(probe))
ast.parse(body)
script=(prefix+body+'INSTALL\n').encode()
with (D/'install_check.sh').open('xb') as f:f.write(script)
print('request',h(script),'len',len(script),'probe',h(probe))
