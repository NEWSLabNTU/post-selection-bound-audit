"""PC-only administrative projection. Never touches the retained output or research data."""
import hashlib,sqlite3
from pathlib import Path
from datetime import datetime
d=Path(__file__).resolve().parent/'station'
w=d/'Q6-CL1330-a01-resume'
db=d/'external.sqlite'
def stable():
    if any((d/(db.name+n)).exists() for n in ('-journal','-shm','-wal')):
        raise ValueError('active transaction')
    return hashlib.sha256(db.read_bytes()).hexdigest()
before=stable()
rows=[]
with sqlite3.connect(db.as_uri()+'?mode=ro&immutable=1',uri=True) as c:
    c.execute('PRAGMA query_only=ON')
    for table,cols in [('intent30','state,bound is not null'),('evaluation','state,reader_link is not null,receipt is not null'),('journal','tag'),('counted','sequence,operation'),('external30','kind')]:
        rows.append((table,c.execute('SELECT '+cols+' FROM '+table).fetchall()))
c.close()
if before!=stable():raise ValueError('active transaction')
print('desktop',datetime.now().astimezone().isoformat(timespec='seconds'),before)
for item in rows:print(*item)
print('receipts',[n for n in ('continuation.json','schedule.json','parked.json','receipt.json','POST_EXIT.json','DONE.json','end.record','complete.json') if (w/n).is_file()])
