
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

import base64
ROOT=P/'isolation/cl51b_idx_a1'
launch=json.loads((ROOT/'LAUNCH.json').read_text())
pick=[ROOT/'LAUNCH.json',ROOT/'run.stdout',ROOT/'run.stderr']
for sub in ('reports','config','revalidation'):
    d=ROOT/sub
    if d.is_dir():pick+=sorted(p for p in d.rglob('*') if p.is_file())
for svc in ('idx','short','extra'):
    for n in ('config.json','scheduler.launch.json','scheduler.exit.json','final_status.json','scheduler.stderr'):
        pick.append(ROOT/svc/n)
pick+=[ROOT/'idx/evidence/VALIDATED_INDEX.json',ROOT/'idx/new_index/production_manifest.json',ROOT/'idx/new_index/scene_manifest.json']
files={}
for p in pick:
    if not p.is_file():continue
    st=p.stat()
    if st.st_size>16*1024**2:files[str(p.relative_to(ROOT))]={'skipped_size':st.st_size,'sha256':sha(p)};continue
    b=p.read_bytes();files[str(p.relative_to(ROOT))]={'base64':base64.b64encode(b).decode(),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
listing=[{'path':str(p.relative_to(ROOT)),'dir':p.is_dir(),'size':p.stat().st_size} for p in sorted(ROOT.rglob('*')) if 'package' not in p.relative_to(ROOT).parts[:1]]
procs={}
for k,pid in (('harness',launch['pid']),):
    procs[k]={'pid':pid,'expected_start_ticks':launch['start_ticks'],'current_start_ticks':ticks(pid)}
svc={}
for s in ('idx','short','extra'):
    f=ROOT/s/'scheduler.launch.json'
    if f.is_file():
        j=json.loads(f.read_text());svc[s]={'pid':j['pid'],'start_ticks':j['start_ticks'],'current_start_ticks':ticks(j['pid'])}
RESULT={'files':files,'listing':listing,'harness':procs,'services':svc,'allocated_bytes':sum(p.stat().st_blocks*512 for p in ROOT.rglob('*'))}

PROD_AFTER=prod_summary()

print('__RESULT__'+json.dumps({'gpu':GPU,'prod_before':PROD_BEFORE,'prod_after':PROD_AFTER,'result':RESULT},default=str),flush=True)
