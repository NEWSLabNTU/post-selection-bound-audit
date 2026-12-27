from pathlib import Path
import json,hashlib
p=Path(__file__).parent/'project_r2.sh'
s=p.read_text()
ns={'__name__':'fixture'}
exec(compile(s.split("<<'WF_K2'\n")[1].rsplit('\nWF_K2',1)[0],'<fixture>','exec'),ns)
keys=ns['FIELDS']
assert len(keys)==len(set(keys))==14
seeds=ns['SEEDS']
g=[[i,[['n',5858],['point',-1],['low',-2],['high',-0.5],['pass',True]]] for i in seeds]
part=[[k,[['n',35],['mean',-2.5],['ci95',[-3.,1.]],['median',99]]] for k in keys]
f=[[i,part+[['other',123]]] for i in seeds]
z=ns['project']([['excluded'],g,f])
assert len(z)==3 and all(len(r['metrics'])==14 for r in z.values())
assert all(q==dict(n=35,mean=-2.5,ci95=[-3.,1.],state='present') for r in z.values() for q in r['metrics'].values())
assert ns['metric'](None)['state']=='absent'
assert ns['metric']([['n',4],['mean',0]])['state']=='ci_suppressed'
assert ns['metric']([['n',0],['mean',None]])['state']=='no_support'
for bad in [g+[g[0]],g[:2]]:
    try:ns['project']([[],bad,f])
    except ValueError:continue
    raise AssertionError
print('PASS synthetic 3x14, projection exclusion, missing/suppression, duplicate and missing gate checks')
print(hashlib.sha256(p.read_bytes()).hexdigest())
