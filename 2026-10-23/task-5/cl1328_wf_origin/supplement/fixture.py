from pathlib import Path
import json,hashlib,copy
src=Path(__file__).with_name('project.sh').read_bytes()
assert hashlib.sha256(src).hexdigest()=='ffbd20f4681ac2fe732a9c60c30b63acf945ae3fcb320cb816b1f6f7147b2a39'
code=src.decode().split("<<'WF_SUPPLEMENT'\n")[1].rsplit('\nWF_SUPPLEMENT',1)[0]
assert "read(root/'private/CORE_PRIVATE" not in code
ns={'__name__':'fixture'}
exec(compile(code,'<static>','exec'),ns)
S=(20261006,20261007,20261008)
names='C|F0 CG|F0 S|F0 Sdonor|F0 M1 M2 N6-1se N1|F0 N2|F0 N3|F0 N4|F0 N5|F0 N6|F0 N6-M1 M2-Ceval N6-M2 N6-1se-N6 Ceval-Ctrain'.split()
def encode(x):
    if isinstance(x,dict):return [[encode(k),encode(v)] for k,v in x.items()]
    if isinstance(x,(tuple,list)):return [encode(v) for v in x]
    return x
def fixture():
    a={}
    for sig in [(s,) for s in S]+[S]:
        a[sig]={k:dict(point=1.,ci95=(.2,2.)) for k in names}
        if sig==S:
            for k in ('N6-M1','M2-Ceval'):a[sig][k].update(ci9875=(-1.,3.),sign95=1,level_sensitive=True)
    ratios={(m,k):dict(per={s:dict(n=5858,used=5000,empty=858,point=.5,band=(.3,.8),undefined=0) for s in S},mean=.5)
            for m in ('swap','native') for k in ('donor','sign','rot')}
    pairs={}
    for ij in [(S[0],S[1]),(S[0],S[2]),(S[1],S[2])]:
        t={d:{ns['TRANSFER']:dict(n=5858,point=-1.,defined=2000,main95=(-2.,0.),nominal9875=(-3.,1.)),
              ns['DEST']:2.,'ratio':-.5} for d in [ij,ij[::-1]]}
        pairs[ij]=(dict(m_mm=1,n=5858,replaceable=1,T1={},T2={},T3=t,T4={}),dict(T1={},T2={},T3={}))
    return dict(core=ns['CORE'],arms=a,pairs=pairs,ratios=ratios,direction='EXCLUDED',archive={},conditional={},gain20_mm={},gain21_tables={})
def emit(x):return ns['project'](encode(x))
x=fixture()
r=emit(x)
assert [len(r[k]) for k in ('arms','ratios','T3')]==[4,6,6]
assert all(set(a['values'])==set(names) for a in r['arms'])
raw=json.dumps(r)
assert 'EXCLUDED' not in raw and 'sign95' not in raw and raw.count('ci9875')==2 and raw.count('nominal9875')==6
a=x['ratios']['swap','donor']
a['per'][S[0]]={'used':4}
a['mean']=None
assert emit(x)['ratios'][0]['per'][S[0]]=={'used':4}
def reject(y):
    try:ns['project'](y)
    except ValueError:return
    raise AssertionError()
reject(encode(x)+[['other',0]])
reject(encode(x)+[['core',ns['CORE']]])
for mutate in (lambda v:v.update(core='0'*64),lambda v:v['arms'][S]['M1'].update(point='text'),
               lambda v:v['arms'][S]['M1'].update(ci95=[0,1,2]),lambda v:v['arms'][S]['M1'].update(prefix=[]),
               lambda v:v['ratios']['swap','donor']['per'][S[0]].update(point=1),
               lambda v:v['pairs'][S[:2]][0]['T3'][S[:2]].update(ratio=[1]),
               lambda v:v['pairs'].pop(S[:2]),lambda v:v['arms'][S]['M1'].update(point=float('nan'))):
    y=copy.deepcopy(x)
    mutate(y)
    reject(encode(y))
print('PASS synthetic only: 4x18 arms, 2 extended intervals, 6 ratios, suppression, 6 directions, 10 rejection cases')
