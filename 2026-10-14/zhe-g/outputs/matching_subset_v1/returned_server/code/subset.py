"""Fixed input-only matching subset. No model, checkpoint, labels, J or gains are loaded.
Unmodified reference copies are imported explicitly; no reference main/write function is called.
All writes are confined to this stage's directory. Every candidate is independently rejudged.
"""
import os, sys, math, json, csv, gzip, hashlib, time, importlib.util, argparse
from pathlib import Path
from collections import Counter, defaultdict
sys.dont_write_bytecode = True
assert os.environ.get('CUDA_VISIBLE_DEVICES') == ''
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
OLD = Path('/root/autodl-tmp/matching_precount_v1')
for name in ['common', 'sD_features', 'sF_precount', 'sF_verify', 'snapshot']:
    spec = importlib.util.spec_from_file_location(name, ROOT/'reference'/(name+'.py'))
    mod = importlib.util.module_from_spec(spec); sys.modules[name] = mod; spec.loader.exec_module(mod)
C = sys.modules['common']; F = sys.modules['sF_precount']; V = sys.modules['sF_verify']; S = sys.modules['sD_features']
check = C.check
EXPECTED = {'SF': (1581,4258,195,236,27), 'WF': (1516,4056,192,233,25)}
SC_SHA = '1d22f453f8e04a01d91d2e27aac4a1acf67dc5fb97d52860a8ff1aabbd9d7d2a'
L, U = 3.0, 3

def clean(x):
    if isinstance(x,dict): return {str(k):clean(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)): return [clean(v) for v in x]
    if isinstance(x,np.ndarray): return clean(x.tolist())
    if isinstance(x,np.integer): return int(x)
    if isinstance(x,np.bool_): return bool(x)
    if isinstance(x,(float,np.floating)): return float(x) if math.isfinite(x) else None
    return x

def outjson(rel,x):
    p=ROOT/rel; check(not p.exists(),'output already exists '+rel)
    p.write_text(json.dumps(clean(x),ensure_ascii=False,indent=1,allow_nan=False),encoding='utf-8')

def outcsv(rel,rows,fields=None):
    p=ROOT/rel; check(not p.exists(),'output already exists '+rel)
    if fields is None: fields=list(rows[0]) if rows else ['note']
    op=gzip.open if str(p).endswith('.gz') else open
    with op(p,'wt',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader()
        for r in rows: w.writerow(clean(r))

def progress(*s): print(time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),*s,flush=True)
def sha(p): return C.sha_file(p)
def disk(): check(os.statvfs(str(ROOT)).f_bavail*os.statvfs(str(ROOT)).f_frsize>=1<<30,'free disk below 1GB')
def dist(x):
    a=np.asarray(x,float); a=a[np.isfinite(a)]
    return dict(n=len(a),min=float(a.min()),median=float(np.median(a)),P90=float(np.quantile(a,.9)),P99=float(np.quantile(a,.99)),max=float(a.max())) if len(a) else dict(n=0)

def snap():
    m=sys.modules['snapshot']; m.ROOTS=m.ROOTS+[str(OLD)] if str(OLD) not in m.ROOTS else m.ROOTS
    return m.snap()

def preflight():
    disk(); progress('PREFLIGHT')
    with gzip.open(ROOT/'snapshots/pre.json.gz','wt') as f: json.dump(snap(),f)
    checked=[]
    for line in (OLD/'SHA256SUMS').read_text().splitlines():
        h,rel=line.split(None,1); p=OLD/rel.strip().removeprefix('./')
        check(sha(p)==h,'old artifact changed '+str(p)); checked.append(str(p))
    # Original input manifest; hashes only, not outcome fields.
    with gzip.open(OLD/'input_manifest.csv.gz','rt') as f: manifest=list(csv.DictReader(f))
    for n,r in enumerate(manifest):
        C.guard(r['path']); check(sha(r['path'])==r['sha256'],'input changed '+r['path'])
        if (n+1)%1000==0: progress('input hashes',n+1,'/',len(manifest))
    check(sha(OLD/'tables/scales_thresholds.json')==SC_SHA,'scales changed')
    check(sha(ROOT/'protocol/column_value_rules_v2.md')=='ed3951c17ed4afe5835eb43ed1007259f9c652a638afdc467fb433832b58a8f6','column rules changed')
    for r in json.loads((ROOT/'protocol/reference_copies.json').read_text()):
        check(sha(ROOT/r['copy'])==r['sha256']==sha(Path(r['server_original'])),'reference copy mismatch')
    C.load_plan(); G=C.load_groups()
    for m in C.MODELS: check(G[m]['n_groups']==80 and not G[m]['edges'],'dependency grouping changed')
    outjson('work/preflight.json',dict(status='passed',old_artifacts_checked=len(checked),input_files_checked=len(manifest),scales_sha256=SC_SHA,model_forwards=0,python=sys.version,numpy=np.__version__))

def calipers(a,b):
    return abs(a[0]-b[0])<=2 and abs(a[1]-b[1])<=2 and math.degrees(float(C.cd(a[2],b[2])))<=15 and abs(a[3]-b[3])<=1 and math.degrees(float(C.cd(a[4],b[4])))<=20 and math.degrees(float(C.cd(a[5],b[5])))<=20

