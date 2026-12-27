"""PC only. Repackage the reviewed delta, no authority and no deployment."""
from pathlib import Path
import io,hashlib,csv,zipfile,json
P=Path(__file__).resolve().parent
A=P.parent/'first22_r2'
U=P.parent/'verify22'
def H(b):return hashlib.sha256(b).hexdigest()
def need(x):
    if not x:raise ValueError('rebind mismatch')
def take(p,h):
    b=p.read_bytes()
    need(H(b)==h)
    return b
def put(n,b):
    with (P/n).open('xb') as f:f.write(b)
    take(P/n,H(b))
    print(n,H(b))
old='c343e3ff3388d2f1b60d226e2bdd268ed59beba36879d3d41843237f79064d81'
new='add107d48f49895f2cf86690686b52ad4e27435b3698f58aa25ae27d44309297'
index='f0b3c3104d35562a306a6e0efb1c874ee8cdafef2bfe2cf677f1c86d1f80b13d'
recipe='096afd7b83848b9dc05cfa5ab77a1ced3d251fe9f2c5c245cb6744b5b9df7dae'
key='code/apply_session.py'
with zipfile.ZipFile(io.BytesIO(take(A/'COLD.zip','7bb54e976aeafb17fc8869d349c752fefcd537884431463710f959287e3b02bb'))) as z:
    prev={n:z.read(n) for n in z.namelist()}
need(len(prev)==64 and H(prev[key])==old)
new_assets=dict(prev)
new_assets[key]=take(U/'apply_session.py',new)
table=take(A/'SOURCES.tsv','572028813de12eeb06f863e73d5b20ecfd23173db4a4a66e8211388fcb2618d8').decode()
lines=table.splitlines(True)
rows=[n for n,l in enumerate(lines) if l.startswith('apply_session.py\t'+old+'\t')]
need(len(rows)==1)
lines[rows[0]]='apply_session.py\t'+new+'\t'+str(U/'apply_session.py')+'\n'
table=''.join(lines)
code={}
for row in csv.DictReader(io.StringIO(table),delimiter='\t'):
    n=row['relative_to_code']
    b=take(Path(row['candidate_on_PC']),row['sha256'])
    need(b==new_assets['code/'+n])
    compile(b,n,'exec')
    code[n]=H(b)
pins=take(A/'COLD.tsv',index).replace(old.encode(),new.encode())
need(pins==''.join(H(b)+'\t'+n+'\n' for n,b in sorted(new_assets.items())).encode())
cfg=take(A/'RECIPE.json',recipe)
need(cfg.count(old.encode())==1)
cfg=cfg.replace(old.encode(),new.encode())
need(len(code)==54 and json.loads(cfg)['sources']==code and json.loads(cfg)['state']=='UNBOUND')
trust=take(A/'trust241.py','1bdd7b0a33af1931ea2e007c4e024201d93984d6e26948062e75b9b7b8a597bb')
for old_h,new_h in ((index,H(pins)),(recipe,H(cfg))):
    need(trust.count(old_h.encode())==1)
    trust=trust.replace(old_h.encode(),new_h.encode())
compile(trust,'trust241.py','exec')
buf=io.BytesIO()
with zipfile.ZipFile(buf,'w') as z:
    for n,b in sorted(new_assets.items()):z.writestr(zipfile.ZipInfo(n),b)
with zipfile.ZipFile(io.BytesIO(buf.getvalue())) as z:
    need(z.testzip() is None and len(z.namelist())==64 and set(z.namelist())==set(prev))
    need([n for n in prev if prev[n]!=z.read(n)]==[key] and H(z.read(key))==new)
put('SOURCES.tsv',table.encode())
put('COLD.zip',buf.getvalue())
put('COLD.tsv',pins)
put('RECIPE.json',cfg)
put('trust241.py',trust)
put('environment.json',take(A/'environment.json',H(new_assets['config/environment.json'])))
