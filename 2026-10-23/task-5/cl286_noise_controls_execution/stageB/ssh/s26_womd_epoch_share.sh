# CL286 s26: read-only. Per-epoch duration of WOMD seed-20261008 v2 (checkpoint mtimes) and GPU co-tenants per epoch from its own console.log.
python3 - <<'PY'
import json, os, glob, collections, datetime as dt, pwd
D='/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2'; R=D+'/runtime/womd-s20261008-v2'
ck=sorted(glob.glob(R+'/checkpoints/epoch=*.ckpt'))
ends=[(int(os.path.basename(p)[6:9]), os.path.getmtime(p)) for p in ck]
start=None
samples=[]  # (t, others list), other info
oth=collections.defaultdict(list)
for line in open(D+'/job/console.log', errors='replace'):
    try: d=json.loads(line)
    except Exception: continue
    s=d.get('section'); t=d.get('t_ns',0)/1e9
    if s=='step_start': start=t
    if s=='gpu_sample': samples.append((t, d.get('others') or []))
    if s=='gpu_other': oth[round(t,0)].append((d.get('pid'), (d.get('uids') or [None])[0], int(d['memory_mib']) if str(d.get('memory_mib','')).isdigit() else 0, d.get('name','')))
def user(u):
    try: return pwd.getpwuid(int(u)).pw_name
    except Exception: return str(u)
# CL286 stage B GPU processes: thsxw, unitraj_cu128 python, ~4.40 GB (4404-4408 MiB) after 2026-11-18 20:15
T0=dt.datetime(2026,11,18,20,15).timestamp()
idx=0; keys=sorted(oth)
def others_at(t):
    return oth.get(round(t,0)) or oth.get(round(t,0)-1) or oth.get(round(t,0)+1) or []
print('epoch end_local dur_min n_samp mean_n_others mean_other_MiB  share_samples_with: cl286like  other_thsxw  other_users  users')
prev=start
for e,te in ends:
    S=[x for x in samples if prev<x[0]<=te]
    n=len(S); no=0; mem=0; c286=0; oth_th=0; oth_u=0; users=collections.Counter()
    for t,o in S:
        L=others_at(t); no+=len(o)
        mem+=sum(m for _,_,m,_ in L)
        is286=[p for p,u,m,nm in L if user(u)=='thsxw' and 'unitraj_cu128' in nm and 4300<=m<=4500 and t>=T0]
        if is286: c286+=1
        if any(user(u)=='thsxw' and p not in is286 for p,u,m,nm in L): oth_th+=1
        if any(user(u)!='thsxw' for p,u,m,nm in L): oth_u+=1
        for p,u,m,nm in L: users[user(u)]+=1
    f=lambda a: '%.2f'%(a/n) if n else '-'
    print('%3d %s %6.1f %5d %s %7s   %s %s %s %s'%(e, dt.datetime.fromtimestamp(te).strftime('%m-%d %H:%M'), (te-prev)/60, n, f(no), ('%.0f'%(mem/n)) if n else '-', f(c286), f(oth_th), f(oth_u), dict(users)))
    prev=te
print('step_start', dt.datetime.fromtimestamp(start).isoformat() if start else None)
PY
echo === end
