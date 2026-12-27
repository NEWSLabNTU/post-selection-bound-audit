"""PC-only construction, never loads a candidate module or issues a run."""
import ast,hashlib,difflib,json,zipfile,io,re
from pathlib import Path
D=Path(__file__).resolve().parent
A=D.parent/'a03'
T=A.parent.parent
H=lambda b:hashlib.sha256(b).hexdigest()
def put(n,b):
 with (D/n).open('xb') as f:f.write(b)
 print(n,len(b),H(b))
def dump(o):return (json.dumps(o,indent=2)+'\n').encode()
def readzip(b):
 with zipfile.ZipFile(io.BytesIO(b)) as z:
  assert len(set(z.namelist()))==len(z.namelist())
  return {k:z.read(k) for k in z.namelist()}
def pack(m):
 b=io.BytesIO()
 with zipfile.ZipFile(b,'w') as z:
  for n,raw in sorted(m.items()):z.writestr(zipfile.ZipInfo(n),raw)
 return b.getvalue()
def edit(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
def change(b):
 return b.replace(b'HP07-a03',b'HP07-a04').replace(b'pair1303_a03',b'pair1303_a04')
def remap(b,m):
 for k,v in m.items():b=b.replace(k.encode(),v.encode())
 return b
def prior(n):
 p=T/'cl131_post_seed2_tools/phase_b/ssh_log'/('%d_10.4.42.241'%n)
 m=json.loads((p/'meta.json').read_bytes())
 b=(p/'stdout.txt').read_bytes()
 assert H(b)==m['stdout_sha256'] and m['rc']==0
 return b
b=(A/'bound24_r2.zip').read_bytes()
assert H(b)=='78d9ae1b477bcd1f8f5418cf71207983836ad58f56e9e13f1a9660c1310c1fa0'
z=readzip(b)
B='cl1312_hp_origin/code_only.zip'
F='cl1312_hp_origin/files.json'
O='cl1312_hp_origin/origin_outer.py'
v=readzip(z[B])
u={k:change(x) for k,x in v.items() if k!='files.json'}
assert len(z)==22 and len(u)==51
J=T/'cl1329_keyan10/a03'
core='cl1306_keyan10/auto/core/'
P,R,K=core+'policy.py',core+'runner.py','cl1307_hp_heldout/pins.py'
for n,h in [('scope29.py','14db235a9529a43c4697d3235c132858e06b23ecf4d59d14c156a6327805ef0e'),('split29.py','adf92143ea904f79019036cdf4b802ecf57621d154285e4c682117b5fc91e2c0')]:
 u[core+n]=(J/n).read_bytes()
 assert H(u[core+n])==h
s=u[P].decode()
s=edit(s,'def policy(m,a,ws,menus,speed):','def policy(m,a,ws,menus,speed,ridge):')
assert s.count('m.ACT.ridge(')==2
s=s.replace('m.ACT.ridge(','ridge(')
s=edit(s,'def preflight(m,seed,ws,a):','def preflight(m,seed,ws,a,ridge,private):')
s=edit(s,'for w in ws],speed)','for w in ws],speed,ridge)')
s=edit(s,'def execute(m,ad,seed,ws,a,plans,sink):','def execute(m,ad,seed,ws,a,plans,sink,ridge):')
s=edit(s,'for v in streams],speed)','for v in streams],speed,ridge)')
a=s.index('        true_old=anchor(')
b=s.index('        for k in old:',a)
s=s[:a]+"""        import sys
        from . import split29
        true_old,H=split29.strict(m,sys.modules[__name__],w,i,h,hp,private)
"""+s[b:]
u[P]=s.encode()
s=u[R].decode()
s=edit(s,'def child(guard,seed,sock):',"""def scoped(site,m):
    from pathlib import Path
    import numpy as np
    from .scope29 import ScopedRidge,LIB
    path=Path(np.__file__).resolve().parent.parent/'numpy.libs'/LIB
    return ScopedRidge(site.parent_pid,site.child_pid,m.ACT.ridge,path)

def child(guard,seed,sock):""")
s=edit(s,'        plans=policy.preflight(m,seed,ws,a)',"""        ridge=scoped(guard.site,m)
        plans=policy.preflight(m,seed,ws,a,ridge,guard.site.private_first)""")
s=edit(s,'policy.execute(m,ad,seed,ws,a,plans,sink)','policy.execute(m,ad,seed,ws,a,plans,sink,ridge)')
u[R]=s.encode()
W='cl1307_keyan10/hp/workers.py'
u[W]+=b"""
    def private_first(self,flags):
        # Only split29's fixed Boolean tree. First failure in this child, private root only.
        def boolean(x):
            if type(x) is dict:return all(boolean(v) for v in x.values())
            if type(x) is tuple:return all(boolean(v) for v in x)
            return type(x) is bool
        need(os.getpid()==self.child_pid and os.getppid()==self.parent_pid and not self.active)
        need(boolean(flags))
        put(self.fd,'child%d.split'%(SEEDS.index(self.seed)+1),wire(flags))
"""
u[K]=remap(u[K],{H(v[k]):H(u[k]) for k in (P,R)})
for n in ['scope29.py','split29.py']:
 u[K]+=("\nCORE['core/"+n+"']='"+H(u[core+n])+"'\n").encode()
parent='cl1307_hp_heldout/parent_r2.py'
combo='cl1307_hp_combo/combo.py'
u[parent]=remap(u[parent],{H(v[k]):H(u[k]) for k in (combo,'cl1307_hp_combo/origin_r5.py')})
files={k:H(x) for k,x in sorted(u.items())}
u['files.json']=(json.dumps(files,indent=1)+'\n').encode()
blob=pack(u)
tree=H((json.dumps(sorted(files.items()),separators=(',',':'))+'\n').encode())
spec=json.loads(z['projection.json'])
projected=dict(MANIFEST=H(u['files.json']),TREE=tree,BUNDLE=H(blob),LINK=H(u['hp07_fd.py']),OBJECTS=spec['projected']['OBJECTS'],combo=H(u[combo]),parent=H(u[parent]))
mp={spec['projected'][k]:x for k,x in projected.items()}
plan=change(z['PLAN.tsv'])
assert plan.count(b'HP07-a04')==18
mp[H(z['PLAN.tsv'])]=H(plan)
w={k:remap(change(x),mp) if k.endswith('.py') else x for k,x in z.items()}
w[B],w[F],w['PLAN.tsv']=blob,u['files.json'],plan
w[O]=edit(edit(w[O],b'len(files)==51',b'len(files)==53'),b'len(z.namelist())==52',b'len(z.namelist())==54')
rows=[]
for row in z['pins.tsv'].decode().splitlines():
 h,p=row.split('\t')
 n=p.replace('\\','/')
 assert h==H(z[n])
 rows.append(H(w[n])+'\t'+p+'\n')
w['pins.tsv']=''.join(rows).encode()
mp[H(z['pins.tsv'])]=H(w['pins.tsv'])
for k in w:
 if k.endswith('.py'):w[k]=remap(w[k],mp)
spec.update(plan=H(plan),pins=H(w['pins.tsv']),projected=projected)
for row in spec['modules'].values():row['sha256']=H(w[row['path']])
for k,row in spec['files'].items():
 n='pins.tsv' if k.endswith('pins.tsv') else k
 row['review_only']=H(w[n] if n in w else u[n])
w['projection.json']=dump(spec)
w['server_call.py']=edit(w['server_call.py'],H(z['projection.json']).encode(),H(w['projection.json']).encode())
patch=[]
for scope,old,new in [('guest',v,u),('outer',z,w)]:
 for k,x in new.items():
  if k.endswith('.py'):
   ast.parse(x,feature_version=(3,10))
   assert b'HP07-a03' not in x and b'pair1303_a03' not in x
   for key,val in old.items():
    if val!=new[key]:assert H(val).encode() not in x
  if k!=B and old.get(k)!=x:
   path=scope+'/'+k
   patch.extend(difflib.unified_diff(old.get(k,b"").decode().splitlines(True),x.decode().splitlines(True),'a/'+path,'b/'+path))
bound=pack(w)
bindings=dict(projected,PLAN=H(plan),PINS=H(w['pins.tsv']),PROJECTION=H(w['projection.json']),BUNDLE24=H(bound),GRANT=spec['grant'],REVIEW=H(w['rhp21c.txt']),members={n:H(x) for n,x in w.items()})
put('bound24_r2.zip',bound)
put('bindings.json',dump(bindings))
put('bound.diff',''.join(patch).encode())
