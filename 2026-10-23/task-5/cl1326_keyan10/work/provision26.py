from base26 import *
import zipfile,io
layout=h(W/'LAYOUT.json')
assert layout=='5a9f9fa9ef1a27560c9ae33d6f918a7b16fe50c87a9cc8c26f476d61ae8d5a52'
assert h(W/'REVIEW.sha256')=='25bd65e754611ee80142665bd003cd47acf71efdd3a8857a08ba4302165fa798'
pins=json.loads(t(W/'LAYOUT.json'))
def sha(v):return hashlib.sha256(v).hexdigest()
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
for line in t(W/'REVIEW.sha256').splitlines():
 k,p=line.split('  ',1)
 assert h(T/p)==k,p
assert len(pins)==10
z=zipfile.ZipFile(W/'WF26.zip')
raw=ast.literal_eval(t(W/'COLD26.sh').split('RAW = ',1)[1].splitlines()[0])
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
const=literals(W/'contract26.py')
assert const['CLAIMS']==h(V) and const['OWNER']==h(G) and const['OFF']==h(P/'PC_OFF_241.txt')
assert const['MAN']==h(A/'MANIFEST.json') and const['PREP']==h(A/'cold24/prepared_9691.json')
for k in ['REG','READY']:assert const[k] in t(log(9736))
if __name__=='__main__':print('PASS',layout,'25 review records, 10 layout entries + layout, 19 entry files. No execution.')
