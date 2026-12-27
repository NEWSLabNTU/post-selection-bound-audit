from pathlib import Path
from types import SimpleNamespace as NS
import ast,hashlib
T=Path(__file__).resolve().parents[2]
R=T/'cl829_mtr_formal_training_entry/exec/cl1330_mt/review7'
q=R/'code'
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert h(q/'FILES.tsv')=='49b326e92f26eac1f89745b1a117ce8c0f844988b774b79fd9bdf82bc614189a'
rows=[s.split('\t') for s in (q/'FILES.tsv').read_text().splitlines()]
assert len(rows)==30 and all(h(q/n)==d for d,n in rows)
assert [n for d,n in rows if h(R.parent/'review5/code'/n)!=d]==['site241.py']
assert h(R/'bind_parent.py')=='1186ad052c4ee257f9049d996e6677b3b982c7101c0b854ab0fad5ba9dbaa122'
print('30/30',h(q/'site241.py'),h(R/'bind_parent.py'))
f,=[n for n in ast.parse((q/'site241.py').read_bytes()).body if isinstance(n,ast.FunctionDef) and n.name=='credit30']
p=dict(boot='a11acd87-d3ec-4314-b818-3d5377592b66',k6_tick=31464776,credit_anon=True)
class Fake:
 def __init__(self,s):self.s=s
 def __truediv__(self,n):return Fake(self.s+'/'+n)
 def stat(self):return NS(st_uid=1000090,st_dev=2,st_ino=self.s,st_size=9686609744,st_blocks=18919160)
 def iterdir(self):return [self/str(n) for n in range(count)]
 def read_text(self):
  if self.s.endswith('boot_id'):return p['boot']
  if self.s.endswith('/status'):return f'VmRSS: 17000000 kB\nVmSwap: {swap} kB\nRssAnon: {anon} kB'
  raise AssertionError(self.s)
 def read_bytes(self):
  return (') '+' '.join(['R']+['0']*18+[str(tick)])).encode()
ns=dict(Path=Fake,UID=1000090,os=NS(readlink=lambda f:'/memfd:k6-rows (deleted)'))
exec(compile(ast.Module(body=[f],type_ignores=[]),'credit','exec'),ns)
b=29059829232
for count,swap,tick,anon,on,expected in [(3,0,31464776,16000000,True,b+16000000*1024),(3,0,31464776,16000000,False,b),(2,0,31464776,16000000,True,0),(3,1,31464776,1,True,0),(3,0,31464777,1,True,0),(3,0,31464776,18000000,True,0)]:
 x=ns['credit30'](dict(p,credit_anon=on))
 print('actual',x,'expected',expected)
 assert x==expected
print('PASS review7 credit only; synthetic')
