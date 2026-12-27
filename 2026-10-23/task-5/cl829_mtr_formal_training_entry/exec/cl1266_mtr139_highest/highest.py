"""CL1266, selected windows only."""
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
def get_prediction(k,h,r):
    raw=(R/'production'/h/r['file']).read_bytes()
    require(sha(raw)==r['sha256'],(k,h))
    with np.load(io.BytesIO(raw),allow_pickle=False) as z:
        return json.loads(z['side_json'].tobytes()),{key:z[key] for key in ('traj','probs','top1','kept_ids','kept_traj','a_type','o_slot','i_index')}
draw=load(D/'draw.json')
pins=draw[s]['pins']
adapter,ident,entry_code=build()
require(ident==hdr['model'] and entry_code==identities[0]['training_entry'],'production model')
def settings():
    return [T.get_float32_matmul_precision(),T.backends.cuda.matmul.allow_tf32,T.backends.cudnn.allow_tf32,T.are_deterministic_algorithms_enabled(),T.backends.cudnn.benchmark]
original=settings()
require(original[:2]==['medium',True] and original[3:]==[True,False] and os.getenv('TORCH_ALLOW_TF32_CUBLAS_OVERRIDE')!='1','original precision')
highest=['highest',False,False,True,False]
say('READY',seed=s,model=ident,original=original)
fields=('traj','probs','top1','kept_ids')
def forward(mode,sz):
    if mode=='highest':
        T.backends.cuda.matmul.allow_tf32=False
        T.backends.cudnn.allow_tf32=False
        T.set_float32_matmul_precision('highest')
        expected=highest
    else:
        T.backends.cudnn.allow_tf32=original[2]
        T.set_float32_matmul_precision('medium')
        expected=original
    require(settings()==expected,'precision setup')
    say('LAYOUT',seed=s,k=k,batch=sz,settings=settings(),actions=n)
    parts=[]
    elapsed=0
    for start in range(0,n,sz):
        keys=acts[start:start+sz]
        x=b.editor.build_actions(S,C,keys)
        if mode=='highest':
            for i,key in enumerate(keys):
                j=start+i
                require(b.editor.tensor_digest(x,i)==meta['tensor_sha256'][j],('tensor',j))
                require(b.editor.check_identity(m['slot_ids'],key[0],key[1],m['cand_ids'],key[2],m['target_id'])==meta['post_ids'][j],('post',j))
        T.cuda.synchronize()
        t=time.perf_counter_ns()
        y=adapter.forward(x,arrays,m)
        T.cuda.synchronize()
        elapsed+=time.perf_counter_ns()-t
        require(settings()==expected,'precision changed')
        if mode=='medium':
            for f in fields:require(eq(y[f],gold[sz][f][start:start+len(keys)]),(k,start,sz,f))
        else:parts.append({f:y[f].copy() for f in fields})
    say('TIMED',seed=s,k=k,batch=sz,mode=mode,ns=elapsed,n=n)
    timings[mode+str(sz)]=elapsed
    if parts:return {f:np.concatenate([z[f] for z in parts]) for f in fields}
def compare(a,b):
    dc=np.abs(a['traj'].astype(np.float64)-b['traj'].astype(np.float64)).reshape(n,-1).max(1)
    kept=(a['kept_ids']!=b['kept_ids']).any(1)
    change=a['top1']!=b['top1']
    def detail(j):
        def top(z):
            q=np.sort(z['probs'][j].astype(np.float64))
            return [int(z['top1'][j]),float(q[-1]-q[-2])]
        return [int(j),float(dc[j]),top(a),top(b),bool(kept[j])]
    return dict(peak=detail(dc.argmax()),over100=int((dc>1e-4).sum()),over1000=int((dc>1e-3).sum()),flips=[detail(j) for j in np.flatnonzero(change)],kept=int(kept.sum()),target=detail(case[1]) if case else None)
for key,(count,hf,hc) in pins.items():
    k=int(key)
    item=manifest['windows'][k]
    m,arrays,digest,_=b.load_window(inputs,item)
    acts=list(b.editor.enumerate_actions(m['slot_ids'],m['cand_ids']))
    n=len(acts)
    require(n==int(count) and k<(5858 if s=='07' else 3645),'frame')
    case=next((r for r in draw['fixed'][s] if r[0]==k),None)
    if case:require(case[2]==m['window_id'] and list(acts[case[1]])==case[3:6],'fixed')
    S,C=({f:arrays[p+f] for f in b.AGENT_FIELDS} for p in ('s0_','cand_'))
    gold={};timings={};metas=[]
    for h,r,sz,pin in zip(('formal','certificate'),records,(128,1),(hf,hc)):
        require(r[k]['sha256']==pin,'shard')
        meta,pred=get_prediction(k,h,r[k])
        require(digest==meta['input_sha256']==item['sha256'] and meta['window_id']==m['window_id'] and meta['n_actions']==n,'input')
        require(all(tuple(int(pred[w][j]) for w in ('a_type','o_slot','i_index'))==tuple(a) for j,a in enumerate(acts)),'keys')
        gold[sz]=pred
        metas.append(meta)
    for f in ('tensor_sha256','post_ids'):require(metas[0][f]==metas[1][f],f)
    F=forward('highest',128)
    H=forward('highest',1)
    for z in (F,H):
        require(z['traj'].shape==(n,64,30,2) and z['probs'].shape==(n,64) and z['kept_ids'].shape==(n,6) and np.isfinite(z['traj']).all() and np.isfinite(z['probs']).all() and np.array_equal(z['probs'].argmax(1),z['top1']),'outputs')
    comparisons={name:compare(x,y) for name,x,y in [('FC',F,H),('FF',F,gold[128]),('CC',H,gold[1])]}
    say('COMPARED',seed=s,k=k,window=m['window_id'],n=n,groups=['fixed' if case else 'random'],results=comparisons)
    forward('medium',128)
    forward('medium',1)
    say('DONE',seed=s,k=k,n=n,times=timings)
say('FINISHED',seed=s)
