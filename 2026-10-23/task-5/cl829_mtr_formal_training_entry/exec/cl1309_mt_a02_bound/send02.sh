set -- 28a68fd2cfcbf6855a1fee674bbb5073cf59235edc0b2c0fd13d1ad5e892ce86 f00cc746f58cbd00e48259875e5d3d5de84b41ee94346cfa34712dde1996b15c 2065 45501587 1e1e674efbe71329e35135e08e64f2f79c14a1cbf28176683e696491f3431748
set -euo pipefail
umask 077
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
date -Is
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
D=/home/thsxw/mtr_formal_241/mt_cl1308_a02
test "$(readlink -f "$D")" = "$D"
# Requires external authority, full-chain review and site receipts before issuing.
test "$#" = 5
/usr/bin/nice -n 19 /usr/bin/ionice -c3 "$PY" -IB - "$@" <<'PYEND'
from pathlib import Path
import hashlib,json,os,sys,stat,time,subprocess,csv,re
root=Path('/home/thsxw/mtr_formal_241/mt_cl1308_a02')
pkg,rel,dev,ino,chain=sys.argv[1:]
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
    raw=b'{"capacity_sha256":"d7430036a8550fd132ef8515e154cc6498b6724201f20da3e29266c676a5cee4","chain_sha256":"1e1e674efbe71329e35135e08e64f2f79c14a1cbf28176683e696491f3431748","exclusive_sha256":"a0331abbdf9379759a7954de822a4be91447db09d6756869187c45df539cdb4b","expires":1797407534,"free_bytes":1073741824,"host":"newslab-server-241","immutable_sha256":"bb7ea2e58b12f058238a825e7c466d2ef0ed7ceba3a869658386bc0ed1de7040","isolation_sha256":"e3bb1643e3ecfc5c31dc534d4f510d71102cff1e9b19ee81325c41fd8c0cfdd7","memory_bytes":8589934592,"original_decision":"4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6","owner":"0fe9408e64ff68268d8d6cb8ed45b0302308924be71086bda0186245a138486b","package":"28a68fd2cfcbf6855a1fee674bbb5073cf59235edc0b2c0fd13d1ad5e892ce86","physical":"7039cdc8a1ddb96fc30a9e2b302a56e09506276ae4946890a931aaad6f76a358","recovery_claims":"23542887e7561970ad1a388a9e126511125db7d520ce424cfa1e16a6c52bc4b0","request":"b3dc6f1052f93c67a136fe84ff031002f55fb049821f336581f79d752254e3d7","review_receipt_sha256":"0046c5ed331212b45d5d5dd6e20f3c724e4c0f2a8876c3db7dbe312b3edb064a","review_result":"PASS","review_sha256":"a4bd87cf66b635b59a7e26939776cae5b84b7c5888a539a3ac04d5a50f884d72","role":"origin","root":"/home/thsxw/mtr_formal_241/mt_cl1308_a02","run":"MT-CL1308-a02","science":"5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a","science_claims":"e6fc84f8483c88e990fd0a2747934c2b91a28573b135f67cd92a43c2b81b2afd","scope":"25a39acaf7d36bad6ed7c689d8f2a3906d3bb37a5d80c57067b7f4b48c28ae05"}\n'
    need(hashlib.sha256(raw).hexdigest()==rel)
    rec=json.loads(raw)
    need(pkg=='28a68fd2cfcbf6855a1fee674bbb5073cf59235edc0b2c0fd13d1ad5e892ce86' and rec['chain_sha256']==chain)
    need(rec['owner']=='0fe9408e64ff68268d8d6cb8ed45b0302308924be71086bda0186245a138486b' and rec['request']=='b3dc6f1052f93c67a136fe84ff031002f55fb049821f336581f79d752254e3d7')
    need(rec['science']=='5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a' and rec['physical']=='7039cdc8a1ddb96fc30a9e2b302a56e09506276ae4946890a931aaad6f76a358')
    need(rec['recovery_claims']=='23542887e7561970ad1a388a9e126511125db7d520ce424cfa1e16a6c52bc4b0')
    need(rec['science_claims']=='e6fc84f8483c88e990fd0a2747934c2b91a28573b135f67cd92a43c2b81b2afd' and rec['original_decision']=='4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6')
    need(all(re.fullmatch('[0-9a-f]{64}',rec[k]) for k in ('review_sha256','review_receipt_sha256','chain_sha256')))
    need(rec['review_sha256']!='f1433dc2a51731829c0d3507815fd7ba46b0b222af4221a43ef2df3459a6aaf1')
    need(rec['review_receipt_sha256']!='aacb54ef75807d0ee055833fdab0243716bf50d0f7c9ef305bc2b65b5af37c3d')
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
