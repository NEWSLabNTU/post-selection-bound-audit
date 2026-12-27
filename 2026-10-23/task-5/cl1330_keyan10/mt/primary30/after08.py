"""Read previously delivered administrative summaries only. No transport and no issue path.
An accepted terminal digest is provided by the original custodian. Never poll with this file.
"""
import hashlib,json,sys
from pathlib import Path

T=Path(__file__).resolve().parents[3]
E=T/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
L=T/'cl131_post_seed2_tools/phase_b/ssh_log'
DIR=E/'link08prod'
COLUMNS='n winner ordered all64 flips reorder sets winner_same ordered_same all64_same_order all64_same_set all64_flip all64_order all64_set'.split()
def need(x):
    if not x:raise ValueError('administrative mismatch')
def digest(x):return hashlib.sha256(x).hexdigest()
def take(p,h):
    raw=p.read_bytes()
    need(digest(raw)==h)
    return raw

def counts(t):
    r=t['counts'];a=t.get('census',t)
    need(t['columns']==COLUMNS and a['windows']==5858 and a['actions']==3150786)
    need(a['replaceable_windows']==3247 and a['hold_N4'] is False)
    need(a['S0_replaceable_outside']==a['outside_unique_max']==0)
    pos=[r['position.'+str(i)] for i in range(128)]
    for v in (pos,[r['full'],r['tail']]):
        need(all(len(x)==len(COLUMNS) for x in v) and list(map(sum,zip(*v)))==r['all'])
    n,f,o,u,flip,reorder,sets,fs,os,same,sameset,uf,uo,us=r['all']
    need(n==3150786 and 0<=f-fs<=flip and 0<=o-os<=reorder and 0<=sets<=reorder)
    need(same+uo==sameset+us==u and us<=uo<=reorder and uf<=min(flip,u))
    return [n,f,o,u,same,flip,reorder,sets,sum(v[3]>0 for v in pos),r['full'][3],r['tail'][3]]

def passed08(pin):
    def p(k):return DIR/('closed08_admin30.'+k)
    z=json.loads(take(p('accepted'),pin))
    need(z['release'] is False and z['run']=='MT139-CL1311-08-a01')
    r=z['receipt']
    need(r['release'] is False and r['rc']==0)
    claim=json.loads(take(p('claim'),z['claim']))
    need(claim['release'] is False and claim['event']['exit']==0)
    t=json.loads(take(p('out'),r['sha256']['out']))
    need(t['arms']==claim['event']['arms'] and t['run']==z['run'] and t['exit']==0)
    need(t['closed']==r['closed'] and t['census_sha']==r['census'] and t['state']=='ADMIN_CLOSED')
    need(t['start']=='4dbec96c9242c625f652c0002c60dd5d6c5bc5b371f27e04dbaccc48c1f24f27')
    need(t['production_only'] is True and t['release'] is False and t['science07']=='NOT_ACCEPTED')
    need(t['prior07_C_exit']==1 and t['prior07_C_end']=='UNKNOWN' and t['common']=='UNRESOLVED')
    need(t['prior07']=='654a5d13c017fb32d12a0d526986242200c3f680ff3a9c4a6f9adc31db67cc46')
    need(t['masks'] is None and t['gap_bound_checked'] is True)
    return t

def comparison(t):
    a=json.loads(take(L/'10116_10.4.42.241/stdout.txt','b50a63f8f3c5f470fd64c230e327f2ca8de63cddc470073deb7f81f1cf02336a').splitlines()[1])
    b=json.loads(take(E/'final07b/aggregate07b.out','9f08a3de75ece16b35ca0d23f937128e157fb46ec84fbb6d2ab861dd3e2feea0').splitlines()[1])
    need(b['receipt']==t['prior07'])
    m=t['summary']
    rows=[counts(x) for x in (a['aggregate'],b['aggregate'],t)]
    need(rows[2][1:4]==[m[k][3] for k in ('winner','ordered','all64')])
    need(rows[2][5:8]==[t['gap_count'],m['order_changes'],m['set_changes']])
    need(t['gap_count']==m['winner_changes'])
    return dict(columns='n winner ordered all64 all64_same_order flips reorder sets hit_positions full_hits tail_hits'.split(),
                rows=dict(zip(('06','07','08'),rows)),summary08=m,union08=t['union'],
                overlap_cells08=None,touches08=None,science_release=False,read_permit=False)
if __name__=='__main__':
    need(len(sys.argv)==2)
    print(json.dumps(comparison(passed08(sys.argv[1])),allow_nan=False,sort_keys=True))
