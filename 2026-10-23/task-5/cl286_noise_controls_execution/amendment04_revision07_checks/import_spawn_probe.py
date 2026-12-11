"""Real spawn/import regression probe; never prepares a role or opens truth."""
from pathlib import Path
import json
import multiprocessing
import os
import subprocess
import sys

ROOT=Path('/home/thsxw/cl131/cl286_rehearsal241_03')
sys.path.insert(0,str(ROOT/'amendment04'))

def child(queue):
    try:
        from cl286_roles import Roles
        cfg=json.loads((ROOT/'amendment04/config.json').read_bytes())
        binding=json.loads((ROOT/'BINDINGS_CL286_TRUTH_v3.json').read_bytes())
        roles=Roles(cfg,binding)
        queue.put(dict(ok=True,reference=sys.modules['reference_predictors'].__file__,
                       nice=os.getpriority(os.PRIO_PROCESS,0),
                       ionice=subprocess.check_output(['ionice','-p',str(os.getpid())],text=True).strip()))
    except BaseException as exc:
        queue.put(dict(ok=False,error=type(exc).__name__+': '+str(exc),
                       reference=getattr(sys.modules.get('reference_predictors'),'__file__',None)))

if __name__=='__main__':
    import cl286_preflight as pf
    from cl286_roles import Roles
    mode=sys.argv[1]
    assert mode in ('before','after')
    cfg=json.loads((ROOT/'amendment04/config.json').read_bytes())
    binding=json.loads((ROOT/'BINDINGS_CL286_TRUTH_v3.json').read_bytes())
    roles=Roles(cfg,binding)
    before=list(sys.path)
    if mode=='after':
        source=Path(sys.argv[2]).read_text()
        exec(compile(source,sys.argv[2],'exec'),pf.__dict__)
    pf.module_identity(roles)
    after=list(sys.path)
    context=multiprocessing.get_context('spawn')
    queue=context.Queue()
    process=context.Process(target=child,args=(queue,))
    process.start()
    result=queue.get(timeout=120)
    process.join(timeout=30)
    assert not process.is_alive(), 'spawn probe did not exit'
    output=dict(mode=mode,sys_path_restored=before==after,spawn_exit=process.exitcode,
                child=result,truth_opens=0,role_calls=0,
                added_paths=[path for path in after if path not in before])
    print(json.dumps(output))
    if mode=='before':
        assert not result['ok'] and 'reference_predictors: resolved import differs' in result['error']
    else:
        assert before==after and result['ok'] and process.exitcode==0
        assert result['nice']==19 and result['ionice']=='best-effort: prio 7'
