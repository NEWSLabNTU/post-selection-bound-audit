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
 "9224": [
  "cl1329_keyan11/aux_30g/wf24/source_w24.py",
  "a30b3559bc4541f063eff5905a0c4e1aa65492615cf7e10e0e4c38a00708bd28"
 ],
 "9225": [
  "cl1329_keyan11/aux_30g/wf24/records/source_w24.txt",
  "89fadfe6b9cb2fb9b00739b6dba1eb37a90d5ae3a53904cedbacd52ed1dfe3bf"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

for n,s in enumerate(raw(9225),1):
    if s.startswith('bind 9213 ') or s.startswith('CLAIMS_ORDER_SEPARATE_CELLS_29C.txt bound') or s.startswith('storage.py bound'):
        print('source_w24.txt',n,s)
for n,s in enumerate(raw(9224),1):
    if '9207,7698' in s or 'k+6' in s or '9213,7141' in s:
        print('source_w24.py',n,s)
