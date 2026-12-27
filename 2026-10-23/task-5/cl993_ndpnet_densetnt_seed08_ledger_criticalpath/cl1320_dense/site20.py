"""Local candidate. Original authenticated operators only, no standalone entry.
Verify this file, AB_inputs19_r2 and the closed AB tree BEFORE import, outside AB.
Use a fresh isolated process under the role interpreter in the authorized detached
session. No signer, issuer, shell, environment discovery, retry, or data access.
Only public snapshots and authenticated administrative receipts may cross custody.
"""
import os, time, subprocess, sys, resource, pwd, socket, json
from pathlib import Path
from contextlib import contextmanager
import AB_inputs19_r2 as inputs
import parent14 as parent
import binding14 as hand
from registry_ab import A,I,B,prior,write_once,folder
from profile13 import ident,need,pinned,SEEDS
from bridge.controller import ROOT,root_identity
from bridge.origin import canonical
from bridge.transfer import sha,private_root,source_identity,ACT,B1,INDEX,WEIGHTS,START_B1
from entry_ab import HOSTS

INPUT_PIN='1a9140b52bc147f1d99b66e8d879b9750ad9a219143d504c47bd166385dc43c4'
# CL1257 241 #9375 stdout.txt lines 5-7,12-14,19-21,72. Order/folds only.
ORDER='8904d9e76b64dd2b2ff4670f7d1e4179c42ef1b40dd2efecb3276e5805e6374f'
FOLDS='877b21fb7f5ebde8618e232bfbafcbabe9c832fac7c59075fea307a67ad1a6d4'

