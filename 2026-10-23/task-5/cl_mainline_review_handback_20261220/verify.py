"""Offline, approved aggregates and source texts only. Python 3.9+, no experiment imports."""
from pathlib import Path
from fractions import Fraction as F
import hashlib, math, json, re, difflib
from datetime import datetime, timezone, timedelta
out=Path(__file__).resolve().parent
t=out.parent
d=t/'cl1329_keyan11'
log=t/'cl131_post_seed2_tools/phase_b/ssh_log'
def raw(f): return f.read_text(encoding='utf-8-sig')
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
def stdout(n): return log/f'{n}_10.4.42.241/stdout.txt'
def match(f,s):
    assert sha(f)==s, f
    print('sha256',f.relative_to(t),s)
hb=t/'cl_mainline_handback_codex_20261220/HANDBACK_TO_CODEX_MAINLINE_20261220.md'
match(hb,'354d7c25630bca2d3959b33cadbd25ec31c8616410e8a48a5da59d2edba901a9')
p=d/'hp07/a05'
b=p/'BOUNDS_HP07_A05_20261220.md'
match(b,'9310531b133a128c210310bdaad50faa32a896d65c3417ebb7bbe44b40741b07')
match(p/'ACCESS_LEDGER_HP07_A05_JOINT_SUMMARY.txt','c2a05d4b34d2fd5ee6dfbf84bdc03759cd3742e1fe762de5edfdb1e049836319')
match(stdout(10072),'7197c4374851397090b857e635dd7c8cb683c4c93598ab9c01c705c6a9da25e6')
f={}
for line in raw(stdout(10072)).splitlines():
    if not line.startswith('BOUND '): continue
    _,pair,s,ref,k,approx,num,den=line.split()
    key=(pair,s,ref,int(k))
    assert key not in f
    f[key]=F(int(num),int(den))
assert len(f)==144 and min(f.values())>=0
cols=['20261006','20261007','20261008','mean']
tested=set()
for row in raw(b).splitlines():
    if ' 到 ' not in row or not row.startswith('| '): continue
    pair,ref,k,*values=[v.strip() for v in row.strip('|').split('|')]
    pair=pair.replace(' 到 ','-')
    keys=[(pair,s,ref,int(k)) for s in cols]
    nums=[f[x] for x in keys]
    assert sum(nums[:3])/3==nums[-1]
    assert [F(x) for x in values]==[F(math.ceil(x*100000),100000) for x in nums]
    assert not tested.intersection(keys)
    tested.update(keys)
assert tested==set(f)
for _,s,r,k in tested:
    assert f['H-O',s,r,k]==f['H-Fo',s,r,k]==0
    assert f['H-U',s,r,k]==f['O-U',s,r,k]
    assert f['Fu-U',s,'S',k]==f['Fu-U',s,'N6',k]
