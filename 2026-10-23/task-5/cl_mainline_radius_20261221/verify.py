"""Reproduce the registered summary contrasts, algebra tests and dated status arithmetic.
Only existing aggregate releases, code, and administrative receipts are used.
"""
from pathlib import Path
import hashlib, csv, io, json, re, math
from datetime import datetime, timedelta
from fractions import Fraction as F
from itertools import combinations, product

out = Path(__file__).resolve().parent
root = out.parent
sources = {
    158: ["cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/difficulty.json","be286a704b1f18e1a7337bb55afcfea8e9fc3345d62febe6d05ba3bf830de6cc"],
    438: ["cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/b3_marginal.json","4f38cdcc3a1a9cb48aaca8dc9aea9918f52f9a15e40f67b1d7ed7f617df72f1d"],
    445: ["cl999_heldout_protected_build_prep/exec_glue/cl999h/SHA256SUMS_SUMMARIES_CL999H_02.txt","db138cb27b06739d725ff1b6add6b7fe280c13b5351bba9483ee80d75f6d27f5"],
    420: ["cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/code/join_registered.py","7072f8834f0eb65525be55c8f80fa5e8a4585c7685172765cf9113f854cb2fa7"],
    439: ["cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/code/join_labels.py","421c42acf07ab734f92b39e4d816331241069846de7f9766a1322abd672ac425"],
    440: ["cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/code/join_stats.py","fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1"],
    443: ["cl162_policy_pipeline_code/code/cl162/report.py","96f859966533474638c144a3a2a90a2e8dcce50582d58d50c41f5d889c70c2fa"],
    444: ["cl162_policy_pipeline_code/code/cl162/core.py","44d0ecd497666e39da15241f794acdd37fc676ac73e54ea621d8b1ce041e1eca"],
    446: ["cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md","739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87"],
    348: ["cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/frozen/statistics_core.py","ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c"],
    449: ["cl829_mtr_formal_training_entry/exec/cl1324_mt/fitted/statistics_core.py","f1e091200035615d0ffd8d72a2c42fd439b45010e648f630cf47e7d0dcc06160"],
    450: ["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/frozen/statistics_core.py","ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c"],
    451: ["cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/frozen/statistics_core.py","ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c"],
    405: ["cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py","a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6"],
    406: ["cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl240_core.py","00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40"],
    407: ["cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl243_core.py","5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8"],
    415: ["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py","86a21dc86c56e60a3065a674b97ef1758e834a86cc1b1b23cbd851f6accc9707"],
    416: ["cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py","a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6"],
    417: ["cl829_mtr_formal_training_entry/exec/cl1324_mt/fitted/cl298_core.py","9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"],
    431: ["cl131_post_seed2_tools/phase_b/ssh_log/10303_10.4.42.241/stdout.txt","ea3f0a88e1e81094d6386dd897308c9a1a8630bd61f5cc78e68174228f5b8b0a"],
    432: ["cl131_post_seed2_tools/phase_b/ssh_log/10304_10.4.42.241/stdout.txt","436a13ee4ba06fb6108eb88aaa331c75e30a0ed03846636781782f83a7796ec4"],
    436: ["cl_mainline_radius_20261221/READ_AHEAD_r2.md","cc1d2c95845edeab912a5f31d5275cdf672b0e50c26a45325cdd43ba37824bde"],
    437: ["cl_mainline_radius_20261221/LEDGER_CHECK.json","4240e7d413b4fd9d8feab6a80d04894569643edf2e441ac7ddb13066702ae88f"],
}
def text(i):
    path,sha=sources[i]
    data=(root/path).read_bytes()
    assert hashlib.sha256(data).hexdigest()==sha, path
    return data.decode('utf-8-sig')
def js(i):return json.loads(text(i))
for i in sources:text(i)
for i in [158,438]:
    path,sha=sources[i]
    assert sha+" *registered/"+Path(path).name in text(445)
