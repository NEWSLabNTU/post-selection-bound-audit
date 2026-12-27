"""Offline builder only. Emit a single installation for one reviewed slot."""
from pathlib import Path
import hashlib,sys,json,shlex,re
w=Path(__file__).resolve().parent
mt=w.parents[3]/'cl1330_keyan10/mt'
def sha(b):return hashlib.sha256(b).hexdigest()
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
NAMES='bound budget30 build06 construct instrument outer30 session30 targetrow terminal07 sharing30'.split()
def package():
    return {n+'.py':(w/(n+'.py')).read_bytes() for n in NAMES}
def job(seed,order):
    root='/home/thsxw/MT_CL1330_TRACE_'+seed
    if seed=='06':
        cwd='/home/thsxw/mtr_formal_241/throughput06_20261206'
        py='/home/thsxw/cl870_mtr_5090_short/venv/bin/python -B -u'
        gpu='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
        extra=''
    else:
        cwd='/var/tmp/thsxw_mtr_womd07_139_20261210'
        py=cwd+'/runtime/bin/python -B -s -u'
        gpu='GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6'
        extra=f'PYTHONNOUSERSITE=1 PYTHONPATH={cwd}/shared/code/derived:{cwd}/shared/repos/MetaDrive:{cwd}/shared/repos/ScenarioNet'
    return f'''set -eCu
umask 077
ulimit -c 0
D={root}
cd "$D"
test "$(pwd -P)" = "$D"
finish(){{
  rc=$?
  trap - EXIT
  /usr/bin/python3 -IBS - "$D" "$rc" <<'RC'
import os,sys
from pathlib import Path
d=Path(sys.argv[1])
with (d/'.pending_EXIT').open('xb') as f:
 f.write((sys.argv[2]+'\\n').encode());f.flush();os.fchmod(f.fileno(),0o400);os.fsync(f.fileno())
os.link(d/'.pending_EXIT',d/'EXIT')
fd=os.open(d,os.O_RDONLY|os.O_DIRECTORY);os.fsync(fd);os.close(fd)
RC
  exit "$rc"
}}
trap finish EXIT
sha256sum --quiet -c checksums
mkdir -m 700 cache cuda torch tmp mpl
cd {cwd}
exec </dev/null
env -i HOME=/home/thsxw PATH=/usr/bin:/bin USER=thsxw LOGNAME=thsxw LC_ALL=C.UTF-8 {extra} CUDA_VISIBLE_DEVICES={gpu} CUDA_DEVICE_ORDER=PCI_BUS_ID CUBLAS_WORKSPACE_CONFIG=:4096:8 PYTHONHASHSEED=202610{seed} PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_CACHE_PATH="$D/cuda" TORCH_HOME="$D/torch" TMPDIR="$D/tmp" MPLCONFIGDIR="$D/mpl" XDG_CACHE_HOME="$D/cache" {py} "$D/outer30.py" {seed} {order} > /dev/null 2>&1
'''
def make(seed,docs,approved,slot,start,end,duration,slot_bytes):
    assert seed=='06' and sha(slot_bytes)==slot
    assert seed in ('06','07') and 0<start<end and duration>0 and start+duration<=end
    assert re.fullmatch('[0-9a-f]{64}',slot)
    src=package()
    src['FILES']=enc({k:sha(v) for k,v in src.items()})
    assert sha(src['FILES'])==approved
    o=dict(seed=seed,kind='CL1330_TRACE_ONLY',slot_clear=True,slot_proof=slot,from_ns=start,until_ns=end,reserve_ns=duration,package=approved)
    assert set(docs)=={'request','owner','handoff','review'}
    for n,b in docs.items():
        o[n]=sha(b);src[n]=b
    src['slot']=slot_bytes
    src['order']=enc(o)
    src['job.sh']=job(seed,sha(src['order'])).encode()
    src['checksums']=''.join(sha(v)+'  '+n+'\n' for n,v in src.items()).encode()
    host='newslab-server-241' if seed=='06' else 'newslab-server139'
    name='MT_CL1330_TRACE_'+seed
    shell=f'''set -eu
umask 077
test "$(hostname)" = {host}
test "$(id -u)" = 1000090
test "$(id -un)" = thsxw
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
if tmux has-session -t '={name}' 2>/dev/null;then exit 46;fi
mkdir -m 700 {name}
cd {name}
/usr/bin/python3 -IBS - <<'INSTALL'
import os
from pathlib import Path
for n,v in {src!r}.items():
 with Path(n).open('xb') as f:
  f.write(v);f.flush();os.fchmod(f.fileno(),0o400);os.fsync(f.fileno())
fd=os.open('.',os.O_RDONLY|os.O_DIRECTORY);os.fsync(fd);os.close(fd)
INSTALL
test "$(sha256sum checksums|cut -c1-64)" = {sha(src['checksums'])}
sha256sum --quiet -c checksums
sha256sum FILES order job.sh
tmux new-session -d -s {name} -c "$PWD" /bin/bash --noprofile --norc "$PWD/job.sh"
echo SUBMITTED
date -Is
'''
    return shell.encode(),src
if __name__=='__main__':
    seed,approved,review,review_sha,slot,start,end,seconds,slot_path=sys.argv[1:]
    docs={k:(mt/n).read_bytes() for k,n in [('request','DECISION_07B.md'),('owner','OWNER08P_r2.txt'),('handoff','DIAG07_HANDOFF.md')]}
    docs['review']=Path(review).read_bytes()
    assert sha(docs['review'])==review_sha
    for k in ('owner','request','handoff'):assert sha(docs[k]) in (w/('outer30.py' if k=='handoff' else 'bound.py')).read_text()
    script,files=make(seed,docs,approved,slot,int(start),int(end),int(seconds)*10**9,Path(slot_path).read_bytes())
    with (w/('trace'+seed+'.sh')).open('xb') as f:f.write(script)
    print('script',sha(script),'order',sha(files['order']),'package',approved)

