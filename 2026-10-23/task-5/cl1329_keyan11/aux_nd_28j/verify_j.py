from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
import sys
from types import SimpleNamespace
from copy import deepcopy
from dataclasses import replace
import numpy as np

branch=sys.argv[1]
targets=[["cl1329_keyan11/aux_28i/aux_i.py","b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"],["cl1329_keyan11/aux_28i_key/aux_i_key.py","125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"],["cl1329_keyan11/aux_nd_28j/cells_j.py","8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"],["cl1329_keyan11/aux_nd_28j/menu_j.py","17f9857c05ecc3365e583967a4f02e6e919bfa9dcd122ca3079189fb4b6f9245"],["cl1329_keyan11/aux_nd_28j/reuse_j.py","1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"]]
for p,h in targets: read(T/p,h)
sys.path[:0]=[str((T/p).parent) for p,h in targets[:2]]
import aux_i, aux_i_key as rev
ck('original module',Path(aux_i.__file__).resolve(),T/targets[0][0])
ck('revised module',Path(rev.__file__).resolve(),T/targets[1][0])

def no(case,fn,reason):
    try: fn()
    except ValueError as ex: got=str(ex)
    else: got='unexpected acceptance'
    ck('REJECT '+case,got,reason)

def fixture():
    x=rev.Axis('AutoBot',tuple(('w',i) for i in range(5)),('u','v'),(True,False),
               ('left','right'),np.array([[1,3,3,1,0],[1,1,1,3,0]]))
    rows=[]
    for label,on,f in zip(x.seeds,x.passed,[1,9]):
        arr={'repl':[0.,1.,1.,1.,1.], 'nR':[0.,2.,4.,6.,8.],
             'W1':np.array([0.,0.,8.,6.,4.])*f,'W4':np.array([1.,0.,2.,0.,3.])*f,
             'B':[-4.,10.,2.,6.,-1.],'G:CG|F0':[-2.,11.,9.,9.,4.],
             'sact':[0.,1.,1.,1.,1.],'nact':[1.,0.,1.,0.,1.]}
        meta={'sact_kind':'record_row','nact_kind':'increment_nonzero',
              'acted_counts':{'CG|F0':5}}
        rows.append((label,SimpleNamespace(gate=on,ids=list(x.keys),a=arr,extra=meta)))
    return x,rows

def test25():
    from cells_j import from_g
    a,c=fixture()
    for _,z in c:
        for f in ('G:CG|F0','B','repl','nR'): del z.a[f]
    t=from_g(a,c)
    ck('PASS G-free all denominator', (t['n'],t['sources'],t['G_matched']), (5,('record','proxy'),False))
    ck('PASS original seed gate and N6 pieces',tuple(t[k]['point'] for k in ('B_S','D_I','O_k','S-k','D_A')),(6/5,7/5,-1/5,12/5,13/5))
    for name,reason,change in (
        ('typed window','window-order',lambda x:x.ids.__setitem__(0,('w','0'))),
        ('seed pass','seed-pass',lambda x:setattr(x,'gate',False)),
        ('record as proxy','origin-sact',lambda x:x.extra.update(sact_kind='increment_nonzero')),
        ('proxy mismatch','proxy',lambda x:x.a['nact'].__setitem__(1,1.))):
        bad=deepcopy(c)
        change(bad[0][1])
        no(name,lambda:from_g(a,bad),reason)
    x,d=fixture()
    ck('PASS no CG flags', from_g(x,d,'CG')['missing'],'per-window-flags')
    arm=rev.Arm('CG',x.keys,x.seeds,[[2,1,7,3,5]]*2,'record',np.ones((2,5),bool))
    u=from_g(x,d,'CG',recorded=arm)
    ck('PASS true zero S gate retained',u['D_I']['point'],2/5)
    no('raw CG total',lambda:from_g(x,d,'CG',recorded=replace(arm,increment_mm=[[-2,11,9,9,4]]*2)),'CG-baseline')

