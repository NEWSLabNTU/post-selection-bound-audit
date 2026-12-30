from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[7]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "4178": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/records/verify_n_r3.txt",
  "2f9bb517990e8056c7372428a7c851333a7ab9d8aeb417f5420581ac13530110"
 ],
 "4300": [
  "cl_mainline_coord_resume_20261226/takeover/P12_JOINT_RUNTIME_29N.md",
  "d11f0eb5c638e27e96d554e89479dcf817c49edf630da1e8b2fd967041caeda9"
 ],
 "4301": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_JOINT_RUNTIME_29N.txt",
  "3213cd2605e72ea61c5117f7da9b4bf15c7edffe086a75249c78f29da1d4756c"
 ],
 "4308": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/sample_joint.sh",
  "0e86065964d0b49e7e5b35063a2ecc449ad1b44cc26c98c26d398945f43dbd1d"
 ],
 "4309": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/SOURCE_CHOICE.txt",
  "66b70a0aefdb8528131e07337391769dc3fcd7d3c1e9f9cba8f45866328f3806"
 ],
 "4310": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/capacity_29n.sh",
  "1b524cce5f8703ef36f9a1a318ebb16c85717a8501a210a6cf2529172c40f4ad"
 ],
 "4311": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "4774": [
  "cl_mainline_coord_resume_20261226/takeover/abmeter29k/r5/foreground.sh",
  "c46ca527c2f4e19fafdaa1f68d92e289cdb75cf6cf4866e86f0b35aba9aab17b"
 ],
 "4835": [
  "cl_mainline_coord_resume_20261226/takeover/wfmeter29k/start.sh",
  "d76ad68ffa4339b36f46a7322e21da40f9a6716e5fe5a2ee7ba3174892b225ba"
 ],
 "6044": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/REQUEST_P12_DENSE_29N_R3.json",
  "d522a3933d77409869edd3532dff279e826abf901c5b14f224d5c2dbdf7f231c"
 ],
 "6054": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/teacher_r3/RUN_REQUEST.md",
  "7aaa6cd9256561af1c218f62b34accbe0b8de72fe39da4743e11374d05315659"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import json,ast,re,shlex,sys,types,difflib,importlib.util
