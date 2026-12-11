
import hashlib,json,os,shutil,sqlite3,subprocess,sys,time
from pathlib import Path
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1')
PROD_CFG=P/'configs/task_C_cross_stage_ledger_v1_0/production.json'
PROD_CFG_SHA='1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3'
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()
def ticks(pid):
    p=Path('/proc',str(pid),'stat')
    try:raw=p.read_text()
    except FileNotFoundError:return None
    return int(raw.rsplit(')',1)[1].split()[19])
def prod_summary():
    assert sha(PROD_CFG)==PROD_CFG_SHA
    cfg=json.loads(PROD_CFG.read_text());db=Path(cfg['ledger_path'])
    c=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True);c.row_factory=sqlite3.Row;c.execute('BEGIN')
    try:data={t:[dict(r) for r in c.execute('SELECT * FROM '+t+' ORDER BY rowid')] for t in ('reservations','artifacts','events','budgets','metadata')}
    finally:c.close()
    openers={}
    for p in (db,Path(str(db)+'-wal'),Path(str(db)+'-shm'),Path(cfg['endpoint']['path'])):
        r=subprocess.run(['fuser',str(p)],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30)
        openers[str(p)]={'exit_code':r.returncode,'pids':r.stdout.split()}
    return {'business_sha256':hashlib.sha256(json.dumps(data,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
        'counts':{t:len(v) for t,v in data.items()},
        'unsettled':[{k:r[k] for k in ('token','task_id','state','reserved_bytes','actual_written_bytes','output_root')} for r in data['reservations'] if r['state'] in ('ACTIVE','HELD')],
        'openers':openers,'scheduler_893054_ticks':ticks(893054),'server_ns':time.time_ns(),'free_bytes':shutil.disk_usage(P).free}
GPU=subprocess.run(['nvidia-smi'],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30,check=True).stdout
PROD_BEFORE=prod_summary()

R=P/'runtime/task_D_train_s02_continuation_v0_27';out=[]
FIELDS={"schema","list_inputs","identity_key","identity_count","target_filtering","frames","anchor_frame_index","velocity",
        "scenario_description_update_summaries","logical_output_files","published","dispatch_context"}
for n in range(2,7):
    w=R/('train-s02-batch-%04d'%n);spec=json.loads((w/'c_dispatch_spec.json').read_text());item=spec['recordings'][0]
    root=Path(spec['output_root'])/'recordings'/'000000';man=json.loads((root/'production_manifest.json').read_text())
    idx=json.loads((Path(spec['output_root'])/'index/scene_manifest.json').read_text())
    rows=[{k:v for k,v in s.items() if k!='path'} for s in idx['scenes'] if s['recording_id']==item['recording_id']]
    sub=json.loads(Path(item['list']['path']).read_text());subrows=sub['rows'] if isinstance(sub,dict) else sub
    out.append({'batch':n,'index_rows_equal_published':rows==man['published'],'published_fields':sorted(man['published'][0]),
      'manifest_fields_exact':set(man)==FIELDS,'identity_count_ok':man['identity_count']==len(subrows),
      'logical_output_files_ok':man['logical_output_files']==len(subrows)+2,
      'list_inputs_ok':man['list_inputs']==[{'path':str(Path(item['list']['path']).resolve()),'sha256':item['list']['sha256'],'rows':len(subrows)}],
      'context_ok':all(man['dispatch_context'].get(k)==v for k,v in {'batch_id':w.name,'recording_id':item['recording_id'],
          'plan_sha256':spec['plan_sha256'],'dispatch_spec_sha256':sha(w/'c_dispatch_spec.json')}.items()),
      'fixed':{k:man.get(k) for k in ('schema','identity_key','target_filtering','frames','anchor_frame_index','velocity','scenario_description_update_summaries')},
      'spec_output_root':spec['output_root'],'dispatch_stderr_exists':(w/'dispatch.stderr').is_file() if n==6 else None,
      'c_runtime_batch_exists':(w/'c_runtime_batch.json').is_file()})
RESULT=out

PROD_AFTER=prod_summary()

print('__RESULT__'+json.dumps({'gpu':GPU,'prod_before':PROD_BEFORE,'prod_after':PROD_AFTER,'result':RESULT},default=str),flush=True)
