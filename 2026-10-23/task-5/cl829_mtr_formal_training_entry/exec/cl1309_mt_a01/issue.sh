set -euo pipefail
umask 077
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
date -Is
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
D=/home/thsxw/mtr_formal_241/mt_cl1308_a01
test "$(readlink -f "$D")" = "$D"
/usr/bin/nice -n 19 /usr/bin/ionice -c3 "$PY" -IB - <<'PYEND'
from pathlib import Path
import hashlib,json,os,sys,stat,time,subprocess,csv
root=Path('/home/thsxw/mtr_formal_241/mt_cl1308_a01')
s=root.lstat()
assert (s.st_dev,s.st_ino,s.st_uid,stat.S_IMODE(s.st_mode))==(2065,45501566,1000090,0o700)
code=root/'code'
assert set(root.iterdir())=={code}
pkg='42ccf8464d5034fa63345190b0ac8f70ec2aece92037a4811c252fafe28deaff'
rel='b7fe921cf1f2e2e0c84a9930dc9c36563f4a087f92523b2580434a5c2f0ed2c5'
raw=b'{"capacity_sha256":"092de221716ba77e40b7568dfa3d5572373d257aa1c982a45e4d65113d44e0fd","exclusive_sha256":"d50ccf3414da56f5132c83b662b0c5191451727a2821f28758d92bc10feeb424","expires":1797406444,"free_bytes":1073741824,"host":"newslab-server-241","immutable_sha256":"639c8e2a74e11c1a53183ae4649e0fef8c639b46ce10c096f428d692fae6719e","isolation_sha256":"e5b1e92e47bb05fa5d921ad45d0afc28676b6f023fc4d286836049ab8b071b34","memory_bytes":8589934592,"owner":"4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6","package":"42ccf8464d5034fa63345190b0ac8f70ec2aece92037a4811c252fafe28deaff","request":"5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a","review_result":"PASS","review_sha256":"cc5b799f39f2c17a84956be96eb0bb125ff37018cabbbc4bd6e97741e1a9a840","role":"origin","root":"/home/thsxw/mtr_formal_241/mt_cl1308_a01","run":"MT-CL1308-a01","scope":"25a39acaf7d36bad6ed7c689d8f2a3906d3bb37a5d80c57067b7f4b48c28ae05"}\n'
assert hashlib.sha256(raw).hexdigest()==rel and time.time()<json.loads(raw)['expires']
manifest=(code/'PACKAGE.tsv').read_bytes()
assert hashlib.sha256(manifest).hexdigest()==pkg
for row in csv.DictReader(manifest.decode().splitlines(),delimiter='\t'):
    assert hashlib.sha256((code/row['file']).read_bytes()).hexdigest()==row['sha256']
with (root/'release.json').open('xb') as f:
    f.write(raw)
    f.flush()
    os.fchmod(f.fileno(),0o400)
    os.fsync(f.fileno())
fd=os.open(root,os.O_DIRECTORY|os.O_RDONLY)
os.fsync(fd)
os.close(fd)
observer="""
import subprocess,sys,os,json,time
from pathlib import Path
root=Path(sys.argv[1])
begin=time.time_ns()
rc=subprocess.run([sys.executable,'-IB',str(root/'code/launch_cpu.py'),*sys.argv[2:]],close_fds=True).returncode
with (root/'PARENT.json').open('xb') as f:
    json.dump(dict(pid=os.getpid(),begin=begin,end=time.time_ns(),exit=rc,package=sys.argv[2],release=sys.argv[3]),f,sort_keys=True)
    f.flush()
    os.fsync(f.fileno())
fd=os.open(root,os.O_DIRECTORY|os.O_RDONLY)
os.fsync(fd)
os.close(fd)
"""
p=subprocess.Popen([sys.executable,'-IB','-c',observer,str(root),pkg,rel],cwd='/',
    stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,
    start_new_session=True,close_fds=True)
print('MT-CL1308-a01 origin receipt parent',p.pid,pkg,rel)
PYEND
