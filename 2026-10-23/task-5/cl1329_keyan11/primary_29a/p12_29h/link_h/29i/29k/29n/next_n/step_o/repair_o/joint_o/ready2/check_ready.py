from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[11]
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
 "4406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/runtime_n.py",
  "b4fa356a10fa485c45f35e4a19b8a52cdb99016fcb97e746e981a0ce6151d664"
 ],
 "4407": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/teacher_r3/single_r3.py",
  "cbeded58a8fdc023edbd29bb668af3f5d492fd665d5f2763a743091753b9ead9"
 ],
 "4456": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/batch_n.py",
  "686ad7b9818ed743164454a471dcef7eeeb22c92c96e4da107fa88701edc7d36"
 ],
 "4513": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "4570": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/desk_o.py",
  "89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926"
 ],
 "4571": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/PARENT_ONLY.tsv",
  "48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9"
 ],
 "4588": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_PREP_LIVE_LINKS_29O.md",
  "71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d"
 ],
 "4594": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/SCOPE_READY2.txt",
  "6cf9abd2be4ed185d388126df51d271a4f86926f6dccf2bebdbf2a9f0d09c79c"
 ],
 "4595": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/loader_body.py",
  "34f8a31718e8c95ae59bb6e365dad4427f5a8f7e87f33642c7e8db7cf6dbf7bb"
 ],
 "4598": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/parent_inproc.py",
  "f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d"
 ],
 "4599": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/admin_charge.py",
  "c9c6a5366b9a2d1e095a918b0a7951c7b9696e34848fd2351e9ab8214bb82047"
 ],
 "5922": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ],
 "6250": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/REQUEST_NDP_BATCH_29N.json",
  "3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494"
 ],
 "6281": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "6282": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "6294": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "6305": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py",
  "a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440"
 ],
 "6308": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/meter_r3.py",
  "9f49c6ef2a0ba92546cf4d243bcc2353ce09abd378fa532db34ddcf13613f4c8"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import sys,ast,inspect,json,importlib.util,base64,builtins,dataclasses
from types import SimpleNamespace
from itertools import combinations
from typing import Optional, Tuple

def refuse(label,reason,f,*a,**kw):
    try:f(*a,**kw)
    except ValueError as e:ck(label,str(e),reason)
    else:ck(label,'accepted',reason)
def software(i):
    b=(T/ref[str(i)][0]).read_bytes()
    ck('pinned at use '+str(i),hashlib.sha256(b).hexdigest(),ref[str(i)][1])
    return b

src={k:raw(k) for k in ref}
ck('isolated no bytecode',(sys.flags.isolated,sys.dont_write_bytecode),(1,True))
print('L1')
capbytes=software(4598)
namespace={'__name__':'reviewed_parent_only'}
exec(compile(capbytes,'<verified-parent-only>','exec',dont_inherit=True),namespace)
m=SimpleNamespace(**namespace)
bodies=tuple(software(i) for i in (6282,6281,6294))
index=tuple((ref[str(i)][0],len(b),ref[str(i)][1]) for i,b in zip((6282,6281,6294),bodies))
ck('three original descriptors',m._BILL==index,True)
ck('payload byte lengths',tuple(map(len,bodies)),(3946,6793,5710))
def exact():
    decoded=m._decode(m._MEMBERS)
    ck('closed member set',tuple(str(x) for x in decoded),tuple(x[0] for x in index))
    for i,(v,b) in enumerate(zip(decoded.values(),bodies)):
        ck('unaltered member '+str(i),v==b,True)
exact()
for i,b in enumerate(bodies):
    changed=list(m._MEMBERS)
    changed[i]=base64.b64encode(bytes([b[0]^1])+b[1:]).decode()
    refuse('one byte member '+str(i),'source-pin',m._decode,tuple(changed))
refuse('missing item','members',m._decode,m._MEMBERS[:-1])
print('L1 PASS')