from dataclasses import replace
from itertools import chain
pair(T/ref['4300'][0],ref['4300'][1],ref['4301'][1])
def pinned(i):
    p,h=ref[str(i)]
    b=(T/p).read_bytes()
    ck('binding '+str(i),hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8')
def reject(k,what,fn):
    try:fn()
    except ValueError as e:got=str(e)
    else:got='accepted'
    ck(k,got,what)

s=pinned(4310)
ck('LF shell','\r' in s,False)
shell=s.split('\n',6)
wf=raw(4835)
ab=raw(4774)
ck('shared silent help and process setup',shell[:6],wf[:6])
ck('first command',shell[0],ab[0])
argv=shlex.split(shell[6])
ck('isolated command',argv[:4],['exec',shlex.split(ab[5])[1],'-IBS','-c'])
ck('single payload',len(argv),5)
ck('only quote pair',shell[6].count("'"),2)
for obj in ast.parse(pinned(3895)).body:
    if isinstance(obj,ast.Assign) and getattr(obj.targets[0],'id','') in ('RM','DENY'):
        pattern=ast.literal_eval(obj.value.args[0])
        ck(obj.targets[0].id,re.findall(pattern,s),[])
print('source changes before first test')
print(''.join(difflib.unified_diff(pinned(4308).splitlines(True),s.splitlines(True))))
print('prior limited stage data only')
for line in raw(4178):
    if 'expected timing record' in line:print(line)
# Windows has no resource module. No real os calls, no shell and no /proc access.
space={'__name__':'artificial'}
sys.modules['resource']=types.ModuleType('resource')
exec(compile(argv[4],'capacity_29n.sh','exec'),space)
spec=importlib.util.spec_from_file_location('joint_budget',D/'joint_budget.py')
pinned(4311)
b=importlib.util.module_from_spec(spec)
sys.modules['joint_budget']=b
spec.loader.exec_module(b)
need0=json.loads(pinned(6044))
ck('dense component minimum',b.DENSE_BASE,need0['resource_contract']['array_plus_wire_floor'])
ck('prior budget',need0['resource_contract']['actual_budget'],None)
ck('NDP operator seam','single_r3.Budget(' in pinned(6054),True)
G=1<<30
root='/sys/fs/cgroup'
hier={'/proc/meminfo':'MemAvailable: '+str(128*G//1024)+' kB',
      '/proc/self/mountinfo':'1 2 0:1 / /sys/fs/cgroup rw - cgroup2 cgroup rw',
      '/proc/self/cgroup':'0::/a/b'}
for sub,high,mx,current,cpu in (('/a',112,120,32,'400000 100000'),('/a/b',104,112,16,'max 100000')):
    path=root+sub+'/'
    hier[path+'memory.high']=str(high*G)
    hier[path+'memory.max']=str(mx*G)
    hier[path+'memory.current']=str(current*G)
    hier[path+'cpu.max']=cpu
    hier[path+'pids.max']='20'
    hier[path+'pids.current']='6'
for x in ('','/a'):hier[root+x+'/cgroup.subtree_control']='memory cpu pids'
def sample(d):
    ticks=iter((100,110))
    return space['sample'](d.__getitem__,lambda:set(range(6)),lambda:{},lambda:next(ticks))
snap=sample(hier)
ck('host, ancestor hard, lower high, CPU, tasks',tuple(snap[z] for z in ('host_bytes','hard_headroom_bytes','usable_bytes','quota_microcores','pid_headroom')),(128*G,88*G,80*G,4000000,14))
half=sample(dict(hier,**{root+'/a/memory.max':str(111*G)}))
ck('one ancestor reduced',half['usable_bytes'],79*G)
ck('inactive v2 leaf',sample(dict(hier,**{root+'/a/cgroup.subtree_control':'memory'}))['quota_microcores'],4000000)
v1={'/proc/meminfo':hier['/proc/meminfo'],'/proc/self/mountinfo':'','/proc/self/cgroup':''}
for i,key in enumerate(('cpu','memory','pids'),1):
    base=root+'/'+key
    v1['/proc/self/mountinfo']+=f'{i} 1 0:1 / {base} rw - cgroup cgroup rw,{key}\n'
    v1['/proc/self/cgroup']+=f'{i}:{key}:/q\n'
    for level in ('','/q'):
        fields={'cpu':{'cpu.cfs_quota_us':'-1','cpu.cfs_period_us':'100000'},
                'memory':{'memory.limit_in_bytes':str(90*G),'memory.usage_in_bytes':str(10*G)},
                'pids':{'pids.max':'max'}}[key]
        v1.update({base+level+'/'+k:x for k,x in fields.items()})
ck('legacy controller',sample(v1)['usable_bytes'],80*G)
env=b.Envelope(110,150,100*G,(('AB29K01',16*G,10*G),('WF29K01',12*G,10*G)),8*G,2000000,8,2*G,2,True)
def need(cell,src,other,fit,procs):
    return b.Need(cell,src*G,other*G,fit*G,procs*G,4*G,7200,scratch=G,inodes=1)
n=need('NDPNet',8,4,12,4)
d=need('DenseTNT',16,2,7,3)
both=(n,d)
def book(m=snap,e=env,group=both):return b.assessment(m,e,group,120)
def options(m=snap,e=env,group=both):
    return [(x,y) for x,y,z in book(m,e,group)['options']]
joint=[(b.CELLS,()),((n.cell,),()),((d.cell,),())]
ck('parallel boundary',options(),joint)
ck('pending once, net, lower workload, upper limit', (book()['pending'],book()['net'],n.work,d.rss_limit),(8*G,64*G,28*G,32*G))
ck('ancestor one GiB short',options(half),[(b.CELLS,('rss',))]+joint[1:])
ck('single ready only',options(group=(d,)),[joint[2]])
ck('same charge reduces only growth',book(e=replace(env,pending=(('AB29K01',16*G,16*G),env.pending[1])))['pending'],2*G)
ck('lower outer allowance',options(e=replace(env,available=79*G))[0][1],('rss',))
for field,value,reason in [('spare_microcores',1000000,'microcores'),('spare_tasks',5,'tasks'),('scratch',G,'scratch'),('inodes',1,'inodes')]:
    ck('single-field '+field,options(e=replace(env,**{field:value})),[(b.CELLS,(reason,))]+joint[1:])
reject('double pending','pending',lambda:book(e=replace(env,pending=env.pending+env.pending[:1])))
reject('unknown growth','pending',lambda:book(e=replace(env,pending=(('AB29K01',None,10*G),env.pending[1]))))
reject('dense short','dense-floor',lambda:book(group=(n,replace(d,source=b.DENSE_BASE-1))))
reject('scope not established','scope',lambda:book(e=replace(env,verified_scope=False)))
reject('sample expired','generation',lambda:book(e=replace(env,expires_ns=120)))
reject('pair not admissible','insufficient',lambda:b.proposal(half,env,both,120))
ck('estimated duration distinct from CPU',options(group=(replace(n,estimated_cpu_s=3000,estimated_elapsed_s=7201),))[0][1],('deadline',))
rows=b.proposal(snap,env,both,120)
for row in rows:
    a=b.Applied(row,True,True,True,True,True,True,True)
    ck('external mapping '+row[0],b.owner_args(row,a,130),(row[0],7200,32*G))
    for field in ('whole_tree','before_parent','rss_hard','clock_hard','single_cpu','no_gpu','hit_and_exit_receipt'):
        reject(field,'external',lambda:b.owner_args(row,replace(a,**{field:False}),130))
    reject('applied to wrong cell','mismatch',lambda:b.owner_args(row,replace(a,row=rows[1-rows.index(row)]),130))
    reject('expired at owner','expired',lambda:b.owner_args(row,a,150))
for i in ref:pinned(i)
print('PC fixtures only. Not a scheduler or live measurement.')
print('RESULT: PASS')
