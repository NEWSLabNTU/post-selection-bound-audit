"""Terminal-only 139 administrative projection. No launcher, window, private table or original recheck."""
import os,sys,stat,socket
from pathlib import Path
import hashlib,json,math,re
from collections import Counter

KEYS=('winner','ordered','all64')
N=3150786
W=5858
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


enc=canonical
HOME=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/r2fdiag/h')
RUN='MT139-CL1311-08-a01'
NEXT=HOME/RUN
PRIOR=HOME/'MT139-CL1311-07-a01'
BASE=HOME/(PRIOR.name+'.CL1330_08')
ORIG={'07':('893fd3e90d9a40c0794592210a064f0ef6ab9fc4433af9fae6404ee7a6153002',)}
PACKAGE='88a9787ad7097f16925a25428807fdef3f2a555b0606aab0d10d0580a5cf6264'
START='00cf44680e7aad7392b4306cdd644b078ca291e0f4a6a1ea16cc4734e1d84ea4'
ISSUE='5eb0481c4750240b217f35dec5c28525f1a71a8dc0a41ef250fbbe53444fcb00'
REL='12095d5e6c99be7a8c333ab9a05a65d47893c2b4b7067d0cc1a7d57660ceadb1'
def validate_close(z):
    need(z['start']==START and z['status']=='ADMIN_CLOSED' and z['scientific_release'] is False)
    x=z['exception']
    need(x['production_only'] is True and x['science07']=='NOT_ACCEPTED' and x['common']=='UNRESOLVED')
    need(x['closed']==ORIG['07'][-1] and x['C_exit']==1 and x['C_end']=='UNKNOWN')
    arms=z['arms']
    need(set(arms)=={'formal','certificate'})
    for role,a in arms.items():
        need(a['counts']==[5858,3150786] and digest(a['runtime_end']))
        need(set(a['pins'])=={'RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json'})
        need(all(digest(h) for h in a['pins'].values()))
        p,q=a['stages']
        need(p['pid']!=q['pid'] and q['pins']==a['pins'] and p['pins']=={k:h for k,h in a['pins'].items() if k!='READBACK.json'})
        for e,phase in [(p,'produce'),(q,'original_readback')]:
            need(e['stage']==role+'_'+phase and type(e['rc']) is int and e['rc']==0 and e['runtime_end']==a['runtime_end'])
    need(arms['formal']['runtime_end']==arms['certificate']['runtime_end'])
    need(sha(enc(arms['formal']))=='d9d91d6ad7c9dbea0cd35946032c472df1d4e2ddc013c2558f3a9202b0687dd6')


COLUMNS='n winner ordered all64 flips reorder sets winner_same ordered_same all64_same_order all64_same_set all64_flip all64_order all64_set'.split()
KEY_COUNTS='windows replaceable_windows actions unique_max_actions outside S0_outside S0_replaceable_outside outside_unique_max'.split()
def project(c,z):
    d=z['diagnostics'];m=d['summary']
    validate_summary(m,d['union'])
    need(digest(d['ordered_window_hashes']) and z['census_sha']==sha(enc(c)))
    need(c['columns']==COLUMNS and c['windows']==W and c['actions']==N)
    for k in KEY_COUNTS:need(type(c[k]) is int and 0<=c[k]<=N)
    need(c['replaceable_windows']==3247 and c['S0_outside']<=min(W,c['outside']))
    need(c['outside_unique_max']<=min(c['outside'],c['unique_max_actions']))
    need(c['hold_N4'] is False and c['S0_replaceable_outside']==c['outside_unique_max']==0)
    rows=c['counts']
    pos=['position.'+str(i) for i in range(128)]
    need(set(rows)=={'all','segment.unknown','full','tail',*pos})
    for v in rows.values():
        need(type(v) is list and len(v)==14 and all(type(i) is int and 0<=i<=v[0] for i in v))
        n,u,o,w,f,j,k,un,on,wn,ws,wf,wj,wk=v
        need(0<=u-un<=f and 0<=o-on<=j and k<=j and w==wn+wj==ws+wk and wk<=wj<=j and wf<=min(f,w))
    a=rows['all']
    need(a[:7]==[N]+[m[k][3] for k in KEYS]+[m[k+'_changes'] for k in ('winner','order','set')])
    need(a==rows['segment.unknown'])
    for keys in (pos,['full','tail']):
        need([sum(rows[k][i] for k in keys) for i in range(14)]==a)
    gaps=c['gap_F_C_maxdiff']
    need(len(gaps)==a[4])
    for x,y,b in gaps:need(all(finite(i) for i in (x,y,b)) and max(x,y)<=2*b)
    # No action identifiers or per-action gap vectors in the capture.
    arms={k:dict(receipt=sha(enc(v)),pins=v['pins'],runtime=v['runtime_end'],exits=[q['rc'] for q in v['stages']])
          for k,v in z['arms'].items()}
    return dict(run=RUN,state='ADMIN_CLOSED',release=False,exit=0,start=START,closed=sha(enc(z)),
        package=PACKAGE,release_sha=REL,issue=ISSUE,prior07=ORIG['07'][-1],prior07_C_exit=1,prior07_C_end='UNKNOWN',
        common='UNRESOLVED',science07='NOT_ACCEPTED',production_only=True,arms=arms,
        ordered=d['ordered_window_hashes'],summary=m,union=d['union'],masks=None,census_sha=z['census_sha'],
        census={k:c[k] for k in KEY_COUNTS+['hold_N4']},columns=COLUMNS,counts=rows,gap_count=len(gaps),
        gap_max=[max(v) for v in zip(*gaps)] if gaps else None,gap_bound_checked=True)

