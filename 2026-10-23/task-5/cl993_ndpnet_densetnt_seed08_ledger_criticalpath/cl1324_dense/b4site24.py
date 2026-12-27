"""241-only B4 extension. Activate only on the accepted, double-signed B3 receipt.
Requires original grant + independent local binding. No label provider or private link."""
import sys,os,hashlib,time,json,socket
from pathlib import Path
J=Path('/home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB')
sys.path[:0]=[str(J),str(J/'code')]
import AB_inputs22 as inputs,site22 as site,parent14,binding14 as hand,registry_ab as reg
from registry_ab import prior,write_once,folder,I,B
from profile13 import need,ident,pinned
from bridge.transfer import sha
from capacity_ab import current
def prepare(fd,accepted_pin,review,permit,issue_by,expiry):
    site.local_role(B)
    for h in (accepted_pin,review,permit):pinned(h)
    need(time.time()<issue_by<expiry<=time.time()+86400)
    need(os.environ['TMUX'] and os.environ['TMUX_PANE'])
    need(not any(n.startswith(hand.prefix(B)) or n=='DenseTNT-CL1312-B4' for n in os.listdir(fd)))
    acc,intakes,basis=site.intake_basis(str(J),folder(fd),accepted_pin)
    d=prior(fd,hand.prefix(I)+'dossier')
    need(ident(d)==prior(fd,hand.prefix(I)+'parent')['pin'])
    p=d['plan']
    need(ident(p)==acc['summary']['intake_plan'] and ident(d['evidence'])==d['release']['local_evidence'])
    need(ident(prior(fd,hand.prefix(I)+'exit'))==acc['summary']['intake_outer'])
    need(prior(fd,hand.prefix(I)+'outer20')['hold'] is False)
    l=site.materialize((J/'AB.sha256').read_bytes(),B,str(J/'code'),str(J))
    runtime={n:dict(path=str(q),sha256=sha(q.read_bytes())) for n in ('json','socket','hashlib')
             for q in (Path(sys.modules[n].__file__).resolve(strict=True),)}
    py=sha(Path(sys.executable).resolve(strict=True).read_bytes())
    p0=ident([accepted_pin,permit,B,issue_by,expiry,folder(fd)])
    h=ident([py,runtime,l['files'],review])
    rows=current()
    need(len(rows)==1 and rows[0]['site_criterion'] and rows[0]['free_inodes']>10000 and rows[0]['available']>=30000000000)
    obs=dict(prior=p0,runtime=h,authority=permit,review=review,site=rows,command=l['command'],parent=l['parent_command'])
    write_once(fd,'B4-observation24',obs)
    approved={k:p[k] for k in ('host_identity','B1_closes','B2_close_admin','same_build','original_retained')}
    approved.update(intakes=intakes,review=review,authority=permit,attempt='DenseTNT-CL1312-B4',
                    scope='unlabelled-inputs-only',evidence=ident(obs),environment=h,chain=ident([accepted_pin,p['chain'],review]))
    e=dict(journal=folder(fd),registry_parent_stat=folder(fd),runtime_files=runtime,python_sha=py,prior='unspent',
           prior_receipt=p0,loaded_receipt=h,no_retry=True,issue_by=issue_by,closes=d['evidence']['closes'],
           CL1205_retained=d['evidence']['CL1205_retained'],originals_retained=d['evidence']['originals_retained'])
    plan=inputs.plan(l,approved,e['closes'],accepted=acc,reference=basis)
    release=dict(expiry=expiry,provider_absent=True,verified_host=p['host_identity'],original_records={p0:ident(plan),h:ident(runtime)})
    st=dict(session=os.environ['TMUX_PANE'],detached=True,original_register=True,site_pass=True,
            hold=False,valid_through=expiry,accepted_pin=accepted_pin)
    z=inputs.draft(l,plan,st,e,release,accepted=acc,reference=basis)
    parent14.admit(fd,B,z)
    write_once(fd,'B4-draft24',z)
    return dict(accepted=accepted_pin,plan=ident(plan),dossier=ident(z),release=z['release_pin'],command=l['command'],
                parent=l['parent_command'],review=review,authority=permit,issue_by=issue_by,expiry=expiry)
def issue(fd,authenticated):
    z=prior(fd,'B4-draft24')
    need(ident(z)==authenticated['dossier'] and ident(z['plan'])==authenticated['plan'])
    need(z['accept_pin']==authenticated['accepted'] and z['plan']['authority']==authenticated['authority'])
    x=site.run_once((J/'AB.sha256').read_bytes(),str(J),z,authenticated['dossier'],authenticated['release'])
    need(x['rc']==0 and x['hold'] is False and prior(fd,hand.prefix(B)+'outer20')['rc']==0)
    write_once(fd,'B4-accepted24',dict(exit=ident(x),close=x['result'],accepted=z['accept_pin']))
