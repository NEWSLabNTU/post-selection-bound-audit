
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

cfg=json.loads(PROD_CFG.read_text())
def usage(db,budgets):
    out={}
    for st,b in budgets.items():
        committed=db.execute('SELECT COALESCE(SUM(actual_allocated_bytes),0) FROM artifacts WHERE stage=?',(st,)).fetchone()[0]
        reserved=db.execute("SELECT COALESCE(SUM(reserved_bytes),0) FROM reservations WHERE stage=? AND state IN ('ACTIVE','HELD')",(st,)).fetchone()[0]
        out[st]={'cap_bytes':b['cap_bytes'],'fixed_overhead_bytes':b['fixed_overhead_bytes'],'committed_bytes':committed,'reserved_bytes':reserved}
    return out
db=sqlite3.connect(Path(cfg['ledger_path']).as_uri()+'?mode=ro',uri=True)
prod={'stages':usage(db,cfg['budgets']),
  'inflight_unwritten_bytes':db.execute("SELECT COALESCE(SUM(MAX(reserved_bytes-actual_written_bytes,0)),0) FROM reservations WHERE state IN ('ACTIVE','HELD')").fetchone()[0],
  'unsettled':[dict(zip(('token','task_id','stage','state','reserved_bytes','actual_written_bytes'),r)) for r in db.execute("SELECT token,task_id,stage,state,reserved_bytes,actual_written_bytes FROM reservations WHERE state IN ('ACTIVE','HELD')")],
  'reserve_free_bytes':cfg['reserve_free_bytes'],'project_root':cfg['project_root'],
  'current_free_bytes':shutil.disk_usage(cfg['project_root']).free}
db.close()
prod_tokens={r['token'] for r in prod['unsettled']}
iso=[]
for p in sorted((P/'isolation').glob('**/*.sqlite3')):
    row={'path':str(p),'sidecars':[s for s in ('-wal','-shm','-journal') if Path(str(p)+s).exists()]}
    try:
        c=sqlite3.connect(p.as_uri()+'?mode=ro',uri=True)
        try:
            rs=[dict(zip(('token','task_id','stage','state','reserved_bytes','actual_written_bytes','output_root'),r)) for r in c.execute("SELECT token,task_id,stage,state,reserved_bytes,actual_written_bytes,output_root FROM reservations WHERE state IN ('ACTIVE','HELD')")]
            row['total_reservations']=c.execute('SELECT COUNT(*) FROM reservations').fetchone()[0]
        finally:c.close()
        row['unsettled']=rs
        row['mirror_of_production']=bool(rs) and {r['token'] for r in rs}<=prod_tokens
        # Copies of production records (same token) are already counted in production; count only own tokens.
        row['own_unwritten_bytes']=sum(max(r['reserved_bytes']-r['actual_written_bytes'],0) for r in rs if r['token'] not in prod_tokens)
    except Exception as exc:row['error']=type(exc).__name__+': '+str(exc)
    iso.append(row)
RESULT={'production':prod,'isolation_ledgers':iso,'server_ns':time.time_ns()}

PROD_AFTER=prod_summary()

print('__RESULT__'+json.dumps({'gpu':GPU,'prod_before':PROD_BEFORE,'prod_after':PROD_AFTER,'result':RESULT},default=str),flush=True)
