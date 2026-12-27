"""No IO. Future restricted parent supplies verified seed commits, admin bytes only.
No dispatch, access or release here. Never print an exception or the inputs.
"""
import hashlib,json
STAGE='968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac'
EXCLUDED='ae4127bfed3b81f47ea854a3d04efeae5c83fdc7f4dcc147f2329000dd9b7d7d'
SEEDS=(20261006,20261007,20261008)
def need(x):
    if not x:raise ValueError('administrative hold')
def sha(b):
    need(type(b) is bytes)
    return hashlib.sha256(b).hexdigest()
def unique(pairs):
    d=dict(pairs)
    need(len(pairs)==len(d))
    return d
def obj(b):
    return json.loads(b,object_pairs_hook=unique)
def columns(b,n):
    lines=b.splitlines()
    need(len(lines)==n)
    for line in lines:
        o=obj(line)
        i,s=o['superset_index'],o['scenario_id']
        need(type(i) is int and 0<=i<5867 and type(s) is str and s)
        yield i,s
def _match(stage,excluded,commits,tickets):
    # Internal comparison, no trust in mere counts. Cache rank reconstructed
    # from the mandatory sorted P7 identity and confirmed by all 3 prelogs.
    rows=list(columns(stage,5867))
    ids=[s for i,s in rows]
    need(all(i==j for j,(i,s) in enumerate(rows)) and len(set(ids))==5867)
    holes=dict(columns(excluded,9))
    need(len(holes)==9 and all(ids[i]==s for i,s in holes.items()))
    keep=[i for i in range(5867) if i not in holes]
    names=[ids[i] for i in keep]
    full={s:i for i,s in enumerate(sorted(ids,key=str.encode))}
    dense={s:i for i,s in enumerate(sorted(names,key=str.encode))}
    lex=[full[s] for s in names]
    store=[dense[s] for s in names]
    # wf16/adapter.py roster_pin: no final newline.
    pin=sha(json.dumps([names,keep,lex,store],sort_keys=True,separators=(',',':'),allow_nan=False).encode())
    need(tuple(commits)==tuple(tickets)==SEEDS)
    for s in SEEDS:
        c,b=commits[s],tickets[s]
        need(c['role']=='seed' and c['seed']==s and type(c['seed']) is int and sha(b)==c['reservation'])
        t=obj(b)
        need(t['unit']=='WF-MAIN-CL1313-%02d-a01'%(s%100) and t['seed']==s and type(t['seed']) is int)
        need(type(t['pid']) is type(c['pid']) is int and t['pid']==c['pid']>0)
        need(t['committed'] is True and t['all_prelabel_before_access'] is True and t['roster']==pin)
    same=lex==store
    need(same==(min(full[s] for s in holes.values())>=5858))
    return dict(census=[5867,9,5858],matched_prelogs=3,rank_equal=same,downstream_release=False)
def compare(stage,excluded,verified_commits,prelogs):
    try:
        need(sha(stage)==STAGE and sha(excluded)==EXCLUDED)
        return _match(stage,excluded,verified_commits,prelogs)
    except Exception:
        return dict(status='HOLD',downstream_release=False)
