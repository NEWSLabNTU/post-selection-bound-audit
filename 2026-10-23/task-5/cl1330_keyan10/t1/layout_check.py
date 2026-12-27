"""PC synthetic only. No source or registrar instantiated, no lookup or trial on a server."""
import ast, math, hashlib, sys, pickle
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
D=Path(__file__).resolve().parent
T=D.parents[1]
K=T/'cl1329_keyan11/newnum/a03'
N=K/'r2/numeric_a03/cl436_womd_reader_implementation/k31_cl1027'
def selected(p,names,**scope):
    b=p.read_bytes()
    print(p.name,hashlib.sha256(b).hexdigest())
    nodes=[n for n in ast.parse(b).body if isinstance(n,ast.FunctionDef) and n.name in names]
    assert {n.name for n in nodes}==set(names)
    ns=dict(np=np,math=math,pickle=pickle,**scope)
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(p),'exec'),ns)
    return NS(**ns)
def require(x,*reason):
    if not x:raise ValueError(reason)
def in_memory(p,h):
    assert p is None and h==hashlib.sha256(data).hexdigest()
    return data
def spec(x):return (str(x.dtype),x.shape,x.strides,x.flags.c_contiguous,x.flags.aligned)
P=selected(T/'cl1324_dense_t1_source24/provider24.py',['read_world'],need=require,bound_bytes=in_memory)
R=selected(D/'reader_r2.py',['prepare_scene','finite','features','menu','score_prepared'],require=require,
           common=NS(fold_of=lambda _:0),statistics_core=NS(additive=lambda *a:({},None),candidate_alignment=lambda *a:{}))
J=selected(K/'t1_r1/main.py',['reconcile'],need=require)
row=next(n for n in ast.parse((N/'cl1257_main/r9_input.py').read_bytes()).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='ROW')
dtype=eval(compile(ast.Expression(row.value),'r9','eval'),{'np':np})
rng=np.random.default_rng(132903)
model=NS(slots=31,adapter='sqlite',features=('geometry','log'),modes=6,order=True)
print(sys.version,np.__version__,'row',dtype.itemsize)
count=0
cases=['C','Ftarget','mixed','negative','offsetGT','offsetXY','ties','single','L30']
for i,label in enumerate(cases):
    st=rng.normal(0,10,(91,3)).astype('f4',order='F' if label=='Ftarget' else 'C')
    state=dict(position=st,heading=np.zeros(91,np.float32),valid=np.ones((91,1),bool))
    scene=dict(id='toy',metadata=dict(sdc_id=1),tracks={'1':dict(metadata=dict(object_id=1),state=state)})
    data=pickle.dumps(scene,protocol=4)
    def truth():
        return P.read_world((0,'toy','1',(*st[20,:2],0.),None,hashlib.sha256(data).hexdigest()))
    valid,gt=truth()
    assert valid.all() and np.array_equal(gt,st[21:51,:2]) and gt.dtype==np.float64
    if label=='negative':gt=gt[::-1]
    if label=='offsetGT':
        buf=np.ndarray(gt.shape,np.float64,buffer=bytearray(gt.nbytes+1),offset=1)
        buf[:]=gt;gt=buf
    m=dict(slots=list(range(1 if label=='single' else 32)),outside=[] if label=='single' else list(range(50,80 if label=='L30' else 51)),
        heading=.7,origin=st[20,:2].astype(float),speed=2.,context=np.zeros(18),cv=None,id='toy',lexical=1,index_number=0)
    keys=list(R.menu(m['slots'],m['outside'],model))
    n=m['actions']=len(keys)
    z=np.zeros(n,dtype=dtype)
    z['xy']=rng.normal(size=(n,6,30,2));z['scores']=rng.normal(size=(n,6))
    z['scores'][0,:]=1
    if label=='ties':
        z['scores'][:]=1;z['xy'][:]=z['xy'][0,0].copy()
    z['top']=z['scores'].argmax(1)
    rows=[(key,np.asfortranarray(v['xy']) if label=='mixed' and k%2 else v['xy'],v['scores'],int(v['top'])) for k,(key,v) in enumerate(zip(keys,z))]
    pack=R.prepare_scene(m,rows,model)
    if label=='offsetXY':pack[0][0]=rows[0]
    taken=[]
    def trace(frame,event,arg):
        if event=='return' and frame.f_code is R.score_prepared.__code__:taken.append(frame.f_locals.get('J28') is not None)
        return trace
    sys.setprofile(trace)
    try:out=R.score_prepared(m,pack,gt,model,i)[0]
    finally:sys.setprofile(None)
    expected=label in ['C','single','L30','ties']
    a=np.array([1000*np.linalg.norm(x[k]-gt,axis=1).mean() for _,x,_,k in pack[0]])
    b=np.array([1000*np.linalg.norm(x-gt,axis=2).mean(1) for _,x,_,_ in pack[0]])
    print(label,n,'gt',spec(gt),'raw',spec(z[0]['xy']),'xy',spec(pack[0][-1 if n==1 else 1][1]),'batch',taken,'expected',expected,flush=True)
    assert taken==[expected]
    assert (a.tobytes(),b.tobytes())==(np.asarray(out['action_ade']).tobytes(),np.asarray(out['mode_ade']).tobytes())
    assert out['top1']==list(z['top']) and out['top1'][0]==0
    assert J.reconcile(out,pack,gt)==n
    count+=n
    try:R.prepare_scene(m,[(rows[0][0],rows[0][1],rows[0][2],1)]+rows[1:],model)
    except ValueError as e: assert 'top1' in str(e)
    else:raise AssertionError('wrong top accepted')
    state['valid'][21]=False
    data=pickle.dumps(scene,protocol=4)
    fv,fy=truth()
    assert not fv.all() and fy is None
print("PASS normal/fallback first maximum + 6 modes; invalid future not consumed, wrong top refused",len(cases),count,6*count)
