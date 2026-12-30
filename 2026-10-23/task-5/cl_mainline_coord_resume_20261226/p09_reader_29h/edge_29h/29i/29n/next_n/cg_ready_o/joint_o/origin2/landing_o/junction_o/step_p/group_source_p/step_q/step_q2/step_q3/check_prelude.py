"""Check software-only concordance and resolution order. Never invoke an operational target."""
from multiprocessing.context import SpawnProcess
from pathlib import Path
import hashlib,importlib.util,inspect,json,sys
here=Path(__file__).resolve().parent
out=here/'records'
owner=here.parents[15]/'cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3'
sys.path.insert(0,str(here))
import prelude_q3 as bridge


def module(name,path,pin):
    data=path.read_bytes()
    if hashlib.sha256(data).hexdigest()!=pin or name in sys.modules:raise AssertionError(name)
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec)
    sys.modules[name]=m
    exec(compile(data,str(path),'exec',dont_inherit=True),m.__dict__)
    return m


def preload():
    for name,pin in [('cg_supervisor_o','dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d'),('local29p','c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6'),
                     ('bounded_q','12f18c50a9a8dca632df81871c0f8e2ff21fb8e0557b1f26dd41b6091716d2b3'),('linux_q','462e690fb4d3e7ffc0a2961478aff0d71ef42ef1eae41c8d550f91e5669237aa'),('cl812_live_q2','b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632')]:
        path=here.parents[8]/'cg_supervisor_o.py' if name=='cg_supervisor_o' else (
             owner/'oversight'/('live_q2.py' if name=='cl812_live_q2' else name+'.py'))
        module(name,path,pin)


def observe(target,member,loader):
    ok=(target is sys.modules['cl812_live_q2']._boot and
        member is sys.modules['bounded_q'].Member and loader is bridge.loader and
        'live_q2' not in sys.modules and bridge._child is None)
    with (out/'resolution.txt').open('x') as f: print(ok,file=f)
    if not ok:raise SystemExit(23)


def check(k,got,want):
    print(k,'observed',got,'expected',want,flush=True)
    if got!=want:raise AssertionError(k)


def main():
    routes=module('routes_q3',owner/'routes_q3.py','de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec')
    index=(owner/'MANIFEST_Q2.json').read_bytes()
    if hashlib.sha256(index).hexdigest()!=routes.HOST_INDEX:raise AssertionError('index')
    program={n:(owner/'program'/n).read_bytes() for n,_,_ in json.loads(index)['modules']}
    extra={n:(owner/'oversight'/n).read_bytes() for n in routes.EXTRA}
    sup_index=(owner/'oversight/MODULES_Q2.sha256').read_bytes()
    shared=routes.concordance(index,program,sup_index,extra)
    check('actual staged common',len(shared),16)
    check('different live',program[routes.LIVE]!=extra[routes.LIVE],True)
    check('both namespaces',routes.PEER,'cl812_live_q2')
    preload()
    sup=sys.modules[routes.PEER]
    check('loader signature',set(inspect.signature(sup.child).parameters)=={
         'plan','seed','binding_bytes','proof','original','journal','authority','engine',
         'original_code','review_bytes','channels','receive_seconds','take'},True)
    check('independent target preloaded',sup._boot.__module__,routes.PEER)
    check('holder did not occupy independent name','live_q2' in sys.modules,False)
    # Pass function and class references as arguments, never as executable targets.
    p=SpawnProcess(target=observe,args=(sup._boot,sup.run.bounded_q.Member,bridge.loader))
    p.start()
    try:
        p.join(15)
        check('child status',p.exitcode,0)
    finally:
        if p.is_alive():
            p.terminate()
            p.join(3)
        if not p.is_alive():p.close()
    check('same objects after unpickling',(out/'resolution.txt').read_text().strip(),'True')
    check('wrong alias matches',sup._boot.__module__=='live_q2',False)
    print('PRELOAD ORDER ONLY',flush=True)


if __name__=='__mp_main__':
    preload()
if __name__=='__main__':
    main()
