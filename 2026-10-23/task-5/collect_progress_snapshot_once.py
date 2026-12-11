import hashlib
import json
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path


BASE = Path(r"D:\Codex\2026-10-23\task-5\task_D_batch6_recovery_approval_final_v0_2")
EVIDENCE = BASE / "execution_01"
STAMP = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
OUT = EVIDENCE / ("progress_snapshot_" + STAMP)
OUT.mkdir(exist_ok=False)

SSH = [
    "ssh",
    "-i", r"C:\Users\12254\.ssh\id_ed25519",
    "-o", "BatchMode=yes",
    "-o", "StrictHostKeyChecking=yes",
    "-o", r"UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts",
    "-o", "HostKeyAlgorithms=ssh-ed25519",
    "-o", "ConnectTimeout=15",
    "thsxw@10.4.42.243",
]

REMOTE = r'''
import hashlib,json,os,re,shutil,sqlite3,subprocess,time
from pathlib import Path

P=Path('/mnt/disk1/thsxw/unitraj_av2_v1')
DEP=P/'code/task_D_batch6_recovery_v0_5'
RUN=P/'runtime/task_D_batch6_recovery_v0_5_attempt1'
LOG=DEP/'approval/execution'
PLAN='9aa4e119498d86e66e563727007f23d3bb5a4cb82be873153ca4a5e6071c3ffd'

def readj(p):
 try:return json.loads(p.read_text())
 except FileNotFoundError:return None

def sha(p):
 if not p.is_file():return None
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()

def proc_ident(pid):
 p=Path('/proc')/str(pid)
 try:
  raw=(p/'stat').read_text();fields=raw.rsplit(')',1)[1].split()
  d={'pid':pid,'state':fields[0],'ppid':int(fields[1]),'pgid':int(fields[2]),'sid':int(fields[3]),'tty_nr':int(fields[4]),'start_ticks':int(fields[19])}
  for n in ('cwd','fd/0','fd/1','fd/2'):
   try:d[n]=os.readlink(p/n)
   except Exception as ex:d[n]='UNREADABLE:'+type(ex).__name__
  try:d['cmdline']=(p/'cmdline').read_bytes().replace(b'\0',b' ').decode('utf-8','replace').strip()
  except Exception as ex:d['cmdline']='UNREADABLE:'+type(ex).__name__
  return d
 except FileNotFoundError:return {'pid':pid,'state':'ABSENT'}
 except Exception as ex:return {'pid':pid,'state':'UNREADABLE','error':type(ex).__name__+': '+str(ex)}

def selected_scalars(obj):
 wanted=('scene','recording','target','ego','sdc','missing','unexpected','duplicate','unmapped','exit_code','status','committed_bytes','actual_bytes','elapsed','duration','start_ns','finish_ns')
 out={}
 def walk(x,path=''):
  if isinstance(x,dict):
   for k,v in x.items():
    q=(path+'.'+k).strip('.')
    if not isinstance(v,(dict,list)) and any(w in k.lower() for w in wanted):out[q]=v
    elif isinstance(v,dict):walk(v,q)
  # Lists are deliberately not walked: no bulk identity output in a progress probe.
 walk(obj)
 return out

nv=subprocess.run(['nvidia-smi'],capture_output=True,text=True)
server_date=subprocess.run(['date','--iso-8601=ns'],capture_output=True,text=True)

cfg=readj(P/'configs/task_C_cross_stage_ledger_v1_0/production.json')
con=sqlite3.connect(Path(cfg['ledger_path']).as_uri()+'?mode=ro',uri=True)
con.row_factory=sqlite3.Row
try:
 con.execute('PRAGMA query_only=ON');con.execute('BEGIN')
 reservations=[dict(x) for x in con.execute('SELECT * FROM reservations ORDER BY rowid')]
 counts={t:con.execute('SELECT COUNT(*) FROM '+t).fetchone()[0] for t in ('reservations','artifacts','events','budgets','metadata')}
finally:con.close()

batch_dirs=[]
for i in range(6,21):
 bid='train-s02-batch-%04d'%i;b=RUN/bid
 if not b.exists():continue
 accepted=readj(b/'ACCEPTED_BATCH.json')
 autobot=readj(b/'autobot.result.json')
 dispatch=readj(b/'dispatch.result.json')
 recovered=readj(b/'recovered_index.result.json')
 rec={'batch_id':bid,'accepted':accepted,'accepted_sha256':sha(b/'ACCEPTED_BATCH.json'),'admission':readj(b/'admission.json'),
      'dispatch_exit':readj(b/'dispatch.exit.json'),'e_exit':readj(b/'e_native.exit.json'),
      'dispatch_summary':selected_scalars(dispatch) if dispatch else None,
      'recovered_index_summary':selected_scalars(recovered) if recovered else None,
      'autobot_summary':selected_scalars(autobot) if autobot else None,
      'autobot_sha256':sha(b/'autobot.result.json')}
 batch_dirs.append(rec)

accepted_ids=[x['batch_id'] for x in batch_dirs if x['accepted'] and x['accepted'].get('status')=='PASS']
current=None
for x in batch_dirs:
 if x['batch_id'] not in accepted_ids:current=x['batch_id'];break
if current is None and batch_dirs:current=batch_dirs[-1]['batch_id'] if batch_dirs[-1]['batch_id'] not in accepted_ids else None

def belongs(r,bid):return bid and bid in str(r.get('task_id',''))
current_rows=[r for r in reservations if belongs(r,current)]
registered=[r for r in current_rows if r.get('component')=='registered_scenes']
runtimes=[r for r in current_rows if r.get('component')=='recording-runtime-v1.10']
current_progress={
 'batch_id':current,
 'registered_scenes_committed_recordings':sum(r['state']=='COMMITTED' for r in registered),
 'registered_scenes_active':[{k:r[k] for k in ('token','task_id','state','reserved_bytes','actual_written_bytes','output_root','updated_unix_ns')} for r in registered if r['state'] in ('ACTIVE','HELD')],
 'runtime_active':[{k:r[k] for k in ('token','task_id','state','reserved_bytes','actual_written_bytes','output_root','updated_unix_ns')} for r in runtimes if r['state'] in ('ACTIVE','HELD')],
 'all_current_state_counts':{s:sum(r['state']==s for r in current_rows) for s in sorted({r['state'] for r in current_rows})},
}

unsettled=[{k:r[k] for k in ('token','task_id','component','stage','state','reserved_bytes','actual_written_bytes','output_root','updated_unix_ns')} for r in reservations if r['state'] in ('ACTIVE','HELD')]

launch=readj(LOG/'CONTROLLER_LAUNCH.json')
sup_saved=readj(LOG/'SUPERVISOR_IDENTITY.json')
controller_pid=launch['identity']['pid'] if launch else 1423827
supervisor_pid=sup_saved['pid'] if sup_saved else 1423826
allstat={}
for q in Path('/proc').iterdir():
 if not q.name.isdigit():continue
 try:
  f=(q/'stat').read_text().rsplit(')',1)[1].split();allstat[int(q.name)]=int(f[1])
 except Exception:pass
tree=set([controller_pid,supervisor_pid])
changed=True
while changed:
 changed=False
 for pid,ppid in allstat.items():
  if ppid in tree and pid not in tree:tree.add(pid);changed=True
process_tree=[proc_ident(pid) for pid in sorted(tree)]

small_files={}
for p in [LOG/'SUPERVISOR_IDENTITY.json',LOG/'CONTROLLER_LAUNCH.json',LOG/'CONTROLLER_EXIT.json',RUN/'FAILED.json',RUN/'FINAL.json']:
 small_files[str(p)]={'exists':p.exists(),'sha256':sha(p),'bytes':p.stat().st_size if p.exists() else None,'json':readj(p)}

doc={
 'server_time_ns':time.time_ns(),'server_date':server_date.stdout.strip(),'server_date_exit':server_date.returncode,
 'nvidia':{'exit':nv.returncode,'stdout':nv.stdout,'stderr':nv.stderr},
 'plan_sha256':PLAN,'run_root':str(RUN),'deploy_root':str(DEP),
 'batch_states':batch_dirs,'accepted_batch_ids':accepted_ids,'current_progress':current_progress,
 'process_tree':process_tree,'controller_saved_identity':launch['identity'] if launch else None,'supervisor_saved_identity':sup_saved,
 'controller_exit':readj(LOG/'CONTROLLER_EXIT.json'),'failed':readj(RUN/'FAILED.json'),'final':readj(RUN/'FINAL.json'),
 'unsettled':unsettled,'ledger_counts':counts,'free_bytes':shutil.disk_usage(P).free,
 'small_files':small_files,
}
print(json.dumps(doc,sort_keys=True),flush=True)
'''


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


