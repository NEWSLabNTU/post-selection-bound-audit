"""Only the new 29L -> corrected checker connection. One native invocation per cell."""
from pathlib import Path
from dataclasses import replace
import sys,json,datetime,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from intake_q4 import root,t5,rec,check,sha,read,sources


def bindings():
    for i,p,h in sources():
        check(str(i)+' '+p.name,sha(p),h)
    for row in read(rec/'freeze.txt').splitlines():
        f,h=row.split()
        check('edition '+f,sha(t5/f),h)


print('start',datetime.datetime.now().astimezone().isoformat(),sys.executable,sha(rec/'freeze.txt'))
bindings()
from ports_q4 import load_port
import paper_q4 as toy


def reject(name,reason,fn):
    try:
        fn()
    except ValueError as e:
        check(name,str(e),reason)
    else:
        check(name,'allowed',reason)


class Trace:
    """Observe only code identities, invocation count and byte identity during this call."""
    def __init__(self,port):
        p=port.producer
        mt=port.model=='MTR'
        self.mt=mt
        self.actions={p.connect.__code__:'connect',port.adapter.adapt.__code__:'adapt',
                      (p.d if mt else p.summary).report.__code__:'report',
                      (p.e if mt else p.counts).increment.__code__:'increment',
                      port.checker.check_cell.__code__:'check_cell'}
        self.events=[]
        self.sent=None
        self.same=False
    def __call__(self,frame,event,arg):
        name=self.actions.get(frame.f_code)
        if name is None:return
        if event=='call':
            self.events.append(name)
            if name=='check_cell':
                self.same=type(self.sent) is bytes and frame.f_locals['delta'] is self.sent
        if name=='connect' and event=='return' and arg is not None:
            self.sent=arg.delta if self.mt else arg


def exercise(model):
    print('BEGIN',model)
    port=load_port(model)
    s,p,offers=toy.credentials(port)
    mt=model=='MTR'
    paths={i:f for i,f,h in sources()}
    for obj,i in ((port.producer,27 if mt else 28),(port.adapter,29 if mt else 31),
                  (port.checker,32),(port.route,26)):
        check('bound module '+obj.__name__,Path(obj.__file__).resolve(),paths[i].resolve())
    if mt:
        batch=toy.mtr_batch(port)
        source=batch.scope
    else:
        authority,rows=toy.dense_rows(port)
        source=s
    check('independent R witness lengths, evaluation order',
          [len(x.signed_pairs) for x in batch.original.ordered] if mt else
          [len(x.swaps.pairs) for x in sorted(rows,key=lambda z:z.superset_index)],
          [0,0,31,434,1054,0])
    trace=Trace(port)
    previous=sys.getprofile()
    sys.setprofile(trace)
    try:
        if mt:
            result=port.mtr(s,p,batch,offers,reused=toy.PRIOR,status=toy.STATUS)
        else:
            result=port.dense(source,p,authority,rows,offers,reused=toy.PRIOR,status=toy.STATUS)
    finally:
        sys.setprofile(previous)
    check('call sequence',trace.events,['connect','adapt','report','increment','check_cell'])
    check('actual bytes crossed without replacement',trace.same,True)
    native,z=result.native,result.checked
    raw=native.delta if mt else native
    check('retained exact bytes',raw is trace.sent,True)
    print('aggregate payload size and digest',len(raw),hashlib.sha256(raw).hexdigest())
    with (rec/(model+'.aggregate.json')).open('xb') as f:f.write(raw)
    doc=json.loads(raw)
    if mt:
        check('native MTR metadata',(native.reused,native.pending,native.gaps),
              (('count.gt31.all',),(),('anchor-speed',)))
        check('MTR wire',sorted(doc),['definitions','fields'])
        fields=doc['fields']
    else:
        check('DenseTNT status',(doc['state'],doc['reuse'],doc['pending'],doc['absent_windows']),
              ('aggregate',['count.gt31.all'],{},dict(qualification=0,anchor_mps=1)))
        fields=doc['new']
    check('emitted fields survive exactly',fields==z.new,True)
    check('split',(len(z.new),z.reuse,z.pending,z.missing,z.unchecked_reuse,z.gaps,z.complete),
          (143,('count.gt31.all',),(),(),(),(),True))
    check('already supplied vector withheld','count.gt31.all' in fields,False)
    check('support',[fields[g+'.n'] for g in ('all','all_eligible','near','near_eligible')],[6,3,2,1])
    check('status',z.observed_status,[[0,0,1,0],[1,0,2,0],[2,3,0,0]])
    speed=fields['all.metrics.speed']
    check('speed and missing',speed['speed_bins_n']+[speed['missing']],[3,1,1,1])
    check('count children',[fields['count.'+j+'.all'] for j in ('32-44','45-64','65+')],
          [[1,0,0,0],[0,0,1,0],[0,0,0,1]])
    check('eligible under actual actions',fields['count.gt31.eligible'],[1,0,1,1])
    check('residual shares',fields['by_womd_count.gt31.all.metrics.speed.valid+q+speed_bins_share']['speed_bins_share'],
          [.5,0.,.5])
    last,closest=(fields['all.metrics.'+name] for name in ('nearest_last','nearest_min'))
    check('distance valid missing',[(v['valid'],v['missing']) for v in (last,closest)],[(4,2),(5,1)])
    check('distance thresholds',[v['threshold_n'] for v in (last,closest)],[[1,2,4,4],[2,3,5,5]])
    check('within two metres',[v['threshold_share'][0] for v in (last,closest)],[1/4,2/5])
    check('nearest outside',fields['all_eligible.metrics.nearest_last']['q'][0],2.)
    check('peak by speed',fields['all.speed_x_peak'],
          [[3,0,0,0,0,0],[0,0,0,0,0,1],[0,0,0,0,1,0],[1,0,0,0,0,0]])
    check('retained complete output',z.definitions['model'],model)
    # Failures exercise only delivery using the original native object. No source rerun.
    def receive(src=source,prior=toy.PRIOR,packet=native):
        return port.receive(packet,s,src,p,offers,reused=prior,status=toy.STATUS)
    held=receive(prior=None).checked
    check('descriptor alone',(held.unchecked_reuse,held.complete),(('count.gt31.all',),False))
    reject('foreign order','port-scope',lambda:receive(src=replace(source,order='@other')))
    reject('missing column altered','coarse-speed',lambda:receive(prior={'count.gt31.all':[1,0,1,0]}))
    if mt:
        reject('MTR inconsistent handoff','port-selection',lambda:receive(packet=replace(native,reused=())))
        # A missing native delta remains out of numerical verification.
        no_payload=replace(native,delta=None,gaps=('history-batch',))
        check('MTR no numeric result',(receive(packet=no_payload).checked,no_payload.gaps),(None,('history-batch',)))
    else:
        reject('decoded copy instead of original bytes','native-bytes',lambda:receive(packet=doc))
    check('retained bytes unchanged',sha(rec/(model+'.aggregate.json')),hashlib.sha256(raw).hexdigest())
    print('END',model)
    return z


mt,dense=exercise('MTR'),exercise('DenseTNT')
check('independent model tags',(mt.definitions['model'],dense.definitions['model']),('MTR','DenseTNT'))
check('two encodings of the same synthetic table, equal field set',set(mt.new)==set(dense.new),True)
check('exact common field comparisons',sum(mt.new[k]==dense.new[k] for k in mt.new),143)
bindings()
print('freeze after',sha(rec/'freeze.txt'))
print('RESULT: PASS')
