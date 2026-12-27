set -euC
umask 077
date -Is
test "$(id -u)" = 1000090
test "$(hostname)" = newslab-server-241
cd /home/thsxw/mtr_formal_241/mt_cl1308_a02
test "$(pwd -P)" = /home/thsxw/mtr_formal_241/mt_cl1308_a02
test "$(cat p08.exit)" = 0
test "$(tail -1 p08.receipt)" = 'CLOSED 0521ef5a1f88067ace4a46170a9712bf2714ac10e45ba1a9af4d6bc8939c671e'
test "$(sha256sum 20261008_predict/CLOSED.json|cut -c1-64)" = 0521ef5a1f88067ace4a46170a9712bf2714ac10e45ba1a9af4d6bc8939c671e
test "$(sha256sum downstream/FILES.tsv|cut -c1-64)" = 49b326e92f26eac1f89745b1a117ce8c0f844988b774b79fd9bdf82bc614189a
for f in TRAINING_HOLD HOLD.json PRECHECK.json 20261008_predict/HOLD.json 20261008_pair 20261008_pair.grant.json c08.receipt c08.errors c08.exit;do
if test -e "$f" || test -L "$f";then exit 45;fi
done
if tmux has-session -t '=MT_CL1308_a02_c08' 2>/dev/null;then exit 46;fi
test "$(ulimit -n)" -ge 128
test "$(df --output=iavail .|tail -1)" -gt 100
/usr/bin/python3 -IBS - <<'INSTALL'
import os,time
from pathlib import Path
import subprocess
def live_cpu(rows,capacity):
 columns=rows[1].split()
 data=[list(map(int,row.split())) for row in rows[3:]]
 assert len(data)==3 and all(len(row)==len(columns) for row in data)
 def total(name):return sum(row[columns.index(name)] for row in data)
 # id excludes wait and steal. Use the interval, not the first (cumulative) line.
 print('admission_cpu',capacity,'load1',os.getloadavg()[0], 'interval_sums_id_wa_si_so_bi_bo',*[total(k) for k in ('id','wa','si','so','bi','bo')],flush=True)
 if capacity*total('id')<2*100*len(data):raise SystemExit('defer:current idle')
 if all(row[columns.index('si')]+row[columns.index('so')]>0 for row in data):raise SystemExit('defer:active swapping')
rows=subprocess.check_output(['/usr/bin/vmstat','-n','1','4'],text=True,env=dict(LC_ALL='C',PATH='/usr/bin:/bin'),timeout=12).splitlines()
live_cpu(rows,len(os.sched_getaffinity(0)))
files={'20261008_pair.grant.json': b'{"boot":"a11acd87-d3ec-4314-b818-3d5377592b66","capacity":"b1a96dd6296962b24acbe59f582f286b57ae709b333c860d1358f19963291c09","cpu_io_ok":true,"credit_anon":true,"duration_ns":2280000000000,"expires_ns":1797782340000000000,"free_bytes":1073741824,"heading":"c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3","host":"newslab-server-241","immutable":"501b7f2756615260602b5f3ce6c2a470fb76e642c3ce1b3c1b14718a7a167251","isolation":"a09547b06d02660598f549d6be06f9ba598d8086df5768bd413d351b2ade242e","k6_tick":31464776,"library_review":"2286f76a7fbb927fe93d7167584e7403f9c6cf87e80688f885ed2d065bb52080","memory_bytes":8589934592,"model":null,"origin":"02227db63cf43b7e63c531eb980db853b00b037a73027230b9d68964313f7204","owner":"0fe9408e64ff68268d8d6cb8ed45b0302308924be71086bda0186245a138486b","prediction_close":"0521ef5a1f88067ace4a46170a9712bf2714ac10e45ba1a9af4d6bc8939c671e","previous_close":"0521ef5a1f88067ace4a46170a9712bf2714ac10e45ba1a9af4d6bc8939c671e","previous_stage":"p08","priority_clear":true,"priority_sha":null,"recovery":"b3dc6f1052f93c67a136fe84ff031002f55fb049821f336581f79d752254e3d7","resource_proof":"b1a96dd6296962b24acbe59f582f286b57ae709b333c860d1358f19963291c09","review":"PASS","review_receipt":"55f6926aae98151125b14f079f25c19e547237a8b0c17c65f973268270de77ac","review_sha":"ed807e0faca9363215ad82027638969c67579322f48e9d33c5984ee07566bf00","role":"pair","run":"MT-CL1308-a02","schedule":"26721788fdd340de0a22f3f48a265f41dfd369f89fc65feb87ecd57fc39f1e07","science":"5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a","seed":20261008,"sharing":"078a92eb40468cede1318855dbf75a6d752f25d52586754dd71891079aee3561","source":"49b326e92f26eac1f89745b1a117ce8c0f844988b774b79fd9bdf82bc614189a","start":"c8cb28e252711c7d0fbda3fe01f34c220f32df001b68e07fe6a3d54d76c5239c"}\n'}
for n,b in files.items():
 with Path(n).open('xb') as f:
  f.write(b);f.flush();os.fsync(f.fileno());os.fchmod(f.fileno(),0o400)
