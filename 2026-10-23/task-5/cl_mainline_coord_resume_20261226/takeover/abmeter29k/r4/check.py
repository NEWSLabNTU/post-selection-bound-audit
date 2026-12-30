"""Local synthetic boundary test: real shell execution and SSH both forbidden here."""
from pathlib import Path
from types import SimpleNamespace as NS
import ast,copy,hashlib,importlib.util,json,os,re,sys
B=Path(__file__).resolve().parent
A=Path('cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j')
SH=Path('cl131_post_seed2_tools/phase_b/ssh_log.py')
SUP=Path('cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py')
def check(k,o,e):
    print(k,'observed',o,'expected',e,flush=True)
    if o!=e or type(o)!=type(e):raise AssertionError(k)
def rejects(k,fn):
    try:fn()
    except (ValueError,FileExistsError,KeyError):ok=True
    else:ok=False
    check(k,ok,True)
def sha(raw):return hashlib.sha256(raw).hexdigest()
for f,h in [
 (B/'meter.in','565cdb36866b1b346f117edaa0a18f44995f5becdc20b66354de746023570406'),
 (B/'render.py','964229bdd743d7f76d3db3c99fc64da19f15ef50cd83ab64ba7e59a37662f16c'),
 (A/'HANDOFF_AB_FIXED_29J.md','36ed61218e2ae4b8881c80e39a3a42c8aa2c65b9afea10ad2230e21ea6409c64'),
 (SUP,'ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e'),
 (A/'launch_ab_29j.sh','e0cb910991d95236b34176cf4bea33e6532f1373263e0d20eae58af7ebb0b7bf'),
 (A/'worker_ab_29j.py','92250e76597923fbf8649d81b53c5066b4c2315b2d21dae6d1fef65bf0a84ff3'),
 (SH,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')]:
    check(f.name,sha(f.read_bytes()),h)
lines=(A/'CLAIMS_HANDOFF_AB_FIXED_29J.txt').read_text(encoding='utf-8-sig').splitlines()
check('step zero',lines[1],'draft sha256 after fill: '+sha((A/'HANDOFF_AB_FIXED_29J.md').read_bytes()))
check('prior receipt',lines[-1],'RESULT: PASS')
spec=importlib.util.spec_from_file_location('render',B/'render.py')
r=importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
launch=(A/'launch_ab_29j.sh').read_bytes()
cmd=str(r.ROOT/'launch_ab_29j.sh')
args=[cmd,sha(launch),'d'*64,'LOCAL_SIM_1']
files=r.compile_pair(*args)
patterns=[ast.literal_eval(n.value.args[0]) for n in ast.parse(SH.read_text(encoding='utf-8-sig')).body if isinstance(n,ast.Assign) and n.targets[0].id in ('DENY','RM')]
check('wrapper guard count',len(patterns),2)
for name,raw in files.items():
    check(name+' guard hits',sum((re.findall(p,raw.decode()) for p in patterns),[]),[])
    check(name+' help',raw.startswith(b'nvidia-smi --help'),True)
    check(name+' gpu off',b"CUDA_VISIBLE_DEVICES=''" in raw,True)
    print('synthetic script',name,len(raw),sha(raw))
check('readonly',b'Popen' not in files['status.sh'] and b".open('xb')" not in files['status.sh'],True)
for i,v in enumerate(['/other/launch_ab.sh','f','c'*65,'../outside']):
    alt=args[:];alt[i]=v
    rejects('bad field '+str(i),lambda:r.compile_pair(*alt))
src=files['start.sh'].decode().removeprefix(r.HEAD).split('raise SystemExit(main("start",')[0]
g={}
exec(compile(src,'<local fixture>','exec'),g)
labels=['total','read','project-and-draw']+[x+'/'+y for x in ['AB','none','A','B'] for y in ['generate','fit-combine','fixed','profile']]
good=dict(terminal='ok',worker_exit=0,stages={k:dict(seconds=2.,tree_peak_rss_bytes=3,misses=0,status='ok') for k in labels},sample_misses=0,unmeasured=[],failed_stages=[])
check('19 labels',sorted(g['validate'](good)['stages']),sorted(labels))
bad=copy.deepcopy(good)
bad['private']=1
rejects('extra output',lambda:g['validate'](bad))
for k,val in [('worker_exit',17),('sample_misses',1),('stages',{}),('unmeasured',['read'])]:
    rejects(k,lambda:g['validate'](dict(good,**{k:val})))
failure=copy.deepcopy(good)
failure.update(terminal='incomplete',worker_exit=17,failed_stages=['AB/fit-combine'])
failure['stages']['AB/fit-combine']['status']='failed'
# Isolated synthetic admin dirs only. No shell, remote worker, or real result is run.
class Job:
    pid=373
    def communicate(self):import time;time.sleep(.050);return self.payload,None
job=Job()
obs=[]
def tmux(argv,**kw):
    obs.append(argv)
    return NS(returncode=tmux.code)
def popen(argv,**kw):
    check('approved argv',argv,['/bin/sh',str(g['CMD']),args[2]])
    check('stderr discard',kw['stderr'],-3)
    return job
g.update(checked=lambda *a:None,identity=lambda _: [1,33,2],
         subprocess=NS(run=tmux,DEVNULL=-3,PIPE=-1,Popen=popen))
import types
sys.modules['resource']=NS(RUSAGE_CHILDREN=-1,getrusage=lambda _:NS(ru_maxrss=1234))
lab=B/'records'/'mock';lab.mkdir()
g['CMD']=str(lab/'local.sh')
Path(g['CMD']).write_bytes(launch)
verify=g['verify']
g['EXE']='a'*64
rejects('wrong executable',verify)
g['EXE']=args[1]
verify()
for i,(rc,payload,state) in enumerate([(0,good,'COMPLETE'),(23,good,'INCOMPLETE'),(1,failure,'INCOMPLETE'),(0,bad,'INCOMPLETE')]):
    tmux.code=0
    g['ADMIN']=lab/str(i)
    def waiting(name,limit):return name=='tmux'
    g['wait_until']=waiting
    check('submission',g['begin'](b'fake watcher')['state'],'SUBMITTED')
    check('private socket',obs[-1][1:5],['-S',str(g['ADMIN']/'m.sock'),'-f','/dev/null'])
    check('detached','-d' in obs[-1],True)
    rejects('repeat submit',lambda:g['begin'](b'fake watcher'))
    job.returncode=rc
    job.payload=json.dumps(payload).encode('ascii')
    g['watch']()
    got=g['status']()
    check('state',got['state'],state)
    check('true outer rc',got['rc'],rc)
    check('peak bytes',got['max_child_rss_bytes'],1234*1024)
    check('monotonic',got['elapsed_ns']>0,True)
    if i==2:check('preserve failure',got['report']['failed_stages'],['AB/fit-combine'])
    if i==3:check('malformed dropped',got['report'],None)
    rejects('second monitor',g['watch'])
tmux.code=1;g['ADMIN']=lab/'reject'
rejects('tmux refused',lambda:g['begin'](b'fake watcher'))
rejects('tmux no release',g['watch'])
check('no child issued',(g['ADMIN']/'reserved.json').exists(),False)
print('PASS PC ONLY')
