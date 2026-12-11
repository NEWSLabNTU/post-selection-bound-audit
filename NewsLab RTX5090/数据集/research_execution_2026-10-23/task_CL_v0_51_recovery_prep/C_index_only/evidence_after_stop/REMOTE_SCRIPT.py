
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

ROOT=P/'isolation/cl51_idx_a1'
db=ROOT/'idx/test.sqlite3'
c=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True);c.row_factory=sqlite3.Row
res=[dict(r) for r in c.execute('SELECT * FROM reservations')]
art=[dict(r) for r in c.execute('SELECT * FROM artifacts')]
ev=[{'sequence':r['sequence'],'kind':r['kind'],'task_id':r['task_id'],'payload':json.loads(r['payload_json']),'unix_ns':r['unix_ns']} for r in c.execute('SELECT * FROM events ORDER BY sequence')]
c.close()
auth=[e['payload'] for e in ev if e['kind']=='write_authorized']
idx=ROOT/'idx/new_index'
RESULT={'reservations':res,'artifacts':art,'events':ev,
  'peak_write_authorization_bytes':max(int(p['actual_written_bytes'])+int(p['next_write_bytes']) for p in auth) if auth else None,
  'write_authorized_events':len(auth),
  'new_index_files':{p.name:{'size':p.stat().st_size,'alloc':p.stat().st_blocks*512,'sha256':sha(p)} for p in sorted(idx.iterdir())},
  'new_index_dir_alloc':idx.stat().st_blocks*512,
  'root_top':sorted(x.name for x in ROOT.iterdir()),'idx_children':sorted(x.name for x in (ROOT/'idx').iterdir()),
  'sidecars':[s for s in ('-wal','-shm') if Path(str(db)+s).exists()],
  'root_allocated_bytes':sum(p.stat().st_blocks*512 for p in ROOT.rglob('*')),
  'harness_alive':ticks(3378140),'idx_service_alive':ticks(3378269)}

PROD_AFTER=prod_summary()

print('__RESULT__'+json.dumps({'gpu':GPU,'prod_before':PROD_BEFORE,'prod_after':PROD_AFTER,'result':RESULT},default=str),flush=True)
