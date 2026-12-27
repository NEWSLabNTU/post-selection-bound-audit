"""PC design only. No CLI, file access, issue, model, ticket creation or execution.
Only for review of a future independently authenticated pre-spawn capacity failure.
All facts are administrative projections. Missing fields stop. A returned plan is
never an authorization. Do not use this to reclassify any spawned worker.
"""
import hashlib
import json
import re

PAIR=(20261006,20261007)
LAST=(20261008,)
A01='DT-B1-CL1307-a01'
R2='0ff830ded961471952a148495457f842ded9479114652290241253afd2f2df03'
START='be8b3c41f5d3afe5e15c58459fd44eb870af7d93223271688ab766a8439f6c40'
TRAIN='3f711cce5d42799ef3b476b409df953bbf663973d644af6613a0436c4ab664b0'
TRAIN_END='5e62cbdbcfe8ee3000b8387c26db15dde692d5056563fa1dfd6b0c2bd394b3a1'
STORAGE='6e2fa831e03899bc2ac5ee53cb49c222f12d961cf3cc83685a300a9f6cd536c8'
NORMAL=(30_000_000_000,15_000_000_000)
PRIOR=(25_000_000_000,15_000_000_000)
EXTRA=(2_500_000_000,500_000_000)
N=3299254

def require(v):
    if not v:raise ValueError('HOLD linked 08')
def pin(h):
    require(type(h) is str and re.fullmatch('[0-9a-f]{64}',h) and len(set(h))>1)
def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def vector(a):
    require(type(a) in (list,tuple) and len(a)==2 and all(type(i) is int and i>=0 for i in a))
    return tuple(a)

def boundary(proof,external_digest):
    """No implied success of all/. Six rc0 plus failed outer are separate facts."""
    pin(external_digest)
    require(digest(proof)==external_digest)
    a,b=proof['original'],proof['calibration']
    require(a['attempt']==A01 and a['manifest']==R2 and a['start']==START)
    require(a['wave']==list(PAIR+LAST) and a['folder']=='all')
    require(a['terminated'] is True and a['complete_absent'] is True and a['pair_accepted'] is True)
    require(a['cause']=='pre-spawn-space' and type(a['outer_rc']) is int and a['outer_rc']!=0)
    require(a['no_active_process'] is True and a['yield_absent'] is True)
    require(a['no_08_workdirs'] is True and a['no_08_files_both_roots'] is True)
    require(a['no_08_spawn'] is True and a['no_08_read_or_forward'] is True)
    require(a['failure_retained'] is True and a['stop_record_accounted'] is True)
    for k in ('outer_exit','ticket','failure_record','zero_work_evidence','pair_close','roots_pin','assignment'):
        pin(a[k])
    require(set(a['exits'])=={f'{s}.{j}' for s in PAIR for j in range(3)})
    for key,x in a['exits'].items():
        require(x['lane']==key and type(x['rc']) is int and x['rc']==0)
        require(x['ticket']==a['ticket'] and x['verified'] is True)
        for h in ('exit','result','identity'):pin(x[h])
    require(len({x['exit'] for x in a['exits'].values()})==6)
    require(b['attempt']=='DT-B2-CL1307-a02' and b['manifest']==TRAIN and b['complete']==TRAIN_END)
    require(b['accepted'] is True and b['independent'] is True and b['a01_failure_retained'] is True)
    require(type(b['rc']) is int and b['rc']==0 and b['hold'] is False)
    require(set(b['closes'])==set(map(str,PAIR+LAST)) and len(set(b['closes'].values()))==3)
    for h in (b['outer'],*b['closes'].values()):pin(h)
    return external_digest