log=io.StringIO()
def say(*a):print(*a,file=log)
say("Input SHA256 verified",len(sources),"incl both published registered summaries against their original list.")
d=js(158); marginal=js(438)
say(d["note_actual_J"])
rows=[]
bands=["L=1-26","L=27-52","L>=53"]
def values(c):
    n=c['counts']
    def v(k):
        rec=c[k] if not k.endswith('_rate') else c[k]['day_equal']
        assert all(rec[z]==n[z] for z in ('windows','days','recordings'))
        return rec['value']
    J,H,B,N,D,R=map(v,['J_native','H_native','C-med - S0','N6 - C-med','S - N6','S_rate'])
    S=B+N+D
    return dict(windows=n['windows'],days=n['days'],J=J,H=H,B=B,W4=N,W2=D,T_S=S,S_rate=R,H_div_J=H/J,
                H_minus_TS=H-S,delta_ratio=(H-S)/J)
given=[[.153,.216,.319],[.146,.224,.338],[.178,.253,.371]]
for k,sid in enumerate(['20261006','20261007','20261008']):
    di=d['P_diff'][sid]
    say("Seed",sid,"Spearman on 4081",marginal[sid])
    for j,L in enumerate(bands):
        c=values(di['margins']['all Q|'+L])
        assert di["blind_members"]==4081
        for f in ('J','H','W2','S_rate'):
            assert abs(c[f]-values(d['actual_J'][sid]['margins']['all Q|'+L])[f])<1e-9
        cell=[values(d['actual_J'][sid]['cells'][f'Q{i}|'+L]) for i in range(1,6)]
        def mix(f):return math.fsum(y[f]*y['windows'] for y in cell)
        assert sum(a['windows'] for a in cell)==c['windows']
        hybrid=mix('H')/mix('J')
        assert round(hybrid,3)==given[k][j]
        say(L,"n,days",c['windows'],c['days'],"mixed %.6f direct %.6f rate %.5f W2 %.6f"%(hybrid,c['H_div_J'],c['S_rate'],c['W2']))
        rows.append(dict(seed=sid,split="marginal",Q="all",band=L,**c))
    for split in ['P_diff','actual_J']:
        for i in range(1,6):
            for L in bands:
                rows.append(dict(seed=sid,split=split,Q=i,band=L,**values(d[split][sid]['cells'][f'Q{i}|'+L])))
for split in ['P_diff','actual_J']:
    rs=[r for r in rows if r['split']==split]
    assert len(rs)==45
    for var in ['H','H_div_J','S_rate','W2','H_minus_TS','delta_ratio']:
        a=[tuple(r[var] for r in rs[j:j+3]) for j in range(0,45,3)]
        say(split,var,"strict/15",sum(x<y<z for x,y,z in a),"end/15",sum(x<z for x,y,z in a))
    bad=[r for r in rs if r['H_minus_TS']<0]
    say(split,"calibrated policy above native menu",len(bad))
    if bad:say("lowest gap",min(bad,key=lambda c:c["H_minus_TS"]))
t=io.StringIO()
w=csv.DictWriter(t,fieldnames=rows[0].keys(),delimiter='\t',lineterminator='\n')
w.writeheader();w.writerows(rows)
def store(path,s):
    f=out/path; data=s.encode('utf8')
    if f.exists():assert data==f.read_bytes(),path
    else:f.write_bytes(data)
store("STRATA.tsv",t.getvalue())

# Counterexamples use scalar displacements; repeat at every frame for ADE.
for m in (1,32,40):
    q=F(m,40)
    h=[1,q/2];rad=[1+q,1]
    for i,(common,rare) in enumerate([((0,1),(-2,1)),((-1,0),(-1,F(1,2)))]):
        joined=rare if m==1 else common+rare
        H=lambda a:1-min(abs(1-u) for u in a+(0,))
        R=lambda a:max(map(abs,a))
        assert (1-q)*H(common)+q*H(joined)==h[i]
        assert (1-q)*R(common)+q*R(joined)==rad[i]
    assert sum(h)/sum(rad)==F(1,2)
    say('decoupled menu',m,'H by window',*h,'R by window',*rad,'ratio',sum(h)/sum(rad))
