from c22 import *
import ast,difflib,base64
a=a22/'batch22';b=a22/sys.argv[1]
assert b!=a and b.parent==a22
p=b/'package'
check=json.loads(t(b/'REVIEW_INPUTS.json'))
for name,pin in check['pins'].items():assert h(b/name)==pin
def manifest(base):
 path=base/'package/MANIFEST.B1'
 obj=json.loads(t(path))
 assert len(obj)==21
 for name,d in obj.items():assert h(path.parent/name)==d
 return obj
old=manifest(a);fresh=manifest(b)
delta={k for k in old if old[k]!=fresh[k]}
assert delta=={'keeper22.py','barrier22.py'} and set(old)==set(fresh)
stage=t(b/'stage.sh')
encoded=stage.split("json.loads(r'''")[1].split("'''")[0]
data=json.loads(encoded)
assert set(data)==set(fresh)|{'MANIFEST.B1'}
for k,x in data.items():assert base64.b64decode(x,validate=True)==(p/k).read_bytes()
assert h(p/'MANIFEST.B1') in stage
def strip(s,x):
 return s.split("json.loads(r'''")[0].replace(x,'REPLACED')+s.split("'''")[-1].replace(x,'REPLACED')
assert strip(stage,h(p/'MANIFEST.B1'))==strip(t(a/'stage.sh'),h(a/'package/MANIFEST.B1'))
for k in ('stage.sh','invoke.sh','package/issue.sh','package/MANIFEST.B1','REVIEW_INPUTS.json'):
 print(k,h(b/k))
for k in sorted(delta):
 f=p/k
 print(k,h(f))
 ast.parse(t(f),feature_version=(3,10))
 for row in difflib.unified_diff(t(a/'package'/k).splitlines(),t(f).splitlines(),n=1):print(row)
print('All source and embedded package bytes verified. No runtime test or host contact.')
