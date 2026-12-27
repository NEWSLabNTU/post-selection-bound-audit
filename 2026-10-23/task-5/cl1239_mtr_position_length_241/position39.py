"""CL1239 diagnostic, one process per seed. No ledger writing."""
from deps39 import paths,segof,PICKS,GPU,load,sha,P
import sys,os,json,time,hashlib
import noise_reg as r
import host_check
import verify_zero_seg as v
b,z,np=r.b,r.z,r.np
torch=b.torch
s=os.environ['CURVE_SEED']
root,rt,pkg,hcheck=paths(s)
def emit(event_name,**data):
    print('MECH39',json.dumps(dict(event=event_name,seed=s,time=b.utc(),**data),sort_keys=True,allow_nan=False),flush=True)
assert __debug__ and os.getcwd()==str(rt) and os.environ['CUDA_VISIBLE_DEVICES']==GPU
assert torch.cuda.is_available() and torch.cuda.device_count()==1 and host_check.card_in_use(b)==GPU
assert P(host_check.__file__)==pkg/'host_check.py' and P(v.__file__)==pkg/'verify_zero_seg.py'
assert b.SEED==20261000+int(s)
host_check.require(str(hcheck),rt,b.SEED,'formal',z)
assert all(v.sha_file(path)==v.EXPECT_CODE[P(path).name] for path in (b.__file__,b.editor.__file__,b.entry.__file__,b.mtr_adapter.__file__,r.__file__,r.c.__file__))
inp=rt/'full_inputs'
items=load(inp/'INPUT.json')['windows']
formal=v.lines_of(pkg/('formal_LEDGER_s'+s+'.jsonl'))
adapter,ident,entry=z.build_real(rt)
assert ident['checkpoint_sha256']==z.CKPT_SHA
F=b.AGENT_FIELDS
K=('traj','probs','kept_ids','top1')
def settings():
    return dict(tf32_matmul=torch.backends.cuda.matmul.allow_tf32,tf32_cudnn=torch.backends.cudnn.allow_tf32,matmul_precision=torch.get_float32_matmul_precision(),cudnn_benchmark=torch.backends.cudnn.benchmark,cudnn_deterministic=torch.backends.cudnn.deterministic,deterministic=torch.are_deterministic_algorithms_enabled(),warn_only=torch.is_deterministic_algorithms_warn_only_enabled(),workspace=os.environ.get('CUBLAS_WORKSPACE_CONFIG'),torch_version=str(torch.__version__),cuda=str(torch.version.cuda),device=host_check.card_in_use(b))
initial=settings()
emit('READY',flags=initial,checkpoint=z.CKPT_SHA,model=ident['mtr_source_sha256'])
def count(a):
    return a['obj_trajs_mask'].any(-1).sum(-1)
def prepare(k):
    item=items[k]
    m,a,_,_=b.load_window(inp,item)
    seg=segof(s,k)
    f=formal[k]
    rr=next(l for l in v.lines_of(seg/'R_WINDOWS.jsonl') if l['ordinal']==k)
    row=next(l for l in v.lines_of(seg/'n2/LEDGER.jsonl') if l['ordinal']==k)
    assert m['window_id']==rr['window_id']==f['window_id']==row['window_id'] and not rr['pass']
    pred,side=v.read_shard(seg/'n2'/row['file'],row['sha256'])
    n=v.check_keys(pred,m)
    assert n==f['n_actions'] and v.chunks(n)==side['batches'] and side['epsilon_m']==0 and side['seed']==b.SEED
    assert v.formal_sha(pred,side,item,(inp/item['file']).read_bytes(),b.SEED,z.CKPT_SHA)==f['sha256']
    S,C=({f:a[p+f] for f in F} for p in ('s0_','cand_'))
    actions=b.editor.enumerate_actions(m['slot_ids'],m['cand_ids'])
    size=side['batches'][0]
    assert actions==v.key_list(m) and size==min(n,128) and actions[0]==(0,-1,-1)
    orig=b.editor.build_actions(S,C,actions[:size])
    assert [b.editor.tensor_digest(orig,j) for j in range(size)]==side['tensor_sha256'][:size]
    ref={key:pred[key][0] for key in K}
    return m,a,rr,S,C,orig,ref,actions

def cell(group,k,size,j):
    assert len(orig[F[0]])==128 and 0<=j<size<=128
    x={f:orig[f][:size].copy() for f in F}
    for f in F:
        x[f][j]=S[f]
        assert b.bitwise_equal(x[f][j],S[f])
        assert b.bitwise_equal(x[f][:j],orig[f][:j]) and b.bitwise_equal(x[f][j+1:],orig[f][j+1:size])
    assert b.editor.tensor_digest(x,j)==b.editor.tensor_digest(S)
    y=adapter.forward(x,a,m)
    assert y['traj'].shape==(size,64,30,2)
    q={key:y[key][j:j+1] for key in K}
    r=v.compare_rows(q,ref)
    same={name:b.bitwise_equal(y[name][j],ref[name]) for name in K}
    assert settings()==initial
    emit('CELL',group=group,k=k,rows=size,j=j,agents=int(count(x).sum()),native_prefix_agents=int(count(orig)[:size].sum()),max_six_m=r['max_six_m'],max64_m=r['max_64_m'],max_prob=r['max_prob'],bitwise=all(same.values()),equal_by_key=same,top1_same=r['top1_differs']==0)
for k in PICKS[s]:
    m,a,rr,S,C,orig,ref,acts=prepare(k)
    for j in [0,1,31,63,127]:
        cell('P',k,128,j)
    for length in [1,6,7,19,43,58,93,125]:
        cell('L',k,length,0)
assert initial==settings() and len(adapter.batch_sizes)==13*len(PICKS[s])
emit('DONE',batches=len(adapter.batch_sizes),flags=settings(),windows=len(PICKS[s]))
