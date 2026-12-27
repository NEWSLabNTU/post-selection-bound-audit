"""CL1254A. Selected target rows only. No result scoring or production writes."""
import os,sys,hashlib,json,io,time
from pathlib import Path as P
s=sys.argv[1]
D=P(__file__).resolve().parent
R=P.cwd()
A=P('/var/tmp/thsxw_mtr_womd07_139_20261210')
sys.path[0]=str(R)
from importlib import import_module
prod=import_module('production_s'+s)
b=prod.b
np,T=b.np,b.torch
def say(key,**kw):print(key,json.dumps(kw,allow_nan=False),flush=True)
def require(ok,what):
    if not ok:raise RuntimeError(str(what))
def load(p):return json.loads(P(p).read_bytes())
def sha(data):return hashlib.sha256(data).hexdigest()
def eq(a,b):return a.shape==b.shape and a.dtype==b.dtype and a.tobytes()==b.tobytes()
def order(p):return [json.loads(z) for z in p.read_bytes().splitlines()]
def diff(a,b):return float(abs(a.astype(np.float64)-b.astype(np.float64)).max())
def profile(adapter,x,arrays,m,pos):
    # Flattened valid-point and valid-polyline axes are packed batch first.
    N=len(x['obj_trajs'])
    obj=x['obj_trajs_mask'].astype(bool)
    mp=np.broadcast_to(arrays['w_map_polylines_mask'].astype(bool),(N,)+arrays['w_map_polylines_mask'].shape)
    lens={'agent':obj,'map':mp}
    lens['tokens']=np.concatenate([obj.any(-1),mp.any(-1)],1)
    hooks=[];tr={}
    def watch(name,module,axis):
        def observe(mod,args,y):
            shape=list(y.shape)
            if axis=='row': z=y[pos]
            elif axis=='query':z=y.reshape(64,N,-1)[:,pos]
            elif axis=='head':z=y.reshape(N,64,-1)[pos]
            else:
                mask=lens[axis.split('.')[0]]
                if axis.endswith('.valid'):mask=mask.any(-1)
                total=mask.reshape(N,-1).sum(1)
                require(int(total.sum())==shape[0],(name,shape,total.tolist()))
                lo=int(total[:pos].sum())
                z=y[lo:lo+int(total[pos])]
            tr[name]=(shape,z.detach().cpu().numpy().copy())
        hooks.append(module.register_forward_hook(observe))
    enc=adapter.model.context_encoder
    for key in ('agent','map'):
        mod=getattr(enc,key+'_polyline_encoder')
        for sub in ('pre_mlps','mlps','out_mlps'):
            seq=getattr(mod,sub)
            if seq is not None:
                for j,layer in enumerate(seq):
                    watch(key+'.'+sub+'.'+str(j),layer,key+('.valid' if sub=='out_mlps' else ''))
        watch(key+'.polyline',mod,'row')
    for j,layer in enumerate(enc.self_attn_layers):watch('encoder.'+str(j),layer,'tokens')
    dec=adapter.model.motion_decoder
    for sub in ('query_feature_fusion_layers','motion_cls_heads','motion_reg_heads'):
        for j,layer in enumerate(getattr(dec,sub)):watch(sub+'.'+str(j),layer,'query' if 'fusion' in sub else 'head')
    try: pred=adapter.forward(x,arrays,m)
    finally:
        for h in hooks:h.remove()
    return pred,tr
def first(t,u):
    require(list(t)==list(u),'hook order')
    for k,(shape,v) in t.items():
        other,w=u[k]
        require(v.shape==w.shape and v.dtype==w.dtype,(k,v.shape,w.shape))
        if not eq(v,w):
            return dict(module=k,shape1=shape,shape2=other,aligned=list(v.shape),dtype=str(v.dtype),max_abs=diff(v,w))
    return None
def compare(p,q,i,j):
    return dict(max_xy_m=diff(p['traj'][i],q['traj'][j]),max_dp=diff(p['probs'][i],q['probs'][j]),top=[int(p['top1'][i]),int(q['top1'][j])],kept_changed=not eq(p['kept_ids'][i],q['kept_ids'][j]))
