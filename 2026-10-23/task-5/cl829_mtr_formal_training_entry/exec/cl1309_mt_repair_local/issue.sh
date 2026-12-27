set -euo pipefail
umask 077
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
date -Is
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
D=/home/thsxw/mtr_formal_241/mt_cl1308_a02
test "$(readlink -f "$D")" = "$D"
# Offline template. No authority, metadata permission or producer of a release here.
# Arguments are the separately authenticated package/receipt digests and exclusive dev/ino.
test "$#" = 4
/usr/bin/nice -n 19 /usr/bin/ionice -c3 "$PY" -IB - "$@" <<'PYEND'
from pathlib import Path
import hashlib,json,os,sys,stat,time,subprocess,csv,re
root=Path('/home/thsxw/mtr_formal_241/mt_cl1308_a02')
pkg,rel,dev,ino=sys.argv[1:]
def need(ok):
    if not ok:raise ValueError('hold')
def issue():
    need(not sys.flags.optimize and all(re.fullmatch('[a-f0-9]{64}',d) for d in (pkg,rel)))
    s=root.lstat()
    need((s.st_dev,s.st_ino,s.st_uid,stat.S_IMODE(s.st_mode))==(int(dev),int(ino),1000090,0o700))
    code=root/'code'
    need(set(root.iterdir())=={code} and code.resolve(strict=True)==code)
    manifest=(code/'PACKAGE.tsv').read_bytes()
    need(hashlib.sha256(manifest).hexdigest()==pkg)
    names={'PACKAGE.tsv'}
    for row in csv.DictReader(manifest.decode().splitlines(),delimiter='\t'):
        n=row['file']
        need(re.fullmatch('[A-Za-z0-9_]+[.](py|tsv|sha256)',n) and n not in names)
        names.add(n)
        p=code/n
        need(p.resolve(strict=True)==p and stat.S_ISREG(p.lstat().st_mode))
        need(hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256'])
    need(names=={p.name for p in code.iterdir()})
    raw=b'__EXTERNALLY_AUTHENTICATED_CANONICAL_RELEASE__\n'
    need(hashlib.sha256(raw).hexdigest()==rel)
    rec=json.loads(raw)
    need(rec['run']=='MT-CL1308-a02' and rec['root']==str(root))
    need(time.time()<rec['expires'] and rec['package']==pkg and rec['role']=='origin')
    need(rec['scope']=='25a39acaf7d36bad6ed7c689d8f2a3906d3bb37a5d80c57067b7f4b48c28ae05' and rec['review_result']=='PASS')
    with (root/'release.json').open('xb') as f:
        f.write(raw)
        f.flush()
        os.fchmod(f.fileno(),0o400)
        os.fsync(f.fileno())
    fd=os.open(root,os.O_DIRECTORY|os.O_RDONLY)
    os.fsync(fd)
    os.close(fd)
    observer=r"""
import subprocess,sys,os,json,time
from pathlib import Path
root=Path(sys.argv[1])
allowed=set('bootstrap identity package probe authority metadata release_recheck reservation output_dir path_recheck mount_plan spawn child_wait exit_write mount_or_exec child_setup worker protocol code_recheck closure done'.split())
begin=time.time_ns()
phase='launcher_spawn'
rc=None
try:
    child=subprocess.Popen([sys.executable,'-IB',str(root/'code/launch_cpu.py'),*sys.argv[2:]],
                         stdout=subprocess.PIPE,close_fds=True)
    phase='launcher_wait'
    data,_=child.communicate()
    rc=child.returncode
    events=data.decode('ascii').splitlines()
    phase=events[-1] if events and all(e in allowed for e in events) else 'no_status'
finally:
    obj=dict(pid=os.getpid(),begin=begin,end=time.time_ns(),exit=rc,
             phase=phase,package=sys.argv[2],release=sys.argv[3])
    raw=(json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode('ascii')
    with (root/'PARENT.json').open('xb') as f:
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())
    fd=os.open(root,os.O_DIRECTORY|os.O_RDONLY)
    os.fsync(fd)
    os.close(fd)
"""
    p=subprocess.Popen([sys.executable,'-IB','-c',observer,str(root),pkg,rel],cwd='/',
        stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,
        start_new_session=True,close_fds=True)
    print('MT-CL1308-a02 origin receipt parent',p.pid,pkg,rel)
try:issue()
except BaseException:sys.exit(73)
PYEND
