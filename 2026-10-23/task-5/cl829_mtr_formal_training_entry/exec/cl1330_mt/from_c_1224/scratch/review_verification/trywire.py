import sys,types,json,hashlib
from pathlib import Path
P=Path(__file__).resolve().parent/'tail08x/ocert08_r3'
m=types.ModuleType('wire');m.__file__=str(P/'wire.py');exec(compile((P/'wire.py').read_bytes(),str(P/'wire.py'),'exec'),m.__dict__)
print('L',m.L,'exists',m.L.exists())
real=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/tail08/ocert08_r3/wire.py').resolve().parent
print('real L',real.parent/'link08prod',(real.parent/'link08prod').exists(),'| one up',(real.parents[1]/'link08prod/contact08.py').exists())
try:m.send('issue',b'x')
except Exception as e:print(type(e).__name__,e)
# expired-ticket check with the original room30 text
E=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
src=(E/'link08prod/overlay/site139.py').read_text();a=src.index('def room30');b=src.index('def available30');ns={};exec(src[a:b],ns)
s=json.loads(Path('D:/Codex/2026-10-23/task-5/cl1330_keyan10/mt/decision08p/resource.json').read_text())['schedule'];s['duration_ns']=1
for name,now,free in (('valid, 40000 free',1797990000*10**9,40000),('valid, 20000 free',1797990000*10**9,20000),('expired, 40000 free',s['expires_ns']+1,40000)):
    print(name,ns['room30'](s,now,free,True,100*2**30,0,12288,0))
