"""Run only under authenticated original dispatch. No user-supplied plan path or trust-on-first-use."""
import os,sys,resource,socket,time
from pathlib import Path
from types import SimpleNamespace as NS
from .output import Output
from .receipts import wire,sha,digest,need,PY,EXE,RUN
from . import custody,bound
from .pair_store import private

READS='9787b49800905fb8175a39717609744f3d5a73c9c359151371d6a8a9d9ef7712'

def modules():
    from .readers39 import main,three,cl247_core
    from .training import consumer
    from . import entry,site,site_calls,physical,adapter,ingress_r3,inputs,parent
    from . import profile_eval,paired_r3,paper_r2,same_pass,auxiliary,secondary_r2
    return NS(core=main,three=three,fit=main.statistics_core.ADD,c247=cl247_core,
              consumer=consumer,entry=entry,site=site,site_calls=site_calls,
              physical=physical,adapter=adapter,ingress=ingress_r3,inputs=inputs,
              parent=parent,eval12=profile_eval,paired=paired_r3,paper=paper_r2,
              r2=same_pass,aux=auxiliary,secondary=secondary_r2)

def authenticate(plan):
    # The original release procedure alone installs this admission outside the candidate
    # after checking the actual owners, witnesses, commands, readbacks and allowed site.
    # A plan, a local digest list or code inventory cannot grant authority.
    from . import original_release as grant
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(resource.getrlimit(resource.RLIMIT_CORE)[0]==0 and os.environ['CUDA_VISIBLE_DEVICES']=='')
    need(sys.executable==PY and sha(Path(PY).read_bytes())==EXE)
    pin=sha(wire(plan))
    need(grant.verify_original(plan,pin,os.getpid(),os.getppid(),time.time_ns()) is True)
    root=Path(plan['code_root'])
    private(root)
    need(plan['reads']==READS and plan['positive_pass'] is True)
    need(len(set(plan['p7']))==len(plan['p7'])==39 and all(digest(h) for h in plan['p7']))
    keys=(custody.COMMON|custody.MAIN)-{'census','all_three_prelabel','seed_access'}
    ev=plan['evidence']
    need(set(ev)==keys and all(digest(h) for h in ev.values()))
    need(ev['owner_transfer']==bound.OWNER and ev['transfer_exit']==bound.TRANSFER)
    need(set(plan['o_priority'])=={'review','site_receipt','mtr06_release','priority_confirmation','pc_prerecord'})
    wait=plan['o_wait']
    need(wait['run']==RUN and wait['grant']==plan['o_pins']['grant'])
    need(wait['outer_rc']==wait['shell_rc']==0 and wait['outer_wait']!=wait['shell_wait'])
    for name,h in plan['code'].items():
        path=root/name
        need(not Path(name).is_absolute() and '..' not in Path(name).parts)
        bound.read(path,h,True)
    for name,module in tuple(sys.modules.items()):
        if name==__package__ or name.startswith(__package__+'.'):
            path=getattr(module,'__file__',None)
            if path is None:
                need(name==__package__+'.readers39')
                continue
            file=Path(path)
            need(sha(file.read_bytes())==plan['code'][file.relative_to(root).as_posix()])
    return True

def main(plan):
    from . import supervisor
    return supervisor.supervise(plan,sys.modules[__name__])
