"""08B. One CPU-only acceptance of the 08 pair after a stop at the last card check alone. No CLI: see entry08.py.
Reads receipts, the two indices, 5,858 window diagnostics, comparison and census. Never a shard, a label, a model or a card.
The original folder is never written and no CLOSED.json is made. The original exit 1 and its mark stay and are repeated here.
"""
import os,stat,json,re,subprocess,time
import classify08 as K
import capture08 as cap
import terminal07
from classify08 import HOME,TOP,CODE,BASE,RUN,START,PACKAGE,STAGES,UID,need,sha,enc,stamp
from pair139 import FILES
from placement import Layout
from reconcile import reconcile
from pathlib import Path
OUT=HOME/(RUN+'.CL1330_08B')
JOB=HOME/'MT_CL1330_08B'
BOX=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/r2fdiag/wd/thsxw')/RUN
SCOPE='08B_SUPPLEMENT_ONLY'
KEYS={'attempt','run','scope','verdict','request','ruling','implementation','independent_review','classified','original'}
ORIGINAL=dict(START=START,HOLD=sha(K.HOLD),EXIT=sha(b'1\n'))
def digest(h):return type(h) is str and re.fullmatch('[0-9a-f]{64}',h) is not None
def validate(a,approved):
    need(sha(enc(a))==approved and set(a)==KEYS)
    need(a['attempt']=='08B' and a['run']==RUN and a['scope']==SCOPE and a['verdict']=='PASS' and a['original']==ORIGINAL)
    need(all(digest(a[k]) for k in ('request','ruling','implementation','independent_review','classified')))
    need(len({a[k] for k in ('request','ruling','implementation','independent_review')})==4)
def save(name,raw):
    with (OUT/name).open('xb') as f:
        need(f.write(raw)==len(raw));f.flush();os.fchmod(f.fileno(),0o400);os.fsync(f.fileno())
    fd=os.open(OUT,os.O_DIRECTORY|os.O_RDONLY)
    try:os.fsync(fd)
    finally:os.close(fd)
    return sha(raw)
def reading():
    """After the fact. Shown next to the result, never a proof of what the original check saw."""
    try:
        row=subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-gpu=uuid,driver_version,memory.free',
            '--format=csv,noheader,nounits'],text=True,timeout=15,env={'PATH':'/usr/bin:/bin','LC_ALL':'C'})
        uid,driver,free=map(str.strip,row.split(','))
        ram=next(int(l.split()[1])*1024 for l in (K.PROC/'meminfo').read_text().splitlines() if l.startswith('MemAvailable:'))
        return dict(gpu=uid,driver=driver,free_mib=int(free),available_bytes=ram,time_ns=time.time_ns(),proof_of_cause=False)
    except Exception:return None
