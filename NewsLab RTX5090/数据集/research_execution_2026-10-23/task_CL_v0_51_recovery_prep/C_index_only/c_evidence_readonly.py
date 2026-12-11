"""Read-only evidence after the cl51 harness stopped: isolated idx ledger rows/events (item 7 figures) and root listing.
No test is executed or re-run; SQLite opened ?mode=ro only; no writes, no signals."""
import json,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE.parent))
from common import run_remote
BODY=r'''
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
'''
def main():
    d=run_remote(BODY,HERE/'evidence_after_stop',timeout=300)
    r=d['result'];print(json.dumps({k:r[k] for k in ('reservations','artifacts','peak_write_authorization_bytes','write_authorized_events','new_index_files','new_index_dir_alloc','root_top','idx_children','root_allocated_bytes','harness_alive','idx_service_alive')},indent=1))
if __name__=='__main__':main()
