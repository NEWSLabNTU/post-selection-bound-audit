"""B1 engineering option. Authority is the independently bound ticket and original
receipt registry. No access to training objects or re-opening the source index."""
import os,re,json,hashlib,time,math
from pathlib import Path
from cl1306_keyan10.dense.storage import N,WIDTH,SEEDS

NORMAL=(30_000_000_000,15_000_000_000)
LAST=(25_000_000_000,15_000_000_000)
MIN_EXTRA=(2_500_000_000,500_000_000)
B2='9063b9966e169390d459216122d7409e587c3890e18b7f8eedde4c77579ffcf7'
def need(x):
    if not x:raise ValueError('hold conditional storage')
def pin(x):
    need(type(x) is str and re.fullmatch('[0-9a-f]{64}',x) and len(set(x))>1)
def digest(b):return hashlib.sha256(b).hexdigest()
def read(p,h):
    pin(h)
    need(p.resolve(strict=True)==p and p.is_file())
    b=p.read_bytes()
    need(digest(b)==h)
    return json.loads(b)
def vector(x):
    need(type(x) is list and len(x)==2 and all(type(q) is int and q>=0 for q in x))
    return x

def accepted_pair(t,root):
    prev=read(root/'first/complete',t['previous'])
    need(prev['manifest']==t['manifest'] and prev['roots']==t['roots'] and prev['seeds']==list(SEEDS[:2]))
    need((root/'issue-initial/rc').read_bytes()==b'0\n')
    for tag in ('STOP','YIELD'):need(not os.path.lexists(root/'first'/tag))
    names={str(s)+'.'+str(l) for s in SEEDS[:2] for l in (0,1,2)}
    need(set(prev['receipts'])==names)
    for k in names:
        r=read(root/'first'/k/'exit',prev['receipts'][k])
        need(r['rc']==0)
        pin(r['result'])

def policy(t,roots,admit):
    need(t['id']=='DT-B1-CL1307-a01' and type(t['training_done']) is bool)
    x=vector(t['scratch'])
    y=vector(t['index'])
    need(all(a+b>=512000000 for a,b in zip(x,y)))
    if 'conditional08' not in t:return list(NORMAL),x
    need(t['wave']==[SEEDS[-1]] and t['training_done'] is True)
    w=t['conditional08']
    need(w['rule']=='CL1313-only-final08' and w['manifest']==t['manifest'] and w['previous']==t['previous'])
    need(w['roots']==t['roots'] and w['quota_evidence']==t['quota_evidence'] and w['review']==t['review'])
    need(w['admission']==t['admission'] and w['registry']==t['registry'])
    for k in ('site','pressure','commitments','peak','pair_close','b2_admin','review','quota_evidence','admission','registry'):
        pin(w[k])
    # The authenticated, non-sensitive B2 administrative summary is bound by its own
    # canonical hash inside the reviewed evidence. No access to any B2 directory.
    b=w['b2']
    need(digest(json.dumps(b,sort_keys=True,separators=(',',':'),allow_nan=False).encode())==w['b2_admin'])
    need(b['id']=='DT-B2-CL1307-a01' and b['manifest']==B2 and b['seeds']==list(SEEDS))
    need(type(b['rc']) is int and b['rc']==0 and b['accepted'] is True and b['hold'] is False)
    need(b['independent'] is True and set(b['closes'])==set(map(str,SEEDS)))
    for h in (b['outer'],b['complete'],*b['closes'].values()):pin(h)
    need(len(set(b['closes'].values()))==3)
    need(all(w[k] is True for k in ('site_permits','pair_accepted','no_contention','peaks_verified','commitments_verified','load_clear')))
    need(w['hold'] is False and w['site_floor']==list(LAST))
    extra=vector(w['extra'])
    peak=vector(w['peak_bytes'])
    busy=vector(w['other_writes'])
    need(type(w['horizon_s']) is int and w['horizon_s']>0)
    for i in (0,1):
        need(extra[i]>=max(busy[i],MIN_EXTRA[i]) and x[i]+y[i]>=peak[i])
    def old_impossible(free):
        # Require failure already at the ordinary peak without optional extra padding.
        caps=[(free[i]-NORMAL[i]-x[i]-y[i]-5858*(t['block'][i]-1))//WIDTH for i in (0,1)]
        need(max(0,N-caps[1])>min(N,caps[0]))
    for k in ('available','block','quota'):vector(t[k])
    need(min(t['block'])>0 and min(t['quota'])>0)
    old_impossible([min(a,q) for a,q in zip(t['available'],t['quota'])])
    if admit:
        accepted_pair(t,roots[0])
        now=time.time()
        need(w['observed_at']<=now<=w['valid_until']<=t['deadline'])
        need(w['through']>=now+w['horizon_s'])
        bound=w['max_load']
        need(len(bound)==3 and all(type(z) in (int,float) and math.isfinite(z) and 0<z<=os.cpu_count() for z in bound))
        need(all(a<=b for a,b in zip(os.getloadavg(),bound)))
        fs=[os.statvfs(p) for p in roots]
        need([z.f_frsize for z in fs]==t['block'])
        old_impossible([min(z.f_frsize*z.f_bavail,q) for z,q in zip(fs,t['quota'])])
    return list(LAST),[a+b for a,b in zip(x,extra)]

def verify_ticket(t,roots,admit):
    leave,scratch=policy(t,roots,admit)
    future=[0,0 if t['training_done'] else 896234890]
    need(t['floor']==[a+b for a,b in zip(leave,future)] and len(t['budgets'])==2)
    for i,b in enumerate(t['budgets']):
        need(b['leave']==leave[i] and b['training']==future[i] and b['scratch']==scratch[i])
        need(b['manifests']==t['index'][i] and b['granule']==t['block'][i])
        need(b['free']==min(t['available'][i],t['quota'][i]))
    return leave
