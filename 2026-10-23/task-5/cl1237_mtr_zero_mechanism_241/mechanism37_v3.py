"""CL1237 diagnostic, one process per seed. No ledger writing."""
from deps37 import paths,segof,PICKS,GPU,load,sha,P
import sys,os,json,time,hashlib
import noise_reg as r
import host_check
import verify_zero_seg as v
b,z,np=r.b,r.z,r.np
torch=b.torch
s=os.environ['CURVE_SEED']
root,rt,pkg,hcheck=paths(s)
def emit(event_name,**data):
    print('MECH37',json.dumps(dict(event=event_name,seed=s,time=b.utc(),**data),sort_keys=True,allow_nan=False),flush=True)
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
def compare(y,ref):
    got={key:y[key][:1] for key in K}
    assert got['traj'].shape==(1,64,30,2)
    e=v.compare_rows(got,ref)
    return e['max_six_m'],e['top1_differs']==0,all(b.bitwise_equal(y[key][0],ref[key]) for key in K),e['max_prob']
def controls(k,m,a,orig,ref):
    donor=5304
    dm,da,_,ds,dc,_,_,acts=prepare(donor)
    assert dm['window_id']!=m['window_id'] and dm['dataset_name']==m['dataset_name'] and dm['center_objects_type']==m['center_objects_type']
    assert len(acts)>=159 and all(q[0]==1 for q in acts[1:32]) and all(q[0]==2 for q in acts[32:159])
    base=count(orig)
    for mode,ids in [('other_equal',list(range(1,128))),('other_changed',list(range(128,159))+list(range(32,128)))]:
        other=b.editor.build_actions(ds,dc,[acts[j] for j in ids])
        x={f:np.concatenate([orig[f][:1],other[f]]) for f in F}
        assert all(b.bitwise_equal(x[f][0],orig[f][0]) for f in F)
        valid=count(x)
        assert len(valid)==len(base)==128
        if mode=='other_equal':
            assert np.array_equal(valid,base)
        else:
            assert int(valid.sum())==int(base.sum())+31
        # Adapter broadcasts one map by default. Inject each companion's own map in memory at its prediction call.
        original_entry=adapter.entry
        calls=[]
        def with_maps(model,batch):
            d=batch['input_dict']
            for key in ['map_polylines','map_polylines_mask','map_polylines_center']:
                native=d[key]
                alt=torch.from_numpy(da['w_'+key].copy()).to(native.device)
                assert native.shape[1:]==alt.shape and alt.dtype==native.dtype
                native[1:].copy_(alt.expand_as(native[1:]))
                assert torch.equal(native[0],torch.from_numpy(a['w_'+key].copy()).to(native.device))
            calls.append(1)
            return original_entry(model,batch)
        adapter.entry=with_maps
        try: y=adapter.forward(x,a,m)
        finally: adapter.entry=original_entry
        assert calls==[1]
        delta,t,equal,dp=compare(y,ref)
        emit('CONTROL',k=k,kind=mode,donor=donor,rows=len(valid),native_agents=int(base.sum()),agents=int(valid.sum()),max_six_m=delta,top1_same=t,bitwise=equal,max_prob=dp)
for k in PICKS[s]:
    m,a,rr,S,C,orig,ref,acts=prepare(k)
    if s=='08' and k==5660:
        controls(k,m,a,orig,ref)
        continue
    table=b.noise_tries('n1',m,0)
    n=len(table['try_index'])
    tail=n%128 or 128
    assert (n,tail)==(rr['rows'],rr['last_batch_rows'])
    # Restore one zero probe at a time, at row 0 of its actual S0 batch.
    start=0 if (s=='08' and k==5660) else n-tail
    size=len(orig[F[0]])
    valid=int(count(orig).sum())
    for lo in range(start,n,128):
        hi=min(n,lo+128)
        X,_,_=b.build_noise_batch('n1',S,table,lo,hi,0.0)
        assert all(b.bitwise_equal(X[f],np.repeat(S[f][None],hi-lo,axis=0)) for f in F)
        eq=flips=0
        mx=mp=0.
        for j in range(hi-lo):
            for f in F:orig[f][0]=X[f][j]
            assert b.editor.tensor_digest(orig,0)==b.editor.tensor_digest(S)
            diff,top,exact,dp=compare(adapter.forward(orig,a,m),ref)
            eq+=int(exact); flips+=int(not top)
            mx=max(mx,diff);mp=max(mp,dp)
        emit('RESTORE',k=k,part='tail' if hi==n else 'full',n1=n,lo=lo,hi=hi,rows=hi-lo,original_size=size,agents=valid,old_window_max=rr['max_six_m'],old_full_max=rr['full_batches_max_six_m'],max_six_m=mx,top1_flips=flips,bitwise_rows=eq,max_prob=mp)
assert initial==settings()
emit('DONE',batches=len(adapter.batch_sizes),flags=settings(),windows=len(PICKS[s]))
