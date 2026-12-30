from pathlib import Path
import sys,hashlib,datetime
here=Path(__file__).resolve().parent
print('local observation',datetime.datetime.now().astimezone().isoformat())
print('script SHA',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
print('executable',sys.executable)
print('version',sys.version)
print('implementation',sys.implementation.name)
print('code API',tuple(n for n in dir((lambda:0).__code__) if n.startswith('co_')))
print('source name list',sorted(p.name for p in here.iterdir()))
print('records name list',sorted(p.name for p in (here/'records').iterdir()))
for f in ["before_06_b.py","before_07_b.py","link06_b.py","link07_b.py","WORKER_06B.in.json","WORKER_07B.in.json","CONTACT_B.json","records/preopen.diff"]:
    print('path',f,'present', (here/f).exists())
for f in ('guard_b.py','toy_b.py','verify_b.py','records/verify_b.txt','records/return74.txt'):
    raw=(here/f).read_bytes()
    rows=raw.decode('utf-16' if raw.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig').splitlines()
    print('RAW',f,'sha',hashlib.sha256(raw).hexdigest(),'lines',len(rows))
    for n,x in enumerate(rows,1):
        if (f=='guard_b.py' and 9<=n<=18) or (f=='toy_b.py' and 117<=n<=132) or (f=='verify_b.py' and 226<=n<=241) or (f.endswith('verify_b.txt') and n>=len(rows)-12) or (f.endswith('return74.txt') and x.startswith(('SSH exit','wrapper as handed','recorded interval','receipt observed','RESULT:'))):
            print(n,x)
print('script SHA',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
