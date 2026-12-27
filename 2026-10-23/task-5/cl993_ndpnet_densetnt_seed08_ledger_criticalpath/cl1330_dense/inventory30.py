"""Static inventory only, no imports of candidates, no network."""
from pathlib import Path
import json,hashlib,difflib,symtable,builtins,ast
a=Path(__file__).resolve().parent
d=a/'outer30'
old=Path('cl1329_keyan11/newnum/a03/r2/e9_a03')
sha=lambda b:hashlib.sha256(b).hexdigest()
wire=lambda x:json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False).encode()
m=(a/'FILES.json').read_bytes()
assert sha(m)=='0275e89abc463ebf97a8b49cd8b97b1e3f1de4ee28ef422fa1cb53f99406c40f'
m=json.loads(m)
assert len(m)==96 and all(sha((a/'tree'/n).read_bytes())==h for n,h in m.items())
names='worker24 admin24 pc24 leg24 dependencies24'.split()
h0='ab9df764f6da06455ca0ce9d7c0575d1dfbb3055516f2d3a023c6e29130fd8be 03f18f841bc7021b1c4f0500d53b71ed34190dd2b0ed45dc1bc4f7afaf913fed 312995b950b8abacd2f9aed8e1a15e23ecfc52f85edcec2a3fdc01b4ec9c2dcd cf9326d03c1e50a3a49acac57d662a701aee3e086ce19f5b1e1cac35957e0a71 c446ea37020f75a89d03f70f9f2a1233270fd18aaf3acba7730beaf170c12acf'.split()
pins={};delta=[]
def walk(t):
 for v in t.get_symbols():
  if v.is_referenced() and v.is_global():
   assert v.get_name() in tab.get_identifiers() or hasattr(builtins,v.get_name()),(t.get_name(),v.get_name())
 for c in t.get_children():walk(c)
for name,h in zip(names,h0):
 n=name+'.py'
 before=(old/n).read_bytes();assert sha(before)==h
 b=(d/n).read_bytes()
 s=b.decode()
 pins[n]=sha(b)
 tab=symtable.symtable(s,n,'exec');walk(tab)
 for node in ast.parse(s).body:
  if isinstance(node,ast.Assign) and getattr(node.targets[0],'id',None)=='INSTALL':ast.parse(node.value.value)
 delta.extend(difflib.unified_diff(before.decode().splitlines(True),s.splitlines(True),'e9_a03/'+n,'outer30/'+n))
print('tree',len(m),'bundle',sha(wire(pins)))
for host in ['118','241']:
 subset={n:h for n,h in m.items() if host=='241' or n.startswith('bridge/') or n in ('activation24.py','pair24.py','custody24.py','profile13.py','registry_ab.py','binding14.py','pair_admin.py')}
 subset.update({n:h for n,h in pins.items() if n!='pc24.py'})
 print(host,len(subset),sha(wire(subset)))
 (a/('outer30_'+host+'.json')).open('xb').write(wire(subset))
(a/'outer30.json').open('xb').write(wire(pins))
(a/'outer30.diff').open('xb').write(''.join(delta).encode())
