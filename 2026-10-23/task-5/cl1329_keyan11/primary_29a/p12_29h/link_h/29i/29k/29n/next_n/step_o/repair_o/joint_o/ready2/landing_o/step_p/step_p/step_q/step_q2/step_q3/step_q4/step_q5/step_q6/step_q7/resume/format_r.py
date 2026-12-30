from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[22]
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
 "5304": [
  "cl1329_keyan11/ndp_s5_port/nl04/code/FILES.json",
  "4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952"
 ],
 "5305": [
  "cl1329_keyan11/ndp_s5_port/l241/build241.py",
  "b2b4948338e0e07d5a076a8097fe338601b7c4dcf6a8a2c71f8e3e561e931272"
 ],
 "5306": [
  "cl1329_keyan11/ndp_s5_port/l241/build_p01_run01.txt",
  "e8201f2325ebbb89a1e56f738406b75d8019a7da068a80138935453a5caa4417"
 ],
 "5307": [
  "cl1329_keyan11/ndp_s5_port/l241/p01_SHA256SUMS.txt",
  "f6cdd5a0548677d56e652eaf97fd1da0ceb2278e14b8d53302d2ecdca83ebbb9"
 ],
 "5308": [
  "cl1329_keyan11/ndp_s5_port/l241/run_p01.template.sh",
  "b2ca7d557d96c5af2b7490803a0bb90bc42bb1553f5236c61f62be030860e20d"
 ],
 "5309": [
  "cl1329_keyan11/ndp_s5_port/l241/p01_call01.txt",
  "0f309b09eec89045f183dc234eae0125d0d1a369e88ebb96193df1cb8ec4d76d"
 ],
 "5310": [
  "cl1329_keyan11/ndp_s5_port/l241/p01b_call01.txt",
  "ab0c23262fa2565ce6c08f8bbdb76d7036880801071d2f924abf90d1065e86ef"
 ],
 "5311": [
  "cl1329_keyan11/ndp_s5_port/l241/run_p01b.sh",
  "4e86e2ff17cf38f997b8ce7889876a4b8c349145005a1c8c3ad0e6eda4aead02"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
def verified(i,j):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(j)][1])

import re,json,ast
li={i:raw(i) for i in range(5304,5312)}
def audit(s):
    return re.sub(r'\b[a-f0-9]{32,}\b|[^\s"\']*[/\\][^"\s\']*','<held>',s)[:150]
def pinned(i):
    return ref[str(i)][1]
for n,l in enumerate(li[5305],1):
    if re.search('PKG|code_files|SUMS|manifest|template|tgz_sha256|run_sha|\\.replace\\(|p01',l):
        print('build logic',n,audit(l))
a=json.loads('\n'.join(li[5306]))
print('fields',list(a))
for k,v in a.items():
    if type(v) is str and len(v)==64:
        print('administrative bytes linkage',k,[i for i in li if pinned(i)==v],[(i,n) for i in (5308,5311) for n,l in enumerate(li[i],1) if v in l and (i==5308 or n<=31)])
for i in [5308,5311]:
    for n,l in enumerate(li[i],1):
        if (i==5308 and n<=44 or i==5311 and n<=31) and re.search(r'(^\w+=|SUMS_OK|SHA256SUMS|sha256sum|sha=|^\s*cd |tar -xzf)',l) and len(l)<300:
            print('start',i,n,'R omitted' if l.startswith('R=') else audit(l))
    print('root form',i,[bool(re.fullmatch(r'R=/[\w./-]+',l)) for l in li[i] if l.startswith('R=')])
for i in [5309,5310]:
    print('marker format',i,[(n,len(l.strip()),l.strip()=='SUMS_OK') for n,l in enumerate(li[i],1) if 'SUMS_OK' in l])
for j in (1,45,52):
    bits=li[5307][j-1].split()
    print('closure item shape',j,len(bits),len(bits[0]),bits[-1].startswith('code/'))
print('RESULT: PASS')
