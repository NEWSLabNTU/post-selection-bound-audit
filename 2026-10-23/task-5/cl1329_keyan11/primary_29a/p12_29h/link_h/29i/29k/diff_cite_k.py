from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[5]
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
import difflib
ref={
 "3519": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "3521": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/HANDOFF_METER_29K.md",
  "6ab4b75c25e48d3c0ab222e8e9c9112fb79ed36abae35398ee610a074c85a0db"
 ],
 "3523": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/records/zero_cite_k.txt",
  "af5fbf01e23bc371f7fea7f355976355cc00fe43fe6c70c890acdbaf004791b2"
 ],
 "3525": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/records/citation_scope_k.txt",
  "1eda28f048fa5431e5618c6dd2584116451cfae52018368b40cd8ccf60a9976e"
 ],
 "3526": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/HANDOFF_METER_29K_r2.md",
  "50ca4b371fc85ae4cf8ce9a72a21f8c95896c55fc458df88db5589a28cbddb6c"
 ]
}
def bound(i):
    path,h=ref[str(i)]
    return read(T/path,h)
bound(3525)
a,b=bound(3521),bound(3526)
ck('lines',len(b),len(a))
ck('diff positions',[i for i,(u,v) in enumerate(zip(a,b),1) if u!=v],[10,45,46])
ck('body',b[9],a[9].replace('[C3297][C3298]','[C3519][C3523]'))
for n,i in [(45,3519),(46,3523)]:
    path,h=ref[str(i)]
    ck('source '+str(n),b[n-1],'C%d | sha | T5\\%s | %s'%(i,str(Path(path)),h))
ck('total references',sum(' | sha | ' in s for s in b),44)
ck('unchanged references',sum(' | sha | ' in s and s==t for s,t in zip(a,b)),42)
ck('bytes proof', (T/ref['3526'][0]).read_bytes()==(T/ref['3521'][0]).read_bytes().replace(a[9].encode(),b[9].encode(),1).replace(a[44].encode(),b[44].encode(),1).replace(a[45].encode(),b[45].encode(),1),True)
for s in difflib.unified_diff(a,b,ref['3521'][0],ref['3526'][0],n=0,lineterm=''): print(s)
print("RESULT: PASS")
