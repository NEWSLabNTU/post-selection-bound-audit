"""HP07-a04. In-domain implementation. The operator binds the exact deployed manifest
and PC prelog through the original authenticated launcher, outside this import tree."""
import sys,os,stat,hashlib,importlib,socket,subprocess,resource,time
from contextlib import contextmanager
from pathlib import Path
from cl1307_hp_heldout import parent_r2 as parent,weights
from cl1307_hp_heldout.sources import SCOPE
from cl1306_keyan10.auto.core import resident
from .workers import Workers
from .receipt import need,wire,put,combined,RUN,SEEDS
from .ledger import GRANT,Counter,pin,plan
from .dispatch import dispatch
GPU='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
BASE=Path('/home/thsxw/cl131/cl1005_multiobj/heldout/pair1303_a04')
def sha(b):return hashlib.sha256(b).hexdigest()
def size():
    return int(next(s.split()[1] for s in Path('/proc/meminfo').read_text().splitlines() if s.startswith('MemAvailable:')))*1024
def smi(q):
    return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-'+q,'--format=csv,noheader,nounits'],
         stderr=subprocess.DEVNULL,timeout=40,stdin=subprocess.DEVNULL).decode('ascii').strip()
def available():
    uid,m=smi('gpu=uuid,memory.free').split(', ')
    need(uid==GPU and smi('compute-apps=pid')=='')
    return int(m)*1048576
def match(p,d):
    need(p.resolve(strict=True)==p and p.is_file() and sha(p.read_bytes())==d)
def libs():
    names=sorted({s.split()[-1] for s in Path('/proc/self/maps').read_text().splitlines()
        if '.so' in s and any(i in s for i in ('libcuda','libtorch','libcublas','libcudnn'))})
    need(any('libcuda' in s for s in names))
    return names
