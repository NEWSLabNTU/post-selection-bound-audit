"""Prepare frozen bootstrap tables, then analyze only complete main formal records.

Usage: python analyze.py prepare --root /root/autodl-tmp/composition_run_v1 [--role main|swap]
       python analyze.py analyze --root ... --model SF [--role main|swap]
The prepare command reads no forward record or gain. No output is overwritten.
r2 (review 2026-10-15): real city labels; type and city x type families; source deletion also
reported with the estimator's own budget rule on the remaining set; role-aware tables and
bootstrap streams (main streams unchanged); single-recording groups recorded.
"""
import argparse
import csv
import gzip
import hashlib
import json
import math
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np
import cstats as cs

MODELS = {'SF': (18, ['top1']), 'WF': (19, ['top1', 'minADE6'])}
TRUNC_BINS = ['1-5', '6-10', '11-20', '21-40', '41+']
# City labels exactly as written in the frozen G tables (r1 used short names that matched nothing but las_vegas).
CITIES = ['las_vegas', 'sg-one-north', 'us-ma-boston', 'us-pa-pittsburgh-hazelwood']
TYPES = ['vehicle', 'pedestrian']  # the frozen subsets contain no bicycle; a bicycle row stops the analysis
ROLES = {'main': ('T', 0), 'swap': ('D', 2)}  # target role in split table; first SeedSequence child index
REC_FIELDS = ['seq', 'stage', 'ftype', 'sid', 'rec', 'group_id', 'donor_row_id',
              'o_rank', 'i_rank', 'J_top1', 'J_minADE6', 'seconds']


