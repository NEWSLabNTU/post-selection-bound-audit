from pathlib import Path
import sys
from dataclasses import replace as edit
D=Path(__file__).resolve().parent
sys.path[:0]=[str(D),str(D.parent/'range_a04_28h')]
from route_h import Scope,Proof,Offer
from wf_route import select,Projection

def check(k,got,want):
    print(k,'observed',got,'expected',want,flush=True)
    if got!=want:raise SystemExit(1)

def reject(k,reason,*args):
    try:select(*args)
    except ValueError as e:result=str(e)
    else:result='accepted'
    check(k,result,reason)

s=Scope('WOMD','Wayformer','@b','@main','@ordered','@pool')
ok=Proof(True,True,True,True,True,True,True)
v='windows|non_ego_pre|anchor_mps|[0,.5),[.5,5),[5,inf),missing|'
offers=[]
expected=[]
for i,axis in enumerate(('le14','15-31','gt31','32-44','45-64','65+')):
    for j,status in enumerate(('all','eligible','no','unknown')):
        name=axis+'.'+status
        path='models.Wayformer.'+name
        f=Offer(s,'A32',path,v+axis+'|'+status,'@p'+str(i)+str(j),True,ok)
        offers.append(Projection(f,i,j,True,True,True))
        expected.append(('count.'+name,'A32',path))
p=tuple(offers)
good=select(s,ok,(),p)
for entry in expected:
    check('individual route '+entry[0],tuple(x for x in good.reuse if x[0]==entry[0]),(entry,))
check('size and gaps',(len(good.reuse),good.pending,good.gaps),(24,(),()))
check('no other families inferred',all(k in good.missing for k in
      ('near.n','all.metrics.speed','all.metrics.nearest_min','all_eligible.metrics.long_peak')),True)
q=p[3]
f=q.field
k='count.le14.unknown'
def change(**kw):
    return edit(q,field=edit(f,**kw))

reject('target model','cell',edit(s,model='MTR'),ok,(),(q,))
reject('target domain','cell',edit(s,domain='nuPlan_dev'),ok,(),(q,))
for name in ('batch','order','pool','view'):
    reject(name,'scope',s,ok,(),(change(scope=edit(s,**{name:'@other'})),))
for path in ('models.AutoBot.le14.unknown','common.le14.unknown','common_eligible_by_ndp_outer_layer_0_to_9',
             'models.Wayformer.le14.no','models.Wayformer.le14.own_layer'):
    reject(path,'route',s,ok,(),(change(path=path),))
reject('unknown as no by axis','route',s,ok,(),(edit(q,status_index=2),))
reject('unknown as no by meaning','definition',s,ok,(),(change(definition=v+'le14|no'),))
reject('layer as speed','definition',s,ok,(),(change(definition='common-decile'),))
reject('drop missing','definition',s,ok,(),(change(definition=f.definition.replace(',missing','')),))
reject('parent as child','route',s,ok,(),(edit(p[8],band_index=3),))
for attr in ('ordered','main_view','all_windows','full_pool','history_only','anchor_source','legal_basis'):
    gap=edit(ok,**{attr:False})
    for label,ref,z in [('target',gap,q),('field',ok,change(proof=gap))]:
        r=select(s,ref,(),(z,))
        check(label+' lacks '+attr,(r.reuse,r.pending,k in r.missing),((),((k,(attr,)),),False))
for name,why in [('same_batch','same-batch'),('same_anchor','same-anchor'),('same_missing','same-missing'),
                 ('receipt','independent-receipt')]:
    z=change(receipt=False) if name=='receipt' else edit(q,**{name:False})
    r=select(s,ok,(),(z,))
    check('unsigned '+name,(r.reuse,r.pending),((),((k,(why,)),)))
check('duplicate projected',select(s,ok,(),p+(q,))==good,True)
reject('changed binding','conflicting-fields',s,ok,(),(q,change(binding='@other')))
d=edit(p[0].field,source='28D01',path='by_womd_count.le14.all.metrics.speed.speed_bins_n+missing')
e=edit(f,source='28E',path='counts.coarse_no_unknown.0-14.unknown')
a=edit(p[19].field,source='28E',path='counts.inside_gt31.45-64.unknown')
native=(d,e,a)
z=select(s,ok,native,p)
check('priority for projected overlap',tuple(x for x in z.reuse if x[1]!='A32'),
      (('count.45-64.unknown','28E',a.path),('count.le14.all','28D01',d.path),(k,'28E',e.path)))
check('no duplicated layer',(len(z.reuse),z.pending),(24,()))
check('reversed projections',select(s,ok,native,p[::-1])==z,True)
reject('conflict native','conflicting-fields',s,ok,(e,),(change(binding='@other'),))
check('unproved source not promoted',select(s,ok,(e,),(change(receipt=False),)).reuse,((k,'28E',e.path),))
check('unproved native no priority',select(s,ok,(edit(e,receipt=False),),(q,)).reuse,((k,'A32',f.path),))
print('RESULT: PASS')
