from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[15]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "4904": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/source_ab_29k.py",
  "1f5e2de3f049f1781804e69cd0e39f7c33d375b4b65d05dfb76d3ee8dccf55cf"
 ],
 "4905": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/worker_ab_29k.py",
  "513545139d439a27785d9e62c109e9c4c700d6c68fd09c0d467a220d65438b1a"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
for k in ref:
    for i,l in enumerate(raw(k),1):
        if len(l)<500: print(k,i,l)
print('RESULT: PASS')
