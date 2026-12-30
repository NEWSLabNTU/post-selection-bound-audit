import sys,json,types,hashlib
from pathlib import Path
d=Path(__file__).resolve().parent
f=d/'custody10.py'
c=types.ModuleType('local')
c.__file__=str(f)
b=f.read_bytes()
assert hashlib.sha256(b).hexdigest()=='0ac242b42ea96c9880ac2cf87f7ca6919ac611e5f4d0a325bd0497bad6f079a5'
exec(compile(b,str(f),'exec'),vars(c))
sys.argv=['check','software']
c.main()
p,j,inv=c.boot()
print('10 signed register and five programs consistent')
fg,files,pins=p.original()
for k,name in [('S','side/service_q3.py'),('W','side/worker_q3.py'),('Z','side/deploy_q2.py'),('issue','issue'),('side','side'),('phase','phase')]:
    assert j.source(inv,k)==files[name]
old=json.loads(c.get(d.parent/'q09/candidate_30J/image09.json','fe60dfe6225779f201ffd5b141af7ac3deaed369d84ee8cf58fee585b3c1d0cb'))
assert set(old)==set(pins) and {k for k in pins if pins[k]!=old[k][1]}=={'side','phase','issue','side/service_q3.py'}
assert len([r for r in files['bill'].splitlines() if r.startswith(b'software\t')])==55
q=j.module(inv,'issue')
try:q.code(c.get(c.T/old['side/service_q3.py'][0],old['side/service_q3.py'][1]),'S')
except ValueError:pass
else:raise AssertionError
print('44 software roles, four deltas, old monitor rejected, worker retained')
i=dict(cell='NDPNet',purpose='control-supervise',attempt=j.ATTEMPT,domain='P12_ND_29Q_AUDIT10',sequence=1)
p.index(i)
try:p.index(dict(i,attempt='P12_ND_29Q09'))
except ValueError:pass
else:raise AssertionError
r=p.compose({'index':i,'epoch':j.EPOCH})
assert b'P12_ND_29Q10' in r and b'P12_ND_29Q09' not in r
assert r.count(b'ND_FOREGROUND_10')==2
assert p.read_failure(b'ND10_FAIL supervise ValueError\n')=='ND10_FAIL supervise ValueError'
assert f.read_bytes()==b
print('10 admin generation, mock command under original wrapper, failure grammar PASS')
