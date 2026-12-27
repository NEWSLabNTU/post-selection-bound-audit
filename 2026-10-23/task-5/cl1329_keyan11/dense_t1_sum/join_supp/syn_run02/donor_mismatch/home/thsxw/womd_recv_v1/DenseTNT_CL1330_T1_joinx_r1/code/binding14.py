"""Private administrative functions under the original authenticated site operator.
No connection creation. No peer secret, product, journal grant or business data on PC."""
import os,time,stat
from registry_ab import A,I,B,prior,write_once,folder,steps
from profile13 import ident,need,pinned,ROUTE,SEEDS
import pair_admin

def prefix(role):
    need(role in (A,I,B))
    return 'DenseTNT-LAB-'+role+'-'

def snapshot(fd,r,pair):
    # Original authenticated operator reads the public part once the ready marker exists.
    t=prefix(r)
    s=prior(fd,t+'start')
    ready=prior(fd,t+'ready')
    h=prior(fd,t+'public')
    need(s['supervisor']==ready['pid'] and s['pair']==ident(pair)==ready['pair'])
    need(ready['command']==pair['commands'][r] and ready['public']==ident(h))
    need(s['plan']==pair['plans'][r] and ready['role']==r)
    return dict(ready=ready,public=h)

def join(pair,records,origin_pins):
    # origin_pins must be independently obtained on the original two authenticated sessions.
    need(pair['route']==ROUTE and set(origin_pins)==set(records)=={A,I})
    for r,x in records.items():
        need(ident(x)==origin_pins[r])
        d=x['ready']
        need((d['pair'],d['command'],d['role'])==(ident(pair),pair['commands'][r],r))
        need(d['pid']>0 and d['public']==ident(x['public']) and time.time()<d['by'])
    public={r:x['public'] for r,x in records.items()}
    pair_admin.check_public(pair,public)
    return dict(pair=ident(pair),public=public,records=origin_pins)

def publish(fd,role,pair,document,authenticated_pin):
    """Original admin session only, once for each end. Durable marker last."""
    need(role in (A,I) and ident(document)==authenticated_pin)
    need(ident(pair)==document['pair'] and set(document['records'])=={A,I})
    own=snapshot(fd,role,pair)
    need(document['records'][role]==ident(own) and time.time()<own['ready']['by'])
    need(document['public'][role]==own['public'])
    pair_admin.check_public(pair,document['public'])
    t=prefix(role)
    write_once(fd,t+'binding',document)
    write_once(fd,t+'pin',authenticated_pin)
    os.mkdir(t+'published',0o700,dir_fd=fd)
    os.fsync(fd)

def barrier(fd,r,pair,expiry):
    def receive(role,pin,here,by):
        need(role==r and ident(pair)==pin and time.time()<by<=expiry)
        t=prefix(r)
        write_once(fd,t+'ready',dict(pid=os.getpid(),role=r,pair=pin,command=pair['commands'][r],
                                     public=ident(here),by=by))
        # Bounded wait inside this same parent, no new service. No re-publication.
        until=time.monotonic()+(by-time.time())
        while time.monotonic()<until and time.time()<by:
            try:a=os.stat(t+'published',dir_fd=fd,follow_symlinks=False)
            except FileNotFoundError:
                time.sleep(0.25)
                continue
            need(stat.S_ISDIR(a.st_mode) and a.st_uid==os.getuid() and stat.S_IMODE(a.st_mode)==0o700)
            doc=prior(fd,t+'binding')
            need(ident(doc)==prior(fd,t+'pin') and doc['pair']==pin)
            need(doc['records'][r]==ident(snapshot(fd,r,pair)) and doc['public'][r]==here)
            return doc['public']
        raise TimeoutError('prebind')
    return receive

def journal(fd,r):
    j=os.open('DenseTNT-CL1312-'+r,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW,dir_fd=fd)
    try:
        identity=folder(j)
        need(set(os.listdir(j))=={'begin',*(str(s)+'-'+k for k,s in steps(r))})
        return identity
    finally:os.close(j)

def closed(fd,r,pair,outer):
    """Check the original detached command exit independently of inner wait status."""
    t=prefix(r)
    start=prior(fd,t+'parent')
    x=prior(fd,t+'exit')
    end=prior(fd,t+'end')
    need(outer['pid']==start['pid']==x['parent'] and outer['rc']==0 and outer['hold'] is False)
    need(outer['command']==start['command'] and outer['exit_pin']==ident(x))
    need(x['role']==r and x['pid']==end['supervisor'] and x['end_sha']==ident(end))
    need(x['rc']==0 and x['hold'] is False and end['hold'] is False)
    need(start['when']<=end['when']<=x['when']<=outer['when']<start['expiry']*10**9)
    need(x['journal']==journal(fd,r))
    need(not any(n in os.listdir(fd) for n in (t+'failure',t+'fault')))
    if r==B:
        need(end['result']==x['result'])
        pinned(x['result'])
        return x
    need(x['command']==pair['commands'][r] and end['pair']==ident(pair))
    need(end['child_exit']==0 and end['eof'] is True and end['public']==ident(prior(fd,t+'paired')))
    begin=prior(fd,t+'start')
    need(end['supervisor']==begin['supervisor'] and begin['pair']==ident(pair))
    need(0<outer['when']-begin['start']<=pair['timeout']*10**9)
    need(snapshot(fd,r,pair)['public']==prior(fd,t+'paired')[r])
    need(ident(prior(fd,t+'binding'))==prior(fd,t+'pin'))
    return dict(end=end,exit=x,public=prior(fd,t+'paired'),binding=prior(fd,t+'pin'),outer=ident(outer))

def accept_on_241(fd,pair,both,authenticated_pins,root):
    """After both detached exits. Reconcile administrative evidence only in 241 custody."""
    from bridge.controller import ROOT,root_identity
    from pathlib import Path
    need(set(both)==set(authenticated_pins)=={A,I})
    need({r:ident(x) for r,x in both.items()}==authenticated_pins)
    need(both[A]['binding']==both[I]['binding']==prior(fd,prefix(I)+'pin'))
    public=both[I]['public']
    need(both[A]['public']==public==prior(fd,prefix(I)+'paired'))
    need(both[I]['exit']==prior(fd,prefix(I)+'exit') and both[I]['end']==prior(fd,prefix(I)+'end'))
    need(root==root_identity(Path(ROOT)))
    j=journal(fd,I)
    summary,outer=pair_admin.reconcile(pair,public,{r:v['end'] for r,v in both.items()},
                                     {r:v['exit'] for r,v in both.items()},root,j)
    record=dict(pins=authenticated_pins,summary=summary,source=outer[A],intake=outer[I])
    write_once(fd,'DenseTNT-LAB-A-accepted',record)
    return ident(record)
