"""One original server-side supervisor per role, launched under the approved detached site parent.
No CLI, polling job, SSH connection or restart. Pin exchange finishes before the authorized source read."""
import json,os,resource,signal,time
import pair_admin,sealed,vault
from registry_ab import write_once,prior,folder
from profile13 import A,I,ROUTE,SEEDS,ident,need,pinned,spec
from dense_drive import bind
from operator_ab import entry

def supervise(role,release_pin,release,fd,plan,evidence,pair,prebind):
    need(role in (A,I) and release['role']==role and ident(release)==release_pin)
    need(release['local_evidence']==ident(evidence) and release['plan']==ident(plan)==pair['plans'][role])
    need(release['pair_pin']==ident(pair) and pair['route']==ROUTE and pair['timeout']==release['timeout'])
    need(release['pairs']==pair['pairs']==plan['pair'] and evidence['journal']==folder(fd))
    need(evidence['paired_plans']==pair['plans'] and pair['commands'][role]==release['command'])
    need(resource.getrlimit(resource.RLIMIT_CORE)[0]==0 and os.isatty(0) is False)
    need(signal.getsignal(signal.SIGALRM)==signal.SIG_DFL and signal.getitimer(signal.ITIMER_REAL)==(0,0))
    end=release['expiry']
    need(0<end-time.time()<=86400)
    bind(plan,release)
    prefix='DenseTNT-LAB-'+role
    write_once(fd,prefix+'-start',dict(plan=ident(plan),pair=ident(pair),supervisor=os.getpid(),start=time.time_ns()))
    offers={k:sealed.Offer(spec(v,int(k),pair['timeout']),role==A) for k,v in pair['pairs'].items()}
    here={k:v.public for k,v in offers.items()}
    write_once(fd,prefix+'-public',here)
    # Existing authenticated original controller binds these exact public records
    # to the two original host and command receipts before either child is released.
    public=prebind(role,ident(pair),here,min(end,evidence['issue_by']))
    pair_admin.check_public(pair,public)
    need(public[role]==here and time.time()<min(end,evidence['issue_by']))
    write_once(fd,prefix+'-paired',public)
    # All work from this point, including peer ACK and final close, is server-only.
    peer=I if role==A else A
    rd,wr=os.pipe()
    child=os.fork()
    if child==0:
        os.close(rd)
        try:
            signal.setitimer(signal.ITIMER_REAL,max(.001,end-time.time()))
            state={k:(o,public[peer][k]) for k,o in offers.items()}
            res=entry(role,release_pin,release,fd,plan,evidence,admin=state)
            b=sealed.wire(res)
            need(0<len(b)<4096 and os.write(wr,b)==len(b))
            os.close(wr)
        except BaseException as exc:
            write_once(fd,prefix+'-failure',dict(kind=type(exc).__name__,when=time.time_ns()))
            os._exit(1)
        os._exit(0)
    os.close(wr)
    offers.clear()
    pid,status=os.waitpid(child,0)
    rc=os.waitstatus_to_exitcode(status)
    data=os.read(rd,4096)
    eof=os.read(rd,1)==b''
    os.close(rd)
    record=dict(supervisor=os.getpid(),child=pid,child_exit=rc,eof=eof,pair=ident(pair),
                public=ident(public),when=time.time_ns(),hold=True,result=None)
    try:
        need(pid==child and rc==0 and eof and time.time()<end)
        result=json.loads(data)
        need(sealed.wire(result)==data and result['plan']==ident(plan) and result['role']==role)
        for s in SEEDS:need(result['transport'][str(s)]==prior(fd,prefix+'-'+str(s)))
        record.update(result=result,hold=False)
    finally:
        write_once(fd,prefix+'-end',record)
    return ident(record)