def build():
    from pathlib import Path
    RUNTIME=R
    S07=A
    RUN_SHA,CKPT_SHA=prod.RUN_SHA,prod.CKPT_SHA
    if s=='07':
        cfg = RUNTIME / "config_s07_a0008.json"
        _, values, _ = b.load_run_config(str(cfg), RUN_SHA)
        expected = {k:v for k,v in values["required_process_env"].items() if k != "CUDA_VISIBLE_DEVICES"}
        if {k:os.environ.get(k) for k in expected} != expected:
            raise b.Refused("production environment differs")
        shared = RUNTIME / "shared"
        old = Path(values["unitraj_root"])
        values["unitraj_root"] = str(shared / "src")
        for name in ("upstream_config_yaml", "method_yaml"):
            x = values[name]
            x["path"] = str(shared / "src" / Path(x["path"]).relative_to(old))
        values["mtr"]["anchors"]["path"] = str(shared / "intention_A.pkl")
        if b.sha256_file(values["mtr"]["anchors"]["path"]) != values["mtr"]["anchors"]["sha256"]:
            raise b.Refused("anchor digest differs")
        if (b.torch.__version__, b.torch.version.cuda) != ("2.11.0+cu128", "12.8"):
            raise b.Refused("production Torch or CUDA differs")
        mods, entry_code = b.import_entry_package(str(shared / "entry_evo"), values)
        path = RUNTIME / "epoch=040-bc707b8aed7014791.ckpt.replica"
        receipt_path = path.with_name(path.name + ".tensor_digests.json")
        receipt = json.loads(receipt_path.read_bytes())
        if b.sha256_file(str(path)) != CKPT_SHA or receipt["identity"] != b.REGISTERED_IDENTITY:
            raise b.Refused("checkpoint digest or seed identity differs")
        ckpt = {"checkpoint_path": str(path)}
        run_record = {"terminal_native_seed": b.SEED, "completed_epochs": 40, "global_step": 76040,
                      "source_receipt": "241 SSH #6681/#6697", "tensor_receipt_sha256": b.sha256_file(str(receipt_path))}
        model, nms, info = b.build_route_model(mods, values, str(path), receipt)
        b.torch.cuda.set_device("cuda:0")
        ident = {"seed": b.SEED, "mode": "real", "device": "cuda:0", "torch": b.torch.__version__,
                 "matmul_precision": b.torch.get_float32_matmul_precision(), "prediction_entry": "trial_eval.mtr_predictions",
                 "entry_sha256": b.sha256_file(str(b.CODE / "cl722_mtr_trial_dispatch/trial_eval.py")),
                 "checkpoint_sha256": CKPT_SHA, "checkpoint": ckpt["checkpoint_path"], "epoch": 40,
                 "run_identity": b.RUN_IDENTITY, "mtr_source_sha256": info["mtr_source_sha256"],
                 "nms_source_sha256": info["nms_source_sha256"], "anchors_sha256": values["mtr"]["anchors"]["sha256"],
                 "run_config_sha256": RUN_SHA}
        adapter = b.mtr_adapter.Adapter(model, nms, b.mtr_predictions, ident, "cuda:0")
    if s=='08':
        cfg = RUNTIME / "config_s08_a0004.json"
        _, values, _ = b.load_run_config(str(cfg), RUN_SHA)
        expected = {k:v for k,v in values["required_process_env"].items() if k != "CUDA_VISIBLE_DEVICES"}
        if {k:os.environ.get(k) for k in expected} != expected:
            raise b.Refused("production environment differs")
        shared = S07 / "shared"
        old = Path(values["unitraj_root"])
        values["unitraj_root"] = str(shared / "src")
        for name in ("upstream_config_yaml", "method_yaml"):
            x = values[name]
            x["path"] = str(shared / "src" / Path(x["path"]).relative_to(old))
        values["mtr"]["anchors"]["path"] = str(shared / "intention_A.pkl")
        if b.sha256_file(values["mtr"]["anchors"]["path"]) != values["mtr"]["anchors"]["sha256"]:
            raise b.Refused("anchor digest differs")
        if (b.torch.__version__, b.torch.version.cuda) != ("2.11.0+cu128", "12.8"):
            raise b.Refused("production Torch or CUDA differs")
        mods, entry_code = b.import_entry_package(str(shared / "entry_evo"), values)
        path = RUNTIME / "epoch=040-bc75ecbce4eb34e50.ckpt.replica"
        receipt_path = path.with_name(path.name + ".tensor_digests.json")
        receipt = json.loads(receipt_path.read_bytes())
        if b.sha256_file(str(path)) != CKPT_SHA or receipt["identity"] != b.REGISTERED_IDENTITY:
            raise b.Refused("checkpoint digest or seed identity differs")
        ckpt = {"checkpoint_path": str(path)}
        run_record = {"terminal_native_seed": b.SEED, "completed_epochs": 40, "global_step": 76040,
                      "source_receipt": "NAS replica epoch=040-bc75ecbce4eb34e50.ckpt.replica sha256 372280801a46eed81cde5e510be8a49da1ec0ef8799114e4146cd62e699751f6, tensor receipt sha256 96dccc6b15c56b5b2808817e44e2b6bd71ca0cff3e1715be5e54d5b413e4dba7; terminal judged from the NAS replica and receipt (CL1017-17)", "tensor_receipt_sha256": b.sha256_file(str(receipt_path))}
        model, nms, info = b.build_route_model(mods, values, str(path), receipt)
        b.torch.cuda.set_device("cuda:0")
        ident = {"seed": b.SEED, "mode": "real", "device": "cuda:0", "torch": b.torch.__version__,
                 "matmul_precision": b.torch.get_float32_matmul_precision(), "prediction_entry": "trial_eval.mtr_predictions",
                 "entry_sha256": b.sha256_file(str(b.CODE / "cl722_mtr_trial_dispatch/trial_eval.py")),
                 "checkpoint_sha256": CKPT_SHA, "checkpoint": ckpt["checkpoint_path"], "epoch": 40,
                 "run_identity": b.RUN_IDENTITY, "mtr_source_sha256": info["mtr_source_sha256"],
                 "nms_source_sha256": info["nms_source_sha256"], "anchors_sha256": values["mtr"]["anchors"]["sha256"],
                 "run_config_sha256": RUN_SHA}
        adapter = b.mtr_adapter.Adapter(model, nms, b.mtr_predictions, ident, "cuda:0")
    return adapter,ident,entry_code