def capture():
    need(socket.gethostname()=='newslab-server139' and os.getuid()==os.geteuid()==1000090)
    def guards():
        for d in (NEXT,BASE,BASE/'reserved',BASE/'journal',PRIOR,HOME/(PRIOR.name+'.CL1330_07B'),HOME/'MT_CL1330_07B',
                  HOME/(PRIOR.name+'.CL1324'),HOME/(PRIOR.name+'.CL1324/reserved'),HOME/(PRIOR.name+'.CL1330')):
            need(d.resolve(strict=True)==d and d.is_dir() and not os.path.lexists(d/'COMMON_STOP'))
            if d not in (PRIOR,HOME/(PRIOR.name+'.CL1324/reserved'),HOME/(PRIOR.name+'.CL1330')):
                need(not os.path.lexists(d/'HOLD'))
    def stamp(s):return s.st_dev,s.st_ino,s.st_uid,s.st_mode,s.st_nlink,s.st_size,s.st_mtime_ns,s.st_ctime_ns
    seen={}
    def raw(p,pin=None):
        need(p not in seen and p.resolve(strict=True)==p)
        s=p.lstat()
        need(s.st_uid==1000090 and stat.S_ISREG(s.st_mode) and not s.st_mode&0o022 and s.st_size<64*2**20)
        with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
            need(stamp(s)==stamp(os.fstat(f.fileno())))
            b=f.read()
            need(len(b)==s.st_size and stamp(s)==stamp(os.fstat(f.fileno())))
        if pin is not None:need(sha(b)==pin)
        seen[p]=stamp(s)
        return b
    def obj(p,pin=None):
        b=raw(p,pin);x=json.loads(b);need(enc(x)==b);return x
    guards()
    need(raw(NEXT/'EXIT')==b'0\n')
    raw(BASE/'reserved/issue08.once',ISSUE)
    raw(NEXT/'code/PACKAGE.sha256',PACKAGE)
    rel=obj(NEXT/'release.json',REL);start=obj(NEXT/'START.json',START)
    need(start['release']==rel and start['package']==PACKAGE and start['run']==RUN)
    box=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/r2fdiag/wd/thsxw')/RUN
    need(start['site']['plan']['paths']==dict(hot=str(box/'hot'),cold=str(box/'cold'),audit=str(NEXT/'audit')))
    z=obj(NEXT/'CLOSED.json');validate_close(z)
    need(z['exception']==rel['exception'] and z['end']>start['time_ns'])
    for role,arm in z['arms'].items():
        need(obj(NEXT/(role+'.json'))==arm)
        for e in arm['stages']:
            name=e['stage']
            need(obj(NEXT/(name+'.exit'))=={k:e[k] for k in ('stage','pid','rc','begin','end','log')})
            need(obj(NEXT/(name+'.pid'))==e['pid'])
    c=obj(NEXT/'audit/census08.json',z['census_sha'])
    result=project(c,z)
    guards()
    need(all(stamp(p.lstat())==v and p.resolve(strict=True)==p for p,v in seen.items()))
    return result
if __name__=='__main__':
    try:out=enc(capture())
    except BaseException:
        print('STOP');sys.exit(1)
    sys.stdout.buffer.write(out)
