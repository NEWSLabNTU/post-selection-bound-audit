from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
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
 "5428": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/fit_n_r3.py",
  "e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a"
 ],
 "8808": [
  "cl1329_keyan11/direct_30e/stages_e.py",
  "f5194df097541a6cf27d743a960a55f7327b2d2b5ebd08770f4d9608e2859ac7"
 ],
 "8809": [
  "cl1329_keyan11/direct_30e/records/stages_e.txt",
  "eda25624e47afa0201ec94c5ba35e23c0035b8b7f4e3547c098d3e62d8d6f251"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import sys
print('python',sys.version)
p=T/ref['5428'][0]
print('raw Path.parents type',type(p.parents))
print('raw length',len(p.parents),'raw item zero',p.parents[0],'raw parent',p.parent)
for n,l in enumerate(raw(8808),1):
    if '.parents' in l:print('source',n,l)
for l in raw(8809)[-12:]:print('raw',l)
