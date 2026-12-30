"""Isolated delta only, no app wrapper, no site, no scoring job."""
import sys,hashlib,types
def ck(name,x,y):
    print(name,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
def fail(name,why,fn,cls=ValueError):
    try:fn()
    except cls as err:ck('reject '+name,str(err),why)
    else:ck(name,'accepted',why)
def sha(b):return hashlib.sha256(b).hexdigest()
def read(name,pin):
    with open(name,'rb') as f:b=f.read()
    ck(name,sha(b),pin)
    return b
ck('isolated',(sys.flags.isolated,sys.dont_write_bytecode),(1,True))
shell=read('request_nd_v2.sh','5b86eeabe19f6351034086ee6e213b78485c9d42d2dadefd8bd780d35750bee5')
_,rest=shell.split(b"<<'END_29L_ND'\n")
body,t=rest.split(b'END_29L_ND\n')
ck('v2 worker',sha(body),'f4f2914649d9d33b85ab35576cfffcd29266c4f8370bdd5b64fe7adb94e6fff8')
ck('worker pin in envelope',sha(body).encode() in t,True)
ns={'__name__':'cold'}
print('preload state before worker observed','numpy.random' in sys.modules,'expected raw observation')
exec(compile(body,'worker.py','exec'),ns)
W,core=ns['load']()
ck('new modules',[(k,h) for k,b,h in ns['modules'][-2:]],
   [('axis_nd','3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4'),('site_nd_v2','2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0')])
ck('random before guard',('numpy.random' in sys.modules,tuple(c.__name__ for c in W.RANDOM_TYPES)),(True,('Generator','PCG64')))
rc=read('receive_nd_v2.py','e8cde34c0a8de18dcbd673e94df9c2d25dc57bb8e2b52e60dc5a3f6576bcab66')
rc0=read('receive_nd_site.py','b857cb61fb982e614cae51d8aa713b09c784362484fa5251f667116538c2d193')
ck('receiver binding delta',rc==rc0.replace(b'request_nd_site.sh',b'request_nd_v2.sh').replace(
     b'1099eeb2a46ed19b51f4a2be69f2c73707a52a352c5ca33bc078c3c836c4ba1c',sha(shell).encode()),True)
guard=W.Local('/dummy','/prior','/out')
axis=W.axis_nd
np=W.np
json=W.json
recorded={}
# Only synthetic dependencies for the previous full reduction and byte sink.
# Exercise the unchanged v2 work code at three positions with the real draw function.
def data_only(store,members,M,sink):
    ck('first draw after guard',(M.shape,M.dtype.str),((20000,3),'<i8'))
    ck('after guard quantile',tuple(np.quantile([1,2,3],[0,1])),(1.,3.))
    keys=('zeta','10','2')
    sink(W.E.Order(W.digest(W.encode(keys)),'synthetic',keys,('u',),M))
    return {'opaque':True}
class Sink:
    def __init__(self):self.written=set()
    def save(self,key,b):
        ck('new '+key,key in self.written,False)
        recorded[key]=json.loads(b)
        self.written.add(key)
delta=types.FunctionType(W.work.__code__,dict(vars(W),N=3,process=data_only))
sys.addaudithook(guard.guard)
ck('v2 work axis receipt',delta(Sink(),core),'STORED')
ck('same summary',recorded['summary'],{'opaque':True})
r=recorded['receipt']['axis']
ck('no keys or data',set(r)=={'scheme','ordered_sha','rank'},True)
ck('rank direction',r['rank'],[2,0,1])
for local in [('2','10','zeta'),('10','zeta','2')]:
    ck('recover original',axis.restore(local,r)==('zeta','10','2'),True)
fail('rank swap','axis-hash',lambda:axis.restore(local,dict(r,rank=[0,2,1])))
fail('different key set','axis-hash',lambda:axis.restore(('10','zeta','3'),r))
fail('duplicate rank','permutation',lambda:axis.restore(local,dict(r,rank=[2,0,0])))
fail('bool rank','permutation',lambda:axis.restore(local,dict(r,rank=[2,False,1])))
fail('duplicate key','unique',lambda:axis.restore(('2','2','zeta'),r))
fail('record extension','axis-record',lambda:axis.restore(local,dict(r,extra=True)))
fail('before issue','source-axis',lambda:axis.issue(W.E.Order('wrong','synthetic',local,(),None)))
fail('unlisted under hook','file',lambda:sys.audit('open','/fake/other',None,0),PermissionError)

def fixture(i=0,depth=1):
    k='fiction-'+str(i)
    secret={'opaque':'SKIP_MARKER"[,{}]'}
    return dict(id=k,fold=W.fold_of(k),index=i,slots=[secret,'SKIP_MARKER'],outside=[secret]*depth,
        actions=[['S0',secret],['D',secret]]+[['R',1,j] for j in range(depth)]+[['O',secret]],
        action_ade=secret,top1=secret,**{'F0-29':dict(S_action=secret,S_abstain=not depth,
        N6_abstain=True,W1=0,W2=0,W4=0,C_eval=16,S=16,N6=16,other_totals={'CG|F0':16,'unused':secret})})
def encode(x):return json.dumps(x,separators=(',',':')).encode()
def decoder(frame,event,arg):
    if event=='call' and frame.f_code is json.loads.__code__:
        arg=frame.f_locals['s']
        if type(arg) is bytes and b'SKIP_MARKER' in arg:raise AssertionError('unrequested decode')
sys.setprofile(decoder)
picked=W.pick(encode(fixture()),W.ITEM)
sys.setprofile(None)
ck('counts only',(picked['slots'],picked['outside']),(2,1))
ck('only types and positions',picked['actions'],[['S0'],['D'],['R',1,0],['O']])
ck('no extras',('S_action' in picked['F0-29'],b'SKIP_MARKER' in encode(picked)),(False,False))
references={}
def stream():
    for i in range(5858):yield encode(fixture(i,i%3))
frames,held=W.rows(stream(),references,True)
ck('held',held==W.request.FIELDS,True)
ck('three counts',[x.counts for x in frames[:3]],[(0,0),(1,1),(2,2)])
ck('zero gain true bits',[(x.row['F0-29']['S_abstain'],x.row['F0-29']['N6_abstain']) for x in frames[:2]],
   [(True,True),(False,True)])
ck('no identifiers in menu comparison',set(references.values())=={(2,j,j>0) for j in range(3)},True)
ck('phase length',len(frames),5858)
q=tuple(references)
card=axis.issue(W.E.Order(W.digest(W.encode(q)),'mock',q,(),None))
ck('full permutation',axis.restore(q[::-1],json.loads(W.encode(card)))==q,True)
def check_row(d,first=True):
    return W.rows([encode(d)],{} if first else references,first)
a=fixture(1)
a['outside'].append(1)
fail('length','menu-lengths',lambda:check_row(a,False))
a=fixture(1)
a['actions'][2][2]=1
fail('R order','legal-R',lambda:check_row(a))
a=fixture(1)
a['actions'][1][0]='O'
fail('D kind','actions',lambda:check_row(a))
a=fixture(0,0)
a['F0-29']['S_abstain']=False
fail('ineligible','S-eligibility',lambda:check_row(a))
a=fixture(1)
a['F0-29']['N6_abstain']=1
fail('bit type','abstain',lambda:check_row(a))
print('RESULT: PASS')
