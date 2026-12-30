from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name+' bound',hashlib.sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "9225": [
  "cl1329_keyan11/aux_30g/wf24/records/source_w24.txt",
  "89fadfe6b9cb2fb9b00739b6dba1eb37a90d5ae3a53904cedbacd52ed1dfe3bf"
 ],
 "9227": [
  "cl1329_keyan11/aux_30g/wf24/records/print_ids_w24.txt",
  "014dead82090907d9bbec05c76548f0e36d7f4b62a1c0b2b9036e1d566d87d94"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import re
rows=raw(9225)
seen={}
ck('first binding location',rows[24].startswith('bind 9213 ') and 'CLAIMS_ORDER_SEPARATE_CELLS_29C.txt ' in rows[24],True)
ck('second binding location',rows[57].startswith('bind 9213 ') and 'wfledger/storage.py ' in rows[57],True)
for n,l in enumerate(rows,1):
    m=re.fullmatch(r'bind (\d+) (.+) ([a-f0-9]{64})',l)
    if not m:continue
    i=9211 if n==25 else int(m[1])
    ck('unchanged payload '+str(n),l.split(' ',2)[2],m[2]+' '+m[3])
    ck('new id '+str(i),i in seen,False)
    seen[i]=(m[2],m[3])
ck('all ids',sorted(seen),list(range(9210,9224)))
for k,(p,h) in seen.items():print('bind',k,p,h)
print('RESULT: PASS')
