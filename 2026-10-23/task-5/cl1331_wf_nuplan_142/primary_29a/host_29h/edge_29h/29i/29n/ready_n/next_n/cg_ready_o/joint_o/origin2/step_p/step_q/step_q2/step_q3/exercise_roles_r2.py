"""Two local isolated software loads, no real service or business calls."""
import csv
import hashlib
import inspect
import io
import json
from multiprocessing.reduction import ForkingPickler
import os
from pathlib import Path
import subprocess
import sys
import types

os.environ['OPENBLAS_NUM_THREADS']=os.environ['OMP_NUM_THREADS']='1'
here=Path(__file__).resolve().parent
host,peer=here/'program',here/'oversight'
approved=(str(host),str(peer))
obs=[]


def check(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:
        raise AssertionError(k)

def sha(b):
    return hashlib.sha256(b).hexdigest()


def load(name,path,code):
    check('fresh '+name,name in sys.modules,False)
    mod=types.ModuleType(name)
    mod.__file__=str(path)
    sys.modules[name]=mod
    exec(compile(code,str(path),'exec',dont_inherit=True),mod.__dict__)
    return mod


def rejects(n,action):
    try:
        action()
    except RuntimeError as e:
        got=str(e)
    else:
        got='accepted'
    check(n,got,plan[n]['reason'])
    obs.append(n)


def run(role):
    check('local process',bool(sys.platform=='linux' and sys.flags.isolated and
           sys.flags.dont_write_bytecode and not sys.flags.optimize),True)
    check('no root on import path',set(approved).isdisjoint(sys.path),True)
    route=load('routes_q3',here/'routes_q3.py',inputs[1])
    hroot,sroot=route.roots(approved,approved)
    check('two actual roots',(str(hroot),str(sroot)),approved)
    check('canonical',all(Path(d).resolve(strict=True)==Path(d) for d in approved),True)
    index=(host/'MANIFEST_Q2.json').read_bytes()
    check('host manifest',sha(index),route.HOST_INDEX)
    blobs={n:(host/n).read_bytes() for n,_,_ in json.loads(index)['modules']}
    route.host_files(index,blobs)
    boot=load('host_q2',host/'host_q2.py',blobs['host_q2.py'])
    # Synthetic projection of a verified module graph only, no host environment or entry call.
    graph={n:load(n,host/(n+'.py'),blobs[n+'.py']) for n in boot.NAMES}
    runtime=sha(b'ordinary role fixture')
    h=graph['live_q2']
    h._install(role,route.HOST_INDEX,runtime)
    claims=[]
    def attest(detail):
        claims.append(json.loads(detail))
        return True
    kw=dict(role=role,runtime=runtime,approved=approved,actual=approved,
            index=index,files=blobs,graph=graph,attest=attest)
    original=tuple(sys.path)
    if role=='holder':
        rejects('R01',lambda:route.roots(approved,(str(peer),str(peer))))
        other=(peer/'live_q2.py').read_bytes()
        rejects('R04',lambda:route.host_files(index,dict(blobs,**{'live_q2.py':other})))
        rejects('R07',lambda:route.bind(**kw,addition='wrong domain'))
        saved=h.__file__
        h.__file__=str(peer/'live_q2.py')
        try:
            rejects('R09',lambda:route.bind(**kw))
        finally:
            h.__file__=saved
        actual,supervision=route.bind(**kw)
        check('only holder',actual is h and supervision is None and
              all(n not in sys.modules for n in ('local29p','linux_q','bounded_q',route.PEER)),True)
        check('holder interface',actual.HolderDesk.__module__,'live_q2')
        check('no external entry',hasattr(actual,'vault'),False)
    else:
        check('role',role,'parent')
        other=route.read_addition(approved=approved,actual=approved)
        m,extra=other
        check('supervisor manifest',sha(m),route.SUP_INDEX)
        check('shared pins',len(route.concordance(index,blobs,*other)),16)
        kw['addition']=other
        rel=(str(host),'oversight')
        same=(str(host),str(host))
        rejects('R02',lambda:route.roots(rel,rel))
        rejects('R03',lambda:route.roots(same,same))
        rejects('R05',lambda:route.concordance(index,blobs,m,dict(extra,**{'live_q2.py':blobs['live_q2.py']})))
        sys.modules[route.PEER]=types.ModuleType('wrong')
        rejects('R06',lambda:route.bind(**kw))
        del sys.modules[route.PEER]
        rejects('R08',lambda:route.bind(**dict(kw,role='child')))
        rejects('R10',lambda:route.concordance(index,blobs,index,extra))
        actual,supervision=route.bind(**kw)
        check('separate',actual is h and supervision is not h and
              supervision.__file__==str(peer/'live_q2.py') and
              supervision is sys.modules[route.PEER] and not hasattr(supervision,'HolderDesk'),True)
        check('entry binding',(supervision._boot.__module__,supervision.parent.__module__),
              (route.PEER,route.PEER))
        check('unique spawn reference',route.PEER.encode('ascii') in bytes(ForkingPickler.dumps(supervision._boot)),True)
        check('one actual shared supervisor',supervision.s is graph['cg_supervisor_o'],True)
        check('one graph',all(sys.modules[n] is obj for n,obj in graph.items()),True)
        check('child handover fields',set(inspect.signature(supervision.child).parameters)-{'seed'},
              {'plan','binding_bytes','proof','original','journal','authority','engine','original_code',
               'review_bytes','channels','receive_seconds','take'})
        check('peer attested',claims[0]['peer_sha256'],route.SUP_LIVE)
    check('attestation calls',len(claims),1)
    check('holder attested',claims[0]['holder_sha256'],route.HOST_LIVE)
    check('actual holder',(h.__file__,h is sys.modules['live_q2']),(str(host/'live_q2.py'),True))
    check('no search path change',tuple(sys.path),original)
    check('negatives',sorted(obs),sorted(k for k,v in plan.items() if v['role']==role))
    print(json.dumps(dict(role=role,pid=os.getpid(),cases=sorted(obs),ok=True)))


if __name__=='__main__':
    paths=(Path(__file__),here/'routes_q3.py',here/'PLAN_ROLES.tsv')
    pins=sys.argv[1:4]
    inputs=[p.read_bytes() for p in paths]
    for path,data,pin in zip(paths,inputs,pins):
        check(path.name,sha(data),pin)
    plan={r['id']:r for r in csv.DictReader(io.StringIO(inputs[2].decode()),delimiter='\t')}
    check('rules',len(plan),10)
    check('test pins',all(r['program']==pins[0] and r['adapter']==pins[1] for r in plan.values()),True)
    if len(sys.argv)==5:
        run(sys.argv[4])
    else:
        results=[]
        for role in ('holder','parent'):
            p=subprocess.run([sys.executable,'-IB','-X','utf8',str(paths[0]),*pins,role],
                capture_output=True,stdin=subprocess.DEVNULL)
            print(p.stdout.decode(),end='',flush=True)
            print(p.stderr.decode(),end='',flush=True)
            check('exit '+role,p.returncode,0)
            check('stderr '+role,p.stderr,b'')
            result=json.loads(p.stdout.splitlines()[-1])
            check('process role',(result['role'],result['ok']),(role,True))
            results.append(result)
        check('distinct child PIDs',len({r['pid'] for r in results}|{os.getpid()}),3)
        check('cases sorted',sorted(k for r in results for k in r['cases']),sorted(plan))
        for path,pin in zip(paths,pins):
            check('after '+path.name,sha(path.read_bytes()),pin)
        print('PASS process-local software only. No service, custody, real spawn handoff or issuer.')
