"""Read only the two authorized administrative summaries on the PC."""
import json, math, hashlib
from datetime import datetime
from pathlib import Path
from decimal import Decimal
base=Path(__file__).resolve().parents[1]
pref='cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/mt07_MT07NU118_20261222_A01_'
def unique(pairs):
    assert len(set(k for k,v in pairs))==len(pairs)
    return dict(pairs)
def get(name,sha,script):
    raw=(base/(pref+name+'.txt')).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==sha
    a=raw.decode("utf-8-sig").splitlines()
    assert len(a)==9 and a[2]=='SCRIPT_SHA256 '+script and a[3]=='--- remote output ---'
    assert a[5:8]==['','--- end ---','SSH_EXIT 0']
    start,end=(datetime.fromisoformat(a[i].split()[1]) for i in (0,-1))
    assert start<end and start.utcoffset().total_seconds()==28800
    print(name,sha,start.isoformat(),end.isoformat(),a[7])
    return json.loads(a[4],object_pairs_hook=unique,parse_float=Decimal)
d=get('DIAG_K7_01','6f5ec7117a90db0ba6ef59151d4c05d5a542d0d5e9bd872fc0182f380c399ec0','8409f4a33707303dc35185a764ab06be05d9fb507e165adac425f216278e4fc2')
b=get('LOC_K7_02','930431b0a7c882faaf05e9209f12344f1f4b421dffbc1e8b1bb97f3036d116b4','908379f7b10d3f1a3df2287e56283f7632aef4cff019d301f6553c62c35e2450')
assert set(b)=={'match','comparisons','counts','windows','upper'} and b['match'] is True
assert d['pair']=='K7' and d['comparable'] is True and d['strict'] is False and b['windows']==d['windows']==2915
assert b['comparisons']==d['comparisons'] and len(b['comparisons'])==3
x,y,z=(b['comparisons'][s] for s in ['alone_vs_first_in_natural_batch','alone_vs_last_in_batch','first_vs_last_in_batch'])
assert x==y and all(v==2915 for v in z['per_field_equal'].values())
c,u=b['counts'],b['upper']
for key,n in [('above_0.1mm',11),('above_1mm',1)]:
    assert c[key]==dict(kept_queries=0,kept_windows=0,queries=n,top_outside_windows=0,top_windows=0,windows=n)
    assert x[key]==n and z[key]==0
assert c['top_outside']==0 and c['unequal_mass']==2912
print('windows',b['windows'],'mass_mismatches',c['unequal_mass'],'top_outside',c['top_outside'])
assert all(math.isfinite(v) and v>=0 for v in u.values()) and u['all_peak_m']==x['max_xy_gap_m']
assert u['A_mm']<=min(u['A_forward_mm'],u['A_reverse_mm']) and u['B']>0
assert u['top_peak_m']<=u['six_peak_m']<Decimal('0.0001')<Decimal('0.001')<u['all_peak_m']
for k in ['top','six','all']:
    print(k,'point_peak_mm',format(u[k+'_peak_m']*1000,'f'))
    print(k,'ADE_bound_mm',format(u[k+'_mm'],'f'))
for k in ['A_mm','B']:print(k,format(u[k],'f'))
print('Aggregates trace. K7 remains failed. No labels, edited actions or all-query weighted error inferred.')
