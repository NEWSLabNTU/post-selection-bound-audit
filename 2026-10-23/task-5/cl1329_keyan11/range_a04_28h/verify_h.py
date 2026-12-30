"""28H independent symbolic expectations. Only the new in-memory adapters run."""
from pathlib import Path
import sys
from dataclasses import replace as change
D=Path(__file__).resolve().parent
sys.path[:0]=[str(D),str(D.parent/'range_a04_28d_distance')]
from history_d1 import Ref,Contract,Window,Menu
from route_h import Scope,Proof,Offer,choose,catalog
from adapt_h import AB,NDP,Dev,Batch,adapt

def ck(label,got,want):
    print(label,'observed',got,'expected',want)
    if got!=want:raise SystemExit(1)

def reject(label,expected,fn,*args):
    try:fn(*args)
    except ValueError as e:answer=str(e)
    else:answer='ACCEPTED'
    ck(label,answer,expected)

yes=Proof(True,True,True,True,True,True,True)
ab=Scope('WOMD','AutoBot','@batch','F0','@order','@pool')
nd=change(ab,model='NDPNet',view='F0-29')
dev=change(ab,domain='nuPlan_dev',view='@dev')
pair=(('@in','@out'),)
keys=('@z','@a')
def make(s):
    isdev=s==dev
    n,delta=(21,.1) if isdev else (2,1.)
    refs=[];windows=[];rows=[]
    for j,k in enumerate(keys):
        r=Ref(k,'@ego',('@out','@in'),'@rec' if isdev else None,'@day' if isdev else None)
        refs.append(r)
        windows.append(Window(k,r.ego,tuple((i+1-n)*delta for i in range(n)),
                       ((1,1,None),)*(n-1)+((0,0,None),),None if j else 0.,
                       (('@out',((0,1),)*(n-1)+(None,)),('@in',((1,0),)*n))))
        inside=('@in',)
        outside=('@out',)
        actions=() if j else pair
        if s==ab:row=AB(('@s2','@s1')[j],k,inside,outside,1,actions,not j,True)
        elif s==nd:row=NDP(k,('@in','@ego'),outside,actions,not j,True)
        else:row=Dev(k,'@rec','@day',2,1,inside,outside,actions,True)
        rows.append(row)
    m=(('@s2','@z'),('@s1','@a')) if s==ab else ()
    return Batch(s,Contract(s.domain,s.model,delta,n,tuple(refs)),tuple(windows),tuple(rows),m)

def row(b,**kw):
    return change(b,rows=(change(b.rows[0],**kw),b.rows[1]))

