"""PC acceptance of Q7 glue. No loading or execution of production services."""
import ast
import hashlib
import io
import json
from pathlib import Path
import stat
import sys
from types import ModuleType, SimpleNamespace as NS

here = Path(__file__).parent
pins = [
 [
  7676,
  "cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/stdout.txt",
  "077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38"
 ],
 [
  7932,
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/routes_q3.py",
  "de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec"
 ],
 [
  7945,
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/oversight/live_q2.py",
  "b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632"
 ],
 [
  7954,
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/program/live_q2.py",
  "590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d"
 ],
 [
  7957,
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/program/origin_ready.py",
  "a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c"
 ],
 [
  7972,
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/link_q5.py",
  "4a331a47ab6430e845d50aaf8a79004c48712a6c0a1fd9337a1a314588bfa30a"
 ],
 [
  8003,
  "cl131_post_seed2_tools/phase_b/ssh_log/12868_10.4.42.241/stdout.txt",
  "193075c968d7e5adfbdfbfadd7d0078296e4d743494d2f5a9c9d54a3d4033d88"
 ],
 [
  8060,
  "wayformer_posttraining_ports/policy31/cl1206_7b/pdiff_cuda_20261219/setB/cl449/realbind.py",
  "4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48"
 ],
 [
  8061,
  "wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/cuda_review/REVIEW.tsv",
  "3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0"
 ]
]
passed = []
def check(label, got, expected):
    print(label, 'observed=', got, 'expected=', expected, flush=True)
    if got != expected:
        raise AssertionError(label)

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def checked(label, path, expected):
    data = path.read_bytes()
    check(label, sha(data), expected)
    return data

_, test_pin, plan_pin, app_pin, scope_pin = sys.argv
checked('script', Path(__file__), test_pin)
plan = checked('plan', here/'PLAN_Q7.tsv', plan_pin).decode('utf-8')
src = checked('adapter', here/'program_q7.py', app_pin)
checked('scope', here/'SCOPE_Q7.txt', scope_pin)
cases = {line.split('\t')[0]: line.split('\t')[-1] for line in plan.splitlines()
         if line.startswith('A') and line[1:3].isdigit()}
check('plan cases', list(cases), ['A%02d'%i for i in range(1,25)])

def pair(i, good, bad):
    name = 'A%02d' % i
    check(name+' positive', good, True)
    observed = 'accepted'
    try:
        bad()
    except ValueError as exc:
        observed = str(exc)
    check(name+' negative', observed, cases[name])
    passed.append(name)

data = {c: checked('C'+str(c), Path(p), h) for c,p,h in pins}
def definitions(name, raw):
    mod = ModuleType(name)
    exec(compile(raw, name+'.py','exec',dont_inherit=True), vars(mod))
    return mod

# Only pure declarations and assembly definitions. realbind is parsed, never imported.
ref = definitions('origin_ready', data[7957])
m = definitions('program_q7', src)
spec = m.inventory(ref, data[8060], data[8061])
orig = ast.literal_eval(next(node.value for node in ast.parse(data[8060]).body
    if isinstance(node, ast.Assign) and getattr(node.targets[0],'id',None)=='EXPECTED'))
first,second,last = seeds = (20261006,20261007,20261008)
check('member order', tuple(o['seed'] for o in spec['members']), seeds)
check('static identities', (spec['host_receipt'],spec['peer_receipt'],spec['link']),
      tuple(sha(data[i]) for i in (7676,8003,7972)))
