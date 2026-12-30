"""Trusted launcher supplement. Import only the standard library before choosing a role."""
from contextlib import ExitStack
import hashlib
import json
import os
from pathlib import Path
import sys
from types import FunctionType

HOST_INDEX='47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542'
HOST_ENTRY='590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d'
INDEPENDENT_ENTRY='b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632'
HOST_ROOT='/home/thsxw/wf_cg_dev_29o_a01/software'
EXE='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PYTHON='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
VERSION='f3d75376f3eb55cfaee80d548d3a992b0a3df2dc5361921de12a2aeccda127ab'
EXTRA={'local29p':'c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6','bounded_q':'12f18c50a9a8dca632df81871c0f8e2ff21fb8e0557b1f26dd41b6091716d2b3','linux_q':'462e690fb4d3e7ffc0a2961478aff0d71ef42ef1eae41c8d550f91e5669237aa'}


def _require(ok,name):
    if not ok:
        raise RuntimeError(name)


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _runtime():
    _require(sys.platform=='linux' and sys.flags.isolated and sys.flags.no_site and
             sys.flags.dont_write_bytecode and not sys.flags.optimize and sys.executable==EXE
             and _sha(Path(EXE).resolve(strict=True).read_bytes())==PYTHON
             and _sha(sys.version.encode('utf8'))==VERSION,'interpreter')


def _loaded(module,root,pin):
    # Original launcher must verify the protected code image before any import.
    path=Path(root)/(module.__name__+'.py')
    _require(path.is_absolute() and path.resolve(strict=True)==path
             and sys.modules.get(module.__name__) is module
             and module.__file__==str(path) and _sha(path.read_bytes())==pin,'module origin')


def _host(graph,role,runtime,extras):
    _runtime()
    entry=graph['live_q2']
    _require(sys.modules.get('live_q2') is entry and
             entry.__file__==HOST_ROOT+'/live_q2.py' and
             entry._IMAGE==(role,HOST_INDEX,runtime,os.getpid()) and
             graph['junction_o'] is entry.junction_o and
             graph['custody2'] is entry.custody2 and graph['transfer_o'] is entry.transfer_o,
             'host activation')
    _require(str(extras)!=HOST_ROOT and not (Path(extras)/'live_q2.py').exists(),'extras')
    import linux_q as run
    for name,pin in EXTRA.items():
        _loaded(sys.modules[name],extras,pin)
    _require(run.s is graph['cg_supervisor_o'] is run.old.s and
             run.bounded_q.old is run.old,'shared modules')
    return entry,run


def _ready(s,address,entry,summary,proof,source_pid):
    a,b=json.loads(address),json.loads(summary)
    s.need(s.wire(a)==address and type(source_pid) is int and source_pid>0 and
           a['pid']!=source_pid and s.valid_hash(entry) and entry!='0'*64 and
           s.valid_hash(b['manifest']) and b['manifest']!='0'*64 and
           s.wire(dict(seed=a['seed'],source=proof['basis'],generation=proof['generation'],
                       pins=proof['pins'],keys_sha256=proof['keys'],windows=2915,
                       manifest=b['manifest']))==summary,'commitment')
    return s.wire(dict(address=a,entry=entry,source_pid=source_pid,
                       summary_sha256=s.digest(summary),proof_sha256=s.digest(s.wire(proof))))


def send(graph,extras,batch,plan,seed,*,pid,binding_bytes,proof,entry,summary,token,key,
         root,child_ids,seconds,publish):
    _,run=_host(graph,'source',plan.runtime,extras)
    address=run._target(plan,seed,pid,binding_bytes)
    ready=_ready(run.s,address,entry,summary,proof,os.getpid())
    with run.source_listener(plan=plan,seed=seed,pid=pid,binding_bytes=binding_bytes,
            entry=entry,summary=summary,token=token,key=key,root=root,child_ids=child_ids,
            seconds=seconds) as once:
        run.need(publish(ready) is True,'publish')
        once(batch)


def child(graph,extras,plan,seed,*,binding_bytes,proof,channels,original_code,review_bytes,
          authority,journal,provider,witness,take,receive_seconds):
    # The host owns _Original.attach, Development and the single worker_exit call.
    host,run=_host(graph,'child',plan.runtime,extras)
    with ExitStack() as budget:
        def endpoint(address,entry):
            run.need(address==run._target(plan,seed,os.getpid(),binding_bytes),'target')
            budget.enter_context(run._deadline(receive_seconds))
            ready,p=take(address,entry)
            run.need(type(p) is dict and type(ready) is bytes and set(p)=={'address','entry',
                     'summary','source_pid','token','key','root','source_ids','attestor'}
                     and p['address']==address and p['entry']==entry and
                     ready==_ready(run.s,address,entry,p['summary'],proof,p['source_pid']),'ready')
            rx=run._Receiver(**{k:p[k] for k in ('address','entry','summary','source_pid',
                                                'token','key','root')})
            rx._budget=budget
            budget.callback(rx.close)
            pair=rx.endpoint(address,entry,attestor=p['attestor'])
            run._peer(rx,rx.source,p['source_ids'])
            return pair
        return host.worker(plan,seed,binding_bytes=binding_bytes,proof=proof,channels=channels,
                           original_code=original_code,review_bytes=review_bytes,endpoint=endpoint,
                           authority=authority,journal=journal,provider=provider,witness=witness)


def parent(root,plan,seed,*,boot,watch,lifetime,grace,prepared,prior,accepted,original_code,
           review_bytes,channels):
    _runtime()
    _require(str(root)!=HOST_ROOT and type(boot) is FunctionType and not boot.__closure__
             and boot.__module__!='__main__' and boot.__name__==boot.__qualname__,
             'independent loader')
    import live_q2 as live
    _loaded(live,root,INDEPENDENT_ENTRY)
    for name,pin in EXTRA.items():
        _loaded(sys.modules[name],root,pin)
    # No active host image in parent. Spawn must start with a clean host loader.
    _require('host_q2' not in sys.modules and
             str(Path(EXE).parent.parent/'lib/python3.10/site-packages') not in sys.path,
             'spawn path')
    import spawn_clean
    import junction_o
    member=None
    def launch(active):
        nonlocal member
        live.need(member is None and type(active) is int and active==seed,'one launch')
        row=live.s._record(plan,active,'custody2-reservation')
        live.need(row['scope']==live.s._scope(plan,live._ticket(plan,seed)),'reservation')
        member=spawn_clean.Member(target=boot,args=(active,))
        return member.begin(root=watch,seed=active,entry=row['value']['entry'],
                            lifetime=lifetime,grace=grace)
    try:
        result=junction_o.supervise(plan,seed,prepared=prepared,prior=prior,
                    accepted=accepted,original_code=original_code,review_bytes=review_bytes,
                    channels=channels,launch=launch)
    finally:
        if member is not None:
            member.finish()
    live.need(live.wire(result)==live.wire(dict(seed=seed,status='ACCOUNTED')),'supervisor')
    live.finish(plan,seed,watch)
    return result
