"""Empirical gain of the best fixed assignment given S firing, with fixed fitted arms.
From project root, python -IB -X utf8 cl_mainline_difficulty_20261222/switch.py
No network, individual records or sampling.
"""
from pathlib import Path
import hashlib, json, statistics as st, math, sys
root=Path(__file__).resolve().parents[1]
pins={199: ('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt', '75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964'), 407: ('cl131_post_seed2_tools/phase_b/ssh_log/10417_10.4.42.241/stdout.txt', '9802d2d8fe583ad752cebc304d15bf998375a071a3c75ff0d18a3b719360883b'), 733: ('cl_mainline_five_models_20261222/compare.py', 'c2f822a5c1b6825e7245b781215e31540761fd963990ab0662c98736fdf61a40'), 734: ('cl_mainline_five_models_20261222/COMPARE.txt', '53cfaa19494edb67897d4a04b54845b6a3676dbe24a718d750f6ae66ec6d61fc'), 754: ('cl_mainline_difficulty_20261222/COMPARISONS.txt', '9227ea786e783b0a98e618120ecd7cdfe375b39c17c0da194ce7ef054db5c28c')}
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
# Counterfactual: best rule with just A as input, restricted to choosing these two outputs.
# Exact signed summaries per fitted strategy are taken from compare.py.
import contextlib,io,runpy
read(733)
with contextlib.redirect_stdout(io.StringIO()) as buf:
    g=runpy.run_path(str(root/pins[733][0]))
assert buf.getvalue().splitlines()==read(734).splitlines()
def value(d,on):
    off=d-on
    v=max(d,0.,on,off)-max(d,0.)
    check(v,(abs(on)+abs(off)-abs(d))/2)
    return v
print('CHOICE cell seed D DA O V_A_mm (or upper cap when DA missing)')
for k in g['keys']:
    gain=[];byarm=[]
    for r in g['fits'](k)+[g['pool'](k)]:
        pooled='k' not in r;d=r['D']
        if 'da' in r:
            z=r['da'];v=value(d,z);emit('CHOICE',k,r.get('k','avg'),d,z,d-z,v)
        else:
            assert r['low']<=d<=r['high']
            v=max(value(d,p) for p in [r['low'],r['high']])
            emit('CHOICE',k,r.get('k','avg'),d,None,None,'cap',v)
        if not pooled:
            gain.append(v);byarm.append(max(d,0))
    vs=mean(byarm)-max(mean(r['D'] for r in g['fits'](k)),0)
    emit('FIXED_FIT extra_over_best_fixed__fit_only__A_after_fit__both',k,vs,mean(gain),mean(gain)+vs)
# Outcomes on the target instance and the reference transfer scale in the same scene units.
wf=json.loads(read(199).splitlines()[2].split(' ',3)[3]);ws=json.loads(read(407).split(' ',1)[1])
print('WF_target fit G B W4 W2 Sraw Nraw Sraw/G')
for k in ks:
    m={r[4]:r[5] for r in wf['core'] if list(map(str,r[3]))==[k]}
    t=[r['transfer']['point'] for r in ws['T3'] if str(r['dst'])==k]
    assert len(t)==2
    check(m['S_S0'],m['B']+m['W4']+m['W2'])
    emit('WF_target',k,mean(t),m['B'],m['W4'],m['W2'],m['S_S0'],m['N6_S0'],m['S_S0']/mean(t))
links=[x.split() for x in read(754).splitlines() if x.startswith('LINK ') and x.split()[1] in ['AB-W','WF-W']]
assert len(links)==2
for col,tag in [(2,'H'),(5,'G')]:
    emit('Descriptive_origin_slope_pooled_WOMD_total_S',tag,sum(float(r[7])for r in links)/sum(float(r[col])for r in links))
print('Concentration versus utility in the A group. Toy examples, not observational data.')
# Fix A and X; reverse the sign of one small Y off A. Concentration holds in both worlds.
for offsign in [1,-1]:
    A=[1,1,0,0];Y=[10,-9,1.*offsign,0];X=[5,-2,0,0]
    def share(sign):
        b=[max(sign*y,0)for y in Y];return sum(a*z for a,z in zip(A,b))/sum(b)
    d=mean(x-y for x,y in zip(X,Y));da=mean(a*(x-y) for a,x,y in zip(A,X,Y))
    emit('toy_positive_negative_high_in_both',offsign,mean(A),share(1),share(-1),d,da,d-da,value(d,da))
