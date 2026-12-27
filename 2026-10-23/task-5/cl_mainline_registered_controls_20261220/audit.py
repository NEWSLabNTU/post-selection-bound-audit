"""From T5 use python -IB cl_mainline_registered_controls_20261220/audit.py
No networking or non-aggregate data. Writes MEASURES.txt, CELLS.tsv once, identical replays OK.
Python standard library only. No draws; all bounds are for fixed sample points.
"""
from pathlib import Path
from collections import Counter
from statistics import mean
from math import sqrt, isclose
from datetime import datetime,timedelta
import json, hashlib, sys
here=Path(__file__).resolve().parent
root=here.parent
h=root/'cl999_heldout_protected_build_prep/exec_glue/cl999h'
log=root/'cl131_post_seed2_tools/phase_b/ssh_log'
out=[]
def line(*a):
    out.append(' '.join(f'{v:.9f}' if isinstance(v,float) else str(v) for v in a))
def put(name,text):
    p=here/name; b=text.encode('utf8')
    if p.exists(): assert p.read_bytes()==b
    else: p.write_bytes(b)
    print(name,len(b),hashlib.sha256(b).hexdigest())
line('python',sys.version,'stdlib only, no sampling')
def read(p):
    b=p.read_bytes()
    sha=hashlib.sha256(b).hexdigest()
    line('IN',p.relative_to(root),sha)
    return b,sha
def eq(a,b):
    assert isclose(a,b,abs_tol=1e-8,rel_tol=1e-12),(a,b)
manifest=read(h/'SHA256SUMS_SUMMARIES_CL999H_02.txt')[0].decode('utf-8-sig')
def get(name):
    f='registered/'+name
    b,sha=read(h/'summaries'/f)
    assert sha+' *'+f in manifest
    return json.loads(b)
u=get('contrasts_theta.json.indexed')
t=u['tables']
r=get('action_rates.json')
match=get('matching_rates.json')
d=get('difficulty.json')['P_diff']
coverage=get('coverage.json')
o10=get('o10.json')
b1=get('b1_adjusted.json')
b2=get('b2_auc.json')
b3=get('b3_marginal.json')
b=read(log/'10200_10.4.42.241/stdout.txt')[0]
q=json.loads(b.splitlines()[0])['supplement']
ids=['20261006','20261007','20261008']
allids=ids+['average']
assert len(u['bundles'])==1
cc=Counter(x[0] for x in u['bundles'][0]['signature'])
n=sum(cc.values())
assert n==243 and min(cc.values())==19 and len(cc)==5
assert coverage['candidate_keys']==4817 and coverage['L0_windows']==736
line('Strata',sorted(cc.values()),'n',n)
def row(k,s):
    a=t[k][s]
    assert a['status']=='defined' and a['day']['n_days']==n
    assert a['day']['index_sha256']==u['bundles'][0]['sha256']
    assert a['day']['usable'] and a['cluster']['usable']
    return a
def m(k,s): return row(k,s)['point']
def var(k,s):return (n-1)*row(k,s)['cluster']['components'][2]
def negcap(k,s,city=False):
    v=var(k,s)
    if city: v-=n*(1-1/min(cc.values()))*row(k,s)['day']['se']**2
    assert v>=0
    a=m(k,s)
    return (sqrt(a*a+v)-a)/2
line('Registered: contrast, s, point, Day L/U, Cluster L/U, Day analytical SE, empirical day variance')
for k in ('S-C-med','N6-C-med','S-N6','S-A-S','S-W-S-recording','S-W-S-system','S-allocation','N6-W-N6-recording','N6-W-N6-system','N6-allocation'):
    eq(m(k,'average'),mean(m(k,s) for s in ids))
    for s in allids:
        a=row(k,s)
        line('REG',k,s,m(k,s),*[a[a1][a2] for a1 in ('day','cluster') for a2 in ('low','high')],a['day']['se'],var(k,s))
