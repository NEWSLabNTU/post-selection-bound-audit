"""P12, only the new Dense wire -> external View -> original teacher connection.
This file never calls the real site gate, a filename-based member reader, or live custody.
"""
from pathlib import Path
from dataclasses import replace
from copy import deepcopy
from types import SimpleNamespace as NS
import sys,os,json,hashlib
D=Path(__file__).resolve().parent
T=D.parents[4]
def compare(label,observed,expected):
    print(label,'observed=',observed,'expected=',expected,flush=True)
    if observed!=expected:
        raise AssertionError(label)
def refuses(label,op,expected):
    try:
        op()
    except ValueError as exc:
        compare(label,str(exc),expected)
    else:
        raise AssertionError('failed to reject '+label)

compare('isolated python',(sys.flags.isolated,sys.dont_write_bytecode,__debug__),(1,True,True))
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[v]='1'
os.environ['CUDA_VISIBLE_DEVICES']=''
refs=json.loads((D/'basis.json').read_bytes())
request=json.loads((D/'REQUEST_P12_DENSE_29N_R3.json').read_bytes())
def filehash(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
for role,(path,h) in refs.items():
    compare('source '+role,filehash(T/path),h)
for fn,h in request['software'].items():
    compare('request '+fn,filehash(D/fn),h)
compare('unissued',(request['issued'],request['approval'],request['resource_contract']['actual_budget']),(False,None,None))
sys.path.insert(0,str(D))
import meter_r3 as mt
link=mt.engine()
compare('empty worker',any(k in sys.modules for k in ('dense_m','primitives','r9_input','f029','fit_n_final')),False)
ctx,r,teacher=mt.load_worker(link)
m=ctx.reader
job=ctx.job
np=job.np
compare('supervisor',filehash(Path(link.__file__)),request['supervision'][1])
compare('teacher',filehash(Path(teacher.__code__.co_filename)),request['teacher'][1])
compare('teacher actual',(teacher.__module__,teacher.__name__),('fit_n_r3','teacher'))
compare('same type and isolated R9',(m is r.core.m,m.world.link is job.link,m.r9 is job.f.ndp.r9),(True,True,False))
compare('no draft in memory',any(k in sys.modules for k in
        ('fit_n_final','packet_n','primitives_n','project_n','read_n','r9_n')),False)
compare('read roles',list(m.MEMBERS),request['roles'])
live=r.contract()
dummy={k:live.N*live.ROWB if k.endswith('.stream') else 1 for k in live.FIXED}
compare('size baseline',r.budget_joint.floor(live,dummy)-9,request['resource_contract']['array_plus_wire_floor'])
compare('size stream',live.N*live.ROWB,request['resource_contract']['seed_wire_bytes'])
refuses('not a close',lambda:r.a.close_record(b'invented'),'close-bytes')
import hand_r3 as hand
a,c,items,external,base=hand.synthetic(m)
cases=[["scope","scope-bytes",0],["foreign","expected-view",0],["mixed","classification",0],["proof","independent-proof",0],["b4proof","B4-provenance",0],["tag","route",0],["origin","T1-source",0],["extra","role-set",0],["label","forbidden-column",0],["alias","aliased-file",0],["cap","budget-ram",0],["ram","budget-ram",0],["disk","budget-disk",0],["expiry","budget-time",0],["cpu","affinity",0],["generation","allocation",0],["revoked","current",0],["column","unregistered-column",3],["order","B4-order-folds",3],["anchor","view-order-anchor",3],["footer","manifest-binding",5],["byte","member-bytes",6],["audit","open-audit",12]]
events=[]
armed=False
def audit(ev,args):
    if armed and (ev in ('open','os.listdir','os.scandir','subprocess.Popen','os.system','os.exec','os.fork')
                  or ev.startswith('socket.')):
        events.append(ev)
        raise PermissionError('unexpected-event')
sys.addaudithook(audit)

def hand_reader(fault,edge):
    v=edge
    constants=deepcopy(a)
    closed=deepcopy(c)
    permit=deepcopy(base)
    k=hand.Toy(items,fault)
    if fault=='foreign':
        v=replace(v,pins=v.pins[::-1])
    if fault=='mixed':permit['members']['features']['disposition']='mixed'
    if fault=='b4proof':permit['members']['20261008.stream']['proof']=hand.fingerprint('unrelated')
    if fault=='tag':permit['first']='blank'
    if fault=='origin':permit['members']['native']['content']=hand.fingerprint('other')
    if fault=='extra':permit['members']['other']={}
    if fault=='label':permit['schemas']['history'].append('label')
    if fault=='column':permit['schemas']['history'].remove('extra_past')
    if fault=='order':constants.REFERENCE=hand.fingerprint('wrong-reference')
    if fault=='anchor':
        v=replace(v,pins=v.pins[::-1])
        permit['view']=hand.fingerprint([v.cell,v.name,v.columns,v.axis,v.pins])
    if fault=='footer':closed['ledgers']['20261006']['footer_sha']=hand.fingerprint('other footer')
    doc=hand.raw(permit)
    pin=hand.sha(doc) if fault!='scope' else hand.sha(b'wrong')
    def op():
        global armed
        armed=True
        try:
            return r._drive(k,constants,closed,doc,pin,k.identity,k.fetch,v)
        finally:
            armed=False
    return k,r._once(op)

for name,reason,n in cases:
    key,take=hand_reader(name,external)
    refuses('negative '+name,take,reason)
    compare(name+' touched roles',tuple(key.fetched),m.MEMBERS[:n])
    if name in ('scope','mixed','origin','b4proof','proof','foreign','extra','label','tag'):
        compare(name+' metadata',len(key.metadata),0)
    if name=='audit':
        refuses('failed consumer cannot repeat',take,'consumed')

class EndOfFirstFold(Exception):
    pass

handoff={}
def supplied(view_type,model,view,columns):
    compare('external type',(type(external) is view_type,external.cell==model,
                             external.name==view,external.columns==columns),(True,True,True,True))
    return external

def bind_artificial(keeper,view):
    compare('external view passed',view is external,True)
    keeper.toy,keeper.call=hand_reader('',view)
    def take():
        obj,expected=keeper.call()
        compare('external not derived',(obj.view==expected,obj.view is not expected,expected is external),(True,True,True))
        handoff['raw']=obj
        return obj,expected
    return take

def one_fold(src,bank):
    # Invoked by the real collect(). Yield only the first actual R3 packet.
    obj=handoff['raw']
    compare('original to common type',type(obj) is m.Projection,True)
    compare('axis',(src.cell.keys,src.view.pins)==(external.axis,external.pins),True)
    compare('groups and support',(len(src.cell.records),len(src.cell.keys),src.cell.live),(3,11,tuple(range(10))))
    compare('all original aliases',src.view.columns==job.f.ndp.COLUMNS and len(src.view.columns)==29,True)
    compare('same arrays and positions',src.cell.records is obj.cell.records and all(
        row.positions==(tuple(range(32,63)) if i<10 else ()) and
        row.actions==(tuple((s,72) for s in range(1,32)) if i<10 else ()) and
        row.fold==i%5 and np.all(row.native[:,1]==1000*(i-j))
        for j,group in enumerate(src.cell.records) for i,row in enumerate(group)),True)
    compare('one immutable bank',all(
        all(group[i].key==w==external.axis[i] for group in src.cell.records)
        and h==external.pins[i] and y.shape==(30,2) and not y.flags.writeable
        for i,(w,h,y) in enumerate(bank)),True)
    it=teacher(src,bank)
    p=next(it)
    compare('first actual R3 packet',(p.cell,p.view,p.tag,p.outer,len(p.test_idx),len(p.train_idx)),
            ('DenseTNT','F0-29','06',0,2,8))
    compare('target identity',np.array_equal(p.target_mm,np.stack([y for w,h,y in bank])),True)
    yield p
    # Resumption requires fold_records and the original job.distinct checks to have returned.
    handoff['delivered']=True
    raise EndOfFirstFold()

keeper=NS(expected_view=supplied)
report={}
try:
    link.execute(ctx,mt.owner(ctx,NS(bind=bind_artificial),keeper),one_fold,report)
except EndOfFirstFold:
    compare('intentional cut after consumer',handoff.get('delivered'),True)
else:
    raise AssertionError('continued beyond first fold')
compare('access events in memory projection',events,[])
compare('same fetch order',tuple(keeper.toy.fetched)==m.MEMBERS,True)
compare('one independent reconciliation',keeper.toy.audited,True)
refuses('reuse',keeper.call,'consumed')
# Single-field faults at the common two-field gate. Neither can substitute for the other.
for absent in ('W3','fine_W'):
    refuses('missing '+absent,lambda:job.distinct({k:0. for k in ('W3','fine_W') if k!=absent}),'two-W-fields')
rows=report['stages']
compare('read, project, bank, fold and total',tuple(rows),('total','read','project-and-draw','AB/generate','AB/fit-combine'))
compare('cut flagged',tuple(v['status'] for v in rows.values()),('failed','ok','ok','ok','failed'))
compare('real samples',all(x['samples']>0 and x['misses']==0 and x['seconds']>=0
            and x['tree_peak_rss_bytes']>0 for x in rows.values()),True)
print('INVENTED STAGES ONLY',[(k,v['seconds'],v['tree_peak_rss_bytes']) for k,v in rows.items()])
public=job.control._project(report,False)
compare('no artificial terminal success',public['failure_class'],True)
compare('number of labels',len(job.control.LABELS),19)
print('DENSE JOINT HAND PASS, NO AUTHORITY OR SITE')
