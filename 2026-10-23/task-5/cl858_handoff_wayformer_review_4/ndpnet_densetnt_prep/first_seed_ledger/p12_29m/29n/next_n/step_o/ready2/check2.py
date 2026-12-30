from pathlib import Path
from types import SimpleNamespace as NS
from copy import deepcopy
from hashlib import sha256
import sys
D=Path(__file__).resolve().parent
T=D.parents[7]
O=T/'cl_mainline_coord_resume_20261226/takeover'
P=D.parent
J=T/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o'
def eq(k,v,e):
    print(k,'observed',v,'expected',e)
    if v!=e:raise AssertionError(k)
def raw(path,pin):
    b=path.read_bytes()
    eq(path.name,sha256(b).hexdigest(),pin)
    return b
def read(p):return p.read_text(encoding='utf-8-sig').splitlines()
def bound(doc,ids):
    for i in ids:
        line,=[x for x in read(doc) if x.startswith('C%d | sha | '%i)]
        _,_,path,pin=line.split(' | ')
        raw(T/path[3:],pin)
        print(line)
def fail(k,fn,reason):
    try:fn()
    except ValueError as e:eq(k,str(e),reason)
    else:raise AssertionError(k)
def hx(x):return sha256(x.encode()).hexdigest()
raw(D/'PLAN2.txt','46d46c6c80eeb223ef2db9c5fc455e77471fbeb94dcb815e33aee62ccc884f20')
code=raw(D/'join2.py','4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b')
bound(P/'preflight/HANDOFF_NDP_PREFLIGHT_29O.md',[1211,1227,1228,1244,1246,1247,1248,1249,6283,6284,810])
bound(J/'HANDOFF_JOINT_O.md',[4535,6281,6282,6294])
bound(P/'install_ready/HANDOFF_CONTACT_R2.md',[1321,1323])
bill=(P/'preflight/SOFTWARE.tsv').read_bytes()
table=(J/'PARENT_ONLY.tsv').read_bytes()
env={'__name__':'join2'}
exec(compile(code,'join2','exec'),env)
n=NS(**env)
roles=tuple(x.split('\t')[0] for x in read(P/'CHECKLIST.tsv')[1:])
eq('ordered roles',roles,n.ROLES)
now=24
terms=dict(sample={},chosen=({'x':1},),scope={},confirmed_row=('NDPNet',86400,34359738368,20,30))
g=dict(request_sha=n.REQUEST,epoch='unit',purpose='P12-NDPNet-F0-29',confirmed_row=list(terms['confirmed_row']),
       reference='/sample/r',landing='/sample/l',reference_sha=hx('r'),landing_sha=hx('l'),
       observer='/sample/o',valid_from_ns=18,admitted_ns=21,valid_until_ns=now+n.WALL,files={},proofs={})
for i,r in enumerate(roles):
    g['files'][r]=dict(path='/sample/'+r,id=[5,i,30,42],sha256=hx(r))
    inner=('source','receipt','readback') if r.startswith('manifest/') else ()
    g['proofs'][r]=dict(sha256=hx(r),epoch='unit',isolated_no_label=True,
                         embedded={k:dict(sha256=hx(k),isolated_no_label=True) for k in inner})
w=deepcopy(g)
def m(v=g):return n.members(v,w,terms,'unit',now)
eq('P1',m(),roles)
z=deepcopy(g);z['files']['native']['id'][3]+=1
fail('mtime',lambda:m(z),'independent')
z=deepcopy(g);z['proofs']['manifest/20261006']['embedded']['receipt']['isolated_no_label']=False
fail('embedded',lambda:m(z),'independent')
fail('epoch',lambda:m(dict(g,epoch='altered')),'scope')
fail('clock',lambda:m(dict(g,valid_until_ns=now+n.WALL-1)),'coverage')
z=deepcopy(g);del z['files']['cache']
fail('missing',lambda:m(z),'independent')
slots,parent=n.shape(bill,table)
lengths=(1,1,4096,4097,1)
caps=dict(zip(sorted(slots),lengths))
pins={k:hx(k) for k in slots}
deployed={k:(v,caps[k]) for k,v in pins.items()}
slot=next(k for k in slots if k.endswith('/entry_n.py'))
entry=('/sample/t5/'+slot,pins[slot])
ix=dict(cell='NDPNet',purpose='unit',attempt='test',domain='sample',sequence=2)
def route(pa=parent,ins=deployed,i=ix):
    return n.route(bill,table,pa,pins,ins,'/sample/t5',entry,4096,caps,4096,i)
eq('P2 entry',route()==entry,True)
bad=dict(parent);bad[next(iter(bad))]=hx('changed')
fail('parent',lambda:route(pa=bad),'parent')
fail('entry',lambda:route(ins={**deployed,slot:(hx('changed'),1)}),'lock')
fail('prior',lambda:route(i=dict(ix,attempt='ND29O-SW01')),'index')
args=n.parent_args(NS(b=NS(Envelope=dict,Need=dict)),terms,'module',entry,'test')
eq('args',args==('NDPNet','module',entry,'test',{}, {},({'x':1},),terms['confirmed_row']),True)
eq('P3',n.charge(4096,lengths,4096,(4096,1)),(56*4096,10))
eq('reflected',n.charge(4096,lengths,4096,(4096,1),reflected=True),(50*4096,5))
fail('over',lambda:route(ins={**deployed,slot:(pins[slot],caps[slot]+1)}),'size')
fail('unit',lambda:n.charge(0,lengths,4096,(0,0)),'bounds')
fail('extra',lambda:n.charge(4096,lengths,4096,None),'external')
def settled(w=0,p=0,r=0,i=ix):
    return n.settled_key(ix,i,dict(host='10.4.42.241',rc=0),dict(worker_exit=r),w,p,0)
eq('P4',settled()==tuple(ix.values()),True)
fail('parent-exit',lambda:settled(p=1),'exit')
fail('worker-exit',lambda:settled(w=1),'exit')
fail('reported',lambda:settled(r=1),'exit')
fail('index',lambda:settled(i=dict(ix,sequence=3)),'link')
raw(D/'join2.py',sha256(code).hexdigest())
print('RESULT: PASS')
