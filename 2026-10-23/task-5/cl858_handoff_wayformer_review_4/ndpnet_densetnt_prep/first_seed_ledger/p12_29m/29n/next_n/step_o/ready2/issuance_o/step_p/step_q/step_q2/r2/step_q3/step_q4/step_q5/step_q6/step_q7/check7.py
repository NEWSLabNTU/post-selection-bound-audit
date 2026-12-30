from pathlib import Path
from hashlib import sha256
import ast,types,sys,copy,json
D=Path(__file__).resolve().parent
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise AssertionError(k)
def h(b):return sha256(b).hexdigest()
def take(name,pin):
    p=D/name
    b=p.read_bytes()
    eq(name,h(b),pin)
    return b
def code(name,b):
    m=types.ModuleType('test_'+name)
    m.__file__=str(D/name)
    exec(compile(b,m.__file__,'exec'),vars(m))
    return m
def reject(k,f,kind=ValueError):
    try:f()
    except kind as e:eq(k,type(e).__name__,kind.__name__)
    else:raise AssertionError(k)
T=D.parents[17]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def order(n,x,y):
    p=A/(n+'.md')
    q=A/('CLAIMS_'+n+'.txt')
    eq('receipt',h(q.read_bytes()),y)
    eq(n,h(p.read_bytes()),x)
    ack=q.read_text(encoding='utf-8-sig').splitlines()
    eq('bound',ack[1],'draft sha256 after fill: '+x)
    eq('result',ack[-1],'RESULT: PASS')
    return p
def ref(md,k):
    r,=[x for x in md.read_text(encoding='utf-8-sig').splitlines() if x.startswith('C%d | sha | '%k)]
    _,_,path,pin=r.split(' | ')
    p=T/path[3:]
    eq(str(k)+' '+p.name,h(p.read_bytes()),pin)
    return p
a=order('ND_SCOPE_29Q7','b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe','8530a4117b5500d4c098e38b74d740cef889477ea6c436649ef68e15eaeb90e6')
b=order('ND_BOOK_29Q7','ce1508f4891cdc741e46d3f03c46a1dc489725e7f3782c6bfe372b2989bc1d6a','896be7444a970417dd073fc45a89e3b101b1e5f12c0f6d5b12c75aa8654415e6')
take('PLAN7.txt','f73921ead22f730acd1e6013160ef0e25c98a1193a6c327f950e9858dc4a28e9')
take('BOOK_PLAN.txt','c5d5866c3b7a7fc06edf9efcb201a424ff6b3685b4423782975efe0a983771fd')
L=code('admit7.py',take('admit7.py','32a83bfc6fedf7198a71e77a79c92441828d600d32bd3bc65c16d01e3b66e412'))
V=code('book7.py',take('book7.py','35d0cfe96e5194ce64ab9d4e9b261ef7ab7928634e1543d9d18342243b36f002'))
n,m=ref(a,7888),ref(a,7788)
source=[ref(a,k).read_bytes() for k in (7896,7893,7895)]
original,facts=L.fixed(*source)
for i,j in [(7893,939),(7894,930),(7895,933),(7896,223),(7887,772)]:
    eq('writer correspondence '+str(i),h(ref(a,i).read_bytes())==h(ref(n,j).read_bytes()),True)
f=ref(n,6012).read_text(encoding='utf8').splitlines()
for role,line in zip(L.BASE,[33,36,39]):
    eq(role,f[line-1],'REFERENCE '+role+' PATHS_EQUAL True PINS_EQUAL True')
eq('cache-index',f[40],'CL279_WOMD_CACHE_PIN_MATCH True')
prior=ref(n,918).read_text(encoding='utf8').splitlines()
eq('features','features prior independent correspondence observed True expected True' in prior,True)
eq('not member locks',sum(x.startswith('prior input and named origin ') and x.endswith('False') for x in prior),3)
J=code('join2.py',ref(m,6714).read_bytes())
K=code('kit_o.py',ref(m,1575).read_bytes())
loader=ref(n,710).read_bytes()
origin={k:(v,1) for k,v in K.originals(loader).items()}
eq('two synthetic lengths',len(L.original_sizes(K,loader,origin)),2)
reject('missing source',lambda:L.original_sizes(K,loader,{}))
for field in [('bad',1),(origin['reference_n.py'][0],True)]:
    reject('bad source',lambda:L.original_sizes(K,loader,{**origin,'reference_n.py':field}))