def test26():
    from cells_j import from_h_split
    from reuse_j import from_old_projection
    a,c=fixture()
    split=[False,False,False,True,True]
    other=[False,True,True,False,False]
    n=[0.,2.,4.,6.,8.]
    lay=[0,0,0,1,2]
    for _,z in c:
        del z.a['nR'],z.a['sact'],z.a['nact']
    v=from_h_split(a,c,a.keys,split,other)
    ck('PASS H groups without nR or arm bits',(v['common']['n'],v['other']['n']),(2,2))
    ck('PASS H common CG-N6,S-CG,S-N6',tuple(v['common'][k]['point'] for k in ('CG-N6','S-CG','S-N6')),(2.5,1.,3.5))
    ck('PASS H other CG-N6,S-CG,S-N6',tuple(v['other'][k]['point'] for k in ('CG-N6','S-CG','S-N6')),(3.,0.,3.))
    ck('PASS own draw denominators',v['common_minus_other']['S-N6']['A95'],(6.,6.))
    no('mask reordered',lambda:from_h_split(a,c,a.keys[::-1],split,other),'group-order')
    b,d=fixture()
    def project(cnt=n,layer=lay,bits=split):
        return from_old_projection(b,d,b.keys,cnt,layer,bits)
    ck('PASS alternate split source',project(),v)
    no('changed projection',lambda:project(bits=[False,False,True,True,True]),'old-split')
    no('changed layer',lambda:project(layer=[0,0,1,1,2]),'H-layer')
    no('changed menu size',lambda:project(cnt=[0.,2.,4.,7.,8.]),'H-count')

def test27():
    from cells_j import from_h_layers
    x,c=fixture()
    lay=[0,0,0,1,2]
    t=from_h_layers(x,c,x.keys,lay)
    ck('PASS float nR and outside row',tuple(g['n'] for g in t['layers']),(2,1,1))
    small=t['layers'][0]
    ck('PASS real zero and proxy',[(s['source'],s['rate']) for s in small['rates'].values()],
       [('record',1.),('count_only',None),('proxy',.5)])
    ck('PASS baseline removed',t['large_minus_small']['S-CG']['point'],-1.)
    d=deepcopy(c)
    del d[0][1].a['nact']
    u=from_h_layers(x,d,x.keys,lay)
    ck('PASS missing flag does not drop gain',(u['layers'][0]['rates']['N6'],u['layers'][0]['W2']['point']),({'source':'missing','rate':None},3.))
    # Shared input vectors keep one physical field in each negative example.
    one=replace(x,seeds=('u',),passed=(True,))
    for title,key,i,val,reason in [('fractional','nR',1,2.5,'nR-integer'),('eligibility','repl',0,1.,'own-vs-nR')]:
        bad=deepcopy(c[:1])
        bad[0][1].a[key][i]=val
        no(title,lambda:from_h_layers(one,bad,one.keys,lay),reason)
    no('seed order',lambda:from_h_layers(x,c[::-1],x.keys,lay),'seed-order')
    no('wrong layer',lambda:from_h_layers(x,c,x.keys,[0,0,0,2,2]),'H-layers')

def test24():
    from menu_j import from_null
    x=aux_i.Axis('NDPNet',('k','z'),('u',),(True,),('a','b'),[[0,1],[0,0]])
    actions=(('R','o','p'),('R','o','q'))
    T=np.zeros((3,30,2)); T[1,:,0]=1.; T[2,:,1]=3.
    record=dict(r=12.,m=2,maxdisp=2,reps=[0,2,1],actual=dict(maxdisp=5.,all=5.,rep8=5.))
    block=['k',actions,actions,T,[12.,11.,7.],record]
    blank=['z',(),(),T[:1],[4.],None]
    def call(row,keys=x.keys):
        return from_null(x,[('u',True,[row,blank])],keys,[True,False])
    t=call(block)
    ck('PASS mapped position and supplied support',(t['n'],t['greedy']['point'],t['locked_random']['point'],t['H']['point']),(1,5.,5.,5.))
    no('support order',lambda:call(block,x.keys[::-1]),'support-order')
    for i,value,reason in [(2,actions[::-1],'R-order'),(5,dict(record,actual=None),'actual-required'),
                           (5,dict(record,maxdisp=1),'maxdisp-row'),(4,[12.,11.,8.],'native-check')]:
        bad=block.copy()
        bad[i]=value
        no(reason,lambda:call(bad),reason)

{'A24':test24,'A25':test25,'A26':test26,'A27':test27}[branch]()
for p,h in targets: read(T/p,h)
print(branch, 'RESULT: PASS')
