"""Offline arithmetic. Input bytes and inode counts only, no site or ledger reader."""
import hashlib
import json
from pathlib import Path
import sys
import types
from itertools import product

here = Path(__file__).resolve().parent
src = here.parents[2] / 'mtr_cache_29m/placement.py'
raw = src.read_bytes()
if hashlib.sha256(raw).hexdigest() != '1d768f2ff0b51e5abec2c4ee05e230e4670e03629d836c520c9bcdb14adbdb2d':
    raise RuntimeError('unexpected placement source')
P = types.ModuleType('_p29m_placement')
sys.modules[P.__name__] = P
exec(compile(raw, str(src), 'exec'), P.__dict__)
SLOTS = tuple(str(s)[-2:] + ('F' if k=='formal' else 'C') for s,k in P.SLOTS)
G = 1 << 30
UNIT = 64*(30*2+1)*4+7

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def integer(a, minimum=0):
    require(type(a) is int and a>=minimum,'unknown or invalid integer')
    return a

def pair(v):
    require(type(v) in (tuple,list) and len(v)==2,'bytes and inodes required')
    return tuple(map(integer,v))

def disk(label, data):
    require(set(data)=={'available','quota','block','directory','margin','liabilities'},'volume fields')
    known = data['liabilities']
    require(set(known)=={'prior06_07','dev08_ledgers','dev08_work','other','overhead'},'liabilities')
    pending = [pair(known[x]) for x in ('prior06_07','dev08_ledgers','dev08_work','other')]
    overhead = pair(known['overhead'])
    avail = tuple(map(min,pair(data['available']),pair(data['quota'])))
    return P.Disk(label,integer(data['block'],1),*avail,*map(sum,zip(*pending)),
                  *overhead,integer(data['margin']),integer(data['directory'],1))

def decide(doc):
    """Assumes the named roles correspond to externally verified distinct volumes.
    Private requests use raw upper bounds or measured bodies. H+E requires measured lengths.
    """
    require(set(doc)=={'mode','disks','files','actions','source'},'input fields')
    require(doc['mode'] in ('private','old'),'mode')
    require(doc['source']=='measured' or (doc['mode']=='private' and doc['source']=='uncompressed_limit'),'length evidence')
    roles=('private',) if doc['mode']=='private' else ('home','evo')
    require(set(doc['disks'])==set(roles),'disk roles')
    vols=[disk(name,doc['disks'][name]) for name in roles]
    top=UNIT*integer(doc['actions'],1)
    require(set(doc['files'])==set(SLOTS),'six filesets')
    costs={}
    for slot,k in zip(SLOTS,P.SLOTS):
        row=doc['files'][slot]
        require(type(row) in (tuple,list) and len(row)==4,'four files')
        body,index,header,receipt=(integer(n,1) for n in row)
        require(body<=top and (doc['source']=='measured' or body==top),'body cap')
        costs[k]=body,index,header,receipt

    # Each stand-alone limit assumes all other ledgers absent. The joint limit
    # enumerates the same indivisible units as place() and includes every side file.
    room=[(d.free-d.system()[0],d.inodes-d.system()[1]) for d in vols]
    report={}
    base={}
    for i,d in enumerate(vols):
        rec={}
        for slot,k in zip(SLOTS,P.SLOTS):
            side=d.cost(costs[k])[0]-d.round(costs[k][0])
            base[i,k]=side
            slack=(room[i][0]-side-d.round(costs[k][0]),room[i][1]-5)
            rec[slot]=dict(raw_standalone=max(0,(room[i][0]-side)//d.block*d.block) if room[i][1]>=5 else 0,
                      extra_if_raw=max(0,side+d.round(top)-room[i][0]),inode_deficit=max(0,5-room[i][1]),
                      current_single_slack=slack)
        report[d.identity]=dict(after_other=(d.free-d.other,d.inodes-d.other_inodes),
                                stage=room[i],slots=rec)
    best=(-1,())
    for path in product(range(len(vols)),repeat=6):
        bound=[]
        for i,d in enumerate(vols):
            n=path.count(i)
            slack=room[i][0]-sum(base[i,k] for k,v in zip(P.SLOTS,path) if v==i)
            if room[i][1]<5*n or slack<0:
                break
            if n:
                bound.append(slack//(n*d.block)*d.block)
        else:
            cand=(min(bound),tuple(path.count(i) for i in range(len(vols))))
            best=max(best,cand)
    B=max(0,best[0])
    try:
        location,used=P.place(costs,vols)
    except ValueError as e:
        if str(e)!='no whole-ledger placement':
            raise
        location,used=None,None
    slot_map=None if location is None else {slot:location[k] for slot,k in zip(SLOTS,P.SLOTS)}
    private_target=None
    if doc['mode']=='private':
        usable=report['private']['after_other']
        private_target=usable[0]>=512*G and usable[1]>=4096
    return dict(volumes=report, equal_space_limit=B, equal_body_limit=min(top,B),
                split=best[1] if B else None, plan=slot_map, used=used, private_target=private_target,
                fit_under_inputs=location is not None, authorization=False)

def unique(items):
    require(len(items)==len(dict(items)), 'duplicate key')
    return dict(items)

if __name__=='__main__':
    require(len(sys.argv)==1,'numeric JSON on stdin')
    print(json.dumps(decide(json.load(sys.stdin,object_pairs_hook=unique)),sort_keys=True))
