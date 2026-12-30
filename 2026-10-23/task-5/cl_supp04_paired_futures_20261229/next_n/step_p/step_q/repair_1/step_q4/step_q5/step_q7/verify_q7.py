"""Test only the new calling conventions against bound signatures.
This file contains no reader, dataset, operational authority or issued identity.
"""
from pathlib import Path
from dataclasses import replace
from types import SimpleNamespace
import sys,inspect,datetime,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from intake_q7 import rec,root,t5,check,read,sources,sha


def frozen():
    for i,path,h in sources():check('prior '+str(i),sha(path),h)
    for line in read(rec/'freeze.txt').splitlines():
        f,h=line.split()
        check(f,sha(t5/f),h)


print('start',datetime.datetime.now().astimezone().isoformat(),sha(rec/'freeze.txt'))
frozen()
import bind_q7 as q
files={i:p for i,p,_ in sources()}
count=negative=0
def eq(k,x,y):
    global count
    count+=1
    check('test '+str(count)+' '+k,x,y)


def reject(k,code,action):
    global negative
    try:action()
    except ValueError as exc:result=str(exc)
    else:result='allowed'
    eq(k,result,code)
    negative+=1


class Recorder:
    """Call only signature.bind, never invoke the old producer, checker or reader."""
    def __init__(self,port):
        self.calls=[]
        self.history=sys.modules['history_d1']
        self.native=getattr(port.implementation,'native',None)
        self.producer=getattr(port.implementation,'producer',None)
        self.triple=object()
        self.endpoint=port.implementation
        self.checker=port.checker
    def capture(self,name,*args,**kw):
        fn=self.checker if name=='prior' else getattr(self.endpoint,name)
        a=inspect.signature(fn).bind(*args,**kw).arguments
        self.calls.append(name)
        return a
    def check(self,*a,**kw):return self.capture('prior',*a,**kw)
    def receive(self,*a,**kw):return self.capture('receive',*a,**kw)
    def mtr(self,*a,**kw):return self.capture('mtr',*a,**kw)
    def summarize(self,*a,**kw):return self.capture('summarize',*a,**kw)
    def convert_b(self,*a,**kw):
        self.seen=self.capture('convert_b',*a,**kw)
        return self.triple


cases=[('WOMD','AutoBot','intake'),('WOMD','NDPNet','intake'),
       ('WOMD','Wayformer','tuple'),('WOMD','MTR','mtr'),
       ('WOMD','DenseTNT','formal_b'),('nuPlan_dev','AutoBot','intake'),
       ('nuPlan_dev','Wayformer','development_batch'),('nuPlan_dev','MTR','tuple')]
for filename in (files[10],root/'calls_q7.tsv'):
    matrix=list(csv.DictReader(read(filename).splitlines(),delimiter='\t'))
    eq('cell order '+filename.name,[(v['domain'],v['model']) for v in matrix],[(a,b) for a,b,k in cases])

# Test labels stay in this process. No actual key or original identity is used.
mods=q._modules('tuple')
r,h=mods[24],mods[21]
proof=r.Proof(True,True,True,True,True,True,True)
blocked=set()
executed=[]
def trace(frame,event,arg):
    if event=='call' and frame.f_code in blocked:executed.append(frame.f_code.co_name)