check('arm and engine', (spec['arm'],spec['plan'],spec['program']), (ref.ARM,ref.PLAN,ref.ENGINE))
refs = ref.references(data[8060], data[8061])
for seed, member in zip(seeds,spec['members']):
    fields,lab = orig[seed]['inputs'],orig[seed]['labels']
    origin = fields['features_dir']+'/'
    ledger = fields['ledger_dir']+'/'
    common = {k:[origin+k,h] for k,h in fields['features_files'].items()}
    check('features '+str(seed), len(common), 7)
    common.update(manifest=[origin+'MANIFEST.json',fields['features_manifest_sha256']],
                  folds=[fields['folds_csv'],fields['folds_csv_sha256']],
                  cache_index=[fields['cache_dir']+'/INDEX.json',fields['cache_index_sha256']])
    stored = dict(dev_store=[lab['h5_path'],lab['h5_sha256']],
                  group_map=[lab['groups_path'],lab['groups_sha256']])
    system = dict(ledger_header=[ledger+'HEADER.json',fields['ledger_header_sha256']],
                  ledger_index=[ledger+'INDEX.json',fields['ledger_index_sha256']],
                  shard=ledger+'{window_id}.npz',shard_pin='ledger_index.windows[].shard_sha256',
                  seed=seed,checkpoint=fields['checkpoint_sha256'],basis=ref.basis(seed,refs[seed]))
    check('common, per-release, member '+str(seed),
          [spec['shared']==common,spec['per_release']==stored,member==system],[True]*3)
pair(1, len(spec['shared'])==10 and len(spec['per_release'])==2,
     lambda:m.inventory(ref, data[8060], data[8061]+b' '))
ids = ((2065,36447877,1000090),(2065,36447878,1000090),(2065,36447904,1000090))
roots = ('/home/thsxw/wf_cg_dev_29o_a01/software','/home/thsxw/wf_cg_dev_29o_a01/oversight')
def installed(actual=ids, names=roots):
    return m._installed(data[7676],data[8003],actual,names) is None
pair(2, installed(), lambda:installed(ids[:2]+((2065,36447905,1000090),)))
pair(3, installed(), lambda:installed(names=(roots[0],'/fixture/elsewhere')))

# Signatures only, including both distinct same-named source functions.
tree = ast.parse(src)
def signature(pin, entry, attr, positional, change=False):
    fn, = [n for n in ast.parse(data[pin]).body if isinstance(n,ast.FunctionDef) and n.name==entry]
    call, = [n for n in ast.walk(tree) if isinstance(n,ast.Call) and
             getattr(n.func,'attr',None)==attr and len(n.args)==positional and
             (attr!='source' or (pin==7954)==(positional==0))]
    expected = [arg.arg for arg in fn.args.kwonlyargs]
    actual = [kw.arg for kw in call.keywords]
    if change:
        actual[actual.index('channels')] = 'channel'
    if sorted(actual)!=sorted(expected) or len(fn.args.args)!=positional:
        raise ValueError('keyword shape')
    return True
interfaces = [(7972,'connect','connect',0),(7954,'source','source',0),(7954,'_peer','_peer',6),
              (7945,'source','source',3),(7945,'parent','parent',2),(7932,'child_fields','fields',3)]
pair(4, all(signature(*args) for args in interfaces),lambda:signature(*interfaces[-1],change=True))
pair(5, str(m._path('/fixture/key'))=='/fixture/key',lambda:m._path('/fixture\\key'))

# Fake OS and in-memory files for all descriptor calls in this test. A path outside
# of the fixture map is a hard test failure. Nothing below touches an OS descriptor.
class Stream(io.BytesIO):
    def fileno(self):
        return 32
    def read(self,*args):
        fs.reads += 1
        return super().read(*args)
    def seek(self,*args):
        fs.seeks += 1
        return super().seek(*args)

