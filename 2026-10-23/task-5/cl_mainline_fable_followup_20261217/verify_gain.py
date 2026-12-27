"""From T5: python -B cl_mainline_fable_followup_20261217/verify_gain.py
Descriptive post hoc analysis of released summaries only. Standard library, no draws.
No attempt to reconstruct any unreported cell. All contributions have the overall denominator.
"""
import sys, json, hashlib, csv, itertools
from pathlib import Path
from math import fsum
print("Python",sys.version.split()[0],"float64; existing summaries only; mm; equal seeds, original day weights")
base=Path("cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered")
def read(name,dig):
    b=(base/name).read_bytes()
    assert hashlib.sha256(b).hexdigest()==dig
    print(name,dig)
    return json.loads(b.decode('utf-8-sig'))
def close(a,b): assert abs(a-b)<1.e-10, (a,b)
def P(x): return max(0.,x)
def mean(items): return fsum(items)/3
def fmt(v): return ' '.join(f'{x:+.9f}' for x in v)
def parts(x,y):
    # Improvement, avoided harm, missed gain, added harm (all gross, nonnegative).
    v=(P(x-max(0,y)),P(min(0,x)-y),P(y-max(0,x)),P(min(0,y)-x))
    close(v[0]+v[1],P(x-y))
    close(v[2]+v[3],P(y-x))
    close(v[0]-v[2],P(x)-P(y))
    close(v[1]-v[3],P(-y)-P(-x))
    close(v[0]-v[2],((x-y)+abs(x)-abs(y))/2)
    return v
for x,y in itertools.product(range(-5,6),repeat=2):parts(x,y)
t=read('contrasts_theta.json.indexed','bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce')['tables']
v=read('displacement_v11.json.indexed','9c3b8fe6f9b05889f26756cec5da179f26fb4057c4069c98bb1ea203f355d57d')
a=read('action_rates.json','6b3c9b3b162f79cc67ffdfb4749ba13f7399b180eb3209ba9b3e5574831e2001')
ids=sorted(v['systems'])
assert ids==['20261006','20261007','20261008']
def get(k):
    f=v['systems'][k]; g=f['groups']
    assert f['geometry_check']['passed'] and not any(f['violations'].values())
    assert all(r['passed'] for r in f['anchors'].values())
    x,y,d,su=[t[n][k]['point'] for n in ['S-C-med','N6-C-med','S-N6','S-A-S']]
    close(d,x-y)
    da=f['C_x']
    close(da,g['V']['acted_U']);close(da,g['V_double']['acted_U'])
    close(x,g['V_prime']['acted_U'])
    assert g['V']['counts']==g['V_prime']['counts']
    for key in ['pi','sigma']:close(g['V'][key],g['V_prime'][key])
    assert f['A']['windows']==a[k]['S']['acted']
    xg,dg=g['V_prime']['group_U'],g['V']['group_U']
    xr,dr=x-xg,da-dg
    z=d-da
    m=g['V_double']
    dist=m['acted_U']/m['acted_per_mm']
    close(dist*m['sigma'],m['group_U']/m['group_per_mm'])
    envelope=dist+1.0e-6*a[k]['S']['day_equal_rate']
    assert min(dr,dg,z)>0 and dist>da
    return dict(X=x,Y=y,D=d,SU=su,NU_A=su-da,U_C=x-su,A=da,Z=z,
                X_G=xg,Y_G=xg-dg,D_G=dg,X_R=xr,Y_R=xr-dr,D_R=dr,
                Srate=a[k]['S']['day_equal_rate'],Nrate=a[k]['N6']['day_equal_rate'],
                Yloss_floor=P(dg-xg)+P(dr-xr)+P(z),dist=dist,cap=(envelope+da)/2)
data=[get(k) for k in ids]
mu={k:mean(r[k] for r in data) for k in data[0]}
for field,key in [('X','S-C-med'),('Y','N6-C-med'),('D','S-N6'),('SU','S-A-S')]:
    close(mu[field],t[key]['average']['point'])
close(mu['A'],v['bands']['C_x']['average']['point'])
for fields in ['X Y D SU NU_A U_C A Z Srate Nrate','X_G Y_G D_G X_R Y_R D_R Yloss_floor dist cap']:
    print('system',fields)
    for k,r in zip(ids+['mean'],data+[mu]):print(k,fmt(r[n] for n in fields.split()))
print('Shares of signed net D in %: Z; A; -Y outside G. Last is a group arithmetic comparison only.')
print(fmt(100*x/mu['D'] for x in [mu['Z'],mu['A'],mu['Z']-mu['Y_R']]))
print('S-N6 advantage on A as share of S-U on A (%)',fmt([100*mu['A']/mu['SU']]))
print('Lower bound on gross N6 harm vs C (not necessarily avoided) in R and Z, averaging seed-specific positive parts',fmt([mu['Yloss_floor']]))
print('Conservative lower bound (%) for gross avoided harm / all S-winning gains; uses D-double geometry only on A')
print(fmt([100*mu['Z']/(mu['Z']+mu['cap'])]))
# Use only two pre-existing displayed groups. Do not solve for any hidden remainder.
for cell in ('00','11'):
    print('Mode cell',cell,'seed windows days X Y D [original cell group_U, overall weights]')
    rows=[]
    for k in ids:
        r=v['systems'][k]['cells'][cell]
        c=r['x']['counts']
        assert c==r['x_prime']['counts'] and c['windows']>=30 and c['days']>=5
        x,d=r['x_prime']['group_U'],r['x']['group_U']
        rows.append([x,x-d,d])
        print(k,c['windows'],c['days'],fmt(rows[-1]))
    print('pooled',fmt(mean(u) for u in zip(*rows)))
    if cell=='11':
        rev=mean(P(-r[2]) for r in rows)
        print('gross D-negative and gross D-positive lower bounds using displayed 11',fmt([rev,mu['D']+rev]))
# Equal-weight toy types stated in signed contribution units. Matching only specified moments.
print('R illustration: each pair is already a weighted contribution, (X,Y), then improvement/aversion/missed/added')
for world in ['extra','avoid']:
    def toy(x,y):
        d=x-y
        m=0.05
        a,b=((d+m,m) if world=='extra' else (-m,-d-m))
        close(x-a,y-b)
        u=[(a,b),(x-a,x-a)]
        close(sum(i for i,j in u),x);close(sum(j for i,j in u),y)
        close(u[0][0]-u[0][1],d)
        return u
    r=toy(mu['X_R'],mu['Y_R'])
    print(world,fmt(z for pair in r for z in pair),fmt(map(fsum,zip(*(parts(*p) for p in r)))))
    total=[]
    for s in data:
        pairs=toy(s['X_G'],s['Y_G'])+toy(s['X_R'],s['Y_R'])+[(0,-s['Z'])]
        q=[s['U_C']/4]*4+[0.]
        close(fsum(i-w for (i,j),w in zip(pairs,q)),s['SU'])
        close(fsum(j-w for (i,j),w in zip(pairs[:-1],q[:-1])),s['NU_A'])
        q2=[fsum(z) for z in zip(*(parts(*p) for p in pairs))]
        close(q2[0]+q2[1]-q2[2]-q2[3],s['D'])
        total.append(q2)
    print('Matching G/R/Z, D, U and seed means only (does NOT match all published summaries):',fmt(mean(z) for z in zip(*total)))
print('Checks passed. No raw data, no new bands, no unreported cell inferred.')
