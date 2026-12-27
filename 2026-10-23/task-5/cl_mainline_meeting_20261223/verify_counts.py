"""Local read-only check of the two approved K2 projections. No resampling."""
from pathlib import Path
import json,hashlib,math
from decimal import Decimal,ROUND_CEILING as UP,ROUND_FLOOR as DOWN
from statistics import fmean

def log(n,h,prefix=b""):
 p=Path('cl131_post_seed2_tools/phase_b/ssh_log')/(str(n)+'_10.4.42.241')
 s=(p/'stdout.txt').read_bytes()
 meta=json.loads((p/'meta.json').read_bytes())
 sha=lambda raw: hashlib.sha256(raw).hexdigest()
 assert sha(s)==h==meta['stdout_sha256'] and meta['rc']==0 and sha((p/'request.txt').read_bytes().replace(b'\r',b''))==meta['request_sha256']
 assert s.startswith(prefix)
 return json.loads(s[len(prefix):].lstrip())
A=log(10414,'8a39d132105ec0404fef79a1957b51ca3a3eec092ed0b61607609194a0531d21')
W=log(10415,'cde06e1186d696bffdcfe8f2c8b407344dedbd8299ea85f72306670074767dcd',b'WF_K2_INTERNAL')
assert (A['support'],A['n_unit'],A['slots'])==('L>=32','scenes',14)
assert (W['min_L'],W['slots'],W['run'])==(32,31,'WF-MAIN-CL1313-a01')
assert W['downstream_release'] is False and A['unit']==W['unit']=='mm'
levels=('D','U1','U32','Uall')
diffs=tuple(v+'_minus_'+u for u,v in zip(levels,levels[1:]))
modes=('raw','abstain')
seeds=('20261006','20261007','20261008')
def edge(q,d):
    return str(Decimal(str(q)).quantize(Decimal('0.001'),rounding=d))
def interval(cell):
    a,b=cell['ci95']
    return f"{cell['mean']:+.3f} [{edge(a,DOWN)}, {edge(b,UP)}]".replace('-', '−')
rows={}
for model,r,n in [('AutoBot',A,2046),('Wayformer',W,1121)]:
    assert set(r['seeds'])==set(seeds)
    for s in seeds:
        u=r['seeds'][s]
        if r is A:
            assert u['state']=='complete' and u['gate']['pass'] is True
            cells=u['items_1_8']
        else:
            assert u['pass'] is True
            cells=u['metrics']
        assert set(cells)=={'alignment_'+z+'_'+k for z in modes for k in levels+diffs}
        for z in modes:
            prefix='alignment_'+z+'_'
            d={k:cells[prefix+k] for k in levels+diffs}
            for cell in d.values():
                assert cell['n']==n and (cell.get('status')=='available' if r is A else cell.get('state')=='present')
                assert len(cell['ci95'])==2 and cell['ci95'][0]<=cell['ci95'][1]
                assert all(math.isfinite(x) for x in (cell['mean'],*cell['ci95']))
            x={k:cell['mean'] for k,cell in d.items()}
            for k,i,j in zip(diffs,levels,levels[1:]):
                assert abs(x[k]-(x[j]-x[i]))<1e-9
            assert abs(sum(x[k] for k in diffs)-(x['Uall']-x['D']))<1e-9
            rows[model,s,z]=d
            print(model, s[-2:],z,'|',*(f"{x[k]:.4f}" for k in levels),'|', ' | '.join(interval(d[k]) for k in diffs))
        for k in levels:
            assert rows[model,s,'abstain'][k]['mean']>=rows[model,s,'raw'][k]['mean']-1e-9
    for z in modes:
        sub=[rows[model,s,z] for s in seeds]
        mean={k:fmean(x[k]['mean'] for x in sub) for k in levels+diffs}
        print('descriptive mean',model,z,'D U1 U32 Uall | U1-D U32-U1 Uall-U32 | Uall-D',
            *(f'{v:.5f}' for v in (*mean.values(),mean['Uall']-mean['D'])))
        print('upper<0 (U1-D), zero inside (U1-D), lower>0 (U32-U1 / Uall-U32)',
            sum(x[diffs[0]]['ci95'][1]<0 for x in sub),
            sum(x[diffs[0]]['ci95'][0]<=0<=x[diffs[0]]['ci95'][1] for x in sub),
            *(sum(x[k]['ci95'][0]>0 for x in sub) for k in diffs[1:]))
assert len(rows)==12
print('PASS. 2 projections, 6 per-seed rows, 84 fields, 36 paired mean identities. No new interval.')