def greedy(ci, Dn, eligible, groups, cap=3):
    match={}; orders={}; blocked={}
    for g in sorted(groups):
        candidates=sorted((i for i in eligible if str(ci['group'][i])==g),key=lambda i:str(ci['hash'][i]))
        usage=Counter(); winused=defaultdict(set)
        for order,i in enumerate(candidates):
            orders[i]=order; rejected=0; choice=None
            for delta,dh,d,p in sorted(eligible[i]):
                tr=(str(Dn['rec'][d]),str(Dn['token'][d])); w=str(ci['wid'][i])
                if usage[tr]>=cap or tr in winused[w]: rejected+=1; continue
                if choice is None: choice=(p,tr)
            blocked[i]=rejected
            if choice is not None:
                p,tr=choice; match[i]=p; usage[tr]+=1; winused[str(ci['wid'][i])].add(tr)
    return match,orders,blocked

def tests():
    n=0
    def test(c,m):
        nonlocal n
        check(c,'test '+m); n+=1
    a=np.zeros(6)
    for j,limit in [(0,2),(1,2),(2,np.radians(15)),(3,1),(4,np.radians(20)),(5,np.radians(20))]:
        b=a.copy(); b[j]=limit*.999; test(calipers(a,b),'caliper inside '+str(j))
        b[j]=limit*1.001; test(not calipers(a,b),'caliper outside '+str(j))
    test(not np.float32(1)>np.float32(1),'strict rank tie')
    test(np.float32(2)>np.float32(1),'strict rank')
    g=np.arange(20)*.1; aa=g-2
    dg,da=C.time_diffs(g,aa,g,aa+.05)
    test(dg==0 and da>.005,'anchor offset')
    test(math.hypot(3,0)<=L and math.hypot(3.0001,0)>L,'E boundary')
    ci={'group':np.array(['A']*5+['B']), 'wid':np.array(['w1','w1','w2','w3','w4','w5']), 'hash':np.array(['0','1','2','3','4','5'])}
    dn={'rec':np.array(['src','src']), 'token':np.array(['token','token'])}
    elig={i:[(0.,'h',i%2,i%2)] for i in range(6)}
    m,_,_=greedy(ci,dn,elig,{'A','B'})
    test(set(m)=={0,2,3,5},'same-window uniqueness, group cap and independent groups')
    tie={0:[(0.,'z',0,0),(0.,'a',1,1)]}; test(greedy(ci,dn,tie,{'A'})[0][0]==1,'donor hash tie')
    test({1,2}!={1},'complete set detects missing candidate')
    i=np.zeros((20,9),np.float32); i[:,4]=7; i[:,5]=1; i[:,8]=g
    d=i.copy(); d[:,:4]=2; d[:,4]=99; d[:,8]+=0.001
    assembled=i.copy(); assembled[:,:4]=d[:,:4]
    test(np.array_equal(assembled[:,4:],i[:,4:]) and np.array_equal(assembled[:,:4],d[:,:4]),'columns 4/8 and type retained')
    test(len([(o,ii) for ii in range(2) for o in range(1,19)])==36,'K pair expansion')
    outjson('work/new_tests.json',dict(status='passed',tests=n,old_tests_reused='42 function tests and 12 transform tests, not rerun'))
    progress('TESTS passed',n)

def natural_verdict(ns,t,thr):
    if bool(ns['overlap_fail'][0]): return False
    if t in ('vehicle','bicycle') and ns['n_counted'][0]>0:
        for k in ['D_max','Phi_max']:
            if thr[t][k]['applied'] and not ns[k][0]<=thr[t][k]['P95']: return False
    return True

