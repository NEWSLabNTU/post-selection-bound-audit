from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[21]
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
 "7912": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q5_12866_live.py",
  "49a69a6997a6510f2b97de9d6b79e258b749fcc73b43cd7b689144a54b7d5181"
 ],
 "7913": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_frame_29q5_12866_live.py",
  "b042deb6b47693f6dc2bd57f9a9c117fb792d071099b62dcdd73f09dd4f5c858"
 ],
 "7914": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_issue_q5_12866_live.py",
  "fefc34f63562242858abf8cf6e98c805e47381b56e180b032759c2e1653b3aa2"
 ],
 "7915": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_rebind_12866_live_plan.txt",
  "50c98e7635fd088618c21079f733ce8924b0d35e4dcf2f24bb95c75aeebedcaf"
 ],
 "7918": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_29q06.py",
  "c93c8f061e5488e0473416001ff2848e360eb47bb1a7ac65217d630372e442cb"
 ],
 "7919": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_29q06.json",
  "55685ed698f0c730d34e686b2babcd3aa4b21fdffa63633bc07dd4a0723e118b"
 ],
 "7920": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_rebind_12866_live_result.txt",
  "bf038937adb7374e0a3a4192ca8f4e21fad1887bf8b8be8d2f66aa5444cdc16c"
 ],
 "7921": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_rebind_12866_live_test.py",
  "ed9a51ed3bec6d2988ad3c14d074e220cfe20722326d282f88f754ade825d855"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import json,ast,re
def clean(s):
    s=re.sub('[a-fA-F0-9]{64}','<digest>',s)
    s=re.sub(r'(?:/mnt/|/home/|[A-Za-z]:\\)\S+','<location>',s)
    return s[:390]
for i in (7912,7913,7914,7915,7918,7919,7920,7921):
    f=raw(i)
    print('rows',i,len(f))
    if i==7919:
        obj=json.loads('\n'.join(f))
        for k,v in obj.items():
            print('resource field',k,type(v).__name__,list(v.keys()) if isinstance(v,dict) else len(v) if isinstance(v,list) else '-')
    elif i in (7915,7920):
        for n,s in enumerate(f,1):
            if n<6 or n>len(f)-5:print(i,n,clean(s))
    else:
        tree=ast.parse('\n'.join(f))
        for z in tree.body:
            print('decl',i,z.lineno,z.end_lineno,getattr(z,'name',type(z).__name__))
        for n,s in enumerate(f,1):
            if i==7918 or i==7914 and ('def ' in s or 'from ' in s or 'import ' in s) or i==7913 and ('def ' in s or 'import ' in s or 'B=' in s) or i==7912 and ('import ' in s or 'def ' in s):
                print(i,n,clean(s))
print('Mode: named public resource sources as text only, no source calls, no ledger or placement operations.')
print('RESULT: PASS')
