from c22 import *
import ast
a=a22/'batch22'
bund=a/'REVIEW_INPUTS.json'
assert h(bund)=='153b966dce17082e7d70ada8f86ab30d4a6ebac45ca7d3b218288fd653678343'
m=json.loads(t(bund))
for n,d in m['pins'].items():assert h(a/n)==d
pkg=a/'package'
p=json.loads(t(pkg/'MANIFEST.B1'))
assert len(p)==21 and h(pkg/'batch08.py')==h(P/'batch08.py')
for n,d in p.items():
 assert h(pkg/n)==d
 if n.endswith('.py'):ast.parse(t(pkg/n),feature_version=(3,10))
print('Batch static hashes',len(p),len(m['pins']),'terminal',h(a/'terminal07.sh'))
print('07 close reviewer',h(B/'rvclose22.txt'))
for f in (P/'b3').glob('*.py'):assert h(f) in t(B/'rvclose22.txt') or f.name=='open22.py'
assert h(a/'terminal07.sh') in t(B/'rvclose22.txt')
q=m['capacity_bytes']
assert q['D1_min_available_after_staging']==15*10**9+2*10**9+1024000000+3000000000+3100000000
assert q['NAS_before_plan_min']==1052420000000+1000000000+13*3100000000
print('Batch min, site and other commitments extra',q['D1_min_available_after_staging'],q['NAS_before_plan_min'])
ab=P/'b3/r2'
rows=t(ab/'AB.sha256').splitlines()
base=set(t(dt18/'AB.sha256').splitlines())
assert len(rows)==33 and len(set(rows)&base)==23
for row in rows:
 if row in base:continue
 d,n=row.split('  ')
 src=ab/'AB'/n
 if not src.exists():src=(P if n=='bridge/plan07.py' else P/'b3')/Path(n).name
 assert h(src)==d
 ast.parse(t(src),feature_version=(3,10))
f=P/'b3/r3/AB_inputs22.py';g=P/'b3/r3/site22.py'
assert h(ab/'AB.sha256') in t(f) and h(f) in t(g)
assert "g['attempt']=='DT-B1-CL1307-a01'" not in t(f)
assert "g['attempt']==seed['id']" in t(f)
print('PC only 23 unchanged rows + 10 verified delta files. Latest external pair',h(f),h(g))
print('07 close conditional. 08 empty. No actual AB grant, transfer or private use.')
