from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent.parent
T=D.parents[7]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'step_o'/'records'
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
 "4106": [
  "cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/f029.py",
  "1cbc510b4dafeef45146ddb0c8e95be69d228bb5d86a25155379e7acc17bb7b9"
 ],
 "4130": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/dense_m.py",
  "321e4e9f39f56277e6257879ef34fb59b58f156c53a6a0c1cef950ef67cbe422"
 ],
 "4175": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r3/fit_n_r3.py",
  "e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a"
 ],
 "4311": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "4400": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_SIGN_AND_ENGINE_29N.md",
  "201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"
 ],
 "4401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt",
  "84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"
 ],
 "4406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/runtime_n.py",
  "b4fa356a10fa485c45f35e4a19b8a52cdb99016fcb97e746e981a0ce6151d664"
 ],
 "4408": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/meter_r3.py",
  "9f49c6ef2a0ba92546cf4d243bcc2353ce09abd378fa532db34ddcf13613f4c8"
 ],
 "4411": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md",
  "e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"
 ],
 "4412": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/ADDITION_SCOPE.txt",
  "6fcd24d5c7b64418e3d257494888c3ea8aa34aa2e6bec6257256ccb5dc91209a"
 ],
 "4415": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/OWNER_BOUNDARY.txt",
  "8fe76b20bd9ce1324542f6442bb4c9c1fb23285ab4183340ce3ee754c3ab4b11"
 ],
 "4416": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_n.py",
  "a8e4d379dee8c917ee2fa684c3c5a690344a0616f99153b336440d4d4b493ef4"
 ],
 "4417": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/RECEIPT_SCOPE.txt",
  "ffad8a9ad6ee12aafba6f894d4b9b48585e39f2386562ae336d2d0678b50770e"
 ],
 "4418": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "4513": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "4774": [
  "cl_mainline_coord_resume_20261226/takeover/abmeter29k/r5/foreground.sh",
  "c46ca527c2f4e19fafdaa1f68d92e289cdb75cf6cf4866e86f0b35aba9aab17b"
 ],
 "4835": [
  "cl_mainline_coord_resume_20261226/takeover/wfmeter29k/start.sh",
  "d76ad68ffa4339b36f46a7322e21da40f9a6716e5fe5a2ee7ba3174892b225ba"
 ],
 "5922": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import sys,json,time,ast,difflib
from dataclasses import replace
from types import SimpleNamespace as NS
import numpy as np
for i in ref:raw(i)
sys.path.insert(0,str(D))
import foreground_29n as m
ck('loaded',Path(m.__file__).resolve(),D/'foreground_29n.py')
print('draft to candidate')
print('\n'.join(difflib.unified_diff(raw(4416),raw(4418))))
def fails(label,why,f):
    try:f()
    except ValueError as e:value=str(e)
    else:value='accepted'
    ck(label,value,why)
b=m.budget
u=1<<30
now=time.time_ns()
snap=dict(state='sample_only',version=1,start_ns=now-1,end_ns=now,usable_bytes=40*u,
          hard_headroom_bytes=42*u,host_bytes=44*u,quota_microcores=3000000,pid_headroom=10)
env=b.Envelope(now,now+300*10**9,40*u,(('existing',11*u,9*u),),3*u,2000000,8,0,0,True)
group=tuple(b.Need(k,16*u,3*u,10*u,4*u,2*u,1000) for k in m.CELLS)
settings=dict(CUDA_VISIBLE_DEVICES='',NVIDIA_VISIBLE_DEVICES='void',CUDA_CACHE_DISABLE='1',XDG_CACHE_HOME='/dev/null',
              **{k:'1' for k in m.THREADS})
ck('29K controls',m.environment(settings,0),None)
fails('one extra thread','threads',lambda:m.environment(dict(settings,MKL_NUM_THREADS='2'),0))
fails('device','isolation',lambda:m.environment(dict(settings,CUDA_VISIBLE_DEVICES='0'),0))
class Usage:
    RUSAGE_CHILDREN=1
    def __init__(self):self.n=0
    def getrusage(self,kind):
        self.n+=1
        return NS(ru_maxrss=8*(self.n-1),ru_utime=self.n,ru_stime=self.n)
def receipt():
    return dict(terminal='ok',worker_exit=0,sample_misses=0,unmeasured=[],failed_stages=[],
        stages={k:dict(seconds=1,tree_peak_rss_bytes=10,misses=0,status='ok') for k in m.STAGES})