started_ns = time.time_ns()
stdout_path = OUT / "raw.stdout.json"
stderr_path = OUT / "raw.stderr.txt"
with stdout_path.open("xb") as out, stderr_path.open("xb") as err:
    process = subprocess.Popen(
        SSH + ["env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= /usr/bin/python3 -B -"],
        stdin=subprocess.PIPE,
        stdout=out,
        stderr=err,
    )
    process.communicate(REMOTE.encode("utf-8"))
    rc = process.returncode
finished_ns = time.time_ns()

query = {
    "local_started_ns": started_ns,
    "local_finished_ns": finished_ns,
    "local_started_utc": datetime.fromtimestamp(started_ns / 1e9, timezone.utc).isoformat(),
    "local_finished_utc": datetime.fromtimestamp(finished_ns / 1e9, timezone.utc).isoformat(),
    "exit_code": rc,
    "remote_body_sha256": hashlib.sha256(REMOTE.encode("utf-8")).hexdigest(),
}
(OUT / "QUERY_EXIT.json").write_text(json.dumps(query, indent=2, sort_keys=True), encoding="utf-8")
if rc == 0:
    parsed = json.loads(stdout_path.read_text(encoding="utf-8"))
    (OUT / "SNAPSHOT.json").write_text(json.dumps(parsed, indent=2, sort_keys=True), encoding="utf-8")

launch_source = BASE / "execute_authorized_once.py"
evidence = {
    "launch_source_path": str(launch_source),
    "launch_source_sha256": digest(launch_source),
    "nohup_command_used": False,
    "mechanism": {
        "supervisor": "Popen(... stdin=DEVNULL, stdout/stderr=files, start_new_session=True)",
        "controller": "Popen(... stdin=DEVNULL, stdout/stderr=files, start_new_session=True)",
    },
    "source_lines": {"supervisor_code": "290-306", "remote_launch": "352-366"},
}
(OUT / "LAUNCH_MECHANISM.json").write_text(json.dumps(evidence, indent=2, sort_keys=True), encoding="utf-8")

manifest = []
for p in sorted(OUT.iterdir()):
    if p.is_file() and p.name != "SHA256_MANIFEST.json":
        manifest.append({"path": p.name, "bytes": p.stat().st_size, "sha256": digest(p)})
(OUT / "SHA256_MANIFEST.json").write_text(json.dumps(manifest, indent=2, sort_keys=True), encoding="utf-8")
print(json.dumps({"output": str(OUT), "exit_code": rc, "files": manifest}, ensure_ascii=False, indent=2))
raise SystemExit(rc)