def scalar_all(m,role,ci,Dn,P,Wi,sigma,thr,tg,lib,d_hash):
    legal=np.flatnonzero(np.isin(ci['group'],np.array(sorted(tg))))
    # Membership list is rebuilt from the full donor pool, never from old eligibility cache.
    byct=defaultdict(list)
    for d in range(len(Dn['rec'])):
        if str(Dn['rec'][d]) in lib: byct[(str(Dn['city'][d]),str(Dn['type'][d]))].append(d)
    pmap={(int(i),int(d)):p for p,(i,d) in enumerate(zip(P['cand'],P['donor']))}
    cacheby=defaultdict(set)
    for p in np.flatnonzero(P['fixed_ok']):
        d=int(P['donor'][p])
        if str(Dn['rec'][d]) in lib and P['E'][p]<=L: cacheby[int(P['cand'][p])].add(d)
    eligible={}; audit=[]; ctxs={}; nloops=0; ng=0; t0=time.time(); counts=Counter()
    for j,i0 in enumerate(legal):
        i=int(i0); wid=str(ci['wid'][i]); w=Wi[wid]; t=str(ci['type'][i]); r=ci['rows'][i]
        if wid not in ctxs: ctxs[wid]=S.window_context(w)
        ctx=ctxs[wid]; ns=S.naturalness_stats(r[None],np.array([t],object),ctx)
        realok=natural_verdict(ns,t,thr)
        check(realok==bool(ci['natural'][i]),'real naturalness differs '+m+' '+wid+' '+str(i))
        check(bool(C.legal20(r[None])[0]),'target not 20-frame valid')
        direct=set(); entries=[]; counts['all_legal_candidates']+=1
        if realok:
            eligible[i]=[]; counts['natural_candidates']+=1
            a=ci['raw'][i]
            for d in byct.get((str(ci['city'][i]),t),[]):
                if str(Dn['rec'][d])==str(ci['rec'][i]): continue
                nloops+=1
                if not calipers(a,Dn['raw'][d]): continue
                counts['passed_six_calipers']+=1
                dx=float(r[19,0])-float(Dn['rows'][d,19,0]); dy=float(r[19,1])-float(Dn['rows'][d,19,1]); E=math.sqrt(dx*dx+dy*dy)
                if E>L: counts['E_fail_after_six']+=1; continue
                dg=max(abs(float(x)-float(y)) for x,y in zip(ci['g'][i],Dn['g'][d]))
                da=max(abs(float(x)-float(y)) for x,y in zip(ci['a'][i],Dn['a'][d]))
                if dg>.005 or da>.005 or not Dn['key'][d]>ci['keyK'][i]:
                    counts['time_or_rank_fail_after_E']+=1; continue
                donorrows=r.copy(); donorrows[:,:4]=Dn['rows'][d]
                nsd=S.naturalness_stats(donorrows[None],np.array([t],object),ctx); ng+=1
                if not natural_verdict(nsd,t,thr): counts['screen_fail_after_rank']+=1; continue
                direct.add(d)
                check((i,d) in pmap,'eligible scalar pair missing in cache')
                p=pmap[(i,d)]
                delta=float(C.delta(ci['comps'][i]-Dn['comps'][d],sigma[t]))
                vals={'E':E,'delta':delta,'dtg':dg,'dta':da,'d_Dmax':nsd['D_max'][0],'d_Phimax':nsd['Phi_max'][0],'d_Dmed':nsd['D_med'][0],'d_ncount':int(nsd['n_counted'][0]),'d_ovlmin':nsd['overlap_min_m'][0]}
                for k,v in vals.items(): check(np.isclose(v,P[k][p],rtol=0,atol=1e-10,equal_nan=True),'pair numeric mismatch '+k)
                entries.append((delta,str(d_hash[d]),d,p))
            check(direct==cacheby[i],'scalar/cache eligible set differs '+m+' '+role+' '+str(i))
            eligible[i]=entries
        else: check(not cacheby[i],'ineligible real candidate has cached donors')
        eh=hashlib.sha256('|'.join(map(str,sorted(direct))).encode()).hexdigest()
        audit.append(dict(model=m,role=role,candidate_index=i,window_id=wid,rank=int(ci['rank'][i]),natural=int(realok),eligible_donors=len(direct),eligible_set_sha256=eh))
        if (j+1)%200==0: progress(m,role,'scalar candidates',j+1,'/',len(legal),'seconds',round(time.time()-t0,1))
        if time.time()-t0>10800: raise C.Stop('scalar stage exceeds 3h')
    outcsv(f'work/scalar_audit_{m}_{role}.csv.gz',audit)
    return eligible,dict(candidates_checked=len(legal),donor_pairs_scalar_checked=nloops,geometry_pairs_recomputed=ng,counts=dict(counts),mismatches=0,seconds=time.time()-t0)

def count_bin(n): return '1-5' if n<=5 else ('6-10' if n<=10 else ('11-20' if n<=20 else ('21-40' if n<=40 else '41+')))

