import hashlib,sys
from pathlib import Path
W=Path(__file__).resolve().parent
with (W/'records/scan_encoding_diag.txt').open('x',encoding='utf-8') as f:
    def log(*x):print(*x,file=f,flush=True)
    def pin():
        h=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        log('self observed',h,'expected',sys.argv[1])
        if h!=sys.argv[1]:raise SystemExit('self')
    pin()
    b=(W/'scan_v4_i.py').read_bytes()
    log('file sha256',hashlib.sha256(b).hexdigest())
    log('interpreter',sys.version)
    line=b.splitlines(keepends=True)[5]
    log('line 6 length',len(line),'first',line[:55],'last',line[-48:])
    for n in (512,1024,2048,4096):
        log('byte boundary',n,line[n-6:n+6])
    for name,x in [('whole file',b),('line 6',line),('first 1023 bytes',line[:1023]),('first 2047 bytes',line[:2047]),('first 4095 bytes',line[:4095])]:
        try:log(name,'UTF-8 decoded length',len(x.decode('utf-8')))
        except UnicodeDecodeError as err:log(name,err.start,err.end,err.reason,x[err.start:err.end])
    pin()
print('scanner byte diagnosis only')
