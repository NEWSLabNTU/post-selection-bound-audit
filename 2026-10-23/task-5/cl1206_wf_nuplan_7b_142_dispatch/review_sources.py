import hashlib,json,ast
from pathlib import Path
root=Path(r'wayformer_posttraining_ports\policy31\cl1206_7b')
fit=root/'fit241'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
s=json.loads((fit/'sign.json').read_text())
assert s['shell']==sha(fit/'code/launch/blindfit_launch.sh') and s['launcher']==sha(fit/'launch241.py')
for k,v in s['systems'].items():
 p=fit/(k+'.json')
 assert sha(p)==v['binding']
 b=json.loads(p.read_text())
 assert b['system']==int(k) and b['mode']=='real' and b['runtime']['device']=='cpu'
 for a,h in b['code'].items():
  path=fit/'code'/a
  assert path.resolve().is_relative_to((fit/'code').resolve()) and sha(path)==h
 print(k,len(b['code']),v['manifest'],b['publish_delay_s'],b['publish_period_s'])
for path in (root/'host142r2').glob('*.py'):ast.parse(path.read_text())
for path in (root/'apply').glob('*.py'):ast.parse(path.read_text())
for name in ('REPORT_CL1206C_142','REPORT_CL1206C_LOG_r2','REPORT_CL1206_FIRST_r3'):
 assert 'RESULT: PASS' in (root/('CLAIMS_'+name+'.txt')).read_text(encoding='utf-8-sig')
 print(name,sha(root/(name+'.md')))
print('142 staging',json.loads((root/'host142r2/inventory.review.json').read_text())['state'])