for m in (1,2,3,4):
    cols=[7,7,3,1]
    assert sum(F(math.comb(4-j,m-1),math.comb(4,m))*r for j,r in enumerate(cols,1))==F(sum(max(c) for c in combinations(cols,m)),math.comb(4,m))
say("P(all 100 samples contain the sole useful column when L=33) =",float(F(32,33)**100))
def trace(z,p,tau,d):
    a=min(d,key=lambda u:abs(u-p));e=abs(a-p)
    x=a if abs(p)-e>tau else 0
    H=abs(z)-min(abs(z-u) for u in [0]+d)
    V=abs(z)-abs(z-x)
    return (H,V,H-V,e,x)
for d0 in [[.5,1.8],[.5,1.8,1],[.5,1.8,1,2]]:
    say("oracle V gap error action",*trace(2,1,0,d0))
say('entry changes conditional mean distance from 0 to',trace(2,1,0,[-.1,.1])[3]/2)
say('negative threshold discrepancy before/after',*[abs(1-trace(2,1,-.5,c)[4]) for c in [[-.6],[-.6,-.4]]])
# Check directed distance and the gate bound on a finite grid, not a proof for all real points.
def dist(z,D):return min(abs(z-u) for u in D)
grid=list(range(-3,4))
for size in range(1,5):
    for d0 in combinations(grid,size):
        A=set(d0)|{0}
        for u in grid:
            B=A|{u}
            assert max(dist(z,A)-dist(z,B) for z in grid)==max(dist(v,A) for v in B)
            r=max(map(abs,A))
            cap={min(r,max(-r,b)) for b in B}
            dr=max(map(abs,B))-r
            assert A<=cap
            for z in grid:
                assert dist(z,A)-dist(z,cap)>=max(0,dist(z,A)-dist(z,B)-dr)
                assert abs(dist(z,cap)-dist(z,B))<=dr
            for p,tau in product(range(-2,3),range(-2,3)):
                def calc(D):
                    e=dist(p,D);P=abs(p);h=int(P>tau);a=int(P-e>tau)
                    x=a*min(D,key=lambda v:abs(v-p))
                    assert abs(x-h*p)==a*e+(h-a)*P
                    return a*e+(h-a)*(P+max(0,-tau))
                assert calc(d0+(u,))<=calc(d0)
say("Exact order statistics, directed distance, gate discrepancy and envelope grid checks passed.")
for i in [348,449,450,451]:
    assert 'candidate_alignment' in text(i) and 'range(100)' in text(i)
    say('K2',i,[x.strip() for x in text(i).splitlines() if 'SeedSequence(' in x][:2])
raw=text(431)
def date(a):return datetime.strptime('2026-'+a,'%Y-%m-%d %H:%M:%S')
times={int(n):date(t) for n,t in re.findall(r'^GROUP (\d+) ([\d-]+ [:\d]+)',raw,re.M)}
times[0]=date(re.search(r'CACHE ([\d-]+ [:\d]+)',raw)[1])
assert max(times)==65
for start in (0,44,55):
    sec=(times[65]-times[start]).total_seconds()/(65-start)
    say('GROUPS',start,65,'sec',round(sec,2),'estimate step107',times[65]+timedelta(seconds=round(sec*42)))
log_mt=text(432)
def rec(prefix):return [json.loads(x[x.index('{'):]) for x in log_mt.splitlines() if x.startswith(prefix)]
assert [ (x['windows'],x['actions']) for x in rec("PRODUCED ") ]==[(5858,148468)]*2
assert [x['rc'] for p in ['produce.exit ','verify.exit '] for x in rec(p)]==[0]*4
assert 'PAIR_CLOSED' in log_mt
say("10304 O and O_CERT two productions 5858 windows 148468 actions each, two production and two verification exits zero, PAIR_CLOSED.")
store('CHECKS.txt',log.getvalue())
print(log.getvalue())