r={'INPUTS':original}
files={k:dict(path=original[k],sha256=original[v]) for k,v in L.BASE.items()}
locks={'scripts':{'FACTS.tsv':facts}}
for s in L.SEEDS:
    locks[s]={n:h((n+s).encode()) for n in ('manifest','receipt','readback')}
    for name in ('manifest','stream'):
        key=name+'/'+s
        files[key]=dict(path='/synthetic/'+key,sha256=h((name+s).encode()))
proofs={k:dict(epoch='test',sha256=v['sha256'],isolated_no_label=True,embedded={}) for k,v in files.items()}
for s in L.SEEDS:
    for key in ('source','receipt','readback'):
        proofs['manifest/'+s]['embedded'][key]=dict(sha256=facts if key=='source' else locks[s][key],isolated_no_label=True)
listed=dict(epoch='test',request_sha=J.REQUEST,files=files,proofs=proofs)
def check(x):return L.coverage(J,original,facts,r,locks,x,'test')
eq('memory only',check(listed),None)
for role,k in [('native','sha256'),('cache','path')]:
    bad=copy.deepcopy(listed)
    bad['files'][role][k]+='x'
    reject(role,lambda:check(bad))
for s in L.SEEDS:
    for key in ('receipt','source','readback'):
        bad=copy.deepcopy(listed)
        e=bad['proofs']['manifest/'+s]['embedded']
        if key=='receipt':e.pop(key)
        else:e[key]['sha256']='0'*64
        reject(s+' '+key,lambda:check(bad))
sup=ref(m,7660)
val=[code('validator.py',ref(doc,k).read_bytes()) for doc,k in [(sup,7907),(m,8103)]]
for c,(doc,i,j) in zip(val,[(sup,7909,7912),(m,7714,7715)]):
    eq('request',h(ref(doc,i).read_bytes()),c.REQUEST)
    eq('reply',h(ref(doc,j).read_bytes()),c.REPLY)
def stub(req,parts,expected,rc):
    if rc!=0 or json.loads(parts['stdout.txt'])['files']!=expected:raise ValueError('test')
mock=types.SimpleNamespace(REQUEST=h(b'test'),REPLY=h(b'{"a":1}'),post=stub,parse=json.loads)
def recv(raw):return L.received(mock,b'test',{'stdout.txt':raw},b'{"a":1}',0)
eq('return actual',recv(b'{"files":{"a":1}}'),{'a':1})
reject('altered reply',lambda:recv(b'{"files":{"a":0}}'))
reject('absent reply',lambda:recv(b'{}'),KeyError)
eq('inventory',h(ref(a,7892).read_bytes()),L.ORDINARY)
registered=ref(b,7919).read_bytes()
quoted=V.verify_public(registered)
for i,pin in [(7912,V.BOOK),(7913,V.FRAME),(7914,V.ISSUE)]:eq('live '+str(i),h(ref(b,i).read_bytes()),pin)
Q=code('issue.py',ref(b,7914).read_bytes())
eq('live B pin',Q.PINS['B'],V.BOOK)
eq('independent public shape',V.compare(Q.same,quoted,copy.deepcopy(quoted),V.START),None)
reject('stale',lambda:V.compare(Q.same,quoted,quoted,V.END))
reject('generation',lambda:V.compare(Q.same,quoted,dict(quoted,generation='old'),V.START))
wrong=copy.deepcopy(quoted)
wrong['resources']['commitments'].reverse()
reject('order',lambda:V.compare(Q.same,quoted,wrong,V.START))
reject('source',lambda:V.verify_public(registered+b' '))
print('RESULT: PASS')