print('HP07 cells',len(tested),'means',len(tested)//4,'missing 0 mismatches 0; H-O and H-Fo all zero; H-U=O-U; Fu-U equal by comparator')
for pair in ['H-U','Fo-Fu','Fu-U']:
    for ref in ['N6','S']:
        print(pair,ref,'ceil-5 k235',*(format(math.ceil(f[pair,'mean',ref,k]*100000)/100000,'.5f') for k in [2,3,5]))
winner=max((v,k) for k,v in f.items() if k[0]=='H-U' and k[1]!='mean')
print('max H-U',winner[1],math.ceil(winner[0]*100000)/100000)
delta=F('3.1852250056378315')
assert str(float(delta)) in raw(t/'cl1301_keyan10_mainlines/autobot/DRAFT_CL1301_TWO_BANDS_r2.md') or '3.1852250056378315' in raw(t/'cl1301_keyan10_mainlines/autobot/DRAFT_CL1301_TWO_BANDS_r2.md')
w=[F(x.split('\t')[3]) for x in raw(t/'cl1324_keyan10/AUTOBOT_MAIN.tsv').splitlines() if x.startswith('nuPlan held-out\taverage\tW2\t')]
assert len(w)==1
print('raw k5 HU N6',float(f['H-U','mean','N6',5]),'percent of delta',float(100*f['H-U','mean','N6',5]/delta))
print('delta',float(delta),'historical W2',float(w[0]),'increment at main=delta',float(delta-w[0]))
for k in [2,3,5]:
    z=f['H-U','mean','N6',k]
    print('k',k,'main decision sensitive point strip mm',float(delta-z),float(delta+z))
rec=next(x for x in raw(stdout(10074)).splitlines() if x.startswith('MARK decision-time'))
mark=json.loads(rec[rec.index('{'):])
I=mark['init_seconds']
G=mark['group_seconds']
est=math.ceil(I+133.5*G)+7200
assert mark['choice']=='full107' and est==mark['estimate_seconds'] and abs(I+G-mark['first_seconds'])<1e-7
dec=datetime.fromtimestamp(mark['at_ns']/1e9,timezone(timedelta(hours=8)))
print('K6 I',I,'G',G,'choice',mark['choice'],'estimate seconds',est,'hours',round(est/3600,5))
print('G constant',dec+timedelta(seconds=106*G),'from issued+budget',dec.replace(hour=10,minute=6,second=46,microsecond=0)+timedelta(seconds=est))
num=d/'newnum/a03'
main=num/'r2/numeric_a03/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main_candidate_CL1318.py'
t1=num/'t1_r1/main.py'
for ff in [main,t1,d/'da29/r2/cand/t1/main.py']:
    print(ff.relative_to(t),sha(ff))
diff=[l for l in difflib.ndiff(raw(main).splitlines(),raw(t1).splitlines()) if l[:1] in {'+','-'}]
print('K6 to T1 lines',len(diff),repr(diff))
assert 'tables21.t1' in raw(t1) and 'tables29.t1' not in raw(t1)
assert 'tables29.t1' in raw(d/'da29/r2/cand/t1/main.py')
for s in ['06','07','08']:
    a=json.loads(raw(d/f'ndp243/tables2/result/out/ledger_202610{s}.json'))
    assert a['rows_all']==sum(a['rows'].values()) and not a['scores_not_exact_in_float32']
    assert not any(a['rows_where_stored_first_choice_is_not_the_first_largest'].values())
    b0=a['table_one']['0']
    b2=a['table_one']['2 units of 2^-24']
    changes={k:v for k,v in a['zero_rows_other_first_choice'].items() if k=='N1' or s=='06'}
    print('NDP',s,'rows',a['rows_all'],'exact ties',b0['rows'],'within2',b2['rows'],'S0within2',b2['by_kind']['S0']['rows'],'changes observed',changes,'N1 all-window mean',a['table_two_N1']['largest_distance_mm']['over_all_windows']['mean'])
    if s=='06':
        v=a['table_two_N2']
        e=v['S0_plus_R_largest']['mean']
        rsum=v['R_largest']['mean']*v['windows']
        assert abs(e-v['R_largest']['mean']-v['S0']['mean'])<1e-12
        print('N2 06 avg bound',e,'windows',v['windows'],'above 1 mm',v['S0_plus_R_largest']['over']['1 mm'],'mean over eligible upper',e*v['windows']/(v['windows']-v['windows_without_R']))
print('score gap scale',2e-6*2**24,'units vs two moving scores',2*25,'units')
oldtab=d/'ndp243/fourwin/result/tables/tables.json'
match(oldtab,'bd8f351c848351e3ac39d39ab743825c9940f2d2ea89d101caab2c5f5edf1f53')
old=json.loads(raw(oldtab))
for kind in ['N1_20261008','N2_20261006']:
    obs=old['other_first_choice'][kind]
    gaps=[(r['formal_scores'][r['formal_choice']]-r['formal_scores'][r['zero_choice']])*2**24 for r in obs]
    assert all(r['formal_scores'][r['formal_choice']]==max(r['formal_scores']) for r in obs)
    exact=sum(r['formal_scores'].count(max(r['formal_scores']))>1 for r in obs)
    assert gaps.count(0)==exact
    print(kind,'flipped',len(obs),'exact top ties in formal',exact,'strict positive gaps',len(obs)-exact,'distinct gaps in 2^-24',sorted(set(gaps)))
    if kind.startswith('N2'):
        v=old[kind]
        largest={}
        for r in obs:
            key=r['window']
            largest[key]=max(largest.get(key,0),1000*r['mean_distance_first30_m']['formal_choice_in_formal_to_zero_choice_in_zero'])
        assert set(largest)==set(v['other_first_choice_windows'])
        assert not set(largest).intersection(v['windows_first30_over_1e4'])
        assert min(largest.values())>math.sqrt(2)*0.1
        print('N2 distinct windows flipped',len(largest),'min of maxima mm',min(largest.values()),'max non-flip in those windows <=',math.sqrt(2)*0.1)
        print('fraction of sum of per-window max R distances percent',100*sum(largest.values())/rsum)
        print('N2 trigger windows (60 frame diagnostic or switch)',len(v['windows_over_gate_line_or_other_choice']),'first30 >1e-4 or switch',len(set(v['windows_first30_over_1e4']).union(largest)),'first30 max mm',1000*v['first30_max_m'])
        print('observed score change 99th in 2^-24',v['score_quantiles']['0.99']*2**24,'maximum in 2^-24',v['score_max']*2**24)
costs=[json.loads(row) for row in raw(d/'k6sim/records/trainstep_118_02.out').splitlines() if row.startswith('{"policy"')]
assert {q['policy'] for q in costs}=={'G_direct','P_del','G_rank'}
totals=next(json.loads(row)['all_three_policies_per_group'] for row in raw(d/'k6sim/records/trainstep_118_02.out').splitlines() if row.startswith('{"all_three_policies_per_group"'))
for side,tot in zip(['low','high'],totals):
    assert abs(tot-sum(q['group_seconds_'+side] for q in costs))<=1 # separately rounded
    train=next(q['group_seconds_'+side] for q in costs if q['policy']=='G_rank')
    print('118 proxy',side,tot,'s hours',tot/3600,'rank fraction',train/tot)
for day,start in [('even pace',dec+timedelta(seconds=106*G)),('budget',dec.replace(hour=10,minute=6,second=46,microsecond=0)+timedelta(seconds=est))]:
    print(day,'+ historical training component only, no overhead',start+timedelta(seconds=43340),'to',start+timedelta(seconds=44246))
print('PASS offline aggregate checks, no server reads, no label inputs')