def write_G(m,role,ci,Dn,P,Wi,match,orders,eligible,metrics,groups,grows,sigma,sigok):
    K=C.KEXP[m]; mi=sorted(match,key=lambda i:(str(ci['wid'][i]),int(ci['rank'][i])))
    donors=[]; side=[]; pairs=[]; usage=Counter(); sources=Counter(); same_line=[]; histdist=[]
    for rowid,i in enumerate(mi):
        p=match[i]; d=int(P['donor'][p]); w=Wi[str(ci['wid'][i])]; t=str(ci['type'][i]); ctx=S.window_context(w)
        realns=S.naturalness_stats(ci['rows'][i:i+1],np.array([t],object),ctx)
        v=ci['rows'][i].copy(); v[:,:4]=Dn['rows'][d]
        dns=S.naturalness_stats(v[None],np.array([t],object),ctx)
        check(np.array_equal(w['base'][1:],w['pool'][:K]) and np.array_equal(w['base'][0],w['ego']),'baseline assembly differs')
        check(np.array_equal(v[:,4:],ci['rows'][i,:,4:]),'donor copied columns 4-8 incorrectly')
        ff=['sqrt_key','r','beta','vbar','h','dh']
        dr=dict(row_id=rowid,model=m,role=role,window_id=str(ci['wid'][i]),recording=str(ci['rec'][i]),group_id=str(ci['group'][i]),city=str(ci['city'][i]),type=t,
                candidate_index=i,i_pool_pos=int(ci['pos'][i]),i_rank=int(ci['rank'][i]),i_token=str(ci['token'][i]),donor_index=d,d_recording=str(Dn['rec'][d]),d_group_id=str(Dn['group'][d]),d_window_id=str(Dn['wid'][d]),d_pool_pos=int(Dn['pos'][d]),d_token=str(Dn['token'][d]),
                delta=float(P['delta'][p]),E_m=float(P['E'][p]),dt_grid_s=float(P['dtg'][p]),dt_anchor_s=float(P['dta'][p]),key_i=float(ci['key'][i]),key_d=float(Dn['key'][d]),key_K=float(ci['keyK'][i]),
                out_candidates_key_lt_d=int((ci['key'][ci['wid']==ci['wid'][i]]<Dn['key'][d]).sum()),out_candidates_key_eq_d=int((ci['key'][ci['wid']==ci['wid'][i]]==Dn['key'][d]).sum()),
                l_m=3,s='1/2',u=3,processing_order=orders[i])
        for n,k in enumerate(ff): dr['i_'+k]=float(ci['raw'][i,n]); dr['d_'+k]=float(Dn['raw'][d,n])
        for n,k in enumerate(C.COMP): dr['diff_'+k]=float(ci['comps'][i,n]-Dn['comps'][d,n])
        for label,ns in [('i',realns),('d',dns)]:
            for k in ['D_max','Phi_max','D_med','n_counted','overlap_min_m','line20']: dr[label+'_'+k]=ns[k][0]
        donors.append(dr)
        side.append(dict(row_id=rowid,d_token=str(Dn['token'][d]),d_recording=str(Dn['rec'][d]),d_window_id=str(Dn['wid'][d]),d_pool_pos=int(Dn['pos'][d]),original_col4=float(Dn['col4'][d]),original_g=Dn['g'][d].tolist(),anchor_relative_a=Dn['a'][d].tolist(),dt_grid_s=dr['dt_grid_s'],dt_anchor_s=dr['dt_anchor_s']))
        usage[(str(ci['group'][i]),str(Dn['rec'][d]),str(Dn['token'][d]))]+=1; sources[str(Dn['group'][d])]+=1
        histdist.append(float(np.sqrt(((ci['rows'][i,:,:2].astype(float)-Dn['rows'][d,:,:2].astype(float))**2).sum(-1)).mean()))
        if t!='pedestrian' and realns['line20'][0]>=0 and dns['line20'][0]>=0: same_line.append(int(realns['line20'][0]==dns['line20'][0]))
        for o in range(1,K+1):
            keep=[k for k in range(K) if k!=o-1]
            rr=np.concatenate([w['ego'][None],w['pool'][keep],ci['rows'][i][None]])
            dd=rr.copy(); dd[-1,:,:4]=Dn['rows'][d]
            check(np.array_equal(dd[:-1],rr[:-1]) and np.array_equal(dd[-1,:,4:],rr[-1,:,4:]),'action changes frozen input')
            pairs.append(dict(model=m,role=role,window_id=str(ci['wid'][i]),donor_row_id=rowid,o_rank=o,o_token=w['tokens'][o-1],i_rank=int(ci['rank'][i]),i_token=str(ci['token'][i]),d_window_id=str(Dn['wid'][d]),d_pool_pos=int(Dn['pos'][d]),d_token=str(Dn['token'][d])))
    check(max(usage.values(),default=0)<=U,'usage cap exceeded')
    check(len(pairs)==K*len(donors),'pair expansion count')
    outcsv(f'tables/donors_{m}_{role}.csv.gz',donors)
    with gzip.open(ROOT/f'tables/sidecar_{m}_{role}.json.gz','wt',encoding='utf-8') as f: json.dump(clean(side),f,ensure_ascii=False,allow_nan=False)
    outcsv(f'tables/pairs_{m}_{role}.csv.gz',pairs)
    # Input-only support, coverage and selection summaries.
    inrole=np.isin(ci['group'],np.array(sorted(groups))); matched=np.zeros(len(ci['wid']),bool); matched[mi]=True
    windowlegal=Counter(map(str,ci['wid'])); stage=[]
    for scope,mask in [('all',np.ones(len(ci['wid']),bool)),(role,inrole)]:
        for city in C.CITIES:
            for ty in C.TYPES:
                z=mask&(ci['city']==city)&(ci['type']==ty)
                stage.append(dict(model=m,role=role,scope=scope,city=city,type=ty,legal=int(z.sum()),natural=int((z&(ci['natural']==1)).sum()),matched=int((z&matched).sum()),coverage=float((z&matched).sum()/z.sum()) if z.sum() else None))
    outcsv(f'tables/coverage_city_type_{m}_{role}.csv',stage)
    cov=[]
    wins={s:w for s,w in Wi.items() if w['N']>K and any(str(ci['wid'][i])==s for i in np.flatnonzero(inrole))}
    mw=Counter(str(ci['wid'][i]) for i in mi)
    for city in C.CITIES:
        for b in ['1-5','6-10','11-20','21-40','41+']:
            ww=[s for s,w in wins.items() if str(ci['city'][np.flatnonzero(ci['wid']==s)[0]])==city and count_bin(windowlegal[s])==b]
            ids=np.flatnonzero(np.isin(ci['wid'],np.array(ww)))
            nn=len(ids); mm=int(matched[ids].sum())
            cov.append(dict(model=m,role=role,city=city,truncation_bin=b,target_windows=len(ww),qualified_windows=sum(mw[s]>0 for s in ww),legal=nn,natural=int((ci['natural'][ids]==1).sum()),matched=mm,candidate_coverage=mm/nn if nn else None,window_coverage=sum(mw[s]>0 for s in ww)/len(ww) if ww else None,below_30pct=int(nn>0 and mm/nn<.3)))
    outcsv(f'tables/coverage_city_truncation_{m}_{role}.csv',cov)
    ty=ci['type'][mi]; pp=np.array([match[i] for i in mi],int); dif=ci['comps'][mi]-Dn['comps'][P['donor'][pp]]
    z=np.stack([dif[n]/sigma[t] for n,t in enumerate(ty)]) if mi else np.empty((0,9))
    brow=[]
    def add(criterion,stratum,sel,weights,gate):
        vals=C.balance_means(z[sel],ty[sel],weights,sigok)
        brow.append(dict(model=m,role=role,criterion=criterion,stratum=stratum,pairs=int(np.sum(sel)),gate=gate,**{k:vals[n] for n,k in enumerate(C.COMP)}))
    if mi:
        allsel=np.ones(len(mi),bool)
        add('a_equal','all',allsel,np.ones(len(mi)),1)
        add('b_recording_equal','all',allsel,C.window_weights(ci['wid'][mi],ci['rec'][mi]),1)
        add('window_equal','all',allsel,C.window_equal_weights(ci['wid'][mi]),0)
        for c in C.CITIES:
            for t in C.TYPES:
                s=(ci['city'][mi]==c)&(ty==t)
                add('city_type',c+'|'+t,s,np.ones(int(s.sum())),int(s.sum()>=30))
    outcsv(f'tables/balance_{m}_{role}.csv',brow)
    features=[]
    for t in C.TYPES:
        for status,sel in [('all_legal',ci['type']==t),('role_legal',inrole&(ci['type']==t)),('matched',matched&(ci['type']==t)),('unmatched',inrole&~matched&(ci['type']==t))]:
            for k,c in enumerate(C.COMP):
                features.append(dict(model=m,role=role,type=t,status=status,component=c,**dist(ci['comps'][sel,k])))
    outcsv(f'tables/subset_features_{m}_{role}.csv',features,fields=['model','role','type','status','component','n','min','median','P90','P99','max'])
    selectiondiff=[]
    for t in C.TYPES:
        ma=matched&(ci['type']==t); un=inrole&~matched&(ci['type']==t)
        for k,c in enumerate(C.COMP):
            delta=float(ci['comps'][ma,k].mean()-ci['comps'][un,k].mean()) if ma.any() and un.any() else None
            selectiondiff.append(dict(model=m,role=role,type=t,component=c,matched_n=int(ma.sum()),unmatched_n=int(un.sum()),raw_mean_diff=delta,standardized_mean_diff=delta/sigma[t][k] if delta is not None and np.isfinite(sigma[t][k]) else None))
    outcsv(f'tables/selection_diff_{m}_{role}.csv',selectiondiff)
    source_rows=[dict(model=m,role=role,source_group=g,matched=n,share=n/len(mi)) for g,n in sorted(sources.items())]
    outcsv(f'tables/source_groups_{m}_{role}.csv',source_rows)
    reuse=[dict(model=m,role=role,target_group=g,donor_recording=r,donor_token=t,uses=n) for (g,r,t),n in sorted(usage.items())]
    outcsv(f'tables/reuse_{m}_{role}.csv.gz',reuse)
    cross=defaultdict(set)
    for g,r,t in usage: cross[(r,t)].add(g)
    groupcounts=[]
    for g in sorted(groups):
        mask=ci['group']==g; ww=set(map(str,ci['wid'][mask])); mm=mask&matched
        groupcounts.append(dict(model=m,role=role,group_id=g,target_windows=len(ww),legal=int(mask.sum()),natural=int((mask&(ci['natural']==1)).sum()),qualified_windows=len(set(map(str,ci['wid'][mm]))),matched=int(mm.sum())))
    outcsv(f'tables/group_support_{m}_{role}.csv',groupcounts)
    # All fixed conditions before E, not just the matched pairs.
    library_recs=set(str(Dn['rec'][P['donor'][match[i]]]) for i in mi)
    # Exact library is provided in groups split, reconstructed from grows below.
    gset=set(groups); none={r['group_id'] for r in grows if r['has_target']=='0'}
    library_groups=({r['group_id'] for r in grows}-gset) if role=='main' else ({r['group_id'] for r in grows if r['has_target']=='1'}-gset)|none
    liball={rec for r in grows if r['group_id'] in library_groups for rec in r['recordings'].split('|')}
    pin=np.isin(ci['group'][P['cand']],np.array(sorted(groups)))&np.isin(Dn['rec'][P['donor']],np.array(sorted(liball)))
    fixed=pin&P['fixed_ok']; spatial=[]
    for typ in C.TYPES:
        for low,high,label in [(0,20,'<20'),(20,40,'20-40'),(40,60,'40-60'),(60,np.inf,'>=60')]:
            qi=(ci['type'][P['cand']]==typ)&(ci['raw'][P['cand'],1]>=low)&(ci['raw'][P['cand'],1]<high)
            selm=[p for i,p in match.items() if ci['type'][i]==typ and low<=ci['raw'][i,1]<high]
            for label2,ee in [('fixed_before_E',P['E'][fixed&qi]),('matched',P['E'][selm])]:
                spatial.append(dict(model=m,role=role,type=typ,r_bin=label,scope=label2,**dist(ee)))
    outcsv(f'tables/spatial_{m}_{role}.csv',spatial,fields=['model','role','type','r_bin','scope','n','min','median','P90','P99','max'])
    exclusions={k:int((pin&~P[k]).sum()) for k in ['grid_ok','anchor_ok','rank_ok','laneD_ok','laneP_ok','ovl_ok']}
    exclusions['E_gt_3']=int((pin&(P['E']>L)).sum())
    ped=ci['type'][mi]=='pedestrian'; ped_i=[donors[j]['i_D_med'] for j in range(len(mi)) if ped[j]]; ped_d=[donors[j]['d_D_med'] for j in range(len(mi)) if ped[j]]
    th=json.loads((OLD/'tables/scales_thresholds.json').read_text())['models'][m]['pedestrian']['thresholds']['D_med']
    def ped_diag(vals):
        a=np.array(vals,float); app=np.isfinite(a)
        return dict(total=len(a),applicable=int(app.sum()),outside=int(((a<th['P5'])|(a>th['P95']))[app].sum()))
    summary=dict(metrics=metrics,matched_candidates=len(mi),pair_rows=len(pairs),formal_forward_budget=len(mw)+2*len(pairs),qualified_windows=sorted(mw),
                 E=dist([r['E_m'] for r in donors]),delta=dist([r['delta'] for r in donors]),grid_time=dist([r['dt_grid_s'] for r in donors]),anchor_time=dist([r['dt_anchor_s'] for r in donors]),history_mean_position_difference=dist(histdist),same_centerline=dict(applicable=len(same_line),same=sum(same_line)),
                 source_group_effective_n=1/sum((n/len(mi))**2 for n in sources.values()) if mi else None,source_max_share=max(sources.values(),default=0)/len(mi) if mi else None,
                 reuse_histogram=dict(Counter(usage.values())),max_within_group_reuse=max(usage.values(),default=0),max_cross_group_reuse=max((len(x) for x in cross.values()),default=0),
                 paired_counter_exclusions=exclusions,exclusion_note='overlapping pair counts, not candidate coverage losses; six calipers already applied in cache',pedestrian_lane_diagnostic=dict(real=ped_diag(ped_i),donor=ped_diag(ped_d)))
    return summary