inputs=A/'full_inputs'
manifest,selection,_=prod.load_inputs(inputs)
hdr=load('production/formal/HEADER.json')
identities=[load('production/'+p+'/RUN_IDENTITY.json') for p in ('formal','certificate')]
if s=='08':identities[1]=identities[1]['part_A']
for ident0 in identities:
    require(ident0['s4b']['verdict']=='pass' and ident0['model']==hdr['model'],'original identity')
records=[order(P('production')/phase/'LEDGER.jsonl') for phase in ('formal','certificate')]
pins=load(D/'selected.json')[s]
def get_prediction(k,h,r):
    raw=(R/'production'/h/r['file']).read_bytes()
    require(sha(raw)==r['sha256'],(k,h))
    with np.load(io.BytesIO(raw),allow_pickle=False) as z:
        return json.loads(z['side_json'].tobytes()),{key:z[key] for key in ('traj','probs','top1','kept_ids','kept_traj','a_type','o_slot','i_index')}
def reproduce(k,j,case):
    item=manifest['windows'][k]
    m,arrays,digest,_=b.load_window(inputs,item)
    acts=b.editor.enumerate_actions(m['slot_ids'],m['cand_ids'])
    S,C=({f:arrays[p+f] for f in b.AGENT_FIELDS} for p in ('s0_','cand_'))
    require(case[2]==m['window_id'] and list(acts[j])==case[3:6],'selection')
    blocks=[];gold=[]
    for h,r,sz in zip(('formal','certificate'),records,(128,1)):
        meta,pred=get_prediction(k,h,r[k])
        require(digest==meta['input_sha256']==item['sha256'] and meta['window_id']==m['window_id'],'input')
        start=j//sz*sz
        keys=acts[start:start+sz]
        x=b.editor.build_actions(S,C,keys)
        for a,key in enumerate(keys):
            row=a+start
            require(tuple(int(pred[w][row]) for w in ('a_type','o_slot','i_index'))==tuple(key),'key')
            require(b.editor.tensor_digest(x,a)==meta['tensor_sha256'][row],'tensor')
            require(b.editor.check_identity(m['slot_ids'],key[0],key[1],m['cand_ids'],key[2],m['target_id'])==meta['post_ids'][row],'post')
        blocks.append((x,j-start))
        gold.append({w:pred[w][start:start+len(keys)] for w in ('traj','probs','top1','kept_ids','kept_traj')})
    def exact(p,q,mode):
        fields={w:eq(p[w],q[w]) for w in q}
        say('EXACT',seed=s,k=k,j=j,mode=mode,fields=fields)
        require(all(fields.values()),(s,k,j,mode,fields))
    for (x,i),g,h in zip(blocks,gold,('formal','single')):
        exact(adapter.forward(x,arrays,m),g,h)
    x,i=blocks[0];n=len(gold[0]['top1'])
    if n>1:
        other=0 if i else n-1
        idx=np.arange(n);idx[i],idx[other]=other,i
        swapped={w:v[idx] for w,v in x.items()}
        blocks.append((swapped,other))
        gold.append(adapter.forward(swapped,arrays,m))
    traces=[]
    for (x,pos),g,h in zip(blocks,gold,('formal','single','swap')):
        got,t=profile(adapter,x,arrays,m,pos)
        exact(got,g,h+'_observed')
        traces.append(t)
    for l in range(1,len(traces)):
        pos=blocks[l][1]
        say('DIAG',seed=s,k=k,j=j,n=n,slot=i,other=pos,mode=('single' if l==1 else 'swap'),first=first(traces[0],traces[l]),effects=compare(gold[0],gold[l],i,pos))
    if n==1:say('NO_SLOT',seed=s,k=k,j=j)
adapter,ident,entry_code=build()
require(ident==hdr['model'] and entry_code==identities[0]['training_entry'],'production model')
say('READY',seed=s,identity=ident,precision=T.get_float32_matmul_precision(),deterministic=T.are_deterministic_algorithms_enabled(),benchmark=T.backends.cudnn.benchmark,tf32=T.backends.cuda.matmul.allow_tf32,device=T.cuda.get_device_name(0))
for case in pins:
    say('CASE',seed=s,selection=case)
    reproduce(case[0],case[1],case)
say('FINISHED',seed=s)