class Site(Workers):
    grant=GRANT;scope=SCOPE;run_id=RUN
    def __init__(self,record,base,files):
        self.record=record;self.base=base;self.files=files;self.tree=sha(wire(sorted(files.items())))
        self.domain=str(BASE/RUN)
        self.parent_pid=os.getpid()
        self.ready=False;self.tasks={};self.sockets={};self.completed={};self.parent_records=self
        self.bound=False;self.fd=None;self.proof=None
    def require_ref(self,k):
        x=self.record['evidence'][k]
        need(len(x)==64 and len(bytes.fromhex(x))==32 and int(x,16)>0)
        return True
    def owner_grant_and_counter_committed(self):
        r=self.record
        need((r['grant'],r['run'],r['scope'],r['authority'],r['tree'])==(GRANT,RUN,SCOPE,
            '12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672',self.tree))
        need(r['objects']==[list(x) for x in plan()] and r['host']==socket.gethostname() and r['uid']==os.geteuid()!=0)
        return all(self.require_ref(k) for k in ('technical_review','pc_prelog','origin_admission','mtr_accept_release'))
    def pair_and_history_admitted(self,r,s):return r==RUN and s==SEEDS and self.record['phases']==['H','pair']
    def verified_bytes_policy_bound(self):
        # Policy before opening. Success for any member requires the existing
        # same-FD reader, verified bytes and closure in the original counter.
        refs=self.record['evidence']
        need(refs['lifetime_decision']=='d5e73c88931ceda0b9821fc7b35fd49b0cfce24bbc09eb7d52220c48382939dd')
        need(refs['bytes_decision']=='2441bfab72f3310e7d4eb49bbd8389ba9a1da5480fcc4012ddb945bde0c09d1c')
        need(self.record['objects']==[list(x) for x in plan()])
        return self.require_ref('origin_admission') and self.require_ref('original_domain')
    def isolation_and_restricted_exit_proven(self):return self.require_ref('original_domain')
    def evaluate_or_reopen_enabled(self):return self.record['operations']!=['cpu_once','gpu0_once']
    def supervised_parent_tree_pinned(self):
        need(self.base.resolve(strict=True)==self.base and self.tree==self.record['tree'])
        need(sys.flags.isolated and not sys.flags.optimize and sys.dont_write_bytecode)
        need(os.environ.get('CUDA_VISIBLE_DEVICES')=='0' and os.environ.get('CUDA_DEVICE_ORDER')=='PCI_BUS_ID')
        need(os.environ.get('CUBLAS_WORKSPACE_CONFIG')==':4096:8')
        need(os.environ.get('OPENBLAS_NUM_THREADS')==os.environ.get('OMP_NUM_THREADS')=='1')
        need(len(os.listdir('/proc/self/task'))==1)
        need(os.getpid()==self.parent_pid and self.record['python']==sys.executable)
        match(Path(sys.executable).resolve(),self.record['python_sha256'])
        for rel,d in self.files.items():match(self.base/rel,d)
        return True
    def cpu_memory_budget_proven(self):
        if self.bound:return self.budget
        m=self.record['budget'];self.gpu=m['gpu']
        self.budget=resident.reserve(size(),m['planned'],{int(k):v for k,v in m['cpu_h'].items()},
            {int(k):v for k,v in m['process_allowance'].items()},dict(self.gpu,free=available()))
        return self.budget
    def quarantine_ready(self):
        st=os.fstat(self.fd)
        return stat.S_ISDIR(st.st_mode) and stat.S_IMODE(st.st_mode)==0o700 and st.st_uid==os.geteuid()
    def bind_sources_without_reopen(self):
        need(not self.bound);self.bound=True;return True
    def same_bound_sources(self,g):return self.bound and g==GRANT
    def verified_modules(self,core,deps,combo):
        for rel,d in core.items():need(self.files['cl1306_keyan10/auto/'+rel]==d)
        for rel,d in combo.items():need(self.files['cl1307_hp_combo/'+rel]==d)
        loaded={}
        for rel in list(deps)+['ho_common.py','cl1005_core.py','ho_core.py']:
            if rel in deps:need(self.files[rel]==deps[rel])
            name=rel.removesuffix('.py').removesuffix('/__init__').replace('/','.')
            mod=importlib.import_module(name)
            need(Path(mod.__file__).resolve()==self.base/rel)
            loaded[name]=mod
        return loaded
    def approved_input_pins(self,s):return pin(s)
    def member(self,*args):return self.counter.member(*args)
    def device_clear(self):return available()>sum(self.gpu.values())
    def updated_cpu_and_device_capacity(self):
        return size()>sum(self.record['budget']['planned'].values()) and self.device_clear()
    def confirm_all_three_historical_checks(self):
        need(self.historical_receipts_same_grant(SEEDS))
        self.history=self.counter.close()
        put(self.fd,'cpu.closed',wire([self.history,[t.ref for t in self.tasks.values()],self.tree,time.time_ns()]))
        return True
    def confirm_mtr06_released_and_lease_241_gpu0(self):
        need(self.history and self.require_ref('mtr_accept_release') and self.device_clear())
        self.ready=True;return True
    def model_source_manifest(self):return (self.base/'bound_seed2.json').read_bytes()
    def attest_model_tree(self,tree,d):
        need(tree==weights.TREE)
        for k in ('unitraj/models/autobot/autobot.py','unitraj/models/base_model/base_model.py',
                  'unitraj/datasets/common_utils.py','unitraj/configs/config.yaml','unitraj/configs/method/autobot.yaml'):
            match(Path(tree)/k,d[k])
        return True
    def check_loaded_model_code(self,mod,d):
        return Path(mod.__file__).resolve()==Path(weights.TREE)/'unitraj/models/autobot/autobot.py'
    def accept_actual_runtime(self,s,info,header):
        self.identity=info
        need(s==self.seed and all(info[k]==header[k] for k in ('checkpoint_sha256','config_fingerprint','autobot_sha256',
            'run_id','global_step','epoch_completed','matmul_precision','deterministic')))
        return True
    def attest_runtime(self,s,ad):
        t=ad.torch
        need(self.verify_barrier_and_device_lease(s,GRANT) and ad.identity==self.identity)
        need(ad.model.training is False and t.cuda.device_count()==1 and t.cuda.current_device()==0)
        need(t.get_float32_matmul_precision()=='highest' and t.are_deterministic_algorithms_enabled())
        need(t.backends.cudnn.deterministic and not t.backends.cudnn.benchmark)
        import hp07_fd
        need(smi('gpu=uuid')==GPU==hp07_fd.GPU and hp07_fd.attest(self) is True)
        return True
    def verify_frozen_runtime(self,s,ad):return self.attest_runtime(s,ad)
    def record_model_completion(self,s,identity,calls,items):
        need(identity==self.identity and calls>0 and items>0)
        self.envdigest=put(self.fd,str(s)+'.env',wire([s,os.getpid(),self.born,GPU,identity,libs(),calls,items,
            resource.getrusage(resource.RUSAGE_SELF).ru_maxrss]))
        return True
    def original_exits_and_eof_bound(self,seeds):return tuple(self.completed)==seeds and all(t.reaped for t in self.tasks.values())
    def counters_reconciled(self):return self.counter.fd is None and all(len(c['weight'])==64 for c in self.completed.values())
    def only_approved_restricted_scalars_and_index(self):return self.quarantine_ready() and not self.evaluate_or_reopen_enabled()
    def commit_restricted_summary_only(self,results):
        self.proof=combined(self.fd,GRANT,results,self.completed);return True
    def first_descriptor(self,opened,ticket):
        need(ticket.book is self.counter and self.counter.seq==1 and not hasattr(self,'first_ns'))
        self.first_ns=opened
        put(self.fd,'first.fd',wire([RUN,GRANT,self.parent_pid,opened,self.counter.chain.hex()]))
    def durable_pending_pc(self):
        # Only the administrative projection. The private summary is never reopened.
        children={s:{k:self.completed[s][k] for k in ('process','exit','raw_wait','weight')}
                  for s in SEEDS}
        put(self.fd,'admin.closed',wire([RUN,GRANT,self.first_ns,self.history,self.proof,children]))
        self.pending=put(self.fd,'pending.pc',wire([RUN,GRANT,self.history,self.proof,'PENDING_PC',time.time_ns()]))
        return True
    def close_projection_lifetime(self,r):return r==RUN and bool(self.pending)
    @contextmanager
    def consumed_scope(self,scope):
        need(scope==SCOPE and self.owner_grant_and_counter_committed() and self.supervised_parent_tree_pinned())
        need(self.isolation_and_restricted_exit_proven() and self.verified_bytes_policy_bound())
        need(BASE.resolve(strict=True)==BASE and not self.evaluate_or_reopen_enabled())
        statv=os.statvfs(BASE);need(statv.f_bavail*statv.f_frsize>=2**31)
        os.mkdir(self.domain,0o700)
        self.fd=os.open(self.domain,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
        try:
            need(self.quarantine_ready())
            put(self.fd,'intent',wire([self.parent_pid,self.record,time.time_ns()]))
            self.counter=Counter(self.fd)
            yield self
        except BaseException as exc:
            self.fault_location(exc)
            self.stop();put(self.fd,'stop',wire([RUN,GRANT,'LOCK',time.time_ns()]));raise
        finally:os.close(self.fd)
def execute(admission,base,files):
    # Admission is already authenticated out of band. No token, default, or local CLI path.
    site=Site(admission,base,files)
    dispatch(parent.Authority(site))
    return site.pending
