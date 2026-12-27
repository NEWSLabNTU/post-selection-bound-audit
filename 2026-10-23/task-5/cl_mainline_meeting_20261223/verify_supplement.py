"""Verify the already aggregated internal WF supplement against the main read and both K2 receipts."""
from pathlib import Path
import json, math, hashlib
from decimal import Decimal,ROUND_CEILING as UP,ROUND_FLOOR as DOWN
from statistics import fmean
from itertools import permutations
def log(n,h,prefix=b""):
 p=Path('cl131_post_seed2_tools/phase_b/ssh_log')/(str(n)+'_10.4.42.241')
 s=(p/'stdout.txt').read_bytes()
 meta=json.loads((p/'meta.json').read_bytes())
 sha=lambda raw: hashlib.sha256(raw).hexdigest()
 assert sha(s)==h==meta['stdout_sha256'] and meta['rc']==0 and sha((p/'request.txt').read_bytes().replace(b'\r',b''))==meta['request_sha256']
 assert s.startswith(prefix)
 return json.loads(s[len(prefix):].lstrip())
W=log(10415,'cde06e1186d696bffdcfe8f2c8b407344dedbd8299ea85f72306670074767dcd',b'WF_K2_INTERNAL')
S=log(10417,'9802d2d8fe583ad752cebc304d15bf998375a071a3c75ff0d18a3b719360883b',b'WF_SUPPLEMENT_INTERNAL')
assert S["run"]==W["run"]=="WF-MAIN-CL1313-a01" and S["downstream_release"] is W["downstream_release"] is False
assert all(S['proof'][k]==v for k,v in W['proof'].items())
oldfile=Path('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt').read_bytes()
assert hashlib.sha256(oldfile).hexdigest()=='75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964'
l=oldfile.decode('utf-8').splitlines()[2]
old=json.loads(l[l.index('{'):])
assert l.split()[1:3]==[S['proof'][x] for x in ('closed','recipient')]
src=Path('cl989_keyan3_dispatch_womd_open_readings/exec/READINGS.json').read_bytes()
assert hashlib.sha256(src).hexdigest()=='1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6'
auto=json.loads(src)
def same(x,y):
    assert math.isclose(x,y,rel_tol=1e-10,abs_tol=1e-9), (x,y)
def band(v):
    assert len(v)==2 and v[0]<=v[1] and all(map(math.isfinite,v))
    return '['+', '.join(str(Decimal(str(val)).quantize(Decimal('0.001'),rounding=dr)) for val,dr in zip(v,(DOWN,UP)))+']'
seeds=tuple(range(20261006,20261009))
arms={tuple(v['seeds']):v['values'] for v in S['arms']}
assert len(arms)==len(S['arms'])==4 and set(arms)=={seeds,*[(s,) for s in seeds]}
assert len(old['gates'])==3 and all(old['gates'][str(i)]['pass'] and old['gates'][str(i)]['n']==5858 for i in seeds)
for k,r in arms.items():
    assert len(r)==18
    main={x[4]:x[5] for x in old['core'] if tuple(x[3])==k}
    p={a:x['point'] for a,x in r.items()}
    for x in r.values(): band(x['ci95'])
    same(main['W4'],p['N6|F0'])
    same(main['W1'],p['S|F0'])
    same(main['W2'],p['S|F0']-p['N6|F0'])
    same(p['Ceval-Ctrain'],main['B_minus_W3'])
    same(p['M2-Ceval'],p['M2'])
    for a,b,c in [('N6-M1','N6|F0','M1'),('N6-M2','N6|F0','M2'),('N6-1se-N6','N6-1se','N6|F0')]:
        same(p[a],p[b]-p[c])
    print('WF',k,'S-M1, S-CG (point differences)',*(round(p['S|F0']-p[a],6) for a in ['M1','CG|F0']))
wf=arms[seeds]
for k,v in wf.items():
    same(v['point'],fmean(arms[(s,)][k]['point'] for s in seeds))
    print('WF',k,f"{v['point']:.6f}",band(v['ci95']),band(v['ci9875']) if 'ci9875' in v else '',v.get('level_sensitive',''))
for model,s,m,c,nm,b95,b98 in [('WF',wf['S|F0'],wf['M1'],wf['CG|F0'],wf['N6-M1'],wf['N6-M1']['ci95'],wf['N6-M1']['ci9875']),('AB',*[auto['arms_pooled'][x+'-C-eval'] for x in ('S(F0)','M1','CG(F0)')],auto['descriptive']['N6-M1'],auto['descriptive']['N6-M1']['A95'],auto['descriptive']['N6-M1']['companion']['A98'])]:
    print(model,'M1-N6',-nm['point'],band([-x for x in b95[::-1]]),band([-x for x in b98[::-1]]),'S-M1, S-CG', s['point']-m['point'],s['point']-c['point'])
assert len(S['ratios'])==6
for r in S['ratios']:
    m,q=r['method'],r['placebo']
    a=auto['12a'][m+'|'+q]
    for i in seeds:
        x=r['per'][str(i)]
        assert x['n']==x['used']==5858 and x['empty']==x['undefined']==0
        band(x['band'])
    same(r['mean'],fmean(x['point'] for x in r['per'].values()))
    same(a['pooled_mean_of_ratios'],fmean(x['point'] for x in a['per_seed'].values()))
    print('mean of ratios AB / WF',m,q,round(a['pooled_mean_of_ratios'],6),round(r['mean'],6))
assert len(S['T3'])==6 and {(r['src'],r['dst']) for r in S['T3']}==set(permutations(seeds,2))
dest={}
for t in S['T3']:
    h=dest.setdefault(t['dst'],t['destination_H'])
    same(t['destination_H'],h)
    o=t['transfer']
    same(o['point']/h,t['ratio'])
    print('T3',str(t['src'])[-2:],str(t['dst'])[-2:], 'dst H, transfer, 95, 98.75, ratio', f"{h:.4f}",f"{o['point']:.4f}",band(o['main95']),band(o['nominal9875']),f"{100*t['ratio']:.4f}%")
print('PASS. Original WF closure, K2 proof, four sets of 18 measures, six ratios, six directed transfers. No new intervals.')
