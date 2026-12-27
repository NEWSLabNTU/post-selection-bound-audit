set -eu
ulimit -c 0
cd /home/thsxw
/usr/bin/python3 -I -B -S - <<'WF_SUPPLEMENT'
import hashlib,os,stat,math,socket,re,json,sys
from pathlib import Path
H=Path('/home/thsxw')
D=H/'WF_CPU_CALLBACK28'
S=H/'WF_CPU_CL1328/state'
R=H/'WF-MAIN-CL1313-a01'
A=H/(R.name+'.server23')
SEEDS=(20261006,20261007,20261008)
CLOSED='2ad99ea36df77f4d823d0faaea48f5b9a98ec30ef558a555a94eb2dbbbfd6d13'
REC='cdd0a20959f65dfdac442fd759d681a1da78f11c15f197e99f40ca0bff4aedd2'
ENV='a96ebbe86fcb47b92b7fdd44c0fd2bd594406c08380d6c710ea9691ee4cc7ec8'
USE='22b3edc704ac618c0c4629387306eacab03aaa9e5b67863245806a4069e35540'
def need(v):
    if not v:raise ValueError()
def num(v):return type(v) in (int,float) and math.isfinite(v)
def zero(v):return type(v) is int and v==0
TRANSFER='oracle-action transfer: scenario-equal mean of D^(dst)_w(a*_src), all windows (zero extension)'
DEST='H-bar of the destination seed'
POOL='29ec2782aaa415200cf43caeea0f7821dce20018eb79e58df8095854792fefa0'
CORE='c933825c54c3907f297ac4a9aac4049917ef99be5ee675e2decb69c87bee36b9'
ARMS=('C|F0','CG|F0','S|F0','Sdonor|F0','M1','M2','N6-1se')+tuple('N%d|F0'%i for i in range(1,7))
PAIRED=('N6-M1','M2-Ceval','N6-M2','N6-1se-N6','Ceval-Ctrain')
GROUPS=tuple((s,) for s in SEEDS)+(SEEDS,)
RATIOS=tuple((m,k) for m in ('swap','native') for k in ('donor','sign','rot'))
PAIRS=((SEEDS[0],SEEDS[1]),(SEEDS[0],SEEDS[2]),(SEEDS[1],SEEDS[2]))
def unpack(rows,keys):
    if type(keys)==str:keys=keys.split()
    need(type(rows)==list and len(rows)==len(keys))
    d={}
    for row in rows:
        need(type(row)==list and len(row)==2)
        k,v=row
        if type(k)==list:
            need(1<=len(k)<=3 and all(type(x) in (int,str) for x in k))
            k=tuple(k)
        need(type(k) in (tuple,str,int) and k in keys and k not in d)
        d[k]=v
    need(set(d)==set(keys))
    return d
def band(x):
    need(type(x)==list and len(x)==2 and all(map(num,x)) and x[0]<=x[1])
    return x
def arms(rows):
    block=unpack(rows,GROUPS)
    out=[]
    for group in GROUPS:
        values=unpack(block[group],ARMS+PAIRED)
        result={}
        for k in ARMS+PAIRED:
            plus=group==SEEDS and k in PAIRED[:2]
            a=unpack(values[k],'point ci95'+(' ci9875 sign95 level_sensitive' if plus else ''))
            need(num(a['point']))
            obj=result[k]=dict(point=a['point'],ci95=band(a['ci95']))
            if plus:
                need(type(a['sign95'])==int and a['sign95'] in (-1,0,1) and type(a['level_sensitive'])==bool)
                obj.update(ci9875=band(a['ci9875']),level_sensitive=a['level_sensitive'])
        out.append(dict(seeds=group,values=result))
    return out
def ratios(rows):
    block=unpack(rows,RATIOS)
    out=[]
    for key in RATIOS:
        g=unpack(block[key],'per mean')
        per=unpack(g['per'],SEEDS)
        ret={}
        suppressed=False
        for seed in SEEDS:
            v=per[seed]
            need(type(v)==list)
            if len(v)==1:
                a=unpack(v,'used')
                need(type(a['used'])==int and 0<=a['used']<=4)
                ret[seed]=dict(used=a['used'])
                suppressed=True
                continue
            a=unpack(v,'n used empty point band undefined')
            need(all(type(a[k])==int for k in ('n','used','empty','undefined')))
            need(a['n']==5858 and 4<a['used']<=5858 and a['empty']==5858-a['used'])
            need(0<=a['undefined']<=20000 and (a['point'] is None or num(a['point'])))
            if a['band'] is not None:
                need(a['undefined']==0 and num(a['point']))
                band(a['band'])
            else:need(a['point'] is None or a['undefined']>0)
            suppressed=suppressed or a['point'] is None
            ret[seed]={k:a[k] for k in ('n','used','empty','point','band','undefined')}
        need(g['mean'] is None if suppressed else num(g['mean']))
        out.append(dict(method=key[0],placebo=key[1],per=ret,mean=g['mean']))
    return out
def transfer(rows):
    block=unpack(rows,PAIRS)
    out=[]
    for pair in PAIRS:
        both=block[pair]
        need(type(both)==list and len(both)==2)
        base=unpack(both[0],'m_mm n replaceable T1 T2 T3 T4')
        need(type(base['n'])==int and base['n']==5858)
        directions=(pair,pair[::-1])
        t=unpack(base['T3'],directions)
        for direction in directions:
            a=unpack(t[direction],(TRANSFER,DEST,'ratio'))
            b=unpack(a[TRANSFER],'n point main95 nominal9875 defined')
            need(type(b['n'])==int and b['n']==5858 and type(b['defined'])==int and b['defined']==2000)
            need(num(a[DEST]) and a[DEST]>0 and num(a['ratio']) and num(b['point']))
            out.append(dict(src=direction[0],dst=direction[1],destination_H=a[DEST],ratio=a['ratio'],
                transfer=dict(point=b['point'],main95=band(b['main95']),nominal9875=band(b['nominal9875']))))
    return out
def project(raw):
    x=unpack(raw,'core pairs ratios direction arms conditional archive gain20_mm gain21_tables')
    need(x['core']==CORE)
    return dict(arms=arms(x['arms']),ratios=ratios(x['ratios']),T3=transfer(x['pairs']))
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
    pids=set()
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
    pin=c['files']['CORE_PRIVATE.json']
    need(x['commit']==POOL and pin==CORE)
    sup=c['files']['SUPPLEMENT_PRIVATE.json']
    need(type(sup)==str and re.fullmatch('[0-9a-f]{64}',sup) and sup!=CORE)
    data=project(read(root/'private/SUPPLEMENT_PRIVATE.json',sup))
    return dict(run=R.name,downstream_release=False,**data,
                proof=dict(closed=CLOSED,recipient=REC,internal_wait=v['internal_wait'],internal=w['internal'],
                           exits=y['exits'],pool_commit=POOL,core=CORE,supplement=sup))
if __name__=='__main__':
    try:
        answer=json.dumps(collect(),sort_keys=True,allow_nan=False,separators=(',',':'))
    except BaseException:
        print('WF_SUPPLEMENT_HOLD')
        sys.exit(41)
    print('WF_SUPPLEMENT_INTERNAL',answer)
WF_SUPPLEMENT
