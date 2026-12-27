import hashlib,json,math,re
from collections import Counter

KEYS=('winner','ordered','all64')
N=3150786
W=5858
PACKAGE='b0fd73f4b0f228be0cd7aca7fe7d439b5901aee80c73a33cb49a5af171cb7965'
CHAIN='8462138db24ff7d5bbaf32e2015e0361e9489e5815115dc8a62aed5a737381a0'

def need(ok):
    if not ok:raise ValueError('preserve evidence for review')
def sha(raw):return hashlib.sha256(raw).hexdigest()
def digest(h):return isinstance(h,str) and re.fullmatch('[0-9a-f]{64}',h) is not None
def canonical(obj):
    return (json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def finite(x):return type(x) in (int,float) and math.isfinite(x) and x>=0

def validate_summary(z,union):
    need(set(z)==set(KEYS)|{'windows','actions','winner_changes','order_changes','set_changes','shared','A_mm','W_mm'})
    for k in ('windows','actions','winner_changes','order_changes','set_changes'):
        need(type(z[k]) is int)
    need((z['windows'],z['actions'])==(W,N))
    need(0<=z['winner_changes']<=N and 0<=z['set_changes']<=z['order_changes']<=N)
    need(finite(z['A_mm']) and finite(z['W_mm']))
    for k in KEYS+('shared',):
        need(type(z[k]) is list and len(z[k])==4)
        n,peak,tenth,count=z[k]
        need(all(type(v) is int for v in (n,tenth,count)) and 0<=count<=tenth<=n<=N)
        need(k=='shared' or n==N)
        need(finite(peak) if n else peak is None)
    hits=[z[k][3] for k in KEYS]
    need(type(union) is int and max(hits)<=union<=min(N,sum(hits)))

def bound_closure(seed,release,closed):
    need(seed=='07')
    rel=json.loads(release)
    need(rel['run']==RUN and rel['chain']==CHAIN and rel['package']==PACKAGE)
    z=json.loads(closed)
    need(z['status']=='ADMIN_CLOSED' and z['scientific_release'] is False)
    if seed=='07':
        need(sha(release)=='c4d1a287b35d8c214740d58c41b18ba36e378f52445bb661b9a52c8fbb6b416d')
        need(z['start']=='fca9daf26d9824be43e7d87598a971c0d6309364ae7c9d4d24c97700b2e806bf')
    runtimes=set()
    for role in ('formal','certificate'):
        arm=z['arms'][role]
        need(arm['counts']==[W,N] and len(arm['stages'])==2)
        need(set(arm['pins'])=={'RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json'})
        need(all(digest(h) for h in arm['pins'].values()) and digest(arm['runtime_end']))
        runtimes.add(arm['runtime_end'])
        for phase,stage in zip(('produce','original_readback'),arm['stages']):
            need(stage['stage']==role+'_'+phase and stage['rc']==0 and stage['runtime_end']==arm['runtime_end'])
            need(stage['pins']=={k:h for k,h in arm['pins'].items() if phase!='produce' or k!='READBACK.json'})
    need(len(runtimes)==1)
    d=z['diagnostics']
    return d

# Local candidate fragment. Assembled with the reviewed closure predicates.
import os,stat,sys,time
from pathlib import Path

SEED='07'
RUN='MT139-CL1311-07-a01'
RELEASE='c4d1a287b35d8c214740d58c41b18ba36e378f52445bb661b9a52c8fbb6b416d'
START='fca9daf26d9824be43e7d87598a971c0d6309364ae7c9d4d24c97700b2e806bf'
FORMAL='854c66e9de4145374dd93d775f4b46958e61619c661caf2a3edafa61a8c1e3c5'
HOME=Path('/home/thsxw')/RUN
HOT=Path('/var/tmp')/RUN

def terminal():
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(sys.argv[1:]==[SEED,PACKAGE,RELEASE])
    need(os.getuid()==os.geteuid()==HOME.stat().st_uid==HOT.stat().st_uid)
    paths=dict(hot=str(HOT),cold=str(HOME/'cold'),audit=str(HOME/'audit'))
    checked={}
    def clear():
        need(not any(os.path.lexists(HOME/name) for name in ('COMMON_STOP','HOLD')))
    def identity(s):
        need(stat.S_ISREG(s.st_mode) and s.st_uid==os.getuid())
        return s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns
    def once(p):
        need(p not in checked and p.resolve(strict=True)==p)
        before=identity(p.lstat())
        need(before[:2] not in {v[:2] for v in checked.values()})
        with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
            need(identity(os.fstat(f.fileno()))==before)
            b=f.read()
            need(len(b)==before[2] and identity(os.fstat(f.fileno()))==before)
        checked[p]=before
        return b
    def data(p):
        b=once(p)
        x=json.loads(b)
        need(canonical(x)==b)
        return x
    clear()
    need(once(HOME/'EXIT')==b'0\n')
    release=once(HOME/'release.json')
    need(sha(release)==RELEASE and sha(once(HOME/'code/PACKAGE.sha256'))==PACKAGE)
    start=once(HOME/'START.json')
    need(sha(start)==START)
    st=json.loads(start)
    need(st['run']==RUN and st['parent']==data(HOME/'PARENT')==2496744)
    need(st['release']==json.loads(release) and st['package']==PACKAGE and st['site']['plan']['paths']==paths)
    closed=once(HOME/'CLOSED.json')
    z=json.loads(closed)
    need(canonical(z)==closed and z['start']==START and set(z['arms'])=={'formal','certificate'})
    evidence=bound_closure(SEED,release,closed)
    need(set(evidence)=={'ordered_window_hashes','summary','union'})
    need(digest(evidence['ordered_window_hashes']))
    prior=st['time_ns']
    counts=[]
    public={}
    for role,folder in [('formal',HOT/'formal'),('certificate',HOME/'cold/certificate')]:
        arm=z['arms'][role]
        arm_bytes=once(HOME/(role+'.json'))
        need(arm_bytes==canonical(arm))
        if role=='formal':need(sha(arm_bytes)==FORMAL)
        need(arm['stages'][0]['pid'] == (2497101 if role=='formal' else 4126006))
        need(arm['stages'][0]['pid']!=arm['stages'][1]['pid'])
        for phase,stage in zip(('produce','original_readback'),arm['stages']):
            key=role+'_'+phase
            pid=data(HOME/(key+'.pid'))
            need(type(pid) is int and pid>1 and pid==stage['pid'])
            need(stage['stage']==key and stage['environment']==st['site']['build'])
            need(stage['log']==sha(once(HOME/(key+'.log'))))
            event=data(HOME/(key+'.exit'))
            need(set(event)=={'pid','stage','begin','end','rc','log'})
            need(all(event[k]==stage[k] for k in event) and type(event['rc']) is int and event['rc']==0)
            need(prior<=event['begin']<=event['end']<=z['end'])
            prior=event['end']
        for name in ('RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json'):
            raw=once(folder/name)
            need(sha(raw)==arm['pins'][name])
            if name=='LEDGER.jsonl':
                need(raw.endswith(b'\n'))
                sizes=[json.loads(line)['n_actions'] for line in raw.splitlines()]
                need(len(sizes)==W and all(type(v) is int and v>0 for v in sizes) and sum(sizes)==N)
                counts.append(sizes)
        need(sha(once(folder/'RUNTIME_END.json'))==arm['runtime_end'])
        public[role]=dict(receipt=sha(arm_bytes),pins=arm['pins'],runtime=arm['runtime_end'],exits=[0,0])
    need(counts[0]==counts[1])
    summary=data(HOME/'audit/comparison.json')
    need(summary==evidence['summary'])
    validate_summary(summary,evidence['union'])
    clear()
    for p,s in checked.items():need(identity(p.lstat())==s and p.resolve(strict=True)==p)
    clear()
    # No diagnostics file, raw ledger, path, log, row or per-window data is emitted.
    proof=dict(run=RUN,start=START,closed=sha(closed),ordered=evidence['ordered_window_hashes'],
               union=evidence['union'],summary=summary,arms=public,masks=None,
               provenance='ORIGINAL_RECONCILE',disposition='REVIEW',release=False)
    return ('TIME %d RELEASE %s PACKAGE %s\n'%(time.time_ns(),RELEASE,PACKAGE)+
            'PARENT_EXIT 0\nADMIN_CLOSED %s %s %d\n'%(proof['closed'],proof['ordered'],proof['union'])+
            'REVIEW '+canonical(proof).decode('ascii')).encode('ascii')

if __name__=='__main__':
    try:
        buf=terminal()
        need(sys.stdout.buffer.write(buf)==len(buf))
        sys.stdout.buffer.flush()
    except BaseException:
        sys.exit(1)