line('Sided reversals for fixed base pairs, no fitted policies. Per-seed window oracle negative mass, day and city ceilings, fractions.')
raw={s:g for s,g in zip(ids,q['gain21_tables']['gain_appendix_mm'][:3])}
for k,col in [('S-N6',None),('S-C-med',3),('N6-C-med',4)]:
    den=[]
    for s in ids:
        g=raw[s];assert g[:3]==['Q6',[int(s)],'mm']
        if col: neg=g[col]
        else:
            neg=g[7]+g[8];eq(g[5]+g[6]-neg,m(k,s))
        den.append(neg)
        ub=negcap(k,s);ubc=negcap(k,s,True)
        line('PAIR',k,s,neg,ub,ubc,ub/neg,ubc/neg)
    ceiling=mean(negcap(k,s) for s in ids)
    line('RATIOS',k,'oracle',mean(den),'day',ceiling,'ratio-of-means',ceiling/mean(den),'mean-of-ratios',mean(negcap(k,s)/i for s,i in zip(ids,den)),'same-day-choice-all-seeds',negcap(k,'average'),'city-shared',negcap(k,'average',True))
line('Gate decomposition, mm in full denominator. Rank: SminusU, UminusC, DA, N6onA, UminusN6onA, UminusN6, missing advantage off, magnitude off, policy-mix thresholds for C and N6')
for s in allids:
    x=m('S-C-med',s);y=m('N6-C-med',s);w=m('S-N6',s); eq(x-y,w)
    def contribution(key):
        a=[q['contribution_mm'][j][key] for j in ids]
        return mean(a) if s=='average' else a[ids.index(s)]
    da=contribution('D_A');off=contribution('off_signed');toff=contribution('T_off')
    assert abs(off)<=toff+1e-8
    eq(da+off,w)
    rank=m('S-A-S',s);rr=x-rank
    line('RANK',s,rank,rr,da,x-da,da-rank,w-rank,off,toff,-rr/rank,1-w/rank)
    for p in ['S','N6']:
        a=p+'-W-'+p+'-recording';b=p+'-W-'+p+'-system'; c=p+'-allocation'
        eq(m(b,s)-m(a,s),m(c,s))
        if s!='average':
            z=r[s][p];mr=match[s][p];count=z['acted']
            assert count==mr['matched_count']==r[s]['W-'+p+'-recording']['acted']==r[s]['W-'+p+'-system']['acted']
            eq(r[s]['W-'+p+'-recording']['day_equal_rate'],z['day_equal_rate'])
            moved=count*(1-mr['shared_share']);eq(moved,round(moved))
            # By nesting within each recording this is the moved number in ONE direction.
            line('FIRE',s,p,count,z['day_equal_rate'],r[s]['W-'+p+'-system']['day_equal_rate'],mr['recording']['not_selected'],mr['system']['not_selected'],round(moved),mr['shared_share'])
        # empirical overlap in centered gains under different window selection policies
        ab=(var(a,s)+var(b,s)-var(c,s))/2
        line('COFLUCT',s,p,ab/sqrt(var(a,s)*var(b,s)),sqrt(var(c,s)))
    for hname in ['recording','system']:
        a='S-W-S-'+hname;b='N6-W-N6-'+hname
        ds=m(a,s);dn=m(b,s)
        line('DECOMP',s,hname,'WS_C WN_C WS_N WS_WN gateDiff W2',x-ds,y-dn,w-ds,w-ds+dn,ds-dn,w)
        eq(w-ds+dn+(ds-dn),w)
        # keep S fixed, allow N6 to choose schedule against its own difficulty competitor.
        line('GATE-UB',s,hname,'benefitOverN6 remainingGapWithS',negcap(b,s),w-negcap(b,s))
        if s=='average':
            for policy in [a,b]:
                line('GATE-SEPARATE',policy,'individual-caps-mean',mean(negcap(policy,i) for i in ids),'shared-cap',negcap(policy,s))
            # variance bound for any schedule fixed in advance on at most a fraction of days
            line('GATE-PROOF',hname,'mean,variance,cauchy_secondmoment',dn,var(b,s),sqrt(dn*dn+var(b,s)))
            # UPPER bound on purely redistributing N6 with just the global/within gate mix; not including N6 itself.
            alloc='N6-allocation'
            line('W-CHOICE',hname,'oracle upper over C between W_rec and W_sys',y-m('N6-W-N6-recording',s)+negcap(alloc,s))
