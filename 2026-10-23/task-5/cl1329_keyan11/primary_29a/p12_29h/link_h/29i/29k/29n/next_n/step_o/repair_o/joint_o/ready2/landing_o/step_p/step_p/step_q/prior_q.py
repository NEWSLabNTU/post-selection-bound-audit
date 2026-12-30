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
 "4900": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/worker_wf_k.py",
  "74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577"
 ],
 "4901": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/measured_wf_k.py",
  "42e76f7e2d332a869fcd42dccc12dea66d9589c89b4bcdd91c8185ddca308f78"
 ],
 "4902": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/HANDOFF_AB_DOMAIN_29K.md",
  "743aaf77a47fe24e0393b1ee5e5a341b906817520b452dc3e8a4a15c92403973"
 ],
 "4903": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/HANDOFF_WF_29K_r2.md",
  "83a039cfb483a8ff2039c2308360a48daf49b79734f2e35058a7cb6dc69c2329"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
for k in ref:
    for i,l in enumerate(raw(k),1):
        if len(l)<700:print(k,i,l)
print('RESULT: PASS')