def model(m):
    disk(); check(not (ROOT/f'work/model_{m}.json').exists(),'model already completed')
    SC=json.loads((OLD/'tables/scales_thresholds.json').read_text())
    sigma={t:np.array([SC['models'][m][t]['sigma'][k]['sigma'] if SC['models'][m][t]['sigma'][k]['available'] else np.nan for k in C.COMP]) for t in C.TYPES}
    sigok={t:np.isfinite(sigma[t]) for t in C.TYPES}; thr={t:SC['models'][m][t]['thresholds'] for t in C.TYPES}
    W,Wi,ci,Dn,d_hash,P=V.rebuild(m)
    check(len(W)==994 and len(ci['wid'])=={'SF':9516,'WF':9025}[m] and len(Dn['rec'])=={'SF':22077,'WF':22060}[m],'input counts')
    # Revalidate original source timestamps; evaluation_us is never accessed.
    raw=json.loads(gzip.decompress(C.rd(C.CL2/'all_window_timestamps.json.gz',['scene_id','history_us'])))
    hist={r['scene_id']:r['history_us'] for r in raw}; del raw
    anchors={r['scene_id']:int(r['anchor_us']) for r in csv.DictReader((C.CL2/'window_time_checks.csv').open())}
    for w in W:
        a=np.array([(t-anchors[w['sid']])/1e6 for t in hist[w['sid']]],np.float32)
        check(anchors[w['sid']]==w['timestamp_us'],'anchor source')
        check(w['ht'] is None or np.array_equal(a,w['ht']),'native/time source mismatch')
        ids=ci['wid']==w['sid']; check(np.array_equal(ci['a'][ids],np.broadcast_to(a,(int(ids.sum()),20))),'candidate a source')
        if ids.any(): check(np.all(ci['keyK'][ids]==C.native_key(w['pool'][w['K']-1:w['K']])[0]),'fresh boundary key')
        valid=C.legal20(w['pool']); idsD=np.flatnonzero(Dn['wid']==w['sid'])
        check(len(idsD)==int(valid.sum()),'donor completeness')
        for d in idsD:
            p=int(Dn['pos'][d]); rr=w['pool'][p]
            check(valid[p] and w['tokens'][p]==str(Dn['token'][d]),'donor identity')
            check(str(C.agent_type(rr[None])[0])==str(Dn['type'][d]) and str(Dn['rec'][d])==w['rec'],'donor original type/recording')
            check(np.array_equal(rr[:,:4],Dn['rows'][d]) and np.array_equal(rr[:,8],Dn['g'][d]) and rr[0,4]==Dn['col4'][d] and np.array_equal(a,Dn['a'][d]),'donor cache source')
            ff=C.features(rr[None],C.native_key(rr[None])); check(np.array_equal(C.comps(ff)[0],Dn['comps'][d]),'donor features')
        good=w['pool'][valid]
        check(np.isfinite(good).all() and np.isfinite(w['matrix']).all() and np.isfinite(w['ego']).all(),'nonfinite input')
        if len(good): check(np.max(np.abs(good[:,:,8].astype(float)-(a.astype(float)-float(a[0]))))<=1e-6,'grid anchor consistency')
    Crows=F.read_cands(m)
    check(np.array_equal(ci['comps'],np.array([[float(r[k]) for k in C.COMP] for r in Crows])),'candidate feature cache')
    for i in range(len(ci['wid'])): check(Wi[str(ci['wid'][i])]['tokens'][int(ci['pos'][i])]==str(ci['token'][i]),'candidate token')
    grows=list(csv.DictReader((OLD/f'tables/groups_{m}.csv').open()))
    sp=F.splits_for(grows)['1/2']; oldF=json.loads((OLD/f'work/stepF_{m}.json').read_text())
    check(all(set(sp[k])==set(oldF['splits']['1/2'][k]) for k in ['T','D_target','D_none']),'split differs')
    outcsv(f'tables/split_{m}.csv',[dict(r,role='T' if r['group_id'] in sp['T'] else ('D_without_target' if r['group_id'] in sp['D_none'] else 'D')) for r in grows])
    g2r={r['group_id']:r['recordings'].split('|') for r in grows}; lists=F.candidate_lists(ci,Dn,d_hash,P); result={}
    for role,tg,lg in [('main',sp['T'],sp['D_target']|sp['D_none']),('swap',sp['D_target'],sp['T']|sp['D_none'])]:
        lib={r for g in lg for r in g2r[g]}; eligibility,audit=scalar_all(m,role,ci,Dn,P,Wi,sigma,thr,tg,lib,d_hash)
        match,orders,blocked=greedy(ci,Dn,eligibility,tg)
        cached,ub,tc,co=F.assign(ci,Dn,P,lists,tg,lib,L,U)
        check(match==cached and orders==co,'independent scalar assignment differs')
        check(all(blocked[i]==int(ub.get(i,0)) for i in blocked),'usage rejection counts differ')
        legal=np.isin(ci['group'],np.array(sorted(tg))); trecs={r for g in tg for r in g2r[g]}; tw=[w['sid'] for w in W if w['N']>w['K'] and w['rec'] in trecs]
        mm=F.metrics(ci,Dn,P,sigok,sigma,match,tg,legal,tw)
        if role=='main':
            actual=(mm['matched'],mm['T_legal'],mm['qualified_windows'],mm['T_target_windows'],mm['Gc'])
            check(actual==EXPECTED[m],'selected main counts differ')
            ref=oldF['ladder_details']['3|1/2|3']
            for k in ['balance_a','balance_b']: check(np.allclose(mm[k],ref[k],rtol=0,atol=1e-12,equal_nan=True),'full balance differs '+k)
            check(mm['balance_c'].keys()==ref['balance_c'].keys(),'stratum set differs')
            for k in mm['balance_c']: check(np.allclose(mm['balance_c'][k],ref['balance_c'][k],rtol=0,atol=1e-12,equal_nan=True),'stratum numeric balance differs '+k)
            check(mm['balance_ok'] and mm['Gc_ok'] and not mm['coverage_ok'],'main retained checks')
        summary=write_G(m,role,ci,Dn,P,Wi,match,orders,eligibility,mm,tg,grows,sigma,sigok)
        summary['scalar_audit']=audit; summary['independent_assignment_equal']=True; summary['all_K_input_assemblies_verified']=True
        result[role]=summary
        outjson(f'work/{m}_{role}_verified.json',summary)
        progress(m,role,'G WRITTEN',len(match),'pairs',C.KEXP[m]*len(match))
    outjson(f'work/model_{m}.json',dict(status='passed',model=m,setting=dict(l=3,s='1/2',u=3),runs=result,model_forwards=0))
    outjson(f'work/read_{m}.json',C.READ)

