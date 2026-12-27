"""Run only within the existing authenticated original parent.
No host selection, key management, ticket creation, scientific inputs or standalone start."""
import os,sys,time
from relay import Stream
from profile13 import PROFILE,ROUTE,A,I,need,pinned,ident
from pair_admin import coordinate,reconcile

def endpoint(role,release_pin,release,journal_fd,plan,evidence):
    import signal,operator_ab
    need(role in (A,I) and role==plan['stage']==release['role'])
    end=release['expiry']
    need(0<end-time.time()<=4*86400)
    # Dedicated interpreter. Parent owns an independent outer deadline and raw exits.
    need(signal.getsignal(signal.SIGALRM)==signal.SIG_DFL and signal.getitimer(signal.ITIMER_REAL)==(0,0))
    signal.setitimer(signal.ITIMER_REAL,max(0.001,end-time.time()))
    io=Stream(sys.stdin.buffer,sys.stdout.buffer,end)
    result=operator_ab.entry(role,release_pin,release,journal_fd,plan,evidence,admin=io)
    io.send(result,8192,end)
    return ident(result)

def paired_close(processes,paired,paired_pin,root,journal,deadline):
    """Pinned parent passes the two actual subprocesses with reserved stdio and
    separately captured stderr. Record both outer exits on exceptions as well."""
    pinned(paired_pin)
    need(ident(paired)==paired_pin and paired['profile']==PROFILE and paired['route']==ROUTE)
    need(time.time()<deadline<=paired['expiry'] and set(processes)=={A,I})
    need(processes[A] is not processes[I])
    sessions={}
    for r,p in processes.items():
        need(p.poll() is None and ident(p.args)==paired['ssh_command_sha'][r])
        sessions[r]=Stream(p.stdout,p.stdin,deadline)
    transport=coordinate(sessions,paired,deadline)
    exits={}
    for r,p in processes.items():
        record=sessions[r].receive(8192,deadline)
        need(set(record)=={'role','plan','result','transport','acks'})
        need(record['plan']==paired['plans'][r] and record['role']==r and record['transport']==transport)
        pinned(record['result'])
        p.stdin.close()
        need(p.stdout.read(1)==b'')
        rc=p.wait(timeout=max(0.001,deadline-time.time()))
        need(rc==0 and time.time()<deadline)
        outer=ident(dict(parent=paired_pin,role=r,pid=p.pid,rc=rc,returned=record))
        exits[r]=dict(record,rc=rc,hold=False,outer_receipt=outer)
    return reconcile(transport,exits[A],exits[I],root,journal),exits