class Fake:
    O_RDONLY,O_NOFOLLOW,O_CLOEXEC,O_NONBLOCK = 0,1,2,4
    pid = 81
    def __init__(self):
        self.blobs = {}
        self.calls = []
        self.reads = self.seeks = self.closed = 0
        self.parent = 2
        self.opened = 3
    def getpid(self):
        return self.pid
    def get_inheritable(self,n):
        assert n in (31,32)
        return False
    def lease(self,seed,event,key,path,digest):
        assert seed==first and path in self.blobs
        self.calls.append((seed,event,key))
        self.body = self.blobs[path]
        self.leaf = path.split('/')[-1]
        return 31,(1,2),(1,3,len(self.body),4,5)
    def stat(self,name,*,dir_fd,follow_symlinks):
        assert (name,dir_fd,follow_symlinks)==(self.leaf,31,False)
        return self.file_stat(3)
    def file_stat(self,ino):
        return NS(st_dev=1,st_ino=ino,st_mode=stat.S_IFREG|0o600,st_size=len(self.body),
                  st_mtime_ns=4,st_ctime_ns=5)
    def fstat(self,fd):
        assert fd in (31,32)
        if fd==31:
            return NS(st_dev=1,st_ino=self.parent,st_mode=stat.S_IFDIR|0o700)
        return self.file_stat(self.opened)
    def open(self,name,flags,*,dir_fd):
        assert (name,flags,dir_fd)==(self.leaf,7,31)
        return 32
    def close(self,fd):
        assert fd==32
        self.closed+=1
    def FileIO(self,fd,mode,closefd):
        assert (fd,mode,closefd)==(32,'rb',True)
        return Stream(self.body)

fs = Fake()
m.os,m.io = fs,fs
token,other = '1'*64,'2'*64
def fixture(name,body):
    path = '/fixture/'+name
    fs.blobs[path] = body
    return [path,sha(body)]

location = fixture('one',b'TEST')
def sample(**change):
    for k,v in change.items():
        setattr(fs,k,v)
    try:
        return m._body(fs.lease,first,token,'one',location)
    finally:
        fs.parent,fs.opened=2,3

pair(6, sample()==b'TEST', lambda:sample(parent=7))
pair(7, sample()==b'TEST', lambda:sample(opened=7))
check('close failed fd',fs.closed,1)
ok = sample()==b'TEST'
fs.blobs[location[0]]=b'XEST'
pair(8,ok,sample)
key = '%064x'%1
body = b'fixture shard'
s_pin = sha(body)
fixture(key+'.npz',body)
def fake_spec(duplicate=False):
    rows = [dict(window_id='%064x'%i,shard_sha256=s_pin) for i in range(1,2916)]
    if duplicate:
        rows[-1]['window_id']=key
    shared = {x:fixture(x,b'shared'+x.encode()) for x in spec['shared']}
    per = {x:fixture(x,b'fake-'+x.encode()) for x in ('dev_store','group_map')}
    header = fixture('header',b'header')
    index = fixture('bad' if duplicate else 'index',ref.canon(dict(windows=rows)))
    return dict(shared=shared,per_release=per,members=[
        dict(seed=first,basis=other,ledger_header=header,ledger_index=index,shard='/fixture/{window_id}.npz')])
fake = fake_spec()
auth = NS(reserve_public_inputs=lambda s,b:token,verified=lambda *a:True,attest=lambda *a:True)
def keeper(s=first,d=fake):
    k = m._Keeper(ref,d,auth,fs.lease)
    assert k.reserve_public_inputs(s,other)==token
    return k
k=keeper()
pair(9,k.document(token,'manifest')==b'sharedmanifest',lambda:k.document(token,'manifest'))
pair(10,k.seed==first,lambda:keeper(second))
pair(11,k.document(token,'folds')==b'sharedfolds',lambda:k.document(other,'folds'))
for x in sorted(k.documents):
    k.document(token,x)
def wrong_shard():
    alt=keeper()
    for x in sorted(alt.documents):
        alt.document(token,x)
    alt.shard(token,key,other)
pair(12,k.shard(token,key,s_pin)==body and k.verified(token,key,s_pin),wrong_shard)
pair(13,len(k.ledger)==2914,lambda:keeper(d=fake_spec(True)).document(token,'ledger_index'))

store=m._Store(first,fake,fs.lease)
reads,seeks=fs.reads,fs.seeks
with store.take_once(token) as stream:
    pair(14,(reads,seeks)==(fs.reads,fs.seeks) and stream.tell()==0,lambda:store.take_once(token))
alt=m._Store(first,fake,fs.lease)
with alt.take_once(token):
    pair(15,store.original_groups(token)==b'fake-group_map',lambda:alt.original_groups(other))