def recover(authority,approved):
    validate(authority,approved)
    seen=K.classify()
    # Nothing has been written up to here. A row other than the one approved spends nothing.
    if seen['row']!='RESOURCE_MARGIN' or sha(enc(seen))!=authority['classified']:return None,seen['row']
    os.umask(0o077)
    OUT.mkdir(mode=0o700)
    phase='reserve'
    try:
        save('START',enc(authority))
        stamps={}
        def get(p,pin=None):
            need(p not in stamps)
            b=K.read(p,pin);stamps[p]=stamp(p.lstat())
            return b
        def obj(p,pin=None):
            b=get(p,pin);v=json.loads(b);need(enc(v)==b);return v
        phase='original'
        after=reading()
        stop=K.TOP/'HOLD'
        get(stop,ORIGINAL['HOLD']);get(TOP/'EXIT',ORIGINAL['EXIT']);get(TOP/'parent.log',seen['log_sha'])
        limit=stop.lstat().st_ctime_ns
        rel=obj(TOP/'release.json',cap.REL);start=obj(TOP/'START.json',START)
        get(BASE/'reserved/issue08.once',cap.ISSUE)
        need(start['run']==RUN and start['package']==PACKAGE and start['release']==rel and start['parent']==K.PARENT)
        need(start['site']['plan']['paths']==dict(hot=str(BOX/'hot'),cold=str(BOX/'cold'),audit=str(TOP/'audit')))
        pins={n:h for h,n in (l.split('  ') for l in get(CODE/'PACKAGE.sha256',PACKAGE).decode().splitlines())}
        need({p.name for p in CODE.iterdir()}==set(pins)|{'PACKAGE.sha256'})
        for n,h in pins.items():get(CODE/n,h)
        terminal07.released(rel,PACKAGE)
        phase='receipts'
        root=Layout(start['site']['plan']['paths'])
        arms={r:obj(TOP/(r+'.json')) for r in ('formal','certificate')}
        view=dict(start=START,status='ADMIN_CLOSED',scientific_release=False,exception=rel['exception'],arms=arms)
        # In memory only: the closing rules of the original receiver, applied to the two arm receipts.
        cap.validate_close(view)
        for role,a in arms.items():
            for e in a['stages']:
                n=e['stage'];task=dict(parent=K.PARENT,stage=n,start=START)
                need(obj(TOP/(n+'.exit'))=={k:e[k] for k in ('stage','pid','rc','begin','end','log')})
                need(obj(TOP/(n+'.pid'))==e['pid'] and obj(TOP/(n+'.task'))==task)
                need(obj(TOP/(n+'.done'))==dict(task=task,pid=e['pid'],pins=e['pins'],environment=e['environment'],runtime_end=e['runtime_end']))
                need(e['environment']==start['site']['build'])
                log=get(TOP/(n+'.log'),e['log'])
                if n.endswith('_original_readback'):
                    need([l for l in log.splitlines() if b'READBACK_PASS' in l]==[f'READBACK_PASS {role} 5858 3150786'.encode()])
            for n in FILES:get(root/role/n,a['pins'][n])
            get(root/role/'RUNTIME_END.json',a['runtime_end'])
        need(arms['certificate']['stages'][0]['pid']==K.WORKER)
        phase='reconcile'
        def sweep():return {e.name:stamp(e.stat(follow_symlinks=False)) for e in os.scandir(root/'diagnostics')}
        before=sweep()
        get(root/'comparison.json')
        again=reconcile(root)
        need(sweep()==before and len(before)==5858)
        phase='census'
        census=obj(TOP/'audit/census08.json')
        view.update(diagnostics=again,census_sha=sha(enc(census)))
        p=cap.project(census,view)
        phase='seal'
        # Everything the original accepted was last changed before it stopped, and nothing moved while it was read.
        own={stop,TOP/'EXIT',TOP/'parent.log'}
        need(all(s[-1]<=limit for f,s in stamps.items() if f not in own) and all(s[-1]<=limit for s in before.values()))
        need(all(f.resolve(strict=True)==f and stamp(f.lstat())==s for f,s in stamps.items()))
        need(K.classify()==seen and not os.path.lexists(OUT/'COMMON_STOP') and not os.path.lexists(JOB/'COMMON_STOP'))
        z=dict(attempt='08B',run=RUN,authority=approved,start=START,package=PACKAGE,release_sha=cap.REL,issue=cap.ISSUE,
            original=dict(exit=1,closed=False,exit_sha=seen['exit_sha'],hold_sha=seen['hold_sha'],log_sha=seen['log_sha'],
                          frames=seen['frames'],error=seen['error'],cause='RESOURCE_MARGIN_GPU_OR_RAM_NOT_SEPARATED'),
            reading_after=after,scientific_release=False,release=False,end=time.time_ns(),
            **{k:p[k] for k in ('prior07','prior07_C_exit','prior07_C_end','common','science07','production_only','arms',
                'ordered','summary','union','census_sha','census','columns','counts','gap_count','gap_max','gap_bound_checked')})
        return save('SUPPLEMENT',enc(z)),seen['row']
    except BaseException as exc:
        trace=[];tb=exc.__traceback__
        while tb is not None:
            trace.append([Path(tb.tb_frame.f_code.co_filename).name,tb.tb_lineno]);tb=tb.tb_next
        save('HOLD',enc(dict(phase=phase,category=type(exc).__name__,trace=trace[-6:],release=False)))
        raise RuntimeError('08B held') from None
