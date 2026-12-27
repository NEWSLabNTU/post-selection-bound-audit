"""Descriptive comparisons of fixed fits. Sensitivity t intervals assume iid Gaussian training draws.
From project root, python -IB -X utf8 cl_mainline_difficulty_20261222/comparisons.py
No network, individual records or sampling.
"""
from pathlib import Path
import hashlib, json, statistics as st, math, sys
root=Path(__file__).resolve().parents[1]
pins={43: ('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json', '1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6'), 199: ('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt', '75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964'), 219: ('cl1324_keyan10/AUTOBOT_MAIN.tsv', '748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090'), 407: ('cl131_post_seed2_tools/phase_b/ssh_log/10417_10.4.42.241/stdout.txt', '9802d2d8fe583ad752cebc304d15bf998375a071a3c75ff0d18a3b719360883b'), 734: ('cl_mainline_five_models_20261222/COMPARE.txt', '53cfaa19494edb67897d4a04b54845b6a3676dbe24a718d750f6ae66ec6d61fc'), 751: ('cl183_seed1_cross_seed_and_slices/REPORT_CL183.md', '12a41cc6ce14e4068220ab16ac2a7b6e7970533ff3b9ef05178c2e6b42c0f085'), 752: ('cl253_swap_information_final_and_cg_f1/REPORT_CL253.md', '45a7877da5dd5fcc331547c113f956865200e2e4a8fe45e67590c86a08f28540'), 762: ('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/b1_adjusted.json', '250772b4cc7ec08afb979c09e0452a81714ad73d393b96285c5af09d876a2423'), 1620: ('cl259_direction_prior_selection_controls/REPORT_CL259.md', '0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37')}
def read(i):
    f,h=pins[i]
    b=(root/f).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h,(i,h)
    return b.decode('utf-8-sig')
def j(i):return json.loads(read(i))
def check(a,b,tol=1e-8):assert abs(a-b)<tol,(a,b)
def emit(*v):print(*(f'{x:.10f}' if type(x) is float else x for x in v))
ks=['20261006','20261007','20261008']
mean=st.fmean
print('Python',sys.version.split()[0],'descriptive, full-precision inputs, no random draws')
from itertools import permutations
ab=j(43);ws=json.loads(read(407).split(' ',1)[1]);wf=json.loads(read(199).splitlines()[2].split(' ',3)[3])
def wfcore(seeds):
    return {r[4]:r[5:] for r in wf['core'] if list(map(str,r[3]))==seeds}
def bandpts(a,b):return (a[0]-b[1],a[1]-b[0])
sides=[l.split() for l in read(734).splitlines()[2:14] if 'mean' not in l]
assert len(sides)==9
print('SIGNS n posGain posSaving bothPos')
emit('SIGNS',len(sides),sum(float(r[12])>0 for r in sides),sum(float(r[13])>0 for r in sides),sum(min(map(float,r[12:14]))>0 for r in sides))
d2={}
for r in sides:
    check(float(r[12])-float(r[13]),float(r[3])-float(r[2]))
    d2.setdefault(r[0],[]).append(float(r[12])+float(r[13]))
for cell,z in d2.items():
    half=math.sqrt(2*.95**2/(1-.95**2))*st.stdev(z)/math.sqrt(3)
    emit('SEED_t2_sensitivity',cell,*z,mean(z),mean(z)-half,mean(z)+half)
# Freeze the descriptive comparison set in this analysis. No M2 and no donor or swap arm.
nine=['C','CG']+['N'+str(i) for i in range(1,7)]+['M1']
names=nine+['N6-1se','S']
ka={n:(n+'(F0)' if n in ('S','CG','C') else n)+'-C-eval' for n in names}
kw={n:(n if n in ['M1','N6-1se'] else n+'|F0') for n in names}
print('ARMS versus C-eval',*names)
stats={}
for model in ['AB-W','WF-W']:
    if model=='AB-W':
        arms={n:ab['arms_pooled'][ka[n]] for n in names}; ci='A95'
        B=ab['arms_pooled']['C-eval-S0']['point']; train=ab['arms_pooled']['C-train-S0']['point']
        raw=list(ab['thresholds']['E_mean_mm'].values());base=mean(raw)
        emit('RAW_range',*raw,max(raw)-min(raw))
        check(base,ab['thresholds']['delta_W_mm']*100)
        w=ab['endpoints']['W2']['point']
    else:
        arms={n:ws['arms'][-1]['values'][kw[n]] for n in names};ci='ci95'
        B=wfcore(ks)['B'][0];train=wfcore(ks)['W3'][0];base=100*wf['threshold'][1]
        w=wfcore(ks)['W2'][0]
        for k,t in zip(ks,ws['arms'][:3]):
            assert t['seeds']==[int(k)]
            a={n:t['values'][kw[n]]['point'] for n in names}
            emit('WF_fit_N6-CF0',k,a['N6']-a['C'],max(nine,key=a.get),a['S']-max(a[n] for n in nine))
            for n in names:check(mean(t['values'][kw[n]]['point'] for t in ws['arms'][:3]),arms[n]['point'])
    a={n:arms[n]['point'] for n in names}
    emit('ARMS',model,*[a[n] for n in names])
    best=max(nine,key=a.get)
    direct=a[best]; assert a['N6-1se']<direct
    s=a['S'];n=a['N6'];check(s-n,w);check(mean(d2[model]),w)
    emit('ORDER',model,*sorted(nine,key=a.get,reverse=True))
    emit('S_minus_C_CG_M1_Best_percentNative_W2_NminusC_NminusTrain',model,s-a['C'],s-a['CG'],s-a['M1'],s-direct,(s-direct)/base*100,w,n-a['C'],B+n-train)
    emit('Projection95_marginals_S_minus_C_CG_notpaired',model,*bandpts(arms['S'][ci],arms['C'][ci]),*bandpts(arms['S'][ci],arms['CG'][ci]))
    stats[model]=B,n,s
