"""Administrative projections already received on the PC. No field access."""
from hashlib import sha256
from pathlib import Path
import json

T = Path(__file__).resolve().parents[3]
L = T / 'cl131_post_seed2_tools/phase_b/ssh_log'
M = T / 'cl829_mtr_formal_training_entry/exec/cl1330_mt'
D = M / 'link08prod'
def local(path, pin, i):
    b = path.read_bytes()
    if sha256(b).hexdigest() != pin:
        raise ValueError(path.name)
    return b.decode().splitlines()[i]

def admin(n, h):
    return local(L / (str(n)+'_10.4.42.241/stdout.txt'), h, 1)

def sealed(r, seed, order):
    assert r['state']=='CLOSED' and r['started'] and not r['hold'] and r['rc']==0
    z=r['summary']
    assert r['order']==order and z['science'] is False and r['seed']==z['seed']==seed
    assert sha256((json.dumps(z,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()).hexdigest()==r['receipt']
    assert [u['role'] for u in z['results']]==[0,1,2]
    return z['results']

def main():
    assert __debug__
    a=json.loads(admin(10235,'19cb222c179cd55baba9628d054dd04a8bb5ebcabced8b76ffd9bf970fe108b6'))
    b=json.loads(local(D/'trace139r2_collect04.out','5b5b0ec35b16206ae44f7e1eabbbd35326b4f4e718dec4d3e2ded1ee0bd75d39',0))
    ca=json.loads(admin(10116,'b50a63f8f3c5f470fd64c230e327f2ca8de63cddc470073deb7f81f1cf02336a'))['aggregate']
    cb=json.loads(local(M/'final07b/aggregate07b.out','9f08a3de75ece16b35ca0d23f937128e157fb46ec84fbb6d2ab861dd3e2feea0',1))['aggregate']
    fa=json.loads(admin(10131,'ba41de394863622c61671b1dc30d2e302cc7c91cea5682023a5a960298c0ab3c'))
    fb=json.loads(local(D/'diag07receipt.out','6fd820b8facb7e40cb71a96cdb24849b721dbfa31758d1d77c8e9ab6785394fa',8).removeprefix('closed_aggregate '))
    assert (cb['C_exit'],cb['C_end'])==(1,'UNKNOWN')
    code=[sha256((M/v/'instrument.py').read_bytes()).hexdigest() for v in ('trace241r6','trace139r2')]
    assert code[0]==code[1]
    print('instrument',code[0])
    totals=[0]*5
    for s,rec,c,f,order in [
        ('06',a,ca,fa,'24b90e64d5f98bb025a983d6a94a3910fa4f224f85a5e5ee1b9002d061a1262e'),
        ('07',b,cb,fb,'777adf1da4c8e68b4637f0fadf32340cafba4d233e79cf917f894f4645649ecb')]:
        rows=sealed(rec,s,order)
        t=f['counts']
        z=dict(zip(c['columns'],c['counts']['all']))
        assert f['seed']==s and f['windows']==c['windows']==5858
        assert t['actions']==z['n']==3150786 and t['over']==z['all64']==sum(t['peak_frame'])
        assert not c['hold_N4'] and c['outside_unique_max']==c['S0_replaceable_outside']==0
        assert t['touches_top']==t['touches_both'] and t['targets']==len(rows)
        v=[z['all64'],z['all64_same_order'],t['touches_six'],t['touches_top'],sum(t['peak_frame'][-2:])]
        print(s,'hits, same order, touches six, touches top, final two frames',*v)
        totals=[x+y for x,y in zip(totals,v)]
        for r in rows:
            j=r['first_effective']
            q=r['branches']
            assert not r['knn_changed'] and r['first_continuous']=='poly'
            assert all(not e['base'] for e in q) and j==r['clamp_layer']
            assert not any(e['slots'] for e in q[:j]) and q[j]['effective']==1
            x,y=r['peak_mm'],r['clamped_peak_mm']
            assert 0<=y<1<x
            print(s,r['role'],'layer',j+1,'mm',round(x,6),'->',round(y,6),'boundary gaps',q[j]['gap'])
    print('combined seed-actions',*totals,'last-two %',round(100*totals[-1]/totals[0],3))
    c=local(D/'trace139r2_after.out','a6ded1b82e4179d21119fd6889c8120d7029645766d45e89c8bbc5c4ce804185',6).split()
    assert c[0]=='sample' and c[2:4]==['751','447892']
    print('08 historical C snapshot',c[1],c[2],c[3],'remaining windows/actions',5858-int(c[2]),3150786-int(c[3]))
    print('Selected cases only. No scientific clearance, no source switch.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('checks required')
    main()
