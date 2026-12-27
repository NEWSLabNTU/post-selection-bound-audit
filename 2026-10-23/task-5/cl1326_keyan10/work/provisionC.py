from base26 import *
import zipfile,io
origW=W
W=W/'C2'
C=Y/'coordC'
layout=h(W/'LAYOUT.json')
assert layout=='4de6718b484deb0579b22f6aa2b05002d1ef049d30a4e264b76fcf1e583c634d'
assert h(W/'REVIEW.sha256')=='8b3ff3cfc8903be9490c22b348953cf4654ed5937674c3bca7b8d219b05d8a22'
pins=json.loads(t(W/'LAYOUT.json'))
def sha(v):return hashlib.sha256(v).hexdigest()
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
for line in t(W/'REVIEW.sha256').splitlines():
 k,p=line.split('  ',1)
 assert h(T/p)==k,p
assert len(pins)==10
z=zipfile.ZipFile(W/'WF26C.zip')
raw=ast.literal_eval(t(W/'COLD26C.sh').split('RAW = ',1)[1].splitlines()[0])
assert set(raw)==set(z.namelist())==set(pins)|{'LAYOUT.json'}
for name,(digest,body) in raw.items():
 b=bytes.fromhex(body)
 assert sha(b)==digest==pins.get(name,layout) and b==z.read(name)
app=zipfile.ZipFile(io.BytesIO(z.read('WF_O_ENTRY.zip')))
m=json.loads(z.read('FILES.json'))
assert len(app.namelist())==19 and app.read('FILES.json')==z.read('FILES.json')
for f,k in m.items():assert sha(app.read(f))==k
def authenticated(n):
 p=log(n)
 data=json.loads(t(log(n,'meta.json')))
 assert data['host']=='10.4.42.241' and data['n']==n and data['rc']==0 and data['stdout_sha256']==h(p)
 return p.read_bytes()
for n in (9705,9736,9737,9738,9739):authenticated(n)
def literals(p):
 return {x.targets[0].id:ast.literal_eval(x.value) for x in ast.parse(p.read_bytes()).body if isinstance(x,ast.Assign) and isinstance(x.value,ast.Constant)}
const=literals(origW/'contract26.py')
assert const['CLAIMS']==h(V) and const['OWNER']==h(G) and const['OFF']==h(P/'PC_OFF_241.txt')
assert const['MAN']==h(A/'MANIFEST.json') and const['PREP']==h(A/'cold24/prepared_9691.json')
for k in ['REG','READY']:assert const[k] in t(log(9736))
if __name__=='__main__':print('PASS',layout,'25 review records, 10 layout entries + layout, 19 entry files. No execution.')

assert pins['registrar.py']==h(C/'registrarC2.py')
assert pins['FILES.json']==h(origW/'stage/FILES.json')
assert pins['bridge26.py']==h(W/'bridge26.py')
for n in (9740,9741,9743):authenticated(n)
assert 'DIAG26_CURRENT_ONLY' in t(log(9743))
assert json.loads(t(log(9742,'meta.json')))['rc']==3 and h(log(9742))=='2c94961f83c24f17007649497c4dd29f7562f8765671768dee8154548897659c'

for n in [9744,9745,9747,9748]:authenticated(n)
assert h(log(9746))=='6da5056cba8e09f1d17b3d5f9b87ada48a5a7c0d2c9ccb9e794b82513ca169c3'
assert 'present":[]' in t(log(9747)) and '2979329' in t(log(9747))
