from base25 import *
w=T/'cl1325_wf_origin'
p=Y/'coord'
for row in t(w/'REVIEW.sha256').splitlines():
 v,n=row.split()
 assert h(T/n)==v
s=t(w/'COLD_ONLY.sh')
old=ast.literal_eval(s.split('RAW = ',1)[1].split('\nDIR =')[0])
files={k:bytes.fromhex(b) for k,(v,b) in old.items()}
files['registrar.py']=(p/'registrar.py').read_bytes()
for k,b in files.items():
 ast.parse(b)
 if k in old:assert hashlib.sha256(b).hexdigest()==old[k][0]
files['LAYOUT.json']=(json.dumps({k:hashlib.sha256(b).hexdigest() for k,b in files.items()},sort_keys=True,separators=(',',':'))+'\n').encode()
put(p/'LAYOUT.json',files['LAYOUT.json'])
raw={k:(hashlib.sha256(b).hexdigest(),b.hex()) for k,b in files.items()}
s=s.split('RAW = ')[0]+'RAW = '+repr(raw)+'\nDIR ='+s.split('\nDIR =')[1]
s=s.replace("'wf_commit24.py','supply25.py'}","'wf_commit24.py','supply25.py','registrar.py','LAYOUT.json'}")
ast.parse(s.split("'COORD_ONLY'\n")[1].split('\nCOORD_ONLY')[0])
put(p/'wf25.sh',s)
for n in ['registrar.py','LAYOUT.json','wf25.sh']:print(n,h(p/n))