def sha(p):
    h = hashlib.sha256()
    with Path(p).open('rb') as f:
        for chunk in iter(lambda: f.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()


def rows(p):
    op = gzip.open if str(p).endswith('.gz') else open
    with op(p, 'rt', encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def write_json(p, value):
    p = Path(p); cs.check(not p.exists(), 'output already exists: '+str(p))
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')


def write_csv(p, rr):
    p = Path(p); cs.check(not p.exists(), 'output already exists: '+str(p))
    fields = list(dict.fromkeys(k for r in rr for k in r))
    with p.open('w', encoding='utf-8', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=fields); wr.writeheader()
        wr.writerows([{k: json.dumps(v, ensure_ascii=False, sort_keys=True) if isinstance(v, (dict, list)) else v
                      for k, v in r.items()} for r in rr])


def trunc_bin(n):
    return '1-5' if n <= 5 else ('6-10' if n <= 10 else ('11-20' if n <= 20 else ('21-40' if n <= 40 else '41+')))


def structure(map_path, model):
    a = np.load(map_path, allow_pickle=False); K = MODELS[model][0]
    cs.check(int(a['K']) == K and str(a['model']) == model, 'action-map model/K mismatch')
    out = {}
    for w, sid0 in enumerate(a['scene_ids']):
        sid = str(sid0); l, h = map(int, a['offsets'][w:w+2])
        ir = a['in_rank0'][l:h].astype(int)+1; dec = a['in_decile'][l:h].astype(int)
        deciles = {}
        for i, d in zip(ir.tolist(), dec.tolist()):
            cs.check(i not in deciles or deciles[i] == d, 'inconsistent frozen in-decile')
            deciles[i] = d
        fullc = int(a['N'][w])-K
        cs.check(fullc == int(a['c_w'][w]), 'H original c != N-K')
        out[sid] = dict(full_c=fullc, legal_c=len(deciles), deciles=deciles,
                        truncation=trunc_bin(fullc), legal_truncation=trunc_bin(len(deciles)))
    return out


def donor_data(tables, model, action_map, role='main'):
    cs.check(role in ROLES, 'unknown role')
    dd = rows(Path(tables)/('donors_%s_%s.csv.gz'%(model, role))); sm = structure(action_map, model)
    cs.check(len(dd) > 0, 'empty main donor table')
    seen = set(); perw = defaultdict(list)
    for d in dd:
        rid = int(d['row_id']); sid = d['window_id']; ir = int(d['i_rank'])
        cs.check(rid not in seen and sid in sm and ir in sm[sid]['deciles'], 'invalid G donor mapping')
        cs.check(d['city'] in CITIES and d['type'] in TYPES, 'unexpected city/type label: %s/%s' % (d['city'], d['type']))
        cs.check(d['model'] == model and d['role'] == role and float(d['l_m']) == 3 and
                 d['s'] == '1/2' and int(d['u']) == 3, 'G setting changed')
        d['row_id'] = rid; d['i_rank'] = ir; d['E_m'] = float(d['E_m']); d['delta'] = float(d['delta'])
        d['in_decile'] = sm[sid]['deciles'][ir]; d.update({k: sm[sid][k] for k in ['full_c','legal_c','truncation','legal_truncation']})
        seen.add(rid); perw[sid].append(d)
    for sid, ds in perw.items():
        cs.check(len({d['i_rank'] for d in ds}) == len(ds), 'duplicate matched candidate')
        cs.check(len({(d['recording'],d['group_id'],d['city']) for d in ds}) == 1, 'window metadata conflict')
    return dd, perw


def prepare(root, tables, maproot, model=None, B=cs.B, role='main'):
    cs.check(role in ROLES, 'unknown role'); target_role, k0 = ROLES[role]
    root, tables, maproot = map(Path, (root,tables,maproot)); out = root/'analysis_prepared'; out.mkdir(parents=True, exist_ok=True)
    prepared = []
    for mi, m in enumerate(MODELS):
        if model and m != model: continue
        mp = maproot/('action_map_%s.npz'%m); dpath = tables/('donors_%s_%s.csv.gz'%(m, role)); sp = tables/('split_%s.csv'%m)
        dd, pw = donor_data(tables, m, mp, role); split = rows(sp); T = [r for r in split if r['role'] == target_role]
        groups = sorted(r['group_id'] for r in T); cs.check(len(set(groups)) == len(groups), 'duplicate T group')
        recgroup = {}
        for r in T:
            for rec in r['recordings'].split('\n'):
                cs.check(rec and rec not in recgroup, 'invalid split recording'); recgroup[rec] = r['group_id']
        recs = sorted(recgroup)
        for d in dd:
            cs.check(d['group_id'] in groups and recgroup.get(d['recording']) == d['group_id'], 'G target outside T')
        # Same streams as r1 for main: SeedSequence(SEED).spawn(2)[mi].spawn(2)[0/1] == spawn_key (mi, 0/1).
        streams = [np.random.SeedSequence(cs.SEED, spawn_key=(mi, k0)), np.random.SeedSequence(cs.SEED, spawn_key=(mi, k0+1))]
        gdraw = np.random.Generator(np.random.PCG64(streams[0])).integers(0,len(groups),size=(B,len(groups)),dtype=np.int16)
        rdraw = np.random.Generator(np.random.PCG64(streams[1])).integers(0,len(recs),size=(B,len(recs)),dtype=np.int16)
        target = out/('bootstrap_%s_%s.npz'%(m, role)); cs.check(not target.exists(), 'bootstrap table exists')
        np.savez(target, model=np.array(m), groups=np.array(groups), recordings=np.array(recs),
                 recording_groups=np.array([recgroup[r] for r in recs]), group_draws=gdraw, recording_draws=rdraw)
        inputs = {str(p.resolve()): sha(p) for p in [dpath,sp,mp]}
        single = all(len(r['recordings'].split('\n')) == 1 for r in T)
        meta = dict(model=m, role=role, target_split_role=target_role, seed=cs.SEED, B=B, groups=groups, recordings=recs,
                    single_recording_groups=single,
                    recording_bootstrap_note=('each target group is one recording: the recording bootstrap is an independent '
                                              'Monte Carlo replicate of the group bootstrap, not a different design') if single else None,
                    windows=len(pw), matched_candidates=len(dd), paired_actions=len(dd)*MODELS[m][0],
                    bootstrap_sha256=sha(target), inputs=inputs,
                    stream_rule='SeedSequence(20261014, spawn_key=(model[SF=0,WF=1], k)); main k=0 group/1 recording; swap k=2 group/3 recording',
                    complete_T_groups_include_unmatched=True)
        write_json(out/('prepare_%s_%s.json'%(m, role)),meta); prepared.append(meta)
    return prepared


def load_records(records, model, dd, perw):
    K, metrics = MODELS[model]; byid = {d['row_id']:d for d in dd}
    records = Path(records)
    with records.open(encoding='utf-8-sig', newline='') as f:
        rd = csv.DictReader(f); cs.check(rd.fieldnames == REC_FIELDS, 'forward-record fields mismatch')
        baseline, data = {}, {'real': {}, 'donor': {}}; seq=0
        for seq, r in enumerate(rd,1):
            cs.check(int(r['seq']) == seq and r['stage'] == 'formal', 'noncontinuous seq or nonformal record')
            sid, typ = r['sid'], r['ftype']; cs.check(sid in perw and typ in ['baseline','real','donor'], 'unknown window/type')
            proto = perw[sid][0]
            cs.check(r['rec'] == proto['recording'] and r['group_id'] == proto['group_id'], 'forward recording/group mismatch')
            v = {'top1':float(r['J_top1'])}
            if model == 'WF': v['minADE6'] = float(r['J_minADE6'])
            cs.check(all(math.isfinite(x) and x >= 0 for x in v.values()), 'nonfinite/negative J')
            dur = float(r['seconds']); cs.check(math.isfinite(dur) and dur >= 0, 'invalid seconds')
            rid, o, ir = map(int,(r['donor_row_id'],r['o_rank'],r['i_rank']))
            if typ == 'baseline':
                cs.check((rid,o,ir) == (-1,-1,-1) and sid not in baseline, 'duplicate/invalid baseline')
                baseline[sid] = v
            else:
                cs.check(rid in byid and byid[rid]['window_id'] == sid and byid[rid]['i_rank'] == ir and 1 <= o <= K, 'formal action does not map to G')
                key = (rid,o); cs.check(key not in data[typ], 'duplicate formal action'); data[typ][key] = v
    expected = {(d['row_id'],o) for d in dd for o in range(1,K+1)}
    cs.check(set(baseline) == set(perw), 'missing baseline')
    cs.check(set(data['real']) == set(data['donor']) == expected, 'formal record incomplete')
    cs.check(seq == len(perw)+2*len(expected), 'formal count mismatch')
    wins = []
    for sid in sorted(perw):
        ds = sorted(perw[sid], key=lambda d:d['row_id']); acts = [(d,o) for d in ds for o in range(1,K+1)]
        w = dict(sid=sid, rec=ds[0]['recording'], group=ds[0]['group_id'], city=ds[0]['city'],
                 truncation=ds[0]['truncation'], legal_truncation=ds[0]['legal_truncation'], full_c=ds[0]['full_c'],
                 legal_c=ds[0]['legal_c'], M=min(64,len(acts)), n=len(acts), baseline=baseline[sid], donors=ds,
                 o=np.array([o for d,o in acts]), decile=np.array([d['in_decile'] for d,o in acts]),
                 type=np.array([d['type'] for d,o in acts]),
                 source=np.array([d['d_group_id'] for d,o in acts]),
                 E=np.array([d['E_m'] for d,o in acts]), delta=np.array([d['delta'] for d,o in acts]))
        for met in metrics:
            w['real_'+met] = np.array([baseline[sid][met]-data['real'][d['row_id'],o][met] for d,o in acts])
            w['donor_'+met] = np.array([baseline[sid][met]-data['donor'][d['row_id'],o][met] for d,o in acts])
        wins.append(w)
    return wins, seq


def aggregate(wins, vals, weighting, unit_names, unit_key):
    """Within-recording means are recomputed for the cell's eligible windows."""
    byrec = defaultdict(list)
    for w,v in zip(wins,vals): byrec[w['rec']].append((w,v))
    ix = {n:i for i,n in enumerate(unit_names)}; A=np.zeros(len(ix)); D=np.zeros(len(ix)); P=np.zeros(len(ix))
    for rec, items in byrec.items():
        for w,v in items:
            z = 1/len(items) if weighting == 'recording' else 1.
            i=ix[w[unit_key]]; A[i]+=z*v; D[i]+=z; P[i]+=z
    return A,D,P


def cell_quantities(wins, metric, selector=None, fixedM=None, g1=False, preserve_M=False):
    ws, rr, dr, jb, details = [],[],[],[],[]
    for w in wins:
        mask = np.ones(w['n'], bool) if selector is None else selector(w)
        nr = int(mask.sum())
        if nr == 0: continue
        M = nr if g1 else (fixedM if fixedM else (w['M'] if preserve_M else min(64,nr)))
        if nr < M: continue
        a, b = w['real_'+metric][mask], w['donor_'+metric][mask]
        ws.append(w); rr.append(cs.E_M(a,M)); dr.append(cs.E_M(b,M)); jb.append(w['baseline'][metric])
        details.append(dict(sid=w['sid'],rec=w['rec'],group=w['group'],city=w['city'],
                            truncation=w['truncation'],legal_truncation=w['legal_truncation'],full_c=w['full_c'],
                            legal_c=w['legal_c'],n_actions=nr,M=int(M),metric=metric,
                            B_real_m=rr[-1],B_donor_m=dr[-1],baseline_m=jb[-1]))
    return ws,np.array(rr),np.array(dr),np.array(jb),details


def interval_position(row, ref):
    lo, hi = row.get('ci_low'),row.get('ci_high')
    return None if lo is None else ('below_reference' if hi < ref else ('above_reference' if lo > ref else 'includes_reference'))


def summary_cells(ws, br, bd, j, weighting, groups, C, recs, CR, family, label, metric):
    cells=[]
    sources = [('B_real',br,np.ones(len(ws)),'mm',0),('B_real_relative',br,j,'relative',0),
               ('B_donor',bd,np.ones(len(ws)),'mm',0),('B_donor_relative',bd,j,'relative',0),
               ('Delta_B',br-bd,np.ones(len(ws)),'mm',0),('Delta_B_relative',br-bd,j,'relative',0),
               ('rho_donor',bd,br,'ratio',1),('baseline',j,np.ones(len(ws)),'mm',None)]
    for name,a,b,unit,ref in sources:
        A,D,P=aggregate(ws,a,weighting,groups,'group'); Db,_,_=aggregate(ws,b,weighting,groups,'group')
        val,_=cs.ratio_cell(A,Db,P,C,groups)
        Ar,_,Pr=aggregate(ws,a,weighting,recs,'rec'); Dr,_,_=aggregate(ws,b,weighting,recs,'rec')
        sens,_=cs.ratio_cell(Ar,Dr,Pr,CR,recs)
        factor=1000 if unit=='mm' else 1
        for k in ['point','ci_low','ci_high','t_ci_low','t_ci_high','t_se']:
            if val.get(k) is not None: val[k]*=factor
        val['recording_boot_ci_low']=sens['ci_low']*factor if sens['ci_low'] is not None else None
        val['recording_boot_ci_high']=sens['ci_high']*factor if sens['ci_high'] is not None else None
        val['recording_boot_invalid']=sens['boot_invalid']
        val.update(metric=metric,family=family,cell=label,weighting=weighting,quantity=name,unit=unit,
                   n_windows=len(ws),n_recordings=len({w['rec'] for w in ws}),reference=ref,
                   sum_num_unit='m',sum_den_unit='m' if unit in ['relative','ratio'] else 'count')
        val['interval_reference_position']=interval_position(val,ref) if ref is not None else None
        cells.append(val)
    return cells


def action_arrays(wins, metric, selector, weighting, unit_names, unit_key):
    selected=[]; recwindows=Counter()
    for w in wins:
        m=np.ones(w['n'],bool) if selector is None else selector(w)
        if m.any(): selected.append((w,m)); recwindows[w['rec']]+=1
    ix={g:i for i,g in enumerate(unit_names)}; ar,ad,aw,ag,aj=[],[],[],[],[]
    for w,m in selected:
        n=int(m.sum()); z=1/(recwindows[w['rec']]*n) if weighting=='recording' else 1/n
        ar.extend(w['real_'+metric][m]); ad.extend(w['donor_'+metric][m]); aw.extend([z]*n)
        ag.extend([ix[w[unit_key]]]*n); aj.extend([w['baseline'][metric]]*n)
    return tuple(np.asarray(x) for x in (ar,ad,aw,ag,aj))


def m1_cells(wins, metric, selector, weighting, groups, C, recs, CR, family, label):
    real,don,wt,gi,jb=action_arrays(wins,metric,selector,weighting,groups,'group')
    pr,rr=cs.distribution(real,wt,gi,C,jb); pd,rd=cs.distribution(don,wt,gi,C,jb)
    _,_,wr,ri,jr=action_arrays(wins,metric,selector,weighting,recs,'rec')
    psr,rsr=cs.distribution(real,wr,ri,CR,jr); psd,rsd=cs.distribution(don,wr,ri,CR,jr)
    out=[]
    totals=np.bincount(gi.astype(int),weights=wt,minlength=len(groups))
    total=float(totals.sum());share=totals/total if total else np.zeros_like(totals)
    ss=float(share@share);geff=1/ss if ss else None
    jmean=float(np.dot(wt,jb)/total) if total else None
    def add(name,value,rep,record_rep,ref=None):
        unit='relative' if name.endswith('_relative') else ('probability' if 'P_pos' in name else 'mm')
        factor=1000 if unit=='mm' else 1
        row=dict(point=value,**cs.interval(rep)); sen=cs.interval(record_rep)
        for k in ['point','ci_low','ci_high']:
            if row[k] is not None: row[k]*=factor
        row.update(recording_boot_ci_low=sen['ci_low']*factor if sen['ci_low'] is not None else None,
                   recording_boot_ci_high=sen['ci_high']*factor if sen['ci_high'] is not None else None,
                   recording_boot_invalid=sen['boot_invalid'],metric=metric,family=family,cell=label,
                   weighting=weighting,quantity=name,unit=unit,n_actions=len(real),
                   n_windows=len({w['sid'] for w in wins if selector is None or selector(w).any()}),
                   G_c=len(set(gi.tolist())),reference=ref)
        row.update(G_eff=geff,max_group_share=float(share.max()) if ss else None,
                   group_weight_shares={g:float(share[i]) for i,g in enumerate(groups) if totals[i]>0},
                   baseline_mean_m=jmean,
                   support_reference_pass=bool(len(set(gi.tolist()))>=20 and geff is not None and geff>=10 and share.max()<=.2))
        # The registered ratio linearization covers means and relative means, not SD/quantiles.
        q=name.split('_',1)[1] if name.startswith('real_') else (name.split('_',1)[1] if name.startswith('donor_') else name[len('paired_difference_'):])
        relative=q.endswith('_relative');q=q.removesuffix('_relative')
        if q in ['signed','abs','positive_mean','P_pos']:
            f=lambda v: {'signed':v,'abs':np.abs(v),'positive_mean':np.maximum(v,0),'P_pos':(v>0).astype(float)}[q]
            v=f(real) if name.startswith('real_') else (f(don) if name.startswith('donor_') else f(real)-f(don))
            nn=np.bincount(gi.astype(int),weights=wt*v,minlength=len(groups))
            den=np.bincount(gi.astype(int),weights=wt*jb,minlength=len(groups)) if relative else totals
            lin=cs.linearized(nn,den,totals)
            for k in ['t_ci_low','t_ci_high','t_se']:
                if lin[k] is not None:lin[k]*=factor
            row.update(lin)
        row['interval_reference_position']=interval_position(row,ref) if ref is not None else None
        out.append(row)
    for side,pt,rp,rps in [('real',pr,rr,rsr),('donor',pd,rd,rsd)]:
        for q in rp: add(side+'_'+q,pt[q]['point'],rp[q],rps[q],0 if q=='signed' else None)
    for q in ['signed','positive_mean','P90','P99','signed_relative','positive_mean_relative','P90_relative','P99_relative']:
        p=None if pr[q]['point'] is None or pd[q]['point'] is None else pr[q]['point']-pd[q]['point']
        add('paired_difference_'+q,p,rr[q]-rd[q],rsr[q]-rsd[q],0)
    return out


def source_diagnostics(wins, metric):
    c=Counter(d['d_group_id'] for w in wins for d in w['donors']); total=sum(c.values())
    shares={g:n/total for g,n in sorted(c.items())}; effective=1/sum(x*x for x in shares.values())
    basews,br,bd,j,_=cell_quantities(wins,metric); baseline={}
    for weight in ['recording','window']:
        recmeans=defaultdict(list)
        for w,a,b in zip(basews,br,bd): recmeans[w['rec']].append((a,b))
        arr=np.array([np.mean(v,axis=0) for v in recmeans.values()]) if weight=='recording' else np.column_stack([br,bd])
        baseline[weight]=dict(delta=float(np.mean(arr[:,0]-arr[:,1])),rho=float(arr[:,1].sum()/arr[:,0].sum()) if arr[:,0].sum() else None)
    results=[]
    for source in sorted(c):
        selector=lambda w,s=source:w['source']!=s
        for budget in ['main','main_recompute','M8','M16','M32','M64','G1_remaining']:
            fixed=int(budget[1:]) if budget.startswith('M') and budget[1:].isdigit() else None
            ws,a,b,j,_=cell_quantities(wins,metric,selector,fixedM=fixed,g1=budget=='G1_remaining',preserve_M=budget=='main')
            for weight in ['recording','window']:
                byrec=defaultdict(list)
                for w,av,bv,jv in zip(ws,a,b,j): byrec[w['rec']].append((av,bv,jv))
                v=np.array([np.mean(vv,axis=0) for vv in byrec.values()]) if weight=='recording' else np.column_stack([a,b,j])
                if not len(v): delta=rho=relative=None
                else:
                    delta=float(np.mean(v[:,0]-v[:,1])); rho=float(v[:,1].sum()/v[:,0].sum()) if v[:,0].sum() else None
                    relative=float((v[:,0]-v[:,1]).sum()/v[:,2].sum()) if v[:,2].sum() else None
                before=[w for w in wins if fixed is None or w['n']>=fixed]
                results.append(dict(metric=metric,removed_source_group=source,budget=budget,weighting=weight,
                                    remaining_windows=len(ws),lost_windows=len(before)-len(ws),remaining_groups=len({w['group'] for w in ws}),
                                    Delta_B_mm=delta*1000 if delta is not None else None,Delta_B_relative=relative,rho_donor=rho,
                                    direction_changed=bool(budget in ('main','main_recompute') and delta is not None and delta*baseline[weight]['delta']<0),
                                    budget_rule={'main':'original M fixed; insufficient windows excluded',
                                                 'main_recompute':'M=min(64, remaining n) on the remaining set (estimator rule applied to the reduced set; both sides same M)',
                                                 'G1_remaining':'max on changed remaining set'}.get(budget,'fixed M; insufficient windows excluded')))
    ranges=[]
    for budget in ['main','main_recompute','M8','M16','M32','M64','G1_remaining']:
        for weight in ['recording','window']:
            z=[r for r in results if r['budget']==budget and r['weighting']==weight]
            vals=[r['Delta_B_mm'] for r in z if r['Delta_B_mm'] is not None]
            rho=[r['rho_donor'] for r in z if r['rho_donor'] is not None]
            ranges.append(dict(budget=budget,weighting=weight,Delta_B_mm_min=min(vals) if vals else None,
                               Delta_B_mm_max=max(vals) if vals else None,rho_min=min(rho) if rho else None,
                               rho_max=max(rho) if rho else None,undefined_source_deletions=sum(r['Delta_B_mm'] is None or r['rho_donor'] is None for r in z),
                               direction_changed_sources=[r['removed_source_group'] for r in z if r['direction_changed']]))
    changed=any(r['direction_changed'] for r in results)
    return dict(source_shares=shares,effective_source_groups=effective,max_source_share=max(shares.values()),
                concentration_reference_flag=effective<10 or max(shares.values())>.2,
                source_sensitivity_flag=effective<10 or max(shares.values())>.2 or changed,ranges=ranges,rows=results)


def distance_diagnostics(wins,metric,groups,C):
    recwindows=Counter(w['rec'] for w in wins); out=[]
    for variable in ['E','delta']:
        xs,ys,ws,gs=[],[],[],[]; ix={g:i for i,g in enumerate(groups)}
        for w in wins:
            # K repeated actions per candidate: using all actions is equivalent to candidate K-average.
            xs.extend(w[variable]); ys.extend(w['real_'+metric]-w['donor_'+metric]);
            ws.extend([1/(recwindows[w['rec']]*w['n'])]*w['n']); gs.extend([ix[w['group']]]*w['n'])
        r=cs.weighted_slope(np.array(xs),np.array(ys),np.array(ws),np.array(gs),C)
        r.update(metric=metric,variable=variable,weighting='recording',
                 slope_unit='m gain per m E' if variable=='E' else 'm gain per standardized distance',
                 interpretation='descriptive association; no absence-of-confounding or causal claim')
        out.append(r)
    return out


def analyze(root,tables,maproot,model,role='main'):
    cs.check(role in ROLES,'unknown role')
    root,tables,maproot=map(Path,(root,tables,maproot)); prepared=root/'analysis_prepared'
    meta=json.loads((prepared/('prepare_%s_%s.json'%(model,role))).read_text(encoding='utf-8'))
    cs.check(meta.get('role')==role,'prepared role mismatch')
    boot=prepared/('bootstrap_%s_%s.npz'%(model,role))
    cs.check(sha(boot)==meta['bootstrap_sha256'],'bootstrap hash changed')
    for p,h in meta['inputs'].items(): cs.check(sha(p)==h,'prepared input changed: '+p)
    with np.load(boot,allow_pickle=False) as z:
        groups=z['groups'].astype(str).tolist(); recs=z['recordings'].astype(str).tolist()
        C=cs.counts(z['group_draws'],len(groups)); CR=cs.counts(z['recording_draws'],len(recs))
    dd,pw=donor_data(tables,model,maproot/('action_map_%s.npz'%model),role)
    records=root/'formal'/('records_%s_%s.csv'%(model,role)); wins,nrec=load_records(records,model,dd,pw)
    cs.check({w['city'] for w in wins}<=set(CITIES),'window city outside registered labels')
    out=root/'analysis'/(model+'_'+role); out.mkdir(parents=True,exist_ok=True)
    cells=[]; m1=[]; details=[]; sources={}; distances=[]
    family_defs=[('main','all',None,None,False),('G1','all',None,None,True)]
    family_defs += [('fixedM',str(M),None,M,False) for M in cs.FIXED_M]
    family_defs += [('city',city,lambda w,c=city:np.full(w['n'],w['city']==c),None,False) for city in CITIES]
    family_defs += [('truncation',b,lambda w,b=b:np.full(w['n'],w['truncation']==b),None,False) for b in TRUNC_BINS]
    family_defs += [('out_rank',str(o),lambda w,o=o:w['o']==o,None,False) for o in range(1,MODELS[model][0]+1)]
    family_defs += [('in_decile',str(d),lambda w,d=d:w['decile']==d,None,False) for d in range(1,11)]
    # r2: candidate type and city x type (action subsets; budget min(64, n_cell) as for out-rank/in-decile).
    family_defs += [('type',t,lambda w,t=t:w['type']==t,None,False) for t in TYPES]
    family_defs += [('city_type',c+'|'+t,lambda w,c=c,t=t:(w['type']==t)&(w['city']==c),None,False) for c in CITIES for t in TYPES]
    for metric in MODELS[model][1]:
        for family,label,selector,M,g1 in family_defs:
            ws,a,b,j,det=cell_quantities(wins,metric,selector,M,g1)
            for row in det: row.update(family=family,cell=label)
            details.extend(det)
            for weight in ['recording','window']:
                cells.extend(summary_cells(ws,a,b,j,weight,groups,C,recs,CR,family,label,metric))
                # fixed-M/G1 are not a change to M=1 action support; no redundant M1 tables.
                if family not in ['fixedM','G1']:
                    m1.extend(m1_cells(wins,metric,selector,weight,groups,C,recs,CR,family,label))
            print('CELL COMPLETE',model,metric,family,label,flush=True)
        sources[metric]=source_diagnostics(wins,metric); distances.extend(distance_diagnostics(wins,metric,groups,C))
    outputs=dict(meta=dict(model=model,role=role,K=MODELS[model][0],windows=len(wins),recordings=len({w['rec'] for w in wins}),
                           T_groups=len(groups),support_groups=len({w['group'] for w in wins}),formal_records=nrec,
                           matched_candidates=len(dd),B=meta['B'],bootstrap_sha256=meta['bootstrap_sha256'],
                           forward_records_sha256=sha(records),development_descriptive=True,conditional_fixed_D=True,
                           subgroup_budget='out-rank/in-decile/type/city_type: min64,ncell; city/truncation keep window main M',
                           single_recording_groups=meta.get('single_recording_groups'),recording_bootstrap_note=meta.get('recording_bootstrap_note'),
                           quantile_rule='smallest observed value whose cumulative weight reaches q'),
                 cells=cells,M1=m1,source_diagnostics=sources,distance_diagnostics=distances)
    write_json(out/'results.json',outputs); write_csv(out/'cells.csv',cells); write_csv(out/'M1.csv',m1)
    write_csv(out/'window_statistics.csv',details); write_csv(out/'distance_diagnostics.csv',distances)
    sr=[r for v in sources.values() for r in v['rows']]; write_csv(out/'source_leave_one_group_out.csv',sr)
    text=['### '+model+' · '+role+' · 严格匹配子集的描述性开发评估','',
          '所有区间均只作描述，以冻结供体库D为条件，不作方向、等效、因果或可部署收益结论。',
          '窗口 %d；recordings %d；支持依赖组 %d；完整T组 %d；正式记录 %d。'%(len(wins),len({w['rec'] for w in wins}),len({w['group'] for w in wins}),len(groups),nrec),'',
          '|指标|加权|量|单位|点估计|描述性95%自助区间|G_c|G_eff|最大组权重|',
          '|---|---|---|---|---:|---|---:|---:|---:|']
    def f(x):return '未定义' if x is None else '%.6g'%x
    for c in cells:
        if c['family']=='main':
            ci='无区间（不可计算%d/%d）'%(c['boot_invalid'],c['boot_replicates']) if c['ci_low'] is None else '[%s, %s]'%(f(c['ci_low']),f(c['ci_high']))
            text.append('|%s|%s|%s|%s|%s|%s|%d|%s|%s|'%(c['metric'],c['weighting'],c['quantity'],c['unit'],f(c['point']),ci,c['G_c'],f(c['G_eff']),f(c['max_group_share'])))
    text += ['', '固定M、G1、城市、原截断程度、换出名次和原换入十分位全部列于 cells.csv；单次分布及正部/P90差列于 M1.csv。线性化t区间和recording重抽敏感性逐格并列；不得将区间位置表述为确认性判断。',
             '', '来源剔除分两种预算并列：main 保持原 M（不足预算的窗口排除并计数）；main_recompute 在剩余动作上按同一规则 M=min(64,n) 重算（两侧同 M，窗口基本保留）。G1_remaining是在变化后的集合上取max，单独标明。距离趋势只作描述；未发现趋势不排除残余失配。',
             '', '每个目标依赖组只含一个 recording：recording 重抽与依赖组重抽是同一设计的两次独立蒙特卡洛重复，不是另一种敏感性。',
             '', '与完整H候选的同预算headroom比较不在本脚本内（定义见注册修订）；没有Q2兑现证据。']
    target=out/'section12.md';cs.check(not target.exists(),'section12 exists');target.write_text('\n'.join(text)+'\n',encoding='utf-8')
    write_json(out/'ANALYSIS_COMPLETE.json',dict(model=model,complete=True,outputs={p.name:sha(p) for p in sorted(out.iterdir()) if p.is_file()}))
    return outputs['meta']


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('command',choices=['prepare','analyze']);ap.add_argument('--root',required=True)
    ap.add_argument('--tables',default='/root/autodl-tmp/matching_subset_v1/tables');ap.add_argument('--maproot',default='/root/autodl-tmp/h_run_v1/structure')
    ap.add_argument('--model',choices=list(MODELS));ap.add_argument('--role',choices=list(ROLES),default='main');args=ap.parse_args()
    if args.command=='prepare': result=prepare(args.root,args.tables,args.maproot,args.model,role=args.role)
    else:
        cs.check(args.model is not None,'analyze requires --model');result=analyze(args.root,args.tables,args.maproot,args.model,args.role)
    print(json.dumps(result,ensure_ascii=False),flush=True)
