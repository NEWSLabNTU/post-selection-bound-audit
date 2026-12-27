"""Test only. Synthetic stand-in for the production module: same names and call shapes, random numbers instead of a network.
A row's answer depends on the bytes of its input alone; with one row per batch a small, fixed, larger-than-zero change is added."""
import hashlib,io,json,sys,time,types
from pathlib import Path
import numpy as np
FIX=json.loads(Path(__file__).with_name('fix.json').read_text())
AGENT_FIELDS=('obj_trajs','obj_trajs_mask','obj_trajs_pos','obj_trajs_last_pos')
WINDOW=('center_objects_world','map_center','track_index_to_predict')
A_S0,A_DEL,A_REP=0,1,2
SEED=None;RUN_IDENTITY=None;REGISTERED_IDENTITY='synthetic'
N2_EPSILONS=(0.01,0.1);NOISE_SEED=20261117;NOISE_EXP={'n1':1,'n2':2}
CODE=Path(__file__).resolve().parents[1]
WORK=CODE/'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work'
class Refused(Exception):pass
class Budget:
    def __init__(self,*a):pass
def canonical_json(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False)
def sha256_json(x):return hashlib.sha256(canonical_json(x).encode()).hexdigest()
def sha256_file(p):
    # Registered model files are named, not present: their registered digest is returned.
    return FIX['registered'].get(Path(p).name) or hashlib.sha256(Path(p).read_bytes()).hexdigest()
def shard_key(w):return hashlib.sha256(w.encode()).hexdigest()[:24]
def utc():return time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
def bitwise_equal(a,b):
    a,b=np.asarray(a),np.asarray(b)
    return a.dtype==b.dtype and a.shape==b.shape and a.tobytes()==b.tobytes()
def tensor_digest(built,j):
    h=hashlib.sha256()
    for f in AGENT_FIELDS:
        v=built[f][j];h.update(f.encode()+str(v.dtype).encode()+str(v.shape).encode());h.update(np.ascontiguousarray(v).tobytes())
    return h.hexdigest()
def n_valid(slots):return sum(s is not None for s in slots)
def build_actions(s0,cand,actions):
    out={f:np.repeat(s0[f][None],len(actions),axis=0) for f in AGENT_FIELDS}
    nv=int(sum(bool(s0['obj_trajs_mask'][s].any()) for s in range(32)))
    for j,(kind,o,i) in enumerate(actions):
        if kind==A_S0:continue
        for f in AGENT_FIELDS:
            out[f][j,o:nv-1]=s0[f][o+1:nv];out[f][j,nv-1]=0 if kind==A_DEL else cand[f][i]
    return out
editor=types.SimpleNamespace(build_actions=build_actions,n_valid=n_valid,tensor_digest=tensor_digest)
class Adapter:
    def __init__(self,model,nms,call,ident,device):self.ident=ident
    def forward(self,part,arrays,meta):
        n=len(part['obj_trajs']);one=n==1
        P,T=[],[]
        for j in range(n):
            g=np.random.Generator(np.random.PCG64(int(tensor_digest(part,j)[:16],16)))
            p=g.random(64)+.01;t=g.normal(size=(64,30,2))*5
            kind=int(g.integers(12));top=int(g.integers(64))
            p[top]=1.4
            if kind==0:p[(top+1)%64]=1.4*(1-1e-6)          # near tie, turns over in the one-row batch
            if one:
                t=t+g.normal(size=t.shape)*2e-6
                if kind==0:p[(top+1)%64]=1.4*(1+1e-6)
                if kind in (1,2):t[int(g.integers(64))]+=.004*(kind+1)   # one of 64 above 1 mm
                if kind==3:t[top]+=.002                      # the winner above 1 mm
            P.append((p/p.sum()).astype('<f4'));T.append(t.astype('<f4'))
        P,T=np.stack(P),np.stack(T)
        top=P.argmax(1);kept=np.argsort(-P,axis=1,kind='stable')[:,:6].astype('<i8')
        return dict(traj=T,probs=P,kept_ids=kept,kept_traj=T[np.arange(n)[:,None],kept],top1=top.astype('<i2'))