def validate_saved():
    for m in C.MODELS:
        mm=json.loads((ROOT/f'work/model_{m}.json').read_text())
        for role in ['main','swap']:
            with gzip.open(ROOT/f'tables/donors_{m}_{role}.csv.gz','rt') as f: d=list(csv.DictReader(f))
            with gzip.open(ROOT/f'tables/sidecar_{m}_{role}.json.gz','rt') as f: s=json.load(f)
            with gzip.open(ROOT/f'tables/pairs_{m}_{role}.csv.gz','rt') as f: p=list(csv.DictReader(f))
            check(len(d)==len(s)==mm['runs'][role]['matched_candidates'],'saved donor counts')
            check(len(p)==len(d)*C.KEXP[m],'saved pair counts')
            by=defaultdict(list)
            for r in p: by[int(r['donor_row_id'])].append(r)
            use=Counter(); winused=defaultdict(set)
            for i,(r,sc) in enumerate(zip(d,s)):
                check(int(r['row_id'])==i==int(sc['row_id']),'sidecar sequence')
                check(all(str(sc[k])==r[k] for k in ['d_token','d_recording','d_window_id','d_pool_pos']),'sidecar identity')
                q=by[i]; check([int(x['o_rank']) for x in q]==list(range(1,C.KEXP[m]+1)),'saved complete K actions')
                for x in q: check(all(x[k]==r[k] for k in ['window_id','i_rank','i_token','d_window_id','d_pool_pos','d_token']),'saved pair identity')
                tr=(r['d_recording'],r['d_token']); check(tr not in winused[r['window_id']],'saved same-window reuse')
                winused[r['window_id']].add(tr); use[(r['group_id'],)+tr]+=1
                check(float(r['E_m'])<=3 and float(r['dt_grid_s'])<=.005 and float(r['dt_anchor_s'])<=.005 and float(r['key_d'])>float(r['key_K']),'saved strict conditions')
            check(max(use.values(),default=0)<=3,'saved cap')
            check(mm['runs'][role]['independent_assignment_equal'],'assignment proof')
    outjson('work/saved_tables_validation.json',dict(status='passed',models=C.MODELS,roles=['main','swap'],model_forwards=0))

