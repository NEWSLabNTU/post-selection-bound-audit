"""Independent review of the current aggregate delivery. Uses no older B2 delivery. 
Prior optional 12/26 source-history check stopped at a refusal for a different file digest.
Its failed record is retained separately. This script never opens that source or its receipt.
No sampling, fitting, private rows or external calls.
"""
import json,sys,math
from pathlib import Path
from hashlib import sha256
print('Python',sys.version.split()[0])
for path,pin in [["cl1329_keyan11\\four_tables_28f\\table2.py","347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"],["cl1329_keyan11\\four_tables_28f\\extensions.py","92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"],["cl1329_keyan11\\four_tables_28g\\cells_g.py","e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"],["cl_mainline_private_20261226\\four_tables_28g_review_1228_07\\records\\review.txt","379cc36cc40a2c5830c14568bffc132d93484779ab9f01b9505c97a0012ebb40"]]:
    h=sha256(Path(path).read_bytes()).hexdigest()
    print('DOC',path,'observed',h,'expected',pin)
    if h!=pin:raise SystemExit(4)
p=Path(r"cl_mainline_private_20261226\cl_dg_1227\menu_length_check_28g.txt")
print('Named supporting text',p,sha256(p.read_bytes()).hexdigest(),'expected lines from received judgement')
s=p.read_text(encoding="utf-8-sig").splitlines()
for item in Path(r"cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_CODEX_28G_REVIEW_20261228.md").read_text(encoding='utf-8-sig').splitlines():
    if 'menu_length_check_28g.txt |' not in item:continue
    k,_,f,n,test=item.split(' | ')
    expected=test.split('"')[1]
    observed=s[int(n)-1]
    print(k,'observed',observed,'expected substring',expected)
    if expected not in observed:raise SystemExit(5)
print("DONE")
root=Path(r'cl_mainline_coord_resume_20261226\takeover\private_print28g_01\delivery')
def read(n):
    return json.loads((root/(n+'.json')).read_text(encoding='utf-8-sig'))
missing=read('missing_first')
overall=read('overall')
more=read('additional')
print('Current 28G printed missing',missing['missing'],'expected []')
low,mid,high=[more['table2_children'][x] for x in ('32-44','45-64','65+')]
print('Support',low['n'],mid['n'],high['n'],'observed total',sum(p['n'] for p in [low,mid,high]),'expected',overall['n'])
models=['AutoBot','NDPNet','Wayformer']
stats=['rm1','rm3','rm7','rm15','H']
def v(p,m,k):return p['models'][m][k]['mm']['point']
def e(p,m):return v(p,m,'E')
def share(p,m,k):return 100*v(p,m,k)/e(p,m)
def marginal(p,m,k):
    rec=p['models'][m][k]['fraction_E']
    return [100*x for x in rec['A95']]
def gap(p,m,k):
    if k!='eq':return share(p,m,k)-share(p,'AutoBot',k)
    pp=p['pairs'][m+'-AutoBot']['equal_budget']
    return 100*(pp['left']['mm']['point']/e(p,m)-pp['right']['mm']['point']/e(p,'AutoBot'))
def paired(p,m,k):
    pp=p['pairs'][m+'-AutoBot']
    return [100*x for x in (pp['equal_budget']['delta'] if k=='eq' else pp['delta'][k])['fraction_E']['A95']]
def compare(d,a,b):
    # high-low. The first two quantities deliberately approximate independent
    # symmetric normal limits. The second two each cover >=95% of empirical
    # differences separately, by counting bad ranks (not a two-sided CI).
    w=math.hypot(a[1]-a[0],b[1]-b[0])/2
    return d-w,d+w,b[0]-a[1],b[1]-a[0]
def fmt(v):return ' '.join(f'{x:.7f}' for x in v)
print('SINGLE columns: m k low% high% high-low pp approx_indep_95_lo/hi empirical_separate_bounds_lo/hi low_mm high_mm delta_mm mm_needed_to_match_low_share low_share_limits high_share_limits')
for m in models:
    print('NATIVE',m,'low high',fmt([e(low,m),e(high,m)]))
    for k in stats:
        a,b=marginal(low,m,k),marginal(high,m,k)
        left,right=share(low,m,k),share(high,m,k)
        r,t=v(low,m,k),v(high,m,k)
        delta=right-left
        need=r*(e(high,m)/e(low,m)-1.)
        print('SINGLE',m,k,fmt([left,right,delta,*compare(delta,a,b),r,t,t-r,need,*a,*b]))
    print('RANDOM1_vs_15',m,'high-low for R1/E and for (R15-R1)/E in pp',fmt([share(high,m,'rm1')-share(low,m,'rm1'),share(high,m,'rm15')-share(low,m,'rm15')-(share(high,m,'rm1')-share(low,m,'rm1'))]))
print('PAIRS columns: m minus AutoBot k low_gap high_gap widening approx_indep_lo/hi empirical_separate_lo/hi pct_reduction_from_full')
for m in models[1:]:
    d0=gap(high,m,'H')-gap(low,m,'H')
    for k in stats+['eq']:
        gl,gh=gap(low,m,k),gap(high,m,k)
        d=gh-gl
        print('PAIRS',m,k,fmt([gl,gh,d,*compare(d,paired(low,m,k),paired(high,m,k)),100*(1-d/d0)]))
    gl,gh=gap(low,m,'eq'),gap(high,m,'eq')
    u=gl-gap(low,m,'H')
    w=gap(high,m,'H')-gh
    print('SIGNED',m,'low m shorter, equal, longer',low['pairs'][m+'-AutoBot']['left_short_equal_long'],'high',high['pairs'][m+'-AutoBot']['left_short_equal_long'],'observed Dfull-Dmatched',d0-(gh-gl),'expected loss A low + loss m high',u,'+',w,'=',u+w)
print('Cardinality gap for NDPNet or Wayformer minus AutoBot:',31-14,'times N minus',31+14,'slots.')
for n in [32,44,45,65]:
    print(n,14*(n-14),31*(n-31),'observed',31*(n-31)-14*(n-14),'expected',17*(n-45))
for k in ['S-CG(F0)','S-N6']:
    print('T4',k,more['table3_4']['ten']['equal'][k],'three-bin mean',more['table3_4']['physical']['equal'][k]['point'],'descriptive',more['table3_4']['descriptive_only'][k])
print('End of comparison, no independent claims on the extrapolation function or exact high-minus-low paired intervals.')