def exercise(domain,model,kind):
    print('CELL',domain,model)
    view='@probeView' if domain!='WOMD' else ('F0-29' if model in ('NDPNet','DenseTNT') else 'F0')
    target=r.Scope(domain,model,'@probeBatch',view,'@probeOrder','@probePool')
    source=replace(target)
    # Opaque objects cannot be mistaken for actual offers, counts or user data.
    offers=(object(),)
    reused,status=object(),object()
    live=q.bind(target,source,proof,offers=offers,reused=reused,status=status)
    eq('route',live.kind,kind)
    blocked.add(live.checker.__code__)
    eq('prior checker',Path(sys.modules[live.checker.__module__].__file__).resolve(),files[30].resolve())
    functions=(('receive','mtr') if kind=='mtr' else
               ('convert_b','summarize') if kind=='formal_b' else ('summarize',))
    for fn in functions:
        actual=getattr(live.implementation,fn)
        blocked.add(actual.__code__)
        eq(fn+' binding',Path(sys.modules[actual.__module__].__file__).resolve(),files[16 if kind=='mtr' else 11].resolve())
    if live.wrapper:
        eq('original return type',Path(sys.modules[live.wrapper.__module__].__file__).resolve(),
           files[43 if kind=='intake' else 44].resolve())
    cap=Recorder(live)
    port=replace(live,implementation=cap,checker=cap.check)
    base,incr=object(),object()
    def unchanged(a):
        return (a['offers'] is offers and a['reused'] is reused and a['status'] is status and
                a['proof'] is proof and a['target'] is target)
    prev=port.prior(base=base,increment=incr)
    eq('no reader or reduction',(cap.calls[:],unchanged(prev),prev['source'] is source,
                                prev['base'] is base,prev['increment'] is incr),(['prior'],True,True,True,True))
    reject('wrong independent scope','source-scope',lambda:q.bind(target,replace(source,pool='@other'),proof))
    cap.calls.clear()
    if kind=='mtr':
        result=live.implementation.producer.Result((),(),('history-batch',),None)
        got=port.mtr_result(result)
        eq('MTR existing native return',(cap.calls[:],got['native'] is result,unchanged(got)),(['receive'],True,True))
        cap.calls.clear()
        batch=live.implementation.producer.Batch(source,SimpleNamespace(ordered=()),())
        got=port.mtr_batch(batch)
        eq('MTR new batch',(cap.calls[:],got['batch'] is batch,unchanged(got)),(['mtr'],True,True))
        reject('MTR changed batch scope','batch-scope',
               lambda:port.mtr_batch(replace(batch,scope=replace(source,order='@other'))))
        reject('MTR cannot enter common tuple','use-mtr-result',lambda:port.returned(None,None))
        return
    # The keys here are opaque in-memory sentinels for the return interface only.
    k1,k2=object(),object()
    original=h.Contract(domain,model,.1,21,(h.Ref(k1,object(),()),h.Ref(k2,object(),())))
    c=replace(original)
    windows=(SimpleNamespace(anchor_mps=None),SimpleNamespace(anchor_mps=0.))
    menus=(SimpleNamespace(key=k1,legal=(object(),)),SimpleNamespace(key=k2,legal=None))
    triple=(c,windows,menus)
    if kind=='intake':
        downgraded=replace(proof,legal_basis=False)
        packet=live.wrapper(source,downgraded,('legal_basis','missing-speed'),triple)
        reject('missing return','intake-missing',lambda:port.returned(original,replace(packet,inputs=None)))
        reject('wrong effective proof','intake-proof',lambda:port.returned(original,replace(packet,proof=proof)))
        reject('missing notice omitted','intake-gaps',lambda:port.returned(original,replace(packet,gaps=('legal_basis',))))
    elif kind=='development_batch':
        packet=live.wrapper(c,windows,menus,(k1,),(k2,))
        reject('unknown omitted','batch-index',lambda:port.returned(original,replace(packet,unknown_keys=())))
    else:packet=triple
    call=port.returned(original,packet,base=base,increment=incr)
    eq('unwrapped once, original retained',(cap.calls[:],call['original'] is original,unchanged(call),
       call['source'] is source,call['base'] is base,call['increment'] is incr,
       all(x is y for x,y in zip(call['inputs'],triple))),(['summarize'],True,True,True,True,True,True))
    reject('foreign contract','return-contract',lambda:port.returned(replace(original,history_n=2),packet))
    reject('incorrect shape','tuple-return',lambda:port.returned(original,triple[:2]))
    cap.calls.clear()
    if kind in ('intake','development_batch'):
        eq('previously extracted triple',port.returned(original,triple)['inputs'] is triple,True)
        cap.calls.clear()
    if kind=='formal_b':
        idx=SimpleNamespace(batch=object(),history_origin=object())
        rows=object()
        result=port.formal_b(original,idx,rows)
        eq('B order and native rows',(cap.calls[:],cap.seen['index'] is idx,cap.seen['rows'] is rows,
           result['inputs'] is cap.triple,unchanged(result)),(['convert_b','summarize'],True,True,True,True))
        reject('demo source','fixture-input',lambda:port.formal_b(original,SimpleNamespace(batch='toy:invalid'),rows))
        reject('old demo authority','fixture-scope',lambda:q.bind(live.implementation.native.SCOPE,
               live.implementation.native.SCOPE,proof))
    else:
        reject('wrong model for formal B','B-only',lambda:port.formal_b(original,None,None))


saved=sys.getprofile()
sys.setprofile(trace)
try:
    for case in cases:exercise(*case)
finally:sys.setprofile(saved)
eq('prior endpoint bodies executed',executed,[])
print('numbered checks',count,'planned negatives',negative)
frozen()
print('freeze after',sha(rec/'freeze.txt'))
print('RESULT: PASS')
