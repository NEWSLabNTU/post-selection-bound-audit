"""241-only CPU handler. The original authenticated event embeds no decision
in this file. It runs this file as __main__ in a dedicated isolated process
and calls consume once, holding the independent physical scheduling lease.
No standalone trigger, CLI grant, reuse of registration, or automatic retry.
"""
from pathlib import Path
import json,hashlib,os,sys,time,types,stat
BASE=Path('/home/thsxw/WF_CPU_CALLBACK27')
REC='daf9396f6141134b5a74795f5c02eb495b3288c6c518def28e727e551018f35d'
def need(x):
    if not x:raise ValueError('hold')
def consume(approved,authority,proofs,scope):
    # approved is the independently authenticated event envelope in memory.
    # The sole late-bound field is this real child's registration digest.
    need(__name__=='__main__' and Path(__file__)==BASE/'handler27.py' and sys.argv==[__file__])
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(os.getuid()==os.geteuid()==1000090 and BASE.resolve()==BASE)
    need(BASE.stat().st_uid==1000090 and stat.S_IMODE(BASE.stat().st_mode)==0o700)
    p=BASE/'receive27.py'
    raw=p.read_bytes()
    need(hashlib.sha256(raw).hexdigest()==REC)
    r=types.ModuleType('receiver27')
    r.__file__=str(p)
    exec(compile(raw,str(p),'exec'),r.__dict__)
    handler=approved['handler']
    r.read(Path(__file__),handler)
    r.read(p,REC)
    m=r.parsed(r.BASE/'MANIFEST.json',r.MAN)
    for name,pin in m.items():r.read(r.BASE/name,pin)
    prep=r.parsed(r.STATE/'prepared.json',r.PREP)
    need(prep['issued'] is False and prep['manifest']==r.MAN)
    d=json.loads(authority)
    need('registration' not in d and r.wire(d)==authority and r.sha(authority)==approved['template'])
    need(d['summary_use']==approved['aggregate']==r.sha(scope))
    need(d['proofs']=={k:r.sha(v) for k,v in proofs.items()} and d['proofs']['first_read']==approved['first_read'])
    need(d['decision']=='APPROVED_ONCE' and d['manifest']==r.MAN and d['prepared']==r.PREP and d['run']==r.RUN)
    need(d['exclusive'] is True and d['pc_disabled'] is True and d['downstream_release'] is False)
    need(d['from_ns']<=time.time_ns()<d['until_ns']<=json.loads(scope)['expiry_ns'])
    need(approved['disposition']=='BIND_ONE_LIVE_CPU_CHILD' and approved['lease']==r.sha(proofs['slot']))
    need(approved['O_final']==r.sha(proofs['final_admin']) and d['settled']['verified_final']==approved['O_final'])
    need(json.loads(scope)['first_read']==approved['first_read'])
    # Validate the original server state, lease and process independently before
    # registration, then again inside the original consume chain after binding.
    need(not any(k.split('.')[0] in ('wf24','wf16') for k in sys.modules))
    need(len(list(Path('/proc/self/task').iterdir()))==1)
    os.umask(0o077)
    import resource
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    pre=os.fork()
    if pre==0:
        try:
            sys.path.insert(0,str(r.BASE))
            from wf24 import site24 as t
            from wf24.control24 import First
            t.runtime()
            t.vacant([r.STATE/x for x in ('CPU.registration.json','CPU.event','CPU.HOLD','CPU.claim','CPU.parent27','CPU.exit27','CPU.accept27','CPU.recipient27')])
            x=First('CPU',r.MAN,r.PREP,authority,proofs,approved['template'])
            x.hand=json.loads(t.pinned(r.HOME/'WF_CL1324/state/O.handover.json',d['handover']))
            need(x.hand['received']==d['receipt'] and x.hand['downstream_release'] is False)
            x.settled()
            t.pinned(t.LOCK,x.hand['lock'])
            x.m_admin=t.layout()['admin/ADMIN39.tsv']
            t.c.check_packet(x,proofs['grant'],t.pinned(t.s.BOX/'received.json',d['receipt']),d['numbers'])
            need(x.site['runtime']==prep['site']['runtime'])
        except BaseException:os._exit(46)
        os._exit(0)
    need(os.waitpid(pre,0)==(pre,0))
    def authorize(pid,reg,facts):
        sys.path.insert(0,str(r.BASE))
        from wf24 import site24 as t
        proc=Path('/proc')/str(pid)
        ticks=(proc/'stat').read_bytes().rsplit(b')',1)[1].split()
        need(int(ticks[1])==os.getpid() and int(ticks[19])==facts['starttick'])
        need(facts['boot']==prep['site']['runtime']['boot'] and facts['handler']==__file__)
        need(facts['argv']==r.sha((proc/'cmdline').read_bytes())==r.sha(Path('/proc/self/cmdline').read_bytes()))
        need(facts['manifest']==r.MAN and facts['prepared']==r.PREP and facts['role']=='CPU')
        t.budget(t.resources(),d['budget'],'CPU')
        need(time.time_ns()+d['budget']['seconds']*10**9<d['until_ns'])
        signed=r.wire(dict(d,registration=reg))
        return signed,r.sha(signed),proofs
    return r.on_owned_event(handler,REC,authorize,scope,approved['aggregate'])