for s in (ab,nd,dev):
    b=make(s)
    label=s.domain+'/'+s.model
    a=adapt(s,yes,b)
    c,h,m=a.inputs
    ck(label+' preserved contract and windows',(c is b.contract,h is b.windows),(True,True))
    ck(label+' menu shape',m,(Menu('@z',s.domain,s.model,2,('@in',),('@out',),pair),
                              Menu('@a',s.domain,s.model,2,('@in',),('@out',),())))
    ck(label+' retained missing speed and early dropout',(h[1].anchor_mps,h[0].others[0][1][-1],a.gaps),
       (None,None,('missing-speed',)))
    reject(label+' menu order','menu-order',adapt,s,yes,change(b,rows=b.rows[::-1]))
    reject(label+' history order','history-order',adapt,s,yes,change(b,windows=b.windows[::-1]))
    reject(label+' subset','all-windows',adapt,s,yes,change(b,windows=b.windows[:1]))
    reject(label+' wrong partition','partition',adapt,s,yes,row(b,outside=('@other',)))
    reject(label+' false completeness','legal-proof',adapt,s,yes,row(b,complete=False))
    reject(label+' reversed replacement','legal-actions',adapt,s,yes,
           row(b,**{('R' if s==nd else 'legal'):(('@out','@in'),)}))
    reject(label+' bad evidence','anchor-source',adapt,s,change(yes,anchor_source=False),b)
    for k in ('ordered','main_view','all_windows','full_pool','history_only'):
        absent=adapt(s,change(yes,**{k:False}),b)
        ck(label+' missing '+k,(absent.gaps,absent.inputs),((k,),None))
    unknown=adapt(s,change(yes,legal_basis=False),b)
    ck(label+' no credential',(unknown.gaps,tuple(x.legal for x in unknown.inputs[2])),
       (('legal_basis','missing-speed'),(None,None)))
    partial=change(b,rows=(b.rows[0],change(b.rows[1],complete=False,**(
        {'R':None,'S_eligible':None} if s==nd else {'legal':None,'replaceable':None} if s==ab else {'legal':None}))))
    res=adapt(s,yes,partial)
    ck(label+' partial basis',(res.gaps,tuple(x.legal for x in res.inputs[2])),
       (('legal_basis','missing-speed'),(pair,None)))
    if s==ab:
        reject('AB scene','scenario',adapt,s,yes,row(b,scenario_id='@s1'))
        reject('AB flags','eligibility',adapt,s,yes,row(b,replaceable=False))
        reject('AB L','outside',adapt,s,yes,row(b,L_w=0))
    if s==nd:
        reject('NDP ego','ego-slot',adapt,s,yes,row(b,slots=('@in',)))
        reject('NDP S','eligibility',adapt,s,yes,row(b,S_eligible=False))
        reject('NDP view','view',adapt,s,yes,change(b,scope=change(s,view='F0')))
    if s==dev:
        reject('dev day','recording',adapt,s,yes,row(b,vehicle_day='@other'))
        reject('dev recording','recording',adapt,s,yes,row(b,recording_id='@other'))
        reject('dev pre','pre-count',adapt,s,yes,row(b,pre_non_ego=1))
        reject('dev grid','cl162',adapt,s,yes,change(b,contract=change(b.contract,history_n=20)))

print('ADAPTERS PASS')
v='windows|non_ego_pre|anchor_mps|[0,.5),[.5,5),[5,inf),missing|'
def offer(s,src,path,definition,binding='@x'):
    return Offer(s,src,path,definition,binding,True,yes)
