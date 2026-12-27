"""Exercise only the new local slot formatter. No real ticket or live call."""
from pathlib import Path
import hashlib,json,runpy,tempfile
from datetime import datetime
from unittest.mock import patch
d=Path(__file__).resolve().parent
f=d/'resource08p.py'
H=lambda b:hashlib.sha256(b).hexdigest()
b=f.read_bytes()
assert H(b)=='60c3abc565ff1bf751b7199715144d1ce542c1fda848c8be532e78ffb6b9c362'
ns=runpy.run_path(str(f))['handoff'].__globals__
p=ns['P']
row=(p/'resources02.out').read_bytes()
assert H(row)=='6e90da3f1520ab9469a001dc2c6c3495dd57d24fa3062fb82553d0c93f94fb0c'
for key,h in ns["pins"].items():ns["exact"](ns["OUT"]/(key+".json"),h)
# Fake challenge, decisions, clock, transfer folder and administrative record.
with tempfile.TemporaryDirectory() as tmp:
    z=Path(tmp)
    ns.update(P=z,OUT=z,msg='0'*64)
    for n in ('slot.py','contact08.py'):(z/n).write_bytes((p/n).read_bytes())
    for n in ('cmd','err','status'):(z/('resources03.'+n)).write_bytes((p/('resources02.'+n)).read_bytes())
    for key in ns['pins']:ns['pins'][key]='0'*64
    pincheck=ns['exact']
    ns['exact']=lambda path,h: None if h=='0'*64 else pincheck(path,h)
    end=datetime.fromisoformat(json.loads((z/'resources03.status').read_bytes())[1]).timestamp()
    raw=row.replace(b'28542, 83 apps 1',b'12288, 0 apps 0').replace(b'28542, 88 apps 1',b'12288, 0 apps 0')
    for name,v,age in [('busy',row,1),('short',raw.replace(b'12288,',b'12287,'),1),('old',raw,302),('idle',raw,2)]:
        (z/'resources03.out').write_bytes(v)
        with patch('time.time',return_value=end+age):
            try:ns['handoff']('resources03',H(v))
            except ValueError as e:
                assert str(e)==('fresh handoff' if name=='old' else 'unavailable') and name!='idle'
                assert not (z/'resource.json').exists()
                print(name,'rejected')
            else:
                assert name=='idle'
                j=json.loads((z/'resource.json').read_bytes())
                assert j['challenge']=='0'*64 and j['schedule']['mode']=='group_idle' and j['schedule']['resource_proof']==H(v)
                assert j['schedule']['duration_ns']==432000000000000
                print('synthetic local only',name,'ok')
