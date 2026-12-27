from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])


import os, ast, shlex, subprocess, copy, contextlib, io
from unittest.mock import patch
base=rec/'dry26'
old=home/'dry26.py'
ck('fixture',sha(old.read_bytes()),'61f4f8828ee694d0a8d0af1bf89d073cb83d546957d583449f13d94dea4ecc75')
evidence=(rec/'dry26.txt').read_bytes()
say('prior fixture sha',sha(evidence))
ck('fixture completed',evidence.decode().splitlines()[-1],'PC synthetic only. No real subprocess, network, tmux, job, ledger or label. PASS')
carrier=home/'carrier26_r2.py'
ck('carrier',sha(carrier.read_bytes()),'f74b2efbf96230118428301fca1eaf446010cded0e5dfe3259ddeef95587f228')
pins=ast.literal_eval(next(n.value for n in ast.parse(carrier.read_bytes()).body if isinstance(n,ast.Assign) and n.targets[0].id=='pins'))
raw=(home/'RELEASE.json').read_bytes()
pin='c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9'
ck('release',sha(raw),pin)
rel=json.loads(raw)
ck('mode',rel['mode'],'real')
ck('seeds',rel['seeds'],[20261006,20261007,20261008])
ck('counts',rel['counts'][0],5858)
ck('time',[rel['valid_from_ns'],rel['expires_ns']],[1798266060000000000,1798525260000000000])
D=mt/'first_read_two_kept'
for p,h in [(D/'code/parent41.py','95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1'),(D/'watch/look41.py','3f10cc3920c6a44b0ecee43ec3f4d73b1045ae4f52e31da0a6a37efb4c48d4f1'),(D/'WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md','bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952')]:
 ck(p,sha(p.read_bytes()),h)
def code(name):
    s=(home/name).read_bytes()
    ck(name,sha(s),pins[name])
    body=s.decode().split("<<'MTR_PY'\n")[1].split('\nMTR_PY\n')[0]
    tree=ast.parse(body)
    n=tree.body[-1]
    ck(name+' main guard',isinstance(n,ast.If) and ast.dump(n.test)==ast.dump(ast.parse("__name__=='__main__'",mode='eval').body),True)
    env={'__name__':'fixture'}
    exec(compile(body,name,'exec'),env)
    return env,compile(ast.Module(n.body,[]),name,'exec')
cores={9,10,12,13,14,19,20,23}
def execute(name,i,declared,mode='ok'):
    env,main=code(name)
    rootmock=base/('step'+str(i))
    env.update(RUN=rootmock,KIT=base/'kit',bound=lambda:copy.deepcopy(rel))
    other=Path.read_bytes
    # Simulate the interpreter's already checked digest, not a Windows read of the real interpreter.
    def simulated(p):
        if str(p)==str(Path(rel['interpreter']['path'])):return b'mocked interpreter'
        return other(p)
    olddigest=env['digest']
    env['digest']=lambda data:rel['interpreter']['sha256'] if data==b'mocked interpreter' else olddigest(data)
    if mode=='bad':
        orig=env['receipted']
        def first(a,s):
            pair=orig(a,s)
            if s==20261007:pair[1][2]=False
            return pair
        env['receipted']=first
    stream=io.StringIO()
    failed=None
    with patch.object(subprocess,'run') as launch,patch.object(os,'sched_getaffinity',create=True,return_value=cores),patch.object(Path,'read_bytes',simulated),patch.object(env['time'],'time_ns',return_value=rel['valid_from_ns']+1),contextlib.redirect_stdout(stream):
        try:exec(main,env)
        except ValueError as e:failed=str(e)
    if mode=='bad':
        ck('failed receipt',failed,'report to board II; do not start 06' if declared is None else 'comparison')
        ck('did not start',launch.call_count,0)
        return
    ck(name+' validation',failed,None)
    say('simulated',name,stream.getvalue())
    ck(name+' call count',launch.call_count,0 if declared is None else 1)
    if declared is None:return
    call=launch.call_args
    ck('arguments',call.kwargs,{'check':True})
    argv=call.args[0]
    ck('tmux',argv[:-1],['tmux','new-session','-d','-s','mtr_womd_run1_'+('preparation' if i<2 else 'formal')])
    bash=shlex.split(argv[-1])
    ck('bash argv',bash[:-1],['/bin/bash','--noprofile','--norc','-c'])
    job=bash[-1]
    ck('only step',[l for l in job.splitlines() if l.startswith('P ')],['P '+declared])
    ck('exact executable',shlex.split(next(l.strip().split(' 2>&1')[0] for l in job.splitlines() if 'parent41.py' in l))[0],rel['interpreter']['path'])
    ck('no GPU',"export CUDA_VISIBLE_DEVICES=''" in job,True)
    ck('first-read-pace guard','FIRST_READ_PACE+x' in job,True)
for i,(n,s) in enumerate([('check','check'),('prelabel','prelabel'),('single06','20261006'),('after06','all')]):
    execute(n+'.sh',i,s)
execute('receipt_check.sh',1,None)
execute('receipt_prelabel.sh',2,None)
execute('receipt_prelabel.sh',2,None,'bad')
execute('single06.sh',2,'20261006','bad')
for name in ('look0.sh','look_all0.sh','look540.sh','look_all540.sh'):
    env,main=code(name)
    env.update(RUN=D,bound=lambda:rel)
    with patch.object(os,'sched_setaffinity',create=True) as aff,patch.object(os,'sched_getaffinity',create=True,return_value=cores),patch.object(os,'execv') as call:
        exec(main,env)
    ck('cpuset',aff.call_args.args,(0,sorted(cores)))
    ck('watch',call.call_args.args,(rel['interpreter']['path'],[rel['interpreter']['path'],'-B','-s',str(D/'watch/look41.py'),rel['root']]+(['540'] if '540' in name else ['0'])+(['all'] if 'all' in name else [])))
ck('carrier after',sha(carrier.read_bytes()),'f74b2efbf96230118428301fca1eaf446010cded0e5dfe3259ddeef95587f228')
ck('after',sha(src.read_bytes()),sys.argv[1])
say('PASS. Synthetic guarded main blocks only; no live bash, tmux, SSH, research or log update.')
