import ast,difflib,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
V=D.parent/'cl1005_multi_object_autobot_dev/heldout_port/cl1330_q6'
def h(b):return hashlib.sha256(b).hexdigest()
def read(p,pin):
 b=p.read_bytes()
 if h(b)!=pin:raise ValueError(p.name)
 return b
read(V/'connection.diff','d0bd6a0304a905a132128f5115d41e759680840e29c9c9231704a4c9849c60f3')
tree=ast.parse(read(V/'connect.py','fa78f66065266b1bfe705f522ab69c9276fd57766c3b72dc04d1a68338c02b92'))
rules=ast.literal_eval(next(x for x in tree.body if isinstance(x,ast.For)).iter.func.value)
pins=read(D/'q6.tsv','7e6a3df28f0b428284650aea521d460863010e25ea64e55bdf44b7f13c2112ed')
base={n:read(D/'q6'/n,s) for s,n in (l.split('\t') for l in pins.decode().splitlines())}
out=dict(base)
out['supply.py']=read(V/'supply.py','dfb238fb457efc8a259b2ed33a7a34ad10275fdd03981e50cb31778792dcc0bd')
rules['ho_label.py'].append(('        extra30.gate(W,reg,want,differing_fields)',"        U.need(supply.verify24(W,reg,want,differing_fields)==24,'independent registered comparison')\n        extra30.gate(W,reg,want,differing_fields)"))
rules['config30.py']=[("branch in ('A','C','OFF')","branch in ('A','C')")]
rules['site_entry.py']=[("self.disclosure in ('A', 'C', 'OFF')","self.disclosure in ('A', 'C')")]
for n,L in rules.items():
 a=base[n].decode()
 for old,new in L:
  x,y=[k.replace('LABEL_FILES = (',"LABEL_FILES = ('config30.py',") for k in (old,new)]
  if a.count(x)!=1:raise ValueError(x)
  a=a.replace(x,y)
 out[n]=a.encode()
out['site_bootstrap.py']=(D/'site_bootstrap.py').read_bytes()
patch=''
for n,b in sorted(out.items()):
 if n.endswith('.py'):compile(b,n,'exec')
 patch+=''.join(difflib.unified_diff(base.get(n,b'').decode().splitlines(True),b.decode().splitlines(True),fromfile='a/'+n,tofile='b/'+n))
target=D/'ac'
target.mkdir()
for n,b in out.items():(target/n).write_bytes(b)
(D/'ac.diff').write_bytes(patch.encode())
(D/'ac.tsv').write_bytes(''.join(h(b)+'\t'+n+'\n' for n,b in sorted(out.items())).encode())
print('merged',len(out),h((D/'ac.tsv').read_bytes()))