ck('labels',len(m.STAGES),19)
for i,cell in enumerate(m.CELLS):
    v=group[i]
    def budget(mode='29K',proof=None,limits=env):
        return m.row_for(cell,snap,limits,(v,),now,mode,proof)
    row=budget()
    ck(cell+' original admission',row,(cell,1000,35*u,now,env.expires_ns))
    fails('missing strengthening proof','mismatch',lambda:budget('hard'))
    ck('optional hardened admission',budget('hard',b.Applied(row,True,True,True,True,True,True,True)),row)
    fails('one byte deficit','insufficient',lambda:budget(limits=replace(env,available=40*u-1)))
    owner_args=('entry','pin') if i==0 else ('parent',)
    calls=[]
    def supervise(*a):
        calls.append(a)
        entered=time.monotonic_ns()
        left=entered
        while left==entered:
            time.sleep(time.get_clock_info('monotonic').resolution)
            left=time.monotonic_ns()
        print('artificial callback raw ns',cell,entered,left,flush=True)
        return receipt()
    stub=NS(supervise=supervise,worker=lambda *a:a,Budget=lambda *a:a)
    folder=R/('pc_'+cell)
    ck('child signature '+cell,m._child(cell,stub,'handle',row),('handle',row[:3]) if not i else ('handle',))
    fails('cross cell','worker-cell',lambda:m._child(m.CELLS[1-i],stub,'handle',row))
    ok=m._lifecycle(cell,stub,owner_args,folder,row,Usage())
    ck('original receipt '+cell,ok,receipt())
    info=json.loads((folder/'end.json').read_bytes())
    print('artificial parent raw',cell,info['start_ns'],info['end_ns'],info['elapsed_ns'],
          info['max_child_rss_bytes'],info['report']['worker_exit'],flush=True)
    ck('one parent, separate counters',(calls,info['max_child_rss_bytes'],info['child_cpu_seconds'],info['report']==ok),
       ([owner_args],8192,2,True))
    try:m._lifecycle(cell,stub,owner_args,folder,row,Usage())
    except FileExistsError:dup='rejected'
    else:dup='accepted'
    ck('exclusive reservation',(dup,calls),('rejected',[owner_args]))
bad=receipt()
bad['stages']['wrong']=bad['stages'].pop('read')
fails('wrong stage','stages',lambda:m._validate(bad))
fails('miss','coverage',lambda:m._validate(dict(receipt(),sample_misses=1)))
fails('extra field','response',lambda:m._validate(dict(receipt(),extra='no')))
badstage=receipt()
badstage['stages']['total']['misses']=1
fails('row miss','meter',lambda:m._validate(badstage))
stub=NS(supervise=lambda *a:dict(receipt(),worker_exit=17))
folder=R/'pc_exit'
fails('failed exit','exit',lambda:m._lifecycle(cell,stub,owner_args,folder,row,Usage()))
hold=json.loads((folder/'hold.json').read_bytes())
ck('only fixed failure evidence',(sorted(hold),hold['worker_exit'],(folder/'end.json').exists()),(['at_ns','worker_exit'],17,False))
# Exercise only the common software checks with synthetic pairs. No member reader.
def extract(i,name,**space):
    tree=ast.parse('\n'.join(raw(i)))
    node,=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name==name]
    exec(compile(ast.Module(body=[node],type_ignores=[]),name,'exec'),space)
    return space[name]
bank_for=extract(4106,'bank_for',need=m.check)
teacher=extract(4175,'teacher',need=m.check,np=np,calibrate=lambda rows,target,axis,live:rows,
                packet=lambda t,a,j,name:(t,a,j,name))
# Independent toy registration corresponds to the owner-only order check.
toy=((9,'b','pb'),(6,'a','pa'))
axis=('a','b')
pins=('pa','pb')
def boundary(items=toy,frames=30,seeds=(axis,axis,axis)):
    ordered=sorted(items)
    m.check(len({r[0] for r in ordered})==len(items),'index')
    m.check(all(k==axis for k in seeds),'seed')
    y=np.zeros((frames,2),dtype=np.float64)
    y.setflags(write=False)
    obj=NS(cell=NS(name='DenseTNT',keys=axis,records=seeds,live=(0,)),
           view=NS(axis=axis,pins=pins,name='F0-29'),bank=lambda code:tuple((k,p,y) for _,k,p in ordered))
    bank=bank_for(obj,'AB')
    return next(teacher(obj,bank))
ck('toy registered axis and full target',boundary(),(axis,0,0,'DenseTNT'))
fails('different pin','bank',lambda:boundary(items=((9,'b','changed'),toy[1])))
fails('index collision','index',lambda:boundary(items=((6,'b','pb'),toy[1])))
fails('second seed reversed','seed',lambda:boundary(seeds=(axis,axis[::-1],axis)))
fails('short target','simulation',lambda:boundary(frames=29))
for i in ref:raw(i)
print('No actual worker, hard limit, grant, network, station, label, business data or real measurement.')
print('RESULT: PASS')
