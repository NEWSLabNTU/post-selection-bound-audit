
import hashlib,json,os,sqlite3,subprocess,time
from pathlib import Path
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1');ISO=P/'isolation'
gpu=subprocess.run(['nvidia-smi'],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30,check=True)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def stat(p):
 s=p.stat();return {'size':s.st_size,'mtime_ns':s.st_mtime_ns,'ctime_ns':s.st_ctime_ns,'dev':s.st_dev,'ino':s.st_ino,'nlink':s.st_nlink}
def inspect(p):
 out={'path':str(p),'realpath':str(p.resolve()),'is_symlink':p.is_symlink(),'stat_before':stat(p)}
 with p.open('rb') as f:out['header_hex']=f.read(100).hex()
 try:
  c=sqlite3.connect(p.as_uri()+'?mode=ro',uri=True);c.row_factory=sqlite3.Row;c.execute('PRAGMA query_only=ON');c.execute('BEGIN')
  try:
   out['schema']=[dict(r) for r in c.execute("SELECT type,name,sql FROM sqlite_master ORDER BY type,name")]
   tables={r['name'] for r in out['schema'] if r['type']=='table'}
   out['table_names']=sorted(tables)
   if 'metadata' in tables:out['metadata']=[dict(r) for r in c.execute('SELECT * FROM metadata')]
   if 'reservations' in tables:
    out['reservations']=[dict(r) for r in c.execute('SELECT * FROM reservations ORDER BY rowid')]
   if 'artifacts' in tables:out['artifacts']=[dict(r) for r in c.execute('SELECT * FROM artifacts ORDER BY rowid')]
   if 'events' in tables:
    out['event_count']=c.execute('SELECT COUNT(*) FROM events').fetchone()[0]
    out['first_events']=[dict(r) for r in c.execute('SELECT * FROM events ORDER BY rowid LIMIT 3')]
    out['last_events']=[dict(r) for r in c.execute('SELECT * FROM events ORDER BY rowid DESC LIMIT 3')]
   if 'budgets' in tables:out['budgets']=[dict(r) for r in c.execute('SELECT * FROM budgets')]
  finally:c.close()
 except Exception as e:out['error']=type(e).__name__+': '+str(e)
 out['stat_after']=stat(p)
 return out
candidates=sorted(ISO.glob('**/*.sqlite3'))
result={'server_ns':time.time_ns(),'gpu':gpu.stdout,'candidates':[inspect(p) for p in candidates]}
prod_cfg=P/'configs/task_C_cross_stage_ledger_v1_0/production.json'
cfg=json.loads(prod_cfg.read_text());assert sha(prod_cfg)=='1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3'
result['production_config']={'path':str(prod_cfg),'sha256':sha(prod_cfg),'content':cfg}
result['production']=inspect(Path(cfg['ledger_path']))
roots=sorted({ISO/p.relative_to(ISO).parts[0] for p in candidates})
evidence=[]
for root in roots:
 selected=set(root.glob('*config*.json'))|set(root.glob('config/*.json'))|set(root.glob('configs/*.json'))
 selected|=set(root.glob('**/*config*.json'))|set(root.glob('**/*snapshot*.json'))
 selected|=set(root.glob('**/*launch*.json'))|set(root.glob('**/*LAUNCH*.json'))
 selected|=set(root.glob('**/FINAL.json'))|set(root.glob('**/source_snapshot.json'))
 for p in sorted(selected):
  if p.is_symlink() or not p.is_file() or p.stat().st_size>1048576:continue
  try:
   d=json.loads(p.read_text())
   # Scope-filter to ledger/config/snapshot/history objects, not unrelated research payloads.
   txt=json.dumps(d)
   if not any(w in txt for w in ('.sqlite3','ledger_path','scheduler','source_snapshot','final_status')):continue
   evidence.append({'path':str(p),'sha256':sha(p),'stat':stat(p),'content':d})
  except (ValueError,UnicodeDecodeError):continue
result['adjacent_evidence']=evidence
print(json.dumps(result),flush=True)