events=[]
class Desk:
    def __init__(self,*,control,store):
        self.store=store
    def admit(self,request):
        events.append('admit')
        return 'stub',token
    def acquire(self,e):
        events.append('acquire')
        return self.store.take_once(e)
    def groups(self,e):
        events.append('groups')
        return self.store.original_groups(e)
h=NS(HolderDesk=Desk,ref=ref,transfer_o=NS(plan_bytes=lambda plan:b''),_peer=lambda *args:events.append('peer'))
def holder(s=first,**change):
    candidate=m._Holder(h,first,fake,object(),fs.lease)
    fields={k:v[1] for k,v in fake['per_release'].items()}
    fields.update(change)
    assert candidate.admit(ref.canon(dict(address=dict(seed=s),basis=other,**fields)))==('stub',token)
    with candidate.acquire(token):
        return candidate.groups(token)==b'fake-group_map'

pair(16,holder(),lambda:holder(second))
pair(17,holder(),lambda:holder(group_map=other))
check('only positive cases reach desk',events,['admit','acquire','groups']*2)

plan_obj=NS(runtime='synthetic')
row=(first,'sim',b'binding')
summary=object()
batch=NS(prepare=lambda:(row,),entries=(((first,'sim','a','b'),summary),),
         accept=lambda plan:plan is plan_obj)
channels=object()
seen=[]
h.source=lambda **kw:batch
def transfer(obj,plan,seed,**fields):
    seen.append(obj is batch and plan is plan_obj and seed==first and
                fields['binding_bytes'] is row[2] and fields['summary'] is summary)
def parent(plan,seed,**fields):
    seen.append(fields['channels'] is channels)
    return 'only-parent'
def child(host,plan,seed,**fields):
    return host is h and fields['channels'] is channels and plan is plan_obj and seed==first
peer=NS(source=transfer,parent=parent)
def role(name):
    return m._Role(name,(h,peer,channels,child),fake,b'code',b'review','synthetic')
def source(s=first,which='source',witness=None):
    worker=role(which).source(batch='sim',custody=auth,witness=witness,lease=fs.lease)
    assert worker.prepare()==(row,) and worker.accept(plan_obj) is True
    worker.transfer(s,pid=91,proof={},entry='sim',token='sim',key='sim',root='sim',
                    child_ids=None,seconds=1,publish=None)
    return seen[-1] and events[-1]=='peer'
pair(18,source(witness=object()),lambda:source(which='holder',witness=object()))
pair(19,source(witness=object()),lambda:source(second,witness=object()))
pair(20,source(witness=object()),lambda:source(witness=auth))
check('same batch deliveries',seen,[True]*3)
def fields(plan):
    return role('child').child_fields(plan,first,binding_bytes=row[2],proof=None,provider=None,
        witness=None,take=None,journal=None,authority=None,receive_seconds=1)
pair(21,fields(plan_obj),lambda:fields(NS(runtime='other')))
owner=role('parent')
def enter():
    return owner.parent(plan_obj,first,loader='stub',watch=None,lifetime=1,grace=1,prepared=None,
                        prior=None,accepted=None)
pair(22,enter()=='only-parent' and seen==[True]*4,enter)
r=role('holder')
def wrong_pid():
    fs.pid+=1
    try:
        r.holder(first,control=auth,lease=fs.lease)
    finally:
        fs.pid-=1
pair(23,isinstance(role('holder').holder(first,control=auth,lease=fs.lease),m._Holder),wrong_pid)
# Two fabricated final boundary states. Do not run an old batch or dataset consumer.
def final_state(pending):
    z=keeper()
    z.documents=set()
    z.ledger={}
    z.pending=pending
    return z.attest(token,first,other,b'fake','fake')
pair(24,final_state(None),lambda:final_state((key,s_pin)))
check('cases completed',passed,list(cases))
catalog=ref.canon(spec)
with (here/'CATALOG_Q7.json').open('xb') as output:
    check('catalog bytes',output.write(catalog),len(catalog))
check('catalog sha256',sha((here/'CATALOG_Q7.json').read_bytes()),sha(catalog))
print('PASS Q7 PC ONLY. No real role, service, installed code, grant, input descriptor or business.')
