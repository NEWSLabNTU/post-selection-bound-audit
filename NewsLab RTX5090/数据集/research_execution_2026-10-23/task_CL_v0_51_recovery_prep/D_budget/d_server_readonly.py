"""CL v0.51 step D.1: read-only live inputs for the four budget gates.
Production ledger ?mode=ro (scheduler formulas re-applied), df, and every isolation test ledger's unsettled rows."""
import json,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE.parent))
from common import run_remote

BODY=r'''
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
'''
def main():
    d=run_remote(BODY,HERE/'server_readonly',timeout=900)
    r=d['result'];print(json.dumps({'free':r['production']['current_free_bytes'],'prod_inflight':r['production']['inflight_unwritten_bytes'],
      'iso_unsettled':[(x['path'][-70:],len(x.get('unsettled',[])),x.get('mirror_of_production'),x.get('own_unwritten_bytes'),x.get('error')) for x in r['isolation_ledgers'] if x.get('unsettled') or x.get('error')]},indent=1))
if __name__=='__main__':main()