line('Auxiliary preregistered scales, Spearman and AUC')
for s in ids:
    line('O10-B2-B3',s,o10[s]['value'],*[b2[s][k]['value'] for k in ('S|P_diff','N6|P_diff','S|J_native','N6|J_native')],*[b3[s][k]['value'] for k in ('spearman_H_J','spearman_H_L')])
for k,pair in b1.items():
    line('B1',k,pair['unadjusted'],pair['adjusted']['value'])
metrics=['J_native','H_native','C-med - S0','N6 - C-med','S - N6']
cellout=['\t'.join(['seed','cell','windows','days',*metrics,'S count','S weighted rate','N6 count','N6 weighted rate'])]
for s in ids:
    panel=d[s];assert panel['blind_members']==4081 and not panel['unavailable'] and panel['suppressed']['cells']==0
    assert panel['L0_excluded']==736 and sum(a['counts']['windows'] for a in panel['cells'].values())==4081
    line('PD',s,'min-sizes',min(v['counts']['windows'] for v in panel['cells'].values()),min(v['counts']['days'] for v in panel['cells'].values()))
    for key,c in (panel['cells']|panel['margins']).items():
        cnt=c['counts']['windows'];nd=c['counts']['days'];assert cnt>=30 and nd>=5 and nd==c['counts']['recordings']
        values=[s,key,cnt,nd]
        for v in metrics:
            assert c[v]['windows']==cnt and c[v]['days']==nd
            values.append(c[v]['value'])
        for a in ('S_rate','N6_rate'):
            ct=c[a]['raw']*cnt;eq(ct,round(ct))
            values.extend([round(ct),c[a]['day_equal']['value']])
        cellout.append('\t'.join(str(v) for v in values))
for group in ['cells','margins']:
    for cell in d[ids[0]][group]:
        def avg(v):return mean(d[s][group][cell][v]['value'] for s in ids)
        if group=='cells':
            for v in metrics:eq(avg(v),d['average_same_name_cells'][cell][v])
        line('CELL',cell,*[avg(v) for v in metrics],*[d[s][group][cell]['S - N6']['value'] for s in ids])
for iq in range(1,6):
    keys=[k for k in d[ids[0]]['cells'] if k.startswith('Q%d|'%iq)]
    vals=[d[s]['cells'][k]['S - N6']['value'] for s in ids for k in keys]
    line('SIGNS',iq,sum(x>0 for x in vals),min(vals),max(vals))
for v in ['H_native','S - N6']:
    line('L-EDGE',v,'L_high minus L_low per quintile all three then average')
    for i in range(1,6):
        vals=[d[s]['cells'][f'Q{i}|L>=53'][v]['value']-d[s]['cells'][f'Q{i}|L=1-26'][v]['value'] for s in ids]
        line('L-DELTA',v,i,*vals,mean(vals))
line('K6 progression. Same a03 administrative markers; no scoring.')
progress=[]
for id_ in ['10203','10282','10285']:
    a=read(log/(id_+'_10.4.42.241')/'stdout.txt')[0].decode('utf-8-sig').splitlines()
    stamp=datetime.strptime(a[0].split()[0],'%Y-%m-%dT%H:%M:%S%z')
    markers=int(next(x for x in a if x.startswith('GROUP_MARKERS')).split()[1])
    progress.append((stamp,markers))
    line('PROGRESS',stamp,markers)
for begin,base in progress[:-1]:
    end,count=progress[-1]
    dt=(end-begin)/(count-base)
    line('ETA',begin,end,count,'sec/marker',dt.total_seconds(),'linear-end',end+dt*(107-count))
put('CELLS.tsv','\n'.join(cellout)+'\n')
put('MEASURES.txt','\n'.join(out)+'\n')