for s in (ab,nd):
    original=catalog(s)
    expected={('models.'+s.model+'.'+axis+'.'+flag,'count.'+axis+'.'+flag,v+axis+'|'+flag)
              for axis in ('le14','15-31','gt31','32-44','45-64','65+')
              for flag in ('all','eligible','no','unknown')}
    got={(path,key,meaning) for (src,path),(key,meaning,_) in original.items() if src=='A32'}
    ck(s.model+' missing A32 mappings',sorted(expected-got),[])
    ck(s.model+' extra A32 mappings',sorted(got-expected),[])
    offers=tuple(offer(s,'A32',path,meaning) for path,_,meaning in sorted(expected))
    chosen=adapt(s,yes,make(s)).select(offers)
    ck(s.model+' distinct projections',(len(chosen.reuse),len(chosen.missing),chosen.pending),(24,120,()))
    ck(s.model+' independent needs',tuple(k in chosen.missing for k in
       ('near.n','near_eligible.n','all.metrics.long_peak','all.metrics.nearest_min',
        'all.metrics.nearest_last','all.pool_x_status','all.metrics.speed')),(True,)*7)
    first=offers[0]
    for k in ('order','batch','pool'):
        reject('different '+k,'scope',choose,s,yes,(change(first,scope=change(s,**{k:'@another'})),))
    for path in ('common.le14.all','common_eligible_by_ndp_outer_layer_0_to_9'):
        reject('intersection','route',choose,s,yes,(change(first,path=path),))
    reject('denominator','definition',choose,s,yes,(change(first,definition='shares'),))
    reject('missing bin','definition',choose,s,yes,(change(first,definition=first.definition.replace(',missing','')),))
    reject('common view','scope',choose,s,yes,(change(first,scope=nd if s==ab else ab),))
    for k in ('ordered','main_view','all_windows','full_pool','history_only','anchor_source'):
        held=choose(s,yes,(change(first,proof=change(yes,**{k:False})),))
        ck('unproven '+k,(held.reuse,held.pending),((),(('count.15-31.all',(k,)),)))
    held=choose(s,yes,(change(first,receipt=False),))
    ck('no independent receipt',(held.reuse,held.pending),((),(('count.15-31.all',('independent-receipt',)),)))
    partial=adapt(s,change(yes,legal_basis=False),make(s)).select(offers)
    ck('qualification gap',(len(partial.reuse),len(partial.pending),partial.gaps),
       (6,18,('legal_basis',)))
    ck('only all',all(k.endswith('.all') for k,_,_ in partial.reuse),True)
    d=offer(s,'28D01','by_womd_count.15-31.all.metrics.speed.speed_bins_n+missing',v+'15-31|all')
    fine=offer(s,'28E','counts.inside_gt31.45-64.unknown',v+'45-64|unknown')
    e=offer(s,'28E','counts.coarse_no_unknown.32+.no',v+'gt31|no')
    z=choose(s,yes,offers+(d,d,fine,e))
    ck('coarse and fine priority',tuple(x for x in z.reuse if x[1]!='A32'),
       (('count.15-31.all','28D01',d.path),('count.45-64.unknown','28E',fine.path),('count.gt31.no','28E',e.path)))
    ck('dedup order independent',z==choose(s,yes,(e,fine,d)+offers),True)
    reject('conflict','conflicting-fields',choose,s,yes,offers+(change(d,binding='@wrong'),))
    ck('eligible is separate',('count.15-31.all' in choose(s,yes,(offers[1],)).missing),True)
for s in (ab,dev):
    pre,post=('coarse','') if s==ab else ('actual','|top1')
    a,b=('paired_centres_anchor_only','paired_centres_history_including_anchor') if s==ab else (
         'object_last_valid_to_fixed_origin','object_valid_to_fixed_origin')
    last=offer(s,'28D01','all.metrics.nearest_last',pre+'|all|'+a+'|own_valid+missing'+post)
    minimum=offer(s,'28D01','all.metrics.nearest_min',pre+'|all|'+b+'|own_valid+missing'+post)
    near=offer(s,'28D01','near.n',pre+'|near|n|anchor_mps<.05')
    peak=offer(s,'28D01','all_eligible.metrics.long_peak',pre+'|all_eligible|long_peak|own_valid+missing'+post)
    found=choose(s,yes,(last,minimum,near,peak))
    ck('independent blocks',tuple(x[0] for x in found.reuse),
       ('all.metrics.nearest_last','all.metrics.nearest_min','all_eligible.metrics.long_peak','near.n'))
    reject('wrong distance','definition',choose,s,yes,(change(last,definition=minimum.definition),))
    reject('wrong near','definition',choose,s,yes,(change(near,definition=near.definition+'='),))
    ck('distance not tied to speed',choose(s,change(yes,anchor_source=False),(last,near)).pending,
       (('near.n',('anchor_source',)),))
    ck('unavailable remains missing',minimum.path in choose(s,yes,(last,)).missing,True)
dev_count=offer(dev,'28E','counts.actual.*.unknown',v+'actual|unknown')
p=choose(dev,yes,(dev_count,))
ck('actual axis',(p.reuse,len(p.missing)),((('count.actual.unknown','28E',dev_count.path),),51))
reject('no dev bins','route',choose,dev,yes,(change(dev_count,path='counts.inside_gt31.65+.unknown'),))
reject('no dev A32','route',choose,dev,yes,(change(dev_count,source='A32'),))
print('ROUTING PASS')
print('RESULT: PASS')
