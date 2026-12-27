from pathlib import Path
import json,hashlib,shlex
t=Path(__file__).resolve().parent
d=t/'exception30'
h=lambda b:hashlib.sha256(b).hexdigest()
doc=Path('cl1330_keyan10/mt')
grant=dict(run='CL1286_06_CL1330',scope='06_CAUSE_ONLY',review='PASS',request='da8b85f01958faee072c379449c568f66dc5c9e2783393e134e87935e2bdb0b7',owner='9fd761610c2c28d8e87fc57782c889ccb3f9cf4c5e2a57808cb40ca762b3fe5c',implementation='c6249289aa3a678ca392e5b8b0f8184d9075b2548719b04e625ab6b750050b89',independent_review='c89da922d29b89b1753dbd60c0370d9d859cd12351e633db05ffc0db61e0d96d')
for k,n in [('owner','OWNER_139.txt'),('request','EXCEPTION_139.txt'),('independent_review','REVIEW06.txt')]:
 assert h((doc/n).read_bytes())==grant[k]
auth=(json.dumps(grant,sort_keys=True,separators=(',',':'))+'\n').encode()
files={'authority.json':auth,'exception30/FILES.tsv':(d/'FILES.tsv').read_bytes()}
assert h(files['exception30/FILES.tsv'])==grant['implementation']
for row in files['exception30/FILES.tsv'].decode().splitlines():
 key,n=row.split('\t')
 b=(d/n).read_bytes()
 assert h(b)==key and Path(n).name==n
 files['exception30/'+n]=b
prior=Path('cl131_post_seed2_tools/phase_b/ssh_log/10093_10.4.42.241/stdout.txt').read_bytes()
assert h(prior)=='9a71633e24f3529d34d8d8780b76af47191c47facff7211a08388a19badd4819'
pins='\n'.join(prior.decode().splitlines()[6:13])
a=(t/'admit06.sh').read_text()
s=a[:a.index('for d in')]+"""umask 077
set -Co pipefail
for d in MT_CL1330_06 cl1286_mtr06_gpu0.CL1330;do test ! -e "$d" && test ! -L "$d";done
sha256sum --quiet -c - <<'PINS'
"""+pins+"""
PINS
test "$(df --output=avail -B1 . | tail -1)" -gt 1073741824
test "$(df --output=iavail . | tail -1)" -gt 40
test "$(ulimit -n)" -ge 64
test "$(id -u)" = 1000090
date -Is
"""+a[a.index('/usr/bin/python3'):a.index('\nPY\n')]+"""
if a+sum(banks.values())-94*2**30<4*2**30:raise SystemExit('DEFER: memory')
if os.getloadavg()[0]>=len(os.sched_getaffinity(0)):raise SystemExit('DEFER: load')
PY
mkdir -m700 MT_CL1330_06
cd MT_CL1330_06
mkdir -m700 exception30
/usr/bin/python3 -IBS - <<'INSTALL'
import os
from pathlib import Path
files="""+repr(files)+"""
for name,raw in files.items():
 with Path(name).open('xb') as f:
  f.write(raw);f.flush();os.fsync(f.fileno())
 Path(name).chmod(0o400)
INSTALL
sha256sum --quiet -c - <<'PINNED'
"""+''.join(h(v)+'  '+n+'\n' for n,v in files.items())+"""PINNED
sha256sum authority.json exception30/FILES.tsv
"""
job=f"""set -uC
umask 077
exec >receipt 2>errors
trap 'rc=$?; echo "$rc" >EXIT' EXIT
date -Is
env -i PATH=/usr/bin:/bin HOME=/home/thsxw LC_ALL=C.UTF-8 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES='' nice -n 19 ionice -c3 /home/thsxw/cl870_mtr_5090_short/venv/bin/python -IB exception30/dispatch.py 06 {grant['implementation']} {h(auth)}
exit $?"""
s+='tmux new-session -d -s MT_CL1330_06 -c "$PWD" /bin/bash --noprofile --norc -c '+shlex.quote(job)+'\necho DISPATCHED\ndate -Is\n'
(t/'issue06.sh').open('xb').write(s.encode())
print(h(auth),h(s.encode()))
