"""Original operator only, after a normal exit in the same authorised process.
No CLI, scanning, polling, new credential or input handle. Failure locks HP07.
All administrative bytes and identities stay in the original domain. Only
activation.origin_once's two unsigned projections can go to the signatories.
"""
from contextlib import ExitStack
from types import SimpleNamespace as NS
import os, socket, stat, io

MANIFEST='97a83f363c1da437aaebd9d3bb24176d0ff6218cc9963ea983d5a3d3c0503449'
SEEDS=('20261006','20261007','20261008')
OUTER=('start','bound','exit')+tuple(n for s in SEEDS for n in
        ('lease'+s,'claim'+s,'gpu'+s+'_0','gpu'+s+'_1'))
INNER=('first.fd','cpu.closed','admin.closed','pending.pc','H.events')+tuple(s+'.events' for s in SEEDS)


def need(x):
    if not x: raise ValueError('HP07 LOCK')


def metadata(st):
    return (st.st_dev,st.st_ino,st.st_size,st.st_ctime_ns,st.st_mtime_ns)


def collect(o):
    """Open only administrative files relative to the pinned directories once.
    No lookup of closed.json, manifest of real inputs, summary, index or env.
    """
    flags=os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC
    seen=set()
    with ExitStack() as stack:
        def directory(name,parent):
            d=os.open(name,flags|os.O_DIRECTORY,dir_fd=parent)
            stack.callback(os.close,d)
            st=os.fstat(d)
            need(st.st_uid==os.geteuid() and stat.S_IMODE(st.st_mode)==0o700)
            return d
        o.private(o.BASE)
        base=directory(o.BASE,None)
        run=directory(o.RUN,base)
        def one(d,name):
            top=d==base
            need(name in (OUTER if top else INNER))
            limit=16*1024**2 if name=='H.events' else 1024**2
            leaf=o.RUN+'.'+name if top else name
            fd=os.open(leaf,flags|os.O_NONBLOCK,dir_fd=d)
            try:
                st=os.fstat(fd)
                need(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==os.geteuid())
                need(stat.S_IMODE(st.st_mode)==(0o400 if top else 0o600))
                key=(st.st_dev,st.st_ino)
                need(key not in seen and 0<st.st_size<=limit)
                seen.add(key)
                with os.fdopen(fd,'rb',closefd=False) as f:
                    raw=f.read(st.st_size+1)
                need(len(raw)==st.st_size and metadata(os.fstat(fd))==metadata(st))
                need(metadata(os.stat(leaf,dir_fd=d,follow_symlinks=False))==metadata(st))
                return raw
            finally:
                os.close(fd)
        return {n:one(base,n) for n in OUTER},{n:one(run,n) for n in INNER}


def decode(o,b):
    value=o.decode(b)
    need(o.wire(value)==b)
    return value


def transitions(o,b):
    for line in io.BytesIO(b):
        yield decode(o,line)


def observation(o,verified,a,outer,inner):
    """In-process administrative provenance, not independent syscall auditing.
    Never certify an attempt from an empty journal or from expected counts.
    adapter.project then verifies every position, predecessor, time and closure.
    """
    need(set(outer)==set(OUTER) and set(inner)==set(INNER))
    events={name:decode(o,b) for name,b in outer.items()}
    need(events['start'][:4]==[o.RUN,MANIFEST,a,os.getpid()])
    run,parent,wrapper,rc,proof,stop=events['exit']
    need(run==o.RUN and type(rc) is int and rc==0)
    need(parent==events['bound'][3][0] and wrapper!=parent)
    pending=inner['pending.pc']
    need(o.sha(pending)==proof)
    cpu=decode(o,inner['cpu.closed'])
    first=decode(o,inner['first.fd'])
    admin=decode(o,inner['admin.closed'])
    need(first[:3]==[run,o.GRANT,events['bound'][3][1]] and len(first)==5)
    need(admin[:4]==[run,o.GRANT,first[3],cpu[0]] and len(admin)==6)
    need(decode(o,pending)[:5]==[run,o.GRANT,cpu[0],admin[4],'PENDING_PC'])
    kids=admin[5]
    need(set(kids)==set(SEEDS) and all(set(v)=={'process','exit','raw_wait','weight'}
                                      for v in kids.values()))
    denials=0
    repeats=0
    counters={}
    for key in ('H',*SEEDS):
        b=inner[key+'.events']
        seen=set()
        count=0
        for count,line in enumerate(io.BytesIO(b),1):
            t,pid,op,item,i,n,prev=decode(o,line)
            need(op in ('START','CONSUME','OK','CLOSED','STOP'))
            denials+=int(op=='STOP')
            if op=='CONSUME':
                repeats+=int((item,i) in seen)
                seen.add((item,i))
            if key=='H' and count==2:
                need((op,item,i,n)==('CONSUME','attributes',0,1))
                need(o.sha(line)==first[4])
        need(count==2+2*(24104 if key=='H' else 1))
        counters[key]=transitions(o,b)
    need(denials==repeats==0)
    result=dict(run=run,pid=parent,wrapper=wrapper,exit=rc,status='PENDING_PC',proof=proof)
    return NS(run=run,grant=o.GRANT,executor=verified.executor,events=events,
              first_open=first[3],closed_sha=admin[4],children=kids,cpu=cpu,
              pending=pending,result=result,counters=counters,signal=None,
              denials=denials,reopened=bool(repeats))


def origin(activation,o,adapter,initial,verified,archive,exchange):
    """Use the pinned CL1311 caller. The external original operator owns
    authentication, private isolation through exit and the original read-only scope.
    Do not supply a network payload or untrusted site as the verified object.
    """
    need(o.MANIFEST==initial.manifest==MANIFEST)
    adapter.source(o,verified)
    need(verified.executor==initial.original_holder)
    need(verified.state=='ACTIVE_ONCE' and verified.target=='241')
    for k in ('original_domain','bytes_decision','lifetime_decision'):
        o.digest(verified.evidence[k])
    need(verified.evidence['bytes_decision']==o.BYTES_DECISION)
    need(verified.evidence['lifetime_decision']==o.LIFETIME_DECISION)
    op=os.getpid()
    used=[]
    def linked(p,a):
        need(not used and p==initial.pc_prelog)
        used.append(a)
        return exchange(p,a)
    def observe():
        a,=used
        need(os.getpid()==op and os.geteuid()==os.getuid()==verified.uid)
        need(socket.gethostname()==verified.host)
        need(o.Path('/proc/sys/kernel/random/boot_id').read_text().strip()==verified.boot)
        obs=observation(o,verified,a,*collect(o))
        # The provenances below are limited to the authenticated operator's
        # original private administrative files. No independent PC signature.
        start,bound=obs.events['start'],obs.events['bound']
        o.digest(bound[3][3])
        need(start[0]==bound[0]==o.RUN and start[2]==bound[1]==a)
        need(initial.activation<start[4]<=bound[2]<=obs.first_open)
        need(obs.cpu[2]==o.TREE and len(obs.cpu[1])==3)
        for proc in obs.cpu[1]:
            need(proc['private_domain']==str(o.BASE/o.RUN))
            need(proc['loaded_tree']==o.TREE and proc['grant']==o.GRANT)
            need(all(proc[k]==getattr(verified,k) for k in ('host','uid','boot')))
        obs.original=start[3]==op
        obs.original_domain=obs.original and bound[3][0]==obs.result['pid']
        obs.authenticated=verified.authenticated is True and obs.original_domain
        return obs
    return activation.origin_once(o,adapter,initial,verified,archive,linked,observe)
