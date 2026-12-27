from pathlib import Path
import ast,difflib,hashlib,io,json,re,zipfile
D=Path(__file__).resolve().parent
T=D.parent
J=T/'cl1329_keyan10'
out=D/'a02'
H=lambda b:hashlib.sha256(b).hexdigest()
wire=lambda x:json.dumps(x,separators=(',',':'),allow_nan=False).encode()
def unpack(b):
 with zipfile.ZipFile(io.BytesIO(b)) as z:
  assert len(z.namelist())==len(set(z.namelist()))
  return {n:z.read(n) for n in z.namelist()}
def pack(m):
 f=io.BytesIO()
 with zipfile.ZipFile(f,'w') as z:
  for n,b in sorted(m.items()):z.writestr(zipfile.ZipInfo(n),b)
 return f.getvalue()
def diag(n,b):
 patch=(D/'pre_failure29.patch').read_text().split('--- a/'+n+'\n')[1].split('--- a/')[0]
 for group in re.split(r'^@@.*\n',patch,flags=re.M)[1:]:
  lines=group.splitlines(True)
  old=''.join(x[1:] for x in lines if x[0]!='+').encode()
  new=''.join(x[1:] for x in lines if x[0]!='-').encode()
  assert b.count(old)==1
  b=b.replace(old,new)
 return b
def change(b):
 return b.replace(b'HP07-a01',b'HP07-a02').replace(b'pair1303',b'pair1303_a02')
def replace(b,mp):
 for x,y in mp.items():b=b.replace(x.encode(),y.encode())
 return b
src=(J/'hp29/bound24_r2.zip').read_bytes()
assert H(src)=='507e6421aa5f2d09f1f5a4c4cb61561b67eb68f41e7de17fb7fc512fdcf4291f'
assert H((D/'pre_failure29.patch').read_bytes())=='61ff03ed1135380bc2dc0cb6210d4e89332a8f3e97798bc0c08286335bb911fe'
z=unpack(src)
B='cl1312_hp_origin/code_only.zip'
O='cl1312_hp_origin/origin_outer.py'
F='cl1312_hp_origin/files.json'
v=unpack(z[B])
s=json.loads(z['projection.json'])
assert len(z)==22 and len(v)==52 and v['files.json']==z[F]
u={k:change(b) for k,b in v.items() if k!='files.json'}
u['entry.py']=diag('entry.py',u['entry.py'])
parent='cl1307_hp_heldout/parent_r2.py'
combo='cl1307_hp_combo/combo.py'
u[parent]=replace(u[parent],{H(v[k]):H(u[k]) for k in (combo,'cl1307_hp_combo/origin_r5.py')})
files={k:H(b) for k,b in sorted(u.items())}
u['files.json']=(json.dumps(files,indent=1)+'\n').encode()
blob=pack(u)
new=dict(MANIFEST=H(u['files.json']),TREE=H(wire(sorted(files.items()))+b'\n'),BUNDLE=H(blob),LINK=H(u['hp07_fd.py']),OBJECTS=s['projected']['OBJECTS'],combo=H(u[combo]),parent=H(u[parent]))
mp={s['projected'][k]:x for k,x in new.items()}
plan=change(z['PLAN.tsv'])
assert plan.count(b'HP07-a02')==18
mp[H(z['PLAN.tsv'])]=H(plan)
private=(D/'origin_outer_private29_r2.py').read_bytes()
assert H(private)=='d3408698cc10b64e018968d501b0edef99b4e20986c526eeec619ba02e4c25d5'
w={k:replace(change(b),mp) if k.endswith('.py') else b for k,b in z.items()}
w[O]=replace(change(diag(O,private)),mp)
w[B]=blob
w[F]=u['files.json']
w['PLAN.tsv']=plan
pins=[]
for line in z['pins.tsv'].decode().splitlines():
 old,path=line.split('\t')
 name=path.replace('\\','/')
 assert old==H(z[name])
 pins.append(H(w[name])+'\t'+path+'\n')
w['pins.tsv']=''.join(pins).encode()
mp[H(z['pins.tsv'])]=H(w['pins.tsv'])
for k in w:
 if k.endswith('.py'):w[k]=replace(w[k],mp)
s.update(plan=H(plan),pins=H(w['pins.tsv']),projected=new)
for row in s['modules'].values():row['sha256']=H(w[row['path']])
for k,row in s['files'].items():
 name='pins.tsv' if k.endswith('pins.tsv') else k
 row['review_only']=H(w[name] if name in w else u[name])
w['projection.json']=(json.dumps(s,indent=2)+'\n').encode()
w['server_call.py']=re.sub(rb"PROJECTION = '[a-f0-9]{64}'",b"PROJECTION = '"+H(w['projection.json']).encode()+b"'",w['server_call.py'])
patch=[]
for group,old,now in [('guest',v,u),('outer',z,w)]:
 for k,b in now.items():
  if k.endswith('.py'):
   ast.parse(b,feature_version=(3,10))
   assert b'HP07-a01' not in b
  if k!=B and b!=old[k]:
   name=group+'/'+k
   patch.extend(difflib.unified_diff(old[k].decode().splitlines(True),b.decode().splitlines(True),'a/'+name,'b/'+name))
for k,b in v.items():
 if k not in ('files.json',) and b!=u[k]:
  for name,c in u.items():
   if name.endswith('.py'):assert H(b).encode() not in c
for old,newh in mp.items():
 if old!=newh:
  for n,b in w.items():
   if n.endswith('.py'):assert old.encode() not in b
assert all(H(u[n])==h for n,h in json.loads(w[F]).items())
bound=pack(w)
bindings=dict(new,PLAN=H(plan),PINS=H(w['pins.tsv']),PROJECTION=H(w['projection.json']),BUNDLE24=H(bound),GRANT=s['grant'],REVIEW=H(w['rhp21c.txt']),members={k:H(b) for k,b in w.items()})
def save(n,b):
 with (out/n).open('xb') as f:f.write(b)
 print(n,H(b),len(b))
out.mkdir(exist_ok=True)
save('bound24_r2.zip',bound)
save('bindings.json',(json.dumps(bindings,indent=2)+'\n').encode())
save('bound.diff',''.join(patch).encode())
print(new)