def local_role(r):
    need(r in (A,I,B) and sys.flags.isolated and sys.dont_write_bytecode and __debug__)
    need(socket.gethostname()==HOSTS[r] and pwd.getpwuid(os.getuid()).pw_name=='thsxw')
    need(sys.executable==parent.PY[r] and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    need(resource.getrlimit(resource.RLIMIT_CORE)[0]==0)
    need(sha(Path(inputs.__file__).read_bytes())==INPUT_PIN)

def materialize(manifest,r,code_root,journal):
    """Return exact argv vectors and hashes, without creating the command or any files."""
    spec=inputs.layout(manifest,r,code_root,journal)
    need(spec['root']==str(parent.HERE))
    for name,h in spec['files'].items():
        path=Path(name)
        need(path.resolve(strict=True)==path and sha(path.read_bytes())==h)
    need(all(not p.is_symlink() and (p.is_dir() or str(p) in spec['files'])
             for p in parent.HERE.rglob('*')))
    return spec

def anchor_pin(g,ticket_bytes,results,verified):
    """118 only. Project authenticated B1 close fields in memory, never open window files.
    results are the already reconciled per-lane result objects for this seed.
    verified is independent admission evidence, not generated from these arguments.
    """
    local_role(A)
    need(sha(ticket_bytes)==g['ticket'])
    ticket=json.loads(ticket_bytes)
    s=g['seed']
    need(s in SEEDS and g['start']==START_B1 and g['ticket']==verified['ticket'])
    need(g['complete']==verified['complete'] and g['outer_exit']==sha(b'0\n'))
    need(ticket['id']==g['attempt'] and ticket['manifest']==B1 and ticket['wave']==list(SEEDS))
    need(tuple(g['devices'])==tuple(verified['devices']) and len(set(g['devices']))==2)
    need(ident(g)==verified['origin'] and g['build']==verified['B1_build']==verified['B2_build'])
    need(set(results)=={0,1,2})
    a={k:g[k] for k in ('seed','attempt','complete','ticket','environment','build','transfer_grant','transfer_code')}
    a.update({k:ticket[k] for k in ('assignment','roots','wave','budgets','used')})
    lane={}
    for j,row in results.items():
        need(row['seed']==s and row['meta']['ticket']==g['ticket'])
        name=f'{s}.{j}'
        need(sha(canonical(row))==verified['results'][name])
        if j!=2:
            need(sha(canonical(row['build']))==g['build'])
            need(row['meta']['card']==g['devices'][j] and row['output']['assignment']==a['assignment'])
            lane[g['devices'][j]]=row['output']['receipts']
            pinned(lane[g['devices'][j]])
    a.update(checkpoint_sha256=WEIGHTS[s],manifest=B1,native=INDEX,actions=ACT,lane_sha=lane,
             close_result=verified['results'][f'{s}.2'],close=results[2]['output'])
    source_identity(a,s)
    return ident(a)

@contextmanager
def journal(path,identity):
    p=Path(path)
    need(p.is_absolute() and str(p)==path and p.resolve(strict=True)==p)
    fd=os.open(p,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        need(folder(fd)==identity and os.path.samestat(p.stat(),os.fstat(fd)))
        yield fd
    finally:
        os.close(fd)

def run_once(manifest,path,d,dossier_pin,release_pin):
    """After both site clearances only. Pins from independent original authorization.
    One call per detached role. On any fault preserve state and hold, never re-enter.
    The peer admin sessions use hand.snapshot, hand.join and hand.publish during prebind.
    """
    r=d['plan']['stage']
    local_role(r)
    pinned(dossier_pin)
    pinned(release_pin)
    need(ident(d)==dossier_pin and ident(d['release'])==d['release_pin']==release_pin)
    need(os.environ.get('TMUX') and os.environ['TMUX_PANE']==d['session'])
    spec=materialize(manifest,r,d['code_root'],path)
    need(spec['files']==d['evidence']['code_files'] and spec['code']==d['plan']['code'])
    need(spec['parent_command']==d['parent_command'] and spec['command']==d['release']['command'])
    need(d['evidence']['prior']=='unspent' and d['evidence']['no_retry'] is True)
    need(d['hold'] is False and d['site_pass'] is d['original_register'] is d['detached'] is True)
    need(time.time()<d['evidence']['issue_by']<d['release']['expiry']<=d['valid_through'])
    tag=hand.prefix(r)
    with journal(path,d['evidence']['journal']) as fd:
        need(not any(n.startswith(tag) or n=='DenseTNT-CL1312-'+r for n in os.listdir(fd)))
        need(d['release']['local_evidence']==ident(d['evidence']))
        need(d['release']['plan']==d['evidence']['plan']==ident(d['plan']))
        if r==B:
            need(d['basis']==inputs.basis(ORDER,FOLDS))
            need(ident(prior(fd,'DenseTNT-LAB-A-accepted'))==d['accept_pin'])
            need(d['release']['provider_absent'] is True)
        else:
            need(d['pair']['expiry']==d['drive']['expiry']==d['release']['expiry'])
            need(d['pair']['drive_capacity_proof']==ident(d['drive']))
            need('DenseTNT-LAB-A-accepted' not in os.listdir(fd))
        write_once(fd,tag+'dossier',d)
        outer=dict(command=spec['parent_command'],pid=None,rc=None,exit_pin=None,hold=True)
        try:
            sealed=parent.checked(fd,r,dossier_pin)
            need(sealed==d)
            if r!=B:parent.requirements(sealed,r)
            parent.admit(fd,r,sealed)
            env=dict(PATH='/usr/bin:/bin',LANG='C.UTF-8',HOME='/home/thsxw',CUDA_VISIBLE_DEVICES='',
                     OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1',
                     TMUX=os.environ['TMUX'],TMUX_PANE=d['session'],DENSE_ORIGINAL_PIN=dossier_pin)
            log=os.open(tag+'outer-log',os.O_CREAT|os.O_WRONLY|os.O_EXCL|os.O_NOFOLLOW,0o600,dir_fd=fd)
            with os.fdopen(log,'wb') as out:
                with subprocess.Popen(spec['parent'],cwd=parent.HERE,env=env,stdin=subprocess.DEVNULL,
                                      stdout=out,stderr=subprocess.STDOUT,close_fds=True) as proc:
                    outer['pid']=proc.pid
                    outer['rc']=proc.wait()
                    outer['when']=time.time_ns()
                out.flush()
                os.fsync(out.fileno())
            outer['exit_pin']=ident(prior(fd,tag+'exit'))
            need(outer['rc']==0 and prior(fd,tag+'parent')['pin']==dossier_pin)
            observed=dict(outer,hold=False)
            result=hand.closed(fd,r,d.get('pair'),observed)
            need(time.time()<d['release']['expiry'])
            outer=observed
        finally:
            outer.setdefault('when',time.time_ns())
            write_once(fd,tag+'outer20',outer)
        need(prior(fd,tag+'outer20')==outer)
        return result

def accept241(path,identity,pair,both,pins):
    """One authenticated A reconciliation. Run only after both real exits, within expiry."""
    local_role(I)
    with journal(path,identity) as fd:
        need(time.time()<pair['expiry'])
        need(ident(prior(fd,hand.prefix(I)+'outer20'))==both[I]['outer'])
        for r in (A,I):pinned(both[r]['outer'])
        return hand.accept_on_241(fd,pair,both,pins,root_identity(private_root(ROOT)))

def intake_basis(path,identity,accepted_pin):
    """241 custody. Project only ACK metadata for the original B4 plan, no ledger reads."""
    local_role(B)
    with journal(path,identity) as fd:
        rec=prior(fd,'DenseTNT-LAB-A-accepted')
        need(ident(rec)==accepted_pin and rec['summary']['no_hold'] is True)
        summary=rec['summary']
        need(summary['intake_journal']==hand.journal(fd,I))
        j=os.open('DenseTNT-CL1312-'+I,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY,dir_fd=fd)
        try:
            need(folder(j)==summary['intake_journal'])
            intakes={}
            for s in SEEDS:
                x=prior(j,f'{s}-ack-sent')
                need(x['plan']==summary['intake_plan'] and x['stage']==I and x['seed']==s)
                need(x['step']=='ack-sent' and ident(x['body'])==x['hash']==summary['acks'][str(s)])
                need(x['body']['seed']==s)
                intakes[str(s)]=x['body']['intake']
                pinned(intakes[str(s)])
        finally:
            os.close(j)
        return rec,intakes,inputs.basis(ORDER,FOLDS)