def run_window(adapter,meta,arrays,size):
    nv,L=n_valid(meta['slot_ids']),len(meta['cand_ids'])
    acts=[(0,-1,-1)]+[(1,o,-1) for o in range(1,nv)]+[(2,o,i) for o in range(1,nv) for i in range(L)]
    s0={f:arrays['s0_'+f] for f in AGENT_FIELDS};cand={f:arrays['cand_'+f] for f in AGENT_FIELDS}
    built=build_actions(s0,cand,acts);n=len(acts);got=[];sizes=[]
    for lo in range(0,n,size):
        part={f:built[f][lo:lo+size] for f in AGENT_FIELDS};got.append(adapter.forward(part,arrays,meta));sizes.append(len(part['obj_trajs']))
    out={k:np.concatenate([g[k] for g in got]) for k in got[0]}
    out.update(a_type=np.array([a[0] for a in acts],np.int8),o_slot=np.array([a[1] for a in acts],np.int16),i_index=np.array([a[2] for a in acts],np.int32))
    for f in WINDOW:out['w_'+f]=arrays['w_'+f]
    return out,dict(meta,n_actions=n,batches=sizes,tensor_sha256=[tensor_digest(built,j) for j in range(n)],post_ids=[],fixed_window_fields_sha256='x')
def readback(folder):
    head=json.loads((folder/'HEADER.json').read_bytes());rows=[]
    for line in (folder/'LEDGER.jsonl').read_bytes().splitlines():
        r=json.loads(line);raw=(folder/r['file']).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=r['sha256']:raise Refused('shard')
        with np.load(io.BytesIO(raw)) as z:side=json.loads(bytes(z['side_json']))
        rows.append(dict(window_id=r['window_id'],actions=r['n_actions'],batches=side['batches']))
    return dict(windows=rows,labels_read=False,model=head['model'],packing=head['packing'])
entry=types.SimpleNamespace(FRAME='synthetic frame',WINDOW_FIELDS=WINDOW,run_window=run_window,readback=readback)
def load_window(inputs,item):
    raw=(inputs/item['file']).read_bytes();h=hashlib.sha256(raw).hexdigest()
    with np.load(io.BytesIO(raw)) as z:arrays={k:z[k] for k in z.files}
    return item['meta'],arrays,h,None
def s4b_check(adapter,meta,arrays):return dict(verdict='pass',rows=128)
def noise_stream(kind,amp,index):return np.random.Generator(np.random.PCG64(np.random.SeedSequence([NOISE_SEED,NOISE_EXP[kind],amp,index])))
def n2_perturb(*a):raise Refused('entry noise is not used here')
def noise_n2_window(adapter,meta,arrays,amp,budget,rec):
    out,side=run_window(adapter,meta,n2_perturb_now(meta,arrays,amp),128);side['epsilon_m']=N2_EPSILONS[amp];return out,side
class _T:
    __version__='2.11.0+cu128';prec='medium';det=False
    version=types.SimpleNamespace(cuda='12.8')
    def get_float32_matmul_precision(self):return self.prec
    def set_float32_matmul_precision(self,v):self.prec=v
    def use_deterministic_algorithms(self,v):self.det=v
    def are_deterministic_algorithms_enabled(self):return self.det
    def is_deterministic_algorithms_warn_only_enabled(self):return False
torch=_T()
torch.backends=types.SimpleNamespace(cuda=types.SimpleNamespace(matmul=types.SimpleNamespace(allow_tf32=False)),
    cudnn=types.SimpleNamespace(allow_tf32=False,benchmark=False,version=lambda:91900))
torch.cuda=types.SimpleNamespace(device_count=lambda:1,current_device=lambda:0,set_device=lambda d:None,
    get_device_properties=lambda i:types.SimpleNamespace(uuid=FIX['gpu'].removeprefix('GPU-')))
mtr_adapter=types.SimpleNamespace(Adapter=Adapter)
mtr_predictions=None
def load_run_config(path,sha):
    need={k:FIX['env'][k] for k in ('CUDA_DEVICE_ORDER',)}
    v=dict(required_process_env=dict(need,CUDA_VISIBLE_DEVICES='x'),unitraj_root='/old/src',upstream_config_yaml=dict(path='/old/src/a.yaml'),
           method_yaml=dict(path='/old/src/b.yaml'),mtr=dict(anchors=dict(path='x',sha256=FIX['registered']['intention_A.pkl'])))
    return None,v,None
def import_entry_package(p,values):return {},'synthetic entry code'
def build_route_model(mods,values,path,receipt):
    return None,None,dict(mtr_source_sha256=FIX['registered']['mtr_source'],nms_source_sha256=FIX['registered']['nms_source'])