def limits(free,leave,aux,extra,blocks):
    """Mirror storage.Budget.cap(1). No prior B1 or accepted B2 bytes subtracted again."""
    f,l,a,e,g=map(vector,(free,leave,aux,extra,blocks))
    require(min(g)>0 and min(a)>=512000000)
    fixed=[l[i]+a[i]+e[i]+5858*(g[i]-1) for i in (0,1)]
    caps=[(f[i]-fixed[i])//5845 for i in (0,1)]
    low,high=max(0,N-caps[1]),min(N,caps[0])
    return dict(fixed=fixed,caps=caps,low=low,high=high,
                target=min(high,max(low,(N+caps[0]-caps[1])//2)) if low<=high else None,
                slack=sum(f)-sum(fixed)-N*5845)

def draft08(proof,external_digest,site,site_pin):
    """Arithmetic only. Choose no lower floor than externally proposed for review.
    If peak, contention, quota or the validity horizon is unresolved, hold instead.
    """
    link=boundary(proof,external_digest)
    pin(site_pin)
    require(digest(site)==site_pin)
    for k in ('site','quota_evidence','load','peak','commitments','horizon','pair_retention'):
        pin(site[k])
    for k in ('fresh','uncontended','original_roots','valid_through_close','load_clear','peaks_verified'):
        require(site[k] is True)
    require(site['roots_pin']==proof['original']['roots_pin'])
    free=[min(a,q) for a,q in zip(vector(site['available']),vector(site['quota']))]
    require(all(n>=5858+r and r>0 for n,r in zip(vector(site['inodes']),vector(site['inode_floor']))))
    blocks=vector(site['block'])
    aux=[x+y for x,y in zip(vector(site['scratch']),vector(site['manifests']))]
    require(all(a>=p for a,p in zip(aux,vector(site['peak_bytes']))))
    busy=vector(site['future_other_writes'])
    normal=limits(free,NORMAL,aux,busy,blocks)
    level=NORMAL
    extra=busy
    if normal['low']>normal['high']:
        # Preserve CL1313's original impossibility rule at unpadded allowance.
        base=limits(free,NORMAL,aux,(0,0),blocks)
        require(base['low']>base['high'])
        extra=tuple(max(x,y) for x,y in zip(EXTRA,busy))
        prior=limits(free,PRIOR,aux,extra,blocks)
        level=PRIOR
        if prior['low']>prior['high']:
            # A lower D0 floor requires new express authority. No automatic relaxation.
            level=vector(site['separately_proposed_floors'])
            require(0<level[0]<PRIOR[0] and level[1]==PRIOR[1])
    require(all(x>=y>0 for x,y in zip(level,vector(site['mandatory_site_minima']))))
    bound=limits(free,level,aux,extra,blocks)
    require(bound['low']<=bound['high'])
    budgets=[dict(free=free[i],granule=blocks[i],leave=level[i],training=0,
                  scratch=site['scratch'][i]+extra[i],manifests=site['manifests'][i]) for i in (0,1)]
    return dict(status='HOLD-PC-DRAFT',link=link,site=site_pin,wave=list(LAST),
                floor=list(level),free=free,aux=aux,extra=list(extra),bounds=bound,storage=STORAGE,
                budgets=budgets)

def whole_windows(draft,draft_pin,allocation,storage_pin,plan):
    """Future in-domain review interface only. Never send the original index to the PC.
    allocation is the authenticated unchanged storage module, plan is original b12.layout.
    This does not perform file I/O. No partial windows or lane reassignment.
    """
    pin(draft_pin)
    require(digest(draft)==draft_pin and storage_pin==STORAGE)
    require(draft['status']=='HOLD-PC-DRAFT' and draft['wave']==list(LAST))
    bounds=draft['bounds']
    budgets=tuple(allocation.Budget(**row) for row in draft['budgets'])
    require(len(budgets)==2 and draft['storage']==STORAGE)
    for i,b in enumerate(budgets):
        require(b.free==draft['free'][i] and b.training==0 and b.leave==draft['floor'][i])
        require(b.scratch+b.manifests==draft['aux'][i]+draft['extra'][i])
        require(b.cap(1)==bounds['caps'][i])
    items,used=allocation.placement(plan,budgets,LAST)
    n0=sum(e[2] for e in items if e[4]==0)
    require(len(items)==5858 and bounds['low']<=n0<=bounds['high'])
    require(all((i,k,n,card)==x[:4] for (i,row,k,n,card),x in zip(plan,items,strict=True)))
    return dict(status='HOLD-PC-DRAFT',used=list(used),assignment=allocation.digest((LAST,items)),
                rows=[n0,N-n0],parent=draft['link'],site=draft['site'])
