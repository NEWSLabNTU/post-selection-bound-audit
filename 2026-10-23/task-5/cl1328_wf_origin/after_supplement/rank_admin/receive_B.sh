set -eu
ulimit -c 0
cd /home/thsxw
/usr/bin/python3 -I -B -S - <<'WF_RANK_B'
import hashlib,os,stat,math,socket,re,json,sys
from pathlib import Path
H=Path('/home/thsxw')
D=H/'WF_CPU_CALLBACK28'
S=H/'WF_CPU_CL1328/state'
R=H/'WF-MAIN-CL1313-a01'
A=H/(R.name+'.server23')
SEEDS=(20261006,20261007,20261008)
"""No IO. Future restricted parent supplies verified seed commits, admin bytes only.
Use only the role, seed and draw fields of the original authenticated commits.
Caller verifies the existing five exits and commit hashes, never the full receiver.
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
def _match(stage,excluded,commits):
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
    need(tuple(commits)==SEEDS)
    for s in SEEDS:
        c=commits[s]
        need(c['role']=='seed' and type(c['seed']) is int and c['seed']==s)
        need(type(c['draw']) is list and len(c['draw'])==4 and c['draw'][0]==pin)
    same=lex==store
    need(same==(min(full[s] for s in holes.values())>=5858))
    return dict(census=[5867,9,5858],matched_commits=3,rank_equal=same,downstream_release=False)
def compare(stage,excluded,verified_commits):
    try:
        need(sha(stage)==STAGE and sha(excluded)==EXCLUDED)
        return _match(stage,excluded,verified_commits)
    except Exception:
        return dict(status='HOLD',downstream_release=False)

CLOSED='2ad99ea36df77f4d823d0faaea48f5b9a98ec30ef558a555a94eb2dbbbfd6d13'
REC='cdd0a20959f65dfdac442fd759d681a1da78f11c15f197e99f40ca0bff4aedd2'
ENV='a96ebbe86fcb47b92b7fdd44c0fd2bd594406c08380d6c710ea9691ee4cc7ec8'
USE='22b3edc704ac618c0c4629387306eacab03aaa9e5b67863245806a4069e35540'
def zero(v):return type(v) is int and v==0
def private(p):
    t=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISDIR(t.st_mode) and t.st_uid==1000090 and stat.S_IMODE(t.st_mode)==0o700)
def read(p,pin=None):
    private(p.parent)
    t=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(t.st_mode) and t.st_uid==1000090 and stat.S_IMODE(t.st_mode)==0o600)
    if p==D/'outer.rc':
        need(t.st_nlink==2 and os.path.samestat(t,(D/'outer.wait').lstat()))
    else:need(t.st_nlink==1)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        def sig(a):return a.st_dev,a.st_ino,a.st_size,a.st_ctime_ns
        need(sig(t)==sig(os.fstat(f.fileno())))
        raw=f.read()
        need(len(raw)==t.st_size and sig(t)==sig(os.fstat(f.fileno()))==sig(p.lstat()))
    need(pin is None or hashlib.sha256(raw).hexdigest()==pin)
    if p==S/'CPU.recipient27':
        # Only authenticate the administrative link. Never decode the old summary.
        head,sep,_=raw.partition(b',"summary":')
        need(sep and raw.endswith(b',"use":"'+USE.encode()+b'"}\n'))
        raw=head+b'}'
    return json.loads(raw)

def index_bytes(p,pin):
    t=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(t.st_mode))
    def sig(x):return x.st_dev,x.st_ino,x.st_size,x.st_mtime_ns,x.st_ctime_ns
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        need(sig(t)==sig(os.fstat(f.fileno())))
        data=f.read()
        need(len(data)==t.st_size and sig(t)==sig(os.fstat(f.fileno()))==sig(p.lstat()))
    need(sha(data)==pin)
    return data
def collect():
    need(Path.cwd()==H and socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    private(H)
    need(not any(os.path.lexists(p) for p in [A/'HOLD.json',R/'HOLD.json',S/'CPU.HOLD']))
    need(zero(read(D/'outer.rc')))
    start=read(D/'start')
    bound=read(D/'bound','ab9ddb6b073bf10dc5d588f1f179a0b57fe96070c3ca7e4d9beb9a2ee783530f')
    close=read(D/'closed',CLOSED)
    accept=read(S/'CPU.accept27','cf1b464af399dc1b52f19021b7a92fe84605609df3f5ac2a38a3d3e7c5356c72')
    end=read(S/'CPU.exit27')
    need(start['pid']==1688755 and start['envelope']==bound['commit']==close['envelope']==ENV)
    need(close['use']==accept['use']==bound['approved']['aggregate']==USE and close['recipient']==REC)
    need(zero(end['rc']) and start['at']<=accept['at']<=end['at']<=close['at'])
    v=read(S/'CPU.recipient27',REC)
    need(v['decision']==accept['decision'] and v['downstream_release'] is False)
    w=read(A/'internal_wait.json',v['internal_wait'])
    need(w['downstream_release'] is False and all(zero(w['waits'][k]) for k in ('outer_rc','shell_rc')))
    y=read(R/'internal.json',w['internal'])
    need(y['downstream_release'] is False and len(set(y['exits']))==len(y['exits'])==5)
    plan=prior=y['plan']
    pids=set(); commits={}
    for i,s in enumerate((None,*SEEDS,None)):
        role='seed' if s else ('pool' if i else 'prelabel')
        root=R/('WF-MAIN-CL1313-%02d-a01'%(s%100) if s else role)
        x=read(root/'exit.json',y['exits'][i])
        wait=read(root/'wait.json',x['wait'])
        c=read(root/'commit.json',x['commit'])
        a=read(root/'start.json',c['start'])
        need(a['index']==i and a['previous']==c['previous']==prior and a['plan']==c['plan']==plan)
        need(zero(x['rc']) and zero(wait['rc']) and wait['start']==c['start'] and x['pid']==wait['pid']==c['pid'])
        need(c['pid'] not in pids and a['parent']==wait['parent']==c['parent'] and a['at']<=c['at']<=wait['at'])
        need(c['role']==role and c['seed']==s)
        pids.add(c['pid'])
        prior=y['exits'][i]

        if role=='seed':
            need(type(c['draw']) is list and len(c['draw'])==4)
            commits[s]=dict(role=c['role'],seed=c['seed'],draw=[c['draw'][0],None,None,None])
    meta=Path('/mnt/evo/thsxw/womd_eval/formal_v1')
    result=compare(index_bytes(meta/'stage0/windows.jsonl',STAGE),
                   index_bytes(meta/'EXCLUDED_INPUT_WINDOWS.jsonl',EXCLUDED),commits)
    need(result.get('matched_commits')==3 and result['downstream_release'] is False)
    return {k:result[k] for k in ('census','matched_commits','rank_equal')}
if __name__=='__main__':
    try:
        answer=json.dumps(collect(),sort_keys=True,allow_nan=False,separators=(',',':'))
    except BaseException:
        print('HOLD')
        sys.exit(41)
    print(answer)
WF_RANK_B
