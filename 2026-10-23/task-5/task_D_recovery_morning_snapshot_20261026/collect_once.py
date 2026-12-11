"""One read-only SSH snapshot; writes evidence only in this local directory."""
import base64
import hashlib
import json
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "evidence"
SSH = ["ssh", "-i", r"C:\Users\12254\.ssh\id_ed25519",
       "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes",
       "-o", r"UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts",
       "-o", "HostKeyAlgorithms=ssh-ed25519", "-o", "ConnectTimeout=15",
       "thsxw@10.4.42.243"]
REMOTE = r'''
import base64,hashlib,json,os,shutil,sqlite3,subprocess,time
from pathlib import Path
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1')
DEP=P/'code/task_D_batch6_recovery_v0_5'
RUN=P/'runtime/task_D_batch6_recovery_v0_5_attempt1'
LOG=DEP/'approval/execution'
PLAN='9aa4e119498d86e66e563727007f23d3bb5a4cb82be873153ca4a5e6071c3ffd'
files={}; gaps=[]
def capture(p):
 p=Path(p);key=str(p)
 if key in files:
  v=files[key]
  return json.loads(base64.b64decode(v['base64'])) if v.get('base64') is not None and p.suffix=='.json' else None
 try:
  st=p.stat()
  if not p.is_file():return None
  if st.st_size>25000000:
   files[key]={'status':'OVER_CAPTURE_LIMIT','bytes':st.st_size};gaps.append(key+': over 25 MB small-evidence limit');return None
  b=p.read_bytes();post=p.stat()
  files[key]={'status':'CAPTURED','bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),
   'mtime_ns_before':st.st_mtime_ns,'mtime_ns_after':post.st_mtime_ns,
   'stable_stat':(st.st_size,st.st_mtime_ns)==(post.st_size,post.st_mtime_ns),
   'base64':base64.b64encode(b).decode()}
  if p.suffix=='.json':return json.loads(b)
 except FileNotFoundError:files[key]={'status':'ABSENT'}
 except Exception as e:
  files[key]={'status':'ERROR','error':repr(e)};gaps.append(key+': '+repr(e))
 return None
def logtail(p):
 try:
  st=p.stat()
  with p.open('rb') as f:f.seek(max(0,st.st_size-65536));b=f.read()
  return {'path':str(p),'bytes':st.st_size,'mtime_ns':st.st_mtime_ns,'tail':b.decode('utf-8','replace'),'tail_sha256':hashlib.sha256(b).hexdigest(),'complete':st.st_size<=65536}
 except FileNotFoundError:return {'path':str(p),'status':'ABSENT'}
 except Exception as e:return {'path':str(p),'error':repr(e)}
def ident(pid,ticks):
 q=Path('/proc')/str(pid)
 try:a=(q/'stat').read_text().rsplit(')',1)[1].split()
 except FileNotFoundError:return {'pid':pid,'expected_start_ticks':ticks,'identity_status':'ABSENT'}
 except Exception as e:return {'pid':pid,'expected_start_ticks':ticks,'identity_status':'UNKNOWN','error':repr(e)}
 d={'pid':pid,'expected_start_ticks':ticks,'start_ticks':int(a[19]),'state':a[0],'ppid':int(a[1]),'pgid':int(a[2]),'sid':int(a[3]),'tty_nr':int(a[4])}
 d['identity_status']='MATCH' if d['start_ticks']==ticks else 'REUSED_NOT_ORIGINAL'
 if d['identity_status']=='MATCH':
  for f in ('fd/0','fd/1','fd/2'):
   try:d[f]=os.readlink(q/f)
   except Exception as e:d[f]=repr(e)
 return d
def elapsed(launch,ex):
 if launch and ex and launch.get('started_unix_ns') is not None and ex.get('finished_unix_ns') is not None:
  return (ex['finished_unix_ns']-launch['started_unix_ns'])/1e9
 return None
def listing(p):
 try:return [{'name':q.name,'is_dir':q.is_dir(),'bytes':q.stat().st_size,'mtime_ns':q.stat().st_mtime_ns} for q in sorted(p.iterdir())]
 except FileNotFoundError:return []
nv=subprocess.run(['nvidia-smi'],capture_output=True,text=True)
dt=subprocess.run(['date','--iso-8601=ns'],capture_output=True,text=True)
start_ns=time.time_ns()
plan=capture(DEP/'inputs/MACHINE_PLAN.json')
actual_plan=files[str(DEP/'inputs/MACHINE_PLAN.json')].get('sha256')
if actual_plan!=PLAN:raise RuntimeError('runtime plan hash differs')
roots={n:capture(RUN/n) for n in ('FINAL.json','FAILED.json','initial_forecast.json')}
launch=capture(LOG/'CONTROLLER_LAUNCH.json')
supervisor=capture(LOG/'SUPERVISOR_IDENTITY.json')
controller_exit=capture(LOG/'CONTROLLER_EXIT.json')
cfg=capture(P/'configs/task_C_cross_stage_ledger_v1_0/production.json')
con=sqlite3.connect(Path(cfg['ledger_path']).as_uri()+'?mode=ro',uri=True,timeout=15)
con.row_factory=sqlite3.Row
try:
 con.execute('PRAGMA query_only=ON');con.execute('BEGIN')
 reservations=[dict(r) for r in con.execute('SELECT * FROM reservations ORDER BY rowid')]
 artifacts=[dict(r) for r in con.execute('SELECT * FROM artifacts ORDER BY rowid')]
 counts={t:con.execute('SELECT COUNT(*) FROM '+t).fetchone()[0] for t in ('reservations','artifacts','events','budgets','metadata')}
 ledger_ns=time.time_ns()
finally:con.close()
unsettled=[r for r in reservations if r['state'] in ('ACTIVE','HELD')]
own=[r for r in reservations if str(RUN) in r['output_root']]
stages={s:{**b,'committed_artifact_bytes':sum(a['actual_allocated_bytes'] for a in artifacts if a['stage']==s),
 'unsettled_reserved_bytes':sum(r['reserved_bytes'] for r in unsettled if r['stage']==s),
 'inflight_unwritten_bytes':sum(max(0,r['reserved_bytes']-r['actual_written_bytes']) for r in unsettled if r['stage']==s)} for s,b in cfg['budgets'].items()}
batch_rows=[];tails=[]
for i in range(6,21):
 bid='train-s02-batch-%04d'%i;w=RUN/bid
 row={'batch_id':bid,'directory_exists':w.exists()}
 if not w.exists():
  row['observation']='NO_BATCH_DIRECTORY';batch_rows.append(row);continue
 objs={}
 for name in ('ACCEPTED_BATCH.json','admission.json','dispatch.launch.json','dispatch.exit.json','dispatch.result.json',
              'index_only.launch.json','index_only.exit.json','recovered_index.result.json','INDEX_VALIDATION_RECORD.json',
              'e_native.launch.json','e_native.exit.json','autobot.result.json','completion_forecast.json','post_conversion_forecast.json'):
  objs[name]=capture(w/name)
 ac=objs['ACCEPTED_BATCH.json'];sc=objs['dispatch.result.json'] or objs['recovered_index.result.json']
 model=objs['autobot.result.json'] or {};native=model.get('native_e_receipt',{});check=native.get('checker',{})
 capture(w/'autobot_sample/checker.stdout.json')
 capture(w/'autobot_sample/checker.stderr')
 refs={}
 for key in ('scene_receipt','autobot_receipt','manifest','index'):
  v=(ac or {}).get(key)
  if v and key in ('scene_receipt','autobot_receipt'):
   actual=files.get(v['path'],{}).get('sha256');refs[key]={'reference':v,'captured_sha256':actual,'matches':actual==v['sha256']}
 row.update(accepted_status=(ac or {}).get('status'),plan_sha256=(ac or {}).get('plan_sha256'),accepted_refs=refs,
  scene_receipt_status=(sc or {}).get('status'),recordings_in_receipt=len(sc['recordings']) if sc and isinstance(sc.get('recordings'),list) else None,
  scene_costs_count=len(sc['scene_costs']) if sc and isinstance(sc.get('scene_costs'),list) else None,
  scene_identity_check=check.get('cheap_identity_check'),
  dispatch_exit=objs['dispatch.exit.json'],index_only_exit=objs['index_only.exit.json'],gate_exit=objs['e_native.exit.json'],
  conversion_or_index_seconds=elapsed(objs['dispatch.launch.json'] or objs['index_only.launch.json'],objs['dispatch.exit.json'] or objs['index_only.exit.json']),
  gate_seconds=elapsed(objs['e_native.launch.json'],objs['e_native.exit.json']),checker_returncode=native.get('checker_returncode'),
  target_counts={k:check.get(k) for k in ('targets_expected','targets_actual','missing_count','unexpected_count','duplicate_identity_count','unmapped_count',
    'expected_ego_training_targets','expected_ego_training_targets_present','scene_sdc_mappings_expected','scene_sdc_mappings_passed','status')},
  h5_actual_bytes=native.get('actual_bytes'),h5_commit=native.get('commit'),
  publication_post_children_validation=(sc or {}).get('native_receipt',{}).get('publication_post_children_validation'),
  index_or_conversion_committed_bytes=(sc or {}).get('total_committed_bytes'))
 batch_own=[r for r in own if bid in r['task_id']]
 row['ledger_registered_scenes_committed_recordings']=sum(r['component']=='registered_scenes' and r['state']=='COMMITTED' for r in batch_own)
 row['unsettled']=[r for r in batch_own if r['state'] in ('ACTIVE','HELD')]
 row['top_files']=listing(w)
 if not ac:
  for name in ('dispatch.stderr','dispatch.stdout','index_only.stderr','index_only.stdout','e_native.stderr','e_native.stdout'):tails.append(logtail(w/name))
  spec=capture(w/'c_dispatch_spec.json')
  if spec:row['spec_recording_count']=len(spec.get('recordings',[]))
 batch_rows.append(row)
doc={'server_started_ns':start_ns,'server_finished_ns':time.time_ns(),'server_date':dt.stdout.strip(),
 'nvidia':{'exit_code':nv.returncode,'stdout':nv.stdout,'stderr':nv.stderr},
 'plan_expected_sha256':PLAN,'plan_actual_sha256':actual_plan,
 'controller':ident(1423827,641298361),'supervisor':ident(1423826,641298360),'scheduler':ident(893054,629264735),
 'controller_launch':launch,'supervisor_launch':supervisor,'controller_exit':controller_exit,
 'final':roots['FINAL.json'],'failed':roots['FAILED.json'],'batches':batch_rows,
 'root_listing':listing(RUN),'launch_logs':listing(LOG),
 'logs':[logtail(LOG/n) for n in ('controller.stdout','controller.stderr','supervisor.stdout','supervisor.stderr')]+tails,
 'ledger_observed_ns':ledger_ns,'ledger_path':cfg['ledger_path'],'ledger_counts':counts,'unsettled':unsettled,'this_run_reservations':own,'stages':stages,
 'free_bytes':shutil.disk_usage(P).free,'gaps':gaps,'files':files}
print(json.dumps(doc,sort_keys=True),flush=True)
'''

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    OUT.mkdir(exist_ok=False)
    started=time.time_ns()
    with (OUT/'raw.stdout.json').open('xb') as out,(OUT/'raw.stderr.txt').open('xb') as err:
        p=subprocess.Popen(SSH+['env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= /usr/bin/python3 -B -'],stdin=subprocess.PIPE,stdout=out,stderr=err)
        p.communicate(REMOTE.encode());rc=p.returncode
    finished=time.time_ns()
    meta={'local_started_utc':datetime.fromtimestamp(started/1e9,timezone.utc).isoformat(),
          'local_finished_utc':datetime.fromtimestamp(finished/1e9,timezone.utc).isoformat(),'ssh_exit_code':rc,
          'remote_body_sha256':hashlib.sha256(REMOTE.encode()).hexdigest(),'collector_sha256':digest(Path(__file__))}
    (OUT/'QUERY_EXIT.json').write_text(json.dumps(meta,indent=2,sort_keys=True),encoding='utf-8')
    manifest=[]
    if rc==0:
        doc=json.loads((OUT/'raw.stdout.json').read_text(encoding='utf-8'))
        remote_files=doc.pop('files')
        for path,v in remote_files.items():
            if v.get('status')!='CAPTURED':continue
            b=base64.b64decode(v.pop('base64'));assert hashlib.sha256(b).hexdigest()==v['sha256']
            rel=Path('files')/Path(path).relative_to('/mnt/disk1/thsxw/unitraj_av2_v1')
            local=OUT/rel;local.parent.mkdir(parents=True,exist_ok=True);local.write_bytes(b)
            v['local_path']=str(rel);v['local_sha256']=digest(local)
        (OUT/'SOURCE_FILE_BINDINGS.json').write_text(json.dumps(remote_files,indent=2,sort_keys=True),encoding='utf-8')
        (OUT/'SNAPSHOT.json').write_text(json.dumps(doc,indent=2,sort_keys=True),encoding='utf-8')
        brief={k:doc[k] for k in ('server_date','controller','supervisor','controller_exit','final','failed','unsettled','free_bytes','gaps')}
        print(json.dumps(brief,ensure_ascii=False,indent=2))
    for f in sorted(OUT.rglob('*')):
        if f.is_file():manifest.append({'path':str(f.relative_to(OUT)),'bytes':f.stat().st_size,'sha256':digest(f)})
    (OUT/'SHA256_MANIFEST.json').write_text(json.dumps(manifest,indent=2,sort_keys=True),encoding='utf-8')
    print(json.dumps({'output':str(OUT),**meta,'manifest_sha256':digest(OUT/'SHA256_MANIFEST.json'),'file_count':len(manifest)},ensure_ascii=False,indent=2))
    raise SystemExit(rc)

if __name__=='__main__':main()