def clline(idx,ln):
    return [v.strip() for v in read(idx).splitlines()[ln-1].strip('|').split('|')]
def dev_pairs():
    for ln in [58,61]:
        v,h,r=(clline(751,ln+o) for o in range(3))
        for n in [2,4,6]:
            a,b=v[n].split(' -> ')
            assert r[n]==h[n]==v[n] and '2915/40' in r
            yield a,b,float(v[n+1]),float(h[n+1]),float(r[n+1])
u=clline(752,316)
stotal,sw1=(float(r.split()[0]) for r in u[1:3])
stats['AB-dev']=stotal-sw1,float(clline(1620,49)[1].split()[0]),sw1
print('DIRECTIONS model target H T_incoming mean_g fit_W1 fit_W2')
print('LINK model Hmean Tmean product mean_g difference Sraw Nraw Sraw/H Sraw/product Sraw/g Nraw/g Cbase/g W1/g W4/g W2/g W2/product')
for model in stats:
    B,n,s=stats[model]
    if model=='AB-W':
        dx=ab['12a']['swap|donor'];dons=dx['per_seed']
        assert all(z['denominator_support']==z['numerator_support']==5858 and z['empty_pool']==0 for z in dons.values())
        dval=dx['pooled_mean_of_ratios']
        rows=[]
        for a,b in permutations(ks,2):
            H=ab['n2'][b+'|0.01']['R']['H_bar']
            check(H,ab['n2'][b+'|0.1']['R']['H_bar'])
            z=ab['step1a']['targets'][b]['ordinary']['Q_'+a]['point']
            rows.append((a,b,H*z,H,z))
        series={k:{row[2]:float(row[3]) for row in [x.split('\t') for x in read(219).splitlines()] if row[0:2]==['WOMD',k] and row[2] in ('W1','W4','W2')} for k in ks}
    elif model=='WF-W':
        dx=next(d for d in ws['ratios'] if d['method']=='swap' and d['placebo']=='donor')
        dons=dx['per'];dval=dx['mean']
        assert all(z['used']==z['n']==5858 and z['empty']==0 for z in dons.values())
        rows=[(str(r['src']),str(r['dst']),r['transfer']['point'],r['destination_H'],r['ratio'])for r in ws['T3']]
        series={k:{a:w[0] for a,w in wfcore([k]).items()} for k in ks}
    else:
        rows=list(dev_pairs())
        series={k:{'W1':float(clline(1620,43)[3+2*i].split()[0]),'W4':float(clline(1620,49)[3+2*i].split()[0])}for i,k in enumerate(ks)}
    if model!='AB-dev':
        check(mean(z['point']for z in dons.values()),dval)
        emit('DONOR',model,*[dons[k]['point']for k in ks],dval)
    assert len(rows)==6 and {(a,b)for a,b,*z in rows}==set(permutations(ks,2))
    for a,b,g,h,r in rows:check(g/h,r)
    Hs=[];Ts=[]
    for b in ks:
        ins=[r for r in rows if r[1]==b]
        h=ins[0][3];check(h,ins[1][3])
        t=mean(x[4]for x in ins);Hs.append(h);Ts.append(t)
        if model=='AB-W':check(t,ab['step1a']['targets'][b]['ordinary']['T']['point'])
        w1=series[b]['W1'];w2=w1-series[b]['W4']
        if model!='AB-dev':check(w2,series[b]['W2'])
        emit('DIRECTIONS',model,b,h,t,t*h,w1,w2)
    H=mean(Hs);T=mean(Ts);G=mean(z[2] for z in rows)
    check(G,mean(h*t for h,t in zip(Hs,Ts)))
    if model=='AB-W':check(T,ab['three_seed_means']['step1a|ordinary|T']['mean'])
    ht=H*T;tot=B+s;w2=s-n
    emit('RANGE',model,min(z[4]for z in rows),max(z[4]for z in rows))
    emit('LINK',model,H,T,ht,G,G-ht,tot,B+n,tot/H,tot/ht,tot/G,(B+n)/G,B/G,s/G,n/G,w2/G,w2/ht)
    emit('EXCISE',model,'baseline_plus_N6_share_of_S_total',(B+n)/tot,'fraction_of_budget_from_W2',w2/tot)
print('AB_W H partial; AB_N H partial (additional speed in AB_N)')
for v in ab['item11'].values():emit('ABW_H',v['support'],v['uncontrolled_spearman'],v['partial'],v['stratified'])
for v in j(762).values():emit('ABN_H',v['counts']['windows'],v['unadjusted'],v['adjusted']['value'])
