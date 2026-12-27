import hashlib,json,subprocess,datetime,io,tarfile,shlex
from pathlib import Path
t=Path(__file__).resolve().parent
d=t/'exception30'
def sha(b):return hashlib.sha256(b).hexdigest()
def save(n,b):
 with (t/('issue07b.'+n)).open('xb') as f:f.write(b)
 print(n,sha(b))
def now():return datetime.datetime.now().astimezone().isoformat()
doc=Path('cl1330_keyan10/mt')
import sys,re
if len(sys.argv)!=2 or not re.fullmatch('[0-9a-f]{64}',sys.argv[1]) or sys.argv[1]=='d1281627ba286991ebe00ec132c6058b8341573e3774c5df2e80fac84aa27861':raise ValueError('review')
previous={'START':'bd9b695bc51e120324cf2c15dd631fe5e076ebb7310cd8583a7cf4194c914fbf','HOLD':'c6fa9d5b3e6a81eb934e23d0078de19ca9a4c88e8bb2cccbb26f9e82aeef7157','EXIT':'4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865'}
v=dict(run='MT139-CL1311-07-a01',scope='07B_SUPPLEMENT_ONLY',review='PASS',request='da8b85f01958faee072c379449c568f66dc5c9e2783393e134e87935e2bdb0b7',owner='9fd761610c2c28d8e87fc57782c889ccb3f9cf4c5e2a57808cb40ca762b3fe5c',implementation='4df89fbf1019afdd6fa0887955dd067ebcce7e2c3728854c6c77d184af891ee8',independent_review=sys.argv[1],attempt='07B',previous=previous,addendum='e598714a0e1989d9a1e8c5ee7f40eb5063e218aa7406c820d797a1b62bc98cba',owner07b='55f21567e54dff27e126c3c82848e677be3bf75c6fc360c2a0d0ee0e0e4ff2da')
for k,f in [('owner','OWNER_139.txt'),('request','EXCEPTION_139.txt'),('independent_review','REVIEW07B.txt'),('owner07b','OWNER07B.txt'),('addendum','ADDENDUM07.txt')]:
 if sha((doc/f).read_bytes())!=v[k]:raise ValueError(k)
auth=(json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode()
m=(d/'FILES.tsv').read_bytes()
if sha(m)!=v['implementation']:raise ValueError('source')
files={'authority.json':auth,'exception30/FILES.tsv':m}
for l in m.decode().splitlines():
 h,n=l.split('\t')
 raw=(d/n).read_bytes()
 if Path(n).name!=n or sha(raw)!=h:raise ValueError(n)
 files['exception30/'+n]=raw
buf=io.BytesIO()
with tarfile.open(fileobj=buf,mode='w') as tar:
 for n,raw in files.items():
  i=tarfile.TarInfo(n);i.mode=0o400;i.size=len(raw);tar.addfile(i,io.BytesIO(raw))
pins=''.join(sha(b)+'  '+n+'\n' for n,b in files.items())
old=(t.parent/'check139.out').read_bytes()
if sha(old)!='49f728aaff24bf968a61f43e42828899918b8f7632050f234aca55fabfce624e':raise ValueError('admin')
oldpins='\n'.join(old.decode().splitlines()[1:9])
job=f"""set -uC
umask 077
exec >receipt 2>errors
trap 'rc=$?; echo "$rc" >EXIT' EXIT
date -Is
env -i PATH=/usr/bin:/bin HOME=/home/thsxw LC_ALL=C.UTF-8 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES='' nice -n 19 ionice -c3 /var/tmp/thsxw_mtr_womd07_139_20261210/runtime/bin/python -IB exception30/dispatch.py 07B {v['implementation']} {sha(auth)}
exit $?"""
cmd=f"""set -euC
umask 077
test "$(hostname)" = newslab-server139
test "$(id -un)" = thsxw
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
r=MT139-CL1311-07-a01
for f in "$r.CL1323" "$r.CL1324/clearance.json" "$r.CL1324/reserved/issue08.once" "$r/COMMON_STOP" "$r.CL1330/SUPPLEMENT" "$r.CL1330/COMMON_STOP" "$r.CL1330_07B" MT_CL1330_07B MT139-CL1311-08-a01 /var/tmp/MT139-CL1311-08-a01 /mnt/wd/thsxw/MT139-CL1311-08-a01;do
test ! -e "$f" && test ! -L "$f" || exit 35
done
test "$(find "$r.CL1324/reserved" -mindepth 1 -maxdepth 1 -printf . | wc -c)" = 2
sha256sum --quiet -c - <<'OLD'
{oldpins}
{previous['START']}  MT139-CL1311-07-a01.CL1330/START
{previous['HOLD']}  MT139-CL1311-07-a01.CL1330/HOLD
{previous['EXIT']}  MT_CL1330_07/EXIT
OLD
test -x /var/tmp/thsxw_mtr_womd07_139_20261210/runtime/bin/python
test "$(awk '/^MemAvailable:/{{print $2}}' /proc/meminfo)" -gt 8388608
test "$(df --output=avail -B1 . | tail -1)" -gt 1073741824
mkdir -m700 MT_CL1330_07B
cd MT_CL1330_07B
mkdir -m700 exception30
tar --keep-old-files -xf -
sha256sum --quiet -c - <<'NEW'
{pins}NEW
date -Is
sha256sum exception30/FILES.tsv authority.json
tmux new-session -d -s MT_CL1330_07B -c "$PWD" /bin/bash --noprofile --norc -c {shlex.quote(job)}
echo DISPATCHED
"""
save('authority',auth)
save('command',json.dumps([now(),cmd,sha(buf.getvalue())]).encode())
r=subprocess.run(['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=18','-o','UpdateHostKeys=no','-o','ServerAliveInterval=15','thsxw@10.4.42.139',cmd],input=buf.getvalue(),capture_output=True,timeout=400)
save('out',r.stdout);save('err',r.stderr);save('status',json.dumps([now(),r.returncode]).encode())
print(r.returncode,r.stdout.decode(),r.stderr.decode()[:180])