print('L2')
# Record only fixed program file opens, write counts and process events during loading.
seen=[]
active=False
def watch(name,args):
    if not active:return
    if name=='open':
        path,mode,flags=args
        token=str(path).replace(chr(92),'/').split('/')[-1]
        if any(token.startswith(Path(rel).stem) for rel,_,_ in index):
            seen.append('source-read')
        if (mode and any(c in str(mode) for c in 'wax+')) or (type(flags) is int and flags&3):
            seen.append('write')
    if name in ('subprocess.Popen','os.system','os.mkdir','os.fork','os.exec','socket.connect'):
        seen.append(name)
sys.addaudithook(watch)
ids=('_p12_controller_29o','_p12_foreground','_p12_existing_joint_budget')
before=(builtins.__import__,importlib.util.spec_from_file_location,sys.path[:],tuple(sys.modules.get(k) for k in ids))
active=True
try:U=m._load()
finally:active=False
after=(builtins.__import__,importlib.util.spec_from_file_location,sys.path[:],tuple(sys.modules.get(k) for k in ids))
ck('member disk access, writes, process or connection events',seen,[])
ck('no global import changes for these components',before==after,True)
ck('one module instance',U.f.budget is U.b,True)
ck('one parent only',tuple(inspect.signature(U.parent).parameters),
   ('name','owner','args','attempt','sample','scope','chosen','confirmed_row','mode','applied'))
for mod,b in zip((U,U.f,U.b),bodies):
    ck('in-memory original source '+mod.__name__,mod.__file__.read_bytes()==b,True)
exact()
ap=T/ref['4599'][0]
spec=importlib.util.spec_from_file_location('charge_actual_software',ap)
charge=importlib.util.module_from_spec(spec)
spec.loader.exec_module(charge)
ck('actual Path type',type(U.f.Path(ap)) is type(ap),True)
ck('unchanged owner version guard',U.f._which('NDPNet',(charge,ap,ref['4599'][1])) is charge,True)
refuse('wrong real software digest','owner-version',U.f._which,'NDPNet',(charge,ap,'a'*64))
print('L2 PASS')

print('L3')
G=1<<30
sample=dict(state='sample_only',version=1,start_ns=100,end_ns=105,usable_bytes=48*G,
            hard_headroom_bytes=48*G,host_bytes=48*G,quota_microcores=1000000,pid_headroom=4)
scope=dict(sampled_ns=105,expires_ns=200,available=48*G,pending=(),reserve=8*G,
           spare_microcores=1000000,spare_tasks=4,scratch=2**20,inodes=8,verified_scope=True)
want=('NDPNet',86400,32*G,105,200)
cost=dict(cell='NDPNet',source=15449710969,other_inputs=4681310720,fit_draw_retained=6942240000,
          processes_allocator=2*G,rss_margin=5138993031,wall_limit_s=86400,tasks=3,scratch=2**20,inodes=8)
terms=dict(sample=sample,scope=scope,chosen=(cost,),confirmed_row=want)
events=[]
def unused(*args):
    events.append('unexpected')
runtime=(SimpleNamespace(supervise=unused),'/toy/runtime_n.py','3'*64)
pair_args=('/toy/work/entry_n.py','4'*64)
args=m._bind(U,runtime,pair_args,'/toy/admin',terms,120)
ck('exact call shape',(args[0],args[1] is runtime,args[2] is pair_args,args[3],args[4] is sample,
   type(args[5]) is U.b.Envelope,type(args[6][0]) is U.b.Need,args[7]),
   ('NDPNet',True,True,'/toy/admin',True,True,True,want))
refuse('row change','confirmed',m._bind,U,runtime,pair_args,'/toy/admin',dict(terms,confirmed_row=want[:-1]+(201,)),120)
refuse('missing entry pin','entry-pair',m._bind,U,runtime,pair_args[:1],'/toy/admin',terms,120)
fn,=[x for x in ast.parse(capbytes).body if isinstance(x,ast.FunctionDef) and x.name=='enter']
calls=[ast.unparse(v.func) for v in ast.walk(fn) if isinstance(v,ast.Call)]
ck('one call to original parent in entry',calls.count('U.parent'),1)
ck('no calls to worker or substitute parent',[n for n in calls if n.endswith(('.worker','.supervise'))],[])
ck('test did not launch',events,[])
print('L3 PASS')

