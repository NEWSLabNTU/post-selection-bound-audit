"""30I only. Offline, no installed application import or data. First freeze the plan."""
import ast
from collections import namedtuple
import hashlib
import json
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace

home=Path(__file__).parent
def sha(b):
    return hashlib.sha256(b).hexdigest()
def check(label,observed,expected):
    print(label,'observed',observed,'expected',expected)
    if observed!=expected:
        raise AssertionError(label)
def reject(label,f):
    try:
        f()
    except ValueError as e:
        check(label,str(e),'P09 original handover required')
    else:
        raise AssertionError(label)
def check_all():
    inputs=[Path(__file__)]+[home/x for x in ('accept.plan','receive06.py','basis.json')]
    check('strict argument count',len(sys.argv)-1,len(inputs))
    for p,h in zip(inputs,sys.argv[1:]):
        check('before '+p.name,sha(p.read_bytes()),h)
    rows=json.loads(inputs[3].read_bytes())['rows']+[[8060,"wayformer_posttraining_ports/policy31/cl1206_7b/pdiff_cuda_20261219/setB/cl449/realbind.py","4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48"],[8061,"wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/cuda_review/REVIEW.tsv","3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0"]]
    paths={i:Path(p) for i,p,_ in rows}
    pins={i:h for i,_,h in rows}
    def data(i):
        raw=paths[i].read_bytes()
        check('C%d'%i,sha(raw),pins[i])
        return raw
    m=ModuleType('local_receive06')
    exec(compile(inputs[2].read_bytes(),'receive06.py','exec',dont_inherit=True),vars(m))
    delta=json.loads(data(8313))['host']
    expected={k:v['sha256'] for k,v in delta['software'].items()}
    expected['release06.py']=delta['entry']['sha256']
    members={paths[n].name:data(n) for n in [8312,8132,8131,8092,7972,7932,8097,8060,8061]}
    checked=m._nine(members)
    check('1 software set',sorted(checked),sorted(expected))
    for name in expected:
        check('1 '+name,sha(checked[name]),expected[name])
    altered=members.copy()
    b=altered['CATALOG_Q7.json']
    altered['CATALOG_Q7.json']=bytes([b[0]^1])+b[1:]
    reject('1 only catalog byte',lambda:m._nine(altered))
    for n,actual in [(7949,m.PROGRAM),(7931,m.INDEX),(8821,m.LIMITS),(8755,m.ROUTE)]:
        check('1 software origin C%d'%n,actual,pins[n])
    both=json.loads(data(8313))['base']
    check('1 SW01 + SW02',[m.SW01,m.SW02],[both[k]['receipt_sha256'] for k in ('SW01','SW02')])
    base=dict.fromkeys('installation peer_receipt identities approved actual index files'.split())
    sep=(object(),object())
    def role(k,packet):
        return m._live(k,base,None,None,None,packet)
    a,b=role('source',sep),role('holder',None)
    check('2 source / holder',(a['independent'] is sep,b['independent'],a['process'],b['process']),
          (True,None,None,None))
    reject('2 only independent changed',lambda:role('holder',sep))
    # Opaque local markers cannot be used as real tickets. Never call a reserve service.
    seeds=(20261006,20261007,20261008)
    fixtures=tuple((s,'toy%d'%i,bytes([i]),bytes([i+3])) for i,s in enumerate(seeds))
    prior=tuple((s,i,sha(x),sha(y)) for s,i,x,y in fixtures)
    def wire(v):
        return (json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode()
    def raw(s,x,y):
        return wire(dict(seed=s,system=dict(authorization=x,reservation=y)))
    prepared=tuple((s,i,raw(s,x,y)) for s,i,x,y in prior)
    calls=[]
    def tokens(arg):
        calls.append(arg)
        return fixtures
    def capture():
        return m._Intake(SimpleNamespace(reserve_batch=tokens,reserve_public_inputs=None,
                                       verified=None,attest=None))
    intake=capture()
    check('3 unchanged original',intake.reserve_batch('toy') is fixtures,True)
    check('3 linked',m._pair(prepared,intake.prior)==(prepared,prior) and calls==['toy'],True)
    s,i,x,y=prior[1]
    changed=prepared[:1]+((s,i,raw(s,sha(b'other'),y)),)+prepared[2:]
    reject('3 only second authorization changed',lambda:m._pair(changed,intake.prior))
    # Match the installed dataclasses without importing the installed module.
    nodes=ast.parse(data(8719)).body
    defs={}
    for cls,fields in [('Ticket','seed issue expected_sha256'),('Root','path device inode'),
                        ('Plan','batch profile runtime tickets admin private')]:
        obj,=[n for n in nodes if isinstance(n,ast.ClassDef) and n.name==cls]
        check('4 '+cls,[a.target.id for a in obj.body if isinstance(a,ast.AnnAssign)],fields.split())
        defs[cls]=namedtuple(cls,fields)
    def canonical(p):
        return wire(dict(p._asdict(),tickets=[x._asdict() for x in p.tickets],
                         admin=p.admin._asdict(),private=p.private._asdict()))
    transfer=SimpleNamespace(sup=SimpleNamespace(**defs),plan_bytes=canonical)
    prot=(('a',1,2),('b',1,3),('w',1,4),('z',1,5))
    spool=('s',1,6)
    def sequence():
        keeper=capture()
        trace=[]
        def prepare():
            trace.append('prepare')
            keeper.reserve_batch('toy')
            return prepared
        def commit(plan,review):
            trace.append(('commit',review==plan))
            def delivery(**kv):
                trace.append(('first',tuple(kv['root']),kv['entry']))
            return delivery
        offer=m._continuation((prepare,commit),keeper,'toy','test',prot,(spool,),transfer)
        (p,r,a),accept=offer()
        check('4 exact proposal',json.loads(p),dict(batch='toy',profile='BOUND_DEV',runtime='test',
              tickets=[dict(seed=s,issue=i,expected_sha256=sha(v)) for s,i,v in prepared],
              admin=dict(path='a',device=1,inode=2),private=dict(path='b',device=1,inode=3)))
        check('4 prior and prepared unchanged',(r is prepared,a==prior),(True,True))
        return p,accept,trace
    p,accept,trace=sequence()
    deliver=accept(p,p)
    deliver(pid=None,proof=None,entry='toy',token=None,key=None,root=spool,
            child_ids=None,seconds=None,publish=None)
    check('4 exact route',trace,['prepare',('commit',True),('first',spool,'toy')])
    p,accept,trace=sequence()
    reject('4 only approved byte changed',lambda:accept(p[:-1]+b' ',p))
    check('4 no forward',trace,['prepare'])
    ops=dict(admit=object(),acquire=object(),groups=object())
    desk=SimpleNamespace(**ops)
    check('5 bound methods',m._holder('holder',desk)==ops,True)
    reject('5 only role changed',lambda:m._holder('source',desk))
    check('strict argument count',len(sys.argv)-1,len(inputs))
    for p,h in zip(inputs,sys.argv[1:]):
        check('after '+p.name,sha(p.read_bytes()),h)
    print('PASS 5 new handoff pairs, PC only')
if __name__=='__main__':
    check_all()
