"""Original MT-CL1308-a02 06 only. Prepare command offline. No remote API."""
from pathlib import Path
import json,sys,hashlib,datetime,shlex,os
w=Path(__file__).resolve().parent
t=w.parent;a=t.parent;top=a.parents[1]
r=t/'review7'; app=r/'code'; rev=top/'cl1330_keyan10'
log=top/'cl131_post_seed2_tools/phase_b/ssh_log'
def sha(b):return hashlib.sha256(b).hexdigest()
def pack(obj):return (json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def check(p,h):
 if sha(p.read_bytes())!=h:raise ValueError(p.name)
 return h
def write(n,b):
 with (w/n).open('xb') as f:f.write(b)
 print(n,sha(b))
source=check(app/'FILES.tsv','49b326e92f26eac1f89745b1a117ce8c0f844988b774b79fd9bdf82bc614189a')
check(r/'bind_parent.py','1186ad052c4ee257f9049d996e6677b3b982c7101c0b854ab0fad5ba9dbaa122')
sys.path.insert(0,str(r))
import bind_parent as bp
priority=check(rev/'mt/PRIORITY7.txt','ed807e0faca9363215ad82027638969c67579322f48e9d33c5984ee07566bf00')
proof=check(rev/'records/rev7.txt','55f6926aae98151125b14f079f25c19e547237a8b0c17c65f973268270de77ac')
libs=check(rev/'mt/TRAIN_REVIEW.txt','2286f76a7fbb927fe93d7167584e7403f9c6cf87e80688f885ed2d065bb52080')
check(w/'libraries.json','281ce751432e04e624db21d6c22a4deb477618770af5faca59c2de240375f209')
check(w/'sidecars.json','9841a8e881fdd4dec78fbf98887d8d26d0c8c0e42267331e4f7310f9310d14f9')
check(t/'files06.json','47f251bb0421534c677dcf2862e1465f3d1332240d698c015e0768fd78de554f')
heading=check(a/'mtr_dev_input_20261212/package_r1/label_free_entry/real_window/mtr_source_readback/bound_source/unitraj/datasets/base_dataset.py','c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3')
def logged(n,h):return check(log/(str(n)+'_10.4.42.241/stdout.txt'),h)
capacity=logged(10103,'cf0584e01a1721ecd01c49cc4890be155c29897f2180b6eafd31447608c8afd2')
isolation=logged(10096,'a09547b06d02660598f549d6be06f9ba598d8086df5768bd413d351b2ade242e')
immutable=logged(10087,'501b7f2756615260602b5f3ce6c2a470fb76e642c3ce1b3c1b14718a7a167251')
def epoch(s):return int(datetime.datetime.fromisoformat('2026-12-20T'+s+':00+08:00').timestamp())*10**9
seed=20261006
m=dict(uuid=bp.GPU,pyvenv_sha256=bp.VENV,libraries=json.loads((w/'libraries.json').read_bytes()),sidecar=json.loads((w/'sidecars.json').read_bytes())[str(seed)],files=json.loads((t/'files06.json').read_bytes()))
shared=dict(run=bp.RUN,seed=seed,expires_ns=epoch('17:40'),boot='a11acd87-d3ec-4314-b818-3d5377592b66',k6_tick=31464776,credit_anon=True,priority_clear=True,cpu_io_ok=True,resource_proof=capacity)
p=pack(dict(**shared,gpu=bp.GPU,priority_proof=priority,mode='group_idle',peak_mib=None,margin_mib=None,exclusive=False,hp07_clear=True,wfo_clear=True,host_bytes=8*2**30,from_ns=epoch('11:40'),duration_ns=3600*10**9))
g=pack(dict(**shared,role='predict',host='newslab-server-241',owner='0fe9408e64ff68268d8d6cb8ed45b0302308924be71086bda0186245a138486b',
 recovery='b3dc6f1052f93c67a136fe84ff031002f55fb049821f336581f79d752254e3d7',science='5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a',source=source,
 origin='02227db63cf43b7e63c531eb980db853b00b037a73027230b9d68964313f7204',start='c8cb28e252711c7d0fbda3fe01f34c220f32df001b68e07fe6a3d54d76c5239c',
 priority_sha=sha(p),prediction_close=None,review='PASS',review_sha=priority,review_receipt=proof,library_review=libs,
 immutable=immutable,isolation=isolation,capacity=capacity,heading=heading,free_bytes=2**30,memory_bytes=8*2**30,model=m))
args=bp.arguments(seed,'predict',source,sha(g),g,priority_bytes=p)
files={'downstream/FILES.tsv':(app/'FILES.tsv').read_bytes(),'20261006_predict.grant.json':g,'20261006.GPU0.priority.json':p}
for line in (app/'FILES.tsv').read_text().splitlines():
 h,n=line.split('\t');check(app/n,h)
 files['downstream/'+n]=(app/n).read_bytes()
assert len(files)==33
entry="""import sys,os,hashlib,traceback
from pathlib import Path
try:
 root=Path('/home/thsxw/mtr_formal_241/mt_cl1308_a02/downstream')
 assert Path.cwd()==root.parent
 assert hashlib.sha256((root/'parent_entry.py').read_bytes()).hexdigest()=='783b40e4b0881f67cf9180fb4d8661904159b909b48e9e27759003a344b1a5a8'
 sys.path.insert(0,str(root))
 import parent_entry
 print('BEGIN',flush=True)
 result=parent_entry.enter(*ARGS)
 print('QUEUED' if result=='queued' else 'CLOSED '+result,flush=True)
except BaseException as e:
 print('HOLD',type(e).__name__,[(Path(f.filename).name,f.lineno) for f in traceback.extract_tb(e.__traceback__) if Path(f.filename).parent.name in ('downstream','code')][-6:],flush=True)
 sys.exit(1)
""".replace('*ARGS','*'+repr(args))
compile(entry,'<pc-entry>','exec')
job="""set -uC
umask 077
exec >p06.receipt 2>p06.errors
trap 'rc=$?; echo "$rc" >p06.exit' EXIT
date -Is
env -i PATH=/usr/bin:/bin HOME=/home/thsxw LC_ALL=C.UTF-8 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES='' nice -n 19 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB -c """+shlex.quote(entry)+'\nexit $?'
cmd="""set -euC
umask 077
date -Is
test "$(id -u)" = 1000090
test "$(hostname)" = newslab-server-241
cd /home/thsxw/mtr_formal_241/mt_cl1308_a02
test "$(pwd -P)" = /home/thsxw/mtr_formal_241/mt_cl1308_a02
for f in downstream TRAINING_HOLD HOLD.json PRECHECK.json 20261006_predict 20261006_predict.grant.json 20261006.GPU0.priority.json p06.receipt p06.errors p06.exit;do
if test -e "$f" || test -L "$f";then exit 45;fi
done
if tmux has-session -t '=MT_CL1308_a02_p06' 2>/dev/null;then exit 46;fi
test "$(ulimit -n)" -ge 128
test "$(df --output=iavail .|tail -1)" -gt 100
/usr/bin/python3 -IBS - <<'INSTALL'
import os,time,hashlib
from pathlib import Path
if os.getloadavg()[0]>=len(os.sched_getaffinity(0)):raise SystemExit('defer:load')
files="""+repr(files)+"""
for n in ('downstream','downstream/cl131'):Path(n).mkdir(mode=0o700)
for n,b in files.items():
 with Path(n).open('xb') as f:
  f.write(b);f.flush();os.fsync(f.fileno());os.fchmod(f.fileno(),0o400)
for n in ('downstream/cl131','downstream'):Path(n).chmod(0o500)
for n in ('downstream/cl131','downstream','.'):
 fd=os.open(n,os.O_DIRECTORY|os.O_RDONLY);os.fsync(fd);os.close(fd)
INSTALL
sha256sum --quiet -c - <<'CHECK'
"""+''.join(sha(b)+'  '+n+'\n' for n,b in files.items())+"""CHECK
sha256sum downstream/FILES.tsv 20261006_predict.grant.json 20261006.GPU0.priority.json
tmux new-session -d -s MT_CL1308_a02_p06 -c "$PWD" /bin/bash --noprofile --norc -c """+shlex.quote(job)+"""
echo PARENT_SUBMITTED
date -Is
"""
write('priority06.json',p)
write('grant06.json',g)
write('issue06predict.sh',cmd.encode())