print('L4')
def sites(ids,name):
    keys=[]
    for i in ids:
        for call in ast.walk(ast.parse('\n'.join(src[str(i)]))):
            if not isinstance(call,ast.Call):continue
            callee=ast.unparse(call.func)
            if callee in (name,'f.'+name):
                keys.append(ast.literal_eval(call.args[1 if name=='_save' else 0]))
    return sorted(keys)
def coverage(cell,observed):
    if observed!=sorted(charge.ND_FILES if cell=='NDPNet' else charge.DT_FILES):
        raise ValueError('unbudgeted-name')
    return True
for name,keys in [('NDPNet',sites((6282,6281),'_save')),('DenseTNT',sites((6305,),'put'))]:
    print(name,'observed',keys,'expected',sorted(charge.ND_FILES if name=='NDPNet' else charge.DT_FILES))
    ck(name+' coverage',coverage(name,keys),True)
    refuse(name+' extra name','unbudgeted-name',coverage,name,keys+['extra'])
ck('strict bound in original Dense writer',any("0<len(b)<1048576" in ln for ln in src['6305']),True)
ck('exclusive Dense writer',any("os.O_EXCL" in ln and 'SLOT/name' in ln for ln in src['6305']),True)
ck('exclusive common writer',any("open('xb')" in ln for ln in src['6281']),True)
# Token lengths are bounded independently of this machine's decimal conversion setting.
# Count JSON syntax with zero-valued numbers, then overcharge every numeric position.
ck('fixed stage count',len(U.f.STAGES),19)
stage=dict(seconds=0,tree_peak_rss_bytes=0,misses=0,status='ok')
rep=dict(terminal='ok',worker_exit=0,stages={s:stage for s in U.f.STAGES},
         sample_misses=0,unmeasured=[],failed_stages=[])
pieces={'reserved':dict(cell='NDPNet',pid=0,at_ns=0),'began':dict(start_ns=0,parent_pid=0),
        'end':dict(start_ns=0,end_ns=0,elapsed_ns=0,child_cpu_seconds=0,max_child_rss_bytes=0,report=rep),
        'hold':dict(at_ns=0,worker_exit=None),'limits':dict(elapsed_over=False,observed_rss_over=False)}
def encoded(x):return json.dumps(x,ensure_ascii=True,allow_nan=False,separators=(',',':')).encode('ascii')
def count(x):
    if type(x) is dict:return sum(count(v) for v in x.values())
    return int(type(x) is int or x is None)
caps=charge.limits('NDPNet',max_decimal_digits=4300)
for k,piece in pieces.items():
    base=len(encoded(piece))
    nums=count(piece)
    bound=base+nums*4301
    head=(8192,80) if k=='end' else (1024,3)
    print(k,'observed syntax, numbers, byte bound',base,nums,bound,'expected at most',*head,caps[k])
    ck('shape within budget '+k,base<=head[0] and nums<=head[1] and bound<=caps[k],True)
refuse('unverified unrestricted width','width',charge.limits,'NDPNet',max_decimal_digits=0)
for cell,nbytes,nfiles,rounded in [('NDPNet',589824,6,589824),('DenseTNT',8388600,9,8388608)]:
    c=charge.charge(cell,unit=4096,directory_and_metadata_bytes=4096,max_decimal_digits=4300)
    ck(cell+' scope',c,dict(logical_bytes=nbytes,rounded_files=rounded,scratch=rounded+4096,inodes=nfiles))
    ck(cell+' exact',charge.covers(c,spare_bytes=c['scratch'],spare_inodes=nfiles),True)
    refuse(cell+' byte short','short',charge.covers,c,spare_bytes=c['scratch']-1,spare_inodes=nfiles)
    refuse(cell+' inode short','short',charge.covers,c,spare_bytes=c['scratch'],spare_inodes=nfiles-1)
print('L4 PASS')
for k in ref:raw(k)
print('RESULT: PASS')
