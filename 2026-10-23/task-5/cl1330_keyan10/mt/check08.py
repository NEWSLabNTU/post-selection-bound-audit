"""Review only. Hash PC sources and compare live admission predicates structurally."""
from pathlib import Path
import ast,hashlib
D=Path('cl829_mtr_formal_training_entry/exec')
B=D/'cl1330_mt'
L=B/'link08r2'
A,O=L/'auto139',L/'overlay'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(man,pin,split,root,base):
 assert sha(man)==pin
 result={}
 for line in man.read_text().splitlines():
  h,n=line.split(split)
  assert n==Path(n).name and n not in result
  p=root/n if (root/n).is_file() else base/n
  assert sha(p)==h,n
  if n.endswith('.py'):ast.parse(p.read_bytes())
  result[n]=p
 print(len(result),'verified',pin)
 return result
pc=check(A/'DELTA.tsv','617e58930733a09b82123f7d9077e8e8790fe1346eb81eb80529d795c4d27004','\t',A,A)
worker=check(O/'PACKAGE.sha256','6900300c83b7de8110129248bd283a78d49fc1a71ac1aa58b4c98522cfa8ff65','  ',O,D/'cl1311_mtr139_r2')
assert len(pc)==7 and len(worker)==22
assert (A/'terminal07.py').read_bytes()==(O/'terminal07.py').read_bytes()
assert sha(O/'aggregate30.py')==sha(Path('cl1330_keyan10/mt/aggregate30.py'))
assert {n for n,p in worker.items() if p.parent==O}=={'pair139.py','terminal07.py','control.py','site139.py','aggregate30.py'}
def fn(p,n):
 return next(x for x in ast.parse(p.read_bytes()).body if isinstance(x,ast.FunctionDef) and x.name==n)
for name in ('room30','available30'):
 assert ast.dump(fn(A/'parent.py',name))==ast.dump(fn(O/'site139.py',name)),name
print('same room30, available30, terminal07 and signed census')
def compare(n,h):
 p=L/n
 assert sha(p)==h
compare('testlinux3.py','3d0c0cbd1fe9bb68d299de339833c782a8b6c66cfa850d012cf2302670a420f9')
compare('sim3.txt','2f6e370c566292d7a327717dabe3ca8b226db55daf04ac3d70517814205d074f')
print('reviewed PC synthetic receipt',sha(L/'sim3.txt'))