fd=os.open('.',os.O_DIRECTORY|os.O_RDONLY);os.fsync(fd);os.close(fd)
INSTALL
sha256sum --quiet -c - <<'CHECK'
4ec7e3e8f6ecd509fa977984e19d45e43c7a86d9aa0d1cb3c8c77a388a72b248  20261008_pair.grant.json
CHECK
sha256sum downstream/FILES.tsv 20261008_pair.grant.json
tmux new-session -d -s MT_CL1308_a02_c08 -c "$PWD" /bin/bash --noprofile --norc -c 'set -uC
umask 077
exec >c08.receipt 2>c08.errors
trap '"'"'rc=$?; echo "$rc" >c08.exit'"'"' EXIT
date -Is
env -i PATH=/usr/bin:/bin HOME=/home/thsxw LC_ALL=C.UTF-8 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES='"'"''"'"' nice -n 19 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB -c '"'"'import sys,os,hashlib,traceback
from pathlib import Path
try:
 root=Path('"'"'"'"'"'"'"'"'/home/thsxw/mtr_formal_241/mt_cl1308_a02/downstream'"'"'"'"'"'"'"'"')
 assert Path.cwd()==root.parent
 assert hashlib.sha256((root/'"'"'"'"'"'"'"'"'parent_entry.py'"'"'"'"'"'"'"'"').read_bytes()).hexdigest()=='"'"'"'"'"'"'"'"'783b40e4b0881f67cf9180fb4d8661904159b909b48e9e27759003a344b1a5a8'"'"'"'"'"'"'"'"'
 sys.path.insert(0,str(root))
 import parent_entry
 print('"'"'"'"'"'"'"'"'BEGIN'"'"'"'"'"'"'"'"',flush=True)
 result=parent_entry.enter(*(20261008, '"'"'"'"'"'"'"'"'pair'"'"'"'"'"'"'"'"', '"'"'"'"'"'"'"'"'4ec7e3e8f6ecd509fa977984e19d45e43c7a86d9aa0d1cb3c8c77a388a72b248'"'"'"'"'"'"'"'"', '"'"'"'"'"'"'"'"'49b326e92f26eac1f89745b1a117ce8c0f844988b774b79fd9bdf82bc614189a'"'"'"'"'"'"'"'"'))
 print('"'"'"'"'"'"'"'"'QUEUED'"'"'"'"'"'"'"'"' if result=='"'"'"'"'"'"'"'"'queued'"'"'"'"'"'"'"'"' else '"'"'"'"'"'"'"'"'CLOSED '"'"'"'"'"'"'"'"'+result,flush=True)
except BaseException as e:
 print('"'"'"'"'"'"'"'"'HOLD'"'"'"'"'"'"'"'"',type(e).__name__,[(Path(f.filename).name,f.lineno) for f in traceback.extract_tb(e.__traceback__) if Path(f.filename).parent.name in ('"'"'"'"'"'"'"'"'downstream'"'"'"'"'"'"'"'"','"'"'"'"'"'"'"'"'code'"'"'"'"'"'"'"'"')][-6:],flush=True)
 sys.exit(1)
'"'"'
exit $?'
echo PARENT_SUBMITTED
date -Is
