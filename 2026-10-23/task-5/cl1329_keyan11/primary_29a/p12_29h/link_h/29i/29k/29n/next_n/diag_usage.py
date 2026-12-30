from pathlib import Path
import hashlib, sys, time
d=Path(__file__).resolve().parent
r=d/'records'
print(sys.version)
for k in ('time','monotonic','perf_counter'):
    print(k,time.get_clock_info(k))
for k in ('reserved','began','hold'):
    p=r/'pc_NDPNet'/(k+'.json')
    if p.is_file():
        data=p.read_bytes()
        print('artificial',p.name,hashlib.sha256(data).hexdigest(),data)
    else:
        print('artificial',p.name,p.is_file())
for p,a,b in [(d/'verify_engine.py',119,154),(d/'foreground_29n.py',125,151),(r/'verify_engine.txt',-14,0)]:
    data=p.read_bytes()
    lines=data.decode('utf-8-sig').splitlines()
    print(p.name,hashlib.sha256(data).hexdigest())
    for i,l in enumerate(lines,1):
        if (a if a>0 else len(lines)+a)<=i<=(b or len(lines)):print(i,l)