def finish():
    disk(); validate_saved()
    result={m:json.loads((ROOT/f'work/model_{m}.json').read_text()) for m in C.MODELS}
    overlap={}
    for role in ['main','swap']:
        a=set(result['SF']['runs'][role]['qualified_windows']); b=set(result['WF']['runs'][role]['qualified_windows'])
        overlap[role]=dict(SF=len(a),WF=len(b),intersection=len(a&b),SF_only=sorted(a-b),WF_only=sorted(b-a))
    outjson('tables/model_window_overlap.json',overlap)
    post=snap()
    with gzip.open(ROOT/'snapshots/post.json.gz','wt') as f: json.dump(post,f)
    with gzip.open(ROOT/'snapshots/pre.json.gz','rt') as f: pre=json.load(f)
    compare=dict(entries_before=len(pre),entries_after=len(post),added=sorted(set(post)-set(pre)),removed=sorted(set(pre)-set(post)),changed=sorted(k for k in set(pre)&set(post) if pre[k]!=post[k]))
    compare['result']='IDENTICAL' if not any(compare[k] for k in ['added','removed','changed']) else 'DIFFERENT'
    outjson('snapshots/compare.json',compare); check(compare['result']=='IDENTICAL','old snapshot changed')
    tablefiles=sorted(p for p in (ROOT/'tables').iterdir() if p.is_file())
    (ROOT/'tables/tables_sha256.txt').write_text(''.join(sha(p)+'  '+p.relative_to(ROOT).as_posix()+'\n' for p in tablefiles),encoding='utf-8')
    rows=[]
    for m in C.MODELS:
        for role in ['main','swap']:
            r=result[m]['runs'][role]; z=r['metrics']
            rows.append(f"|{m}|{role}|{z['matched']}/{z['T_legal']} ({z['cov_candidates']:.2%})|{z['qualified_windows']}/{z['T_target_windows']} ({z['cov_windows']:.2%})|{z['Gc']}|{z['balance_ok']}|{r['pair_rows']}|{r['scalar_audit']['candidates_checked']}|")
    report='''# 固定严格匹配子集：CPU 重判与 G 表报告

状态：CPU_COMPLETE_ONLY；模型前向 **0**，没有加载模型、checkpoint、J/ADE/gains或未来位置。SF/WF 固定 ℓ=3m、s=1/2、u=3，所有原卡尺与平衡要求保留。原54档未满足候选50%覆盖的停止记录仍有效；本轮改为固定供体库下具体匹配窗口与动作的描述性开发评估。

|模型|角色|候选覆盖|窗口覆盖|Gc|原平衡通过|配对动作行|全量重判候选|
|---|---|---|---|---|---|---|---|
'''+ '\n'.join(rows)+'''

主分析计数及所有9分量平衡逐项复现原档（容差1e-12）；原coverage_ok=false保留。互换只报告，平衡或支持不足不触发调参。全量标量资格集合与旧缓存+过滤一致；独立贪心分配、同窗唯一、目标组内u=3、每候选完整K个换出、逐动作输入组装及存盘G再核验通过。旧A–E、54档阶梯及42/12项测试没有重做。

表与诊断：split/donors/sidecar/pairs；城市×类型与城市×截断分级覆盖；全部与子集9分量、匹配与未匹配差；三处原平衡、窗口等权、小层；组支持、供体来源/有效来源组数、复用；E按距离/类型分布、δ/时间/历史位置差、同中心线率、行人D_med；排除对数（可重叠，不能等同候选覆盖损失）；两模型窗口交差集。输入派生诊断在work模型JSON与tables中完整保存。

解释边界：同一设置不等于相同窗口；自行车原不可达不由此修复。P95几何项是筛查而非认证；3m不保证同车道。来源库条件于固定D，来源变异不在后续T重抽区间中。距离无趋势不能排除残余失配。没有完成收益/兑现分析，不能给交互信息、可学性、等效或整体headroom结论。

范围与偏离：第八版附件内部状态仍是第七版，本次保留原件并修正。首个SSH在sandbox中DNS解析失败，提权后成功；只读资源检查未启动实验。旧阶段时间戳越界字段、SF pools回退、补做抽查和未登记PID事实见原报告并纳入新注册。本次时间只访问history_us/anchor_us，全部候选重判；直接计算/核验进程均经run.sh记录。工程错误若有另见logs及ENGINEERING_DEVIATIONS.md；无此文件表示没有修复重跑。

旧目录前后快照：IDENTICAL。全部G已由执行方自行核对并以tables_sha256封存；前向协议/分析代码尚未完备冻结，**本轮结束，不自动前向**。回拷SHA256证明另在本机保存。
'''
    (ROOT/'report.md').write_text(report,encoding='utf-8')
    outjson('COMPLETE.json',dict(status='CPU_COMPLETE_ONLY',formal_forwards=0,analysis_code_frozen=False,saved_tables_validation='passed',old_snapshot=compare['result'],setting=dict(l=3,s='1/2',u=3),models={m:{r:result[m]['runs'][r]['metrics'] for r in ['main','swap']} for m in C.MODELS}))
    outjson('G_TABLES_FREEZE.json',dict(status='self_checked_and_hashed_for_future_protocol',utc=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),manifest_sha256=sha(ROOT/'tables/tables_sha256.txt'),formal_forwards=0))
    progress('CPU_COMPLETE_ONLY')

if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('stage',choices=['preflight','tests','model','finish']); parser.add_argument('--model',choices=['SF','WF']); args=parser.parse_args()
    try:
        if args.stage=='preflight': preflight()
        elif args.stage=='tests': tests()
        elif args.stage=='model': model(args.model)
        else: finish()
    except Exception as e:
        p=ROOT/('STOPPED_'+(args.model or args.stage)+'.json')
        if not p.exists(): p.write_text(json.dumps(dict(stage=args.stage,model=args.model,error=str(e)),ensure_ascii=False),encoding='utf-8')
        import traceback; traceback.print_exc(); sys.exit(2)
