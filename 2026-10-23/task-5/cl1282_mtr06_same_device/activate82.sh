set -euC
umask 077
D=/home/thsxw/cl1282_mtr06_gpu0
test "$(hostname)" = newslab-server-241
free0(){
 date -Is
 nvidia-smi -i 0 --query-gpu=uuid,driver_version,name,memory.free,utilization.gpu --format=csv
 test "$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)" = GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
 pids=$(nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader)
 echo "GPU0 compute PIDs $pids"
 test -z "$pids"
 test "$(nvidia-smi -i 0 --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 24000
}
free0
test ! -e "$D"
echo "ABSENT $D"
mkdir -m 700 "$D"
cd "$D"
cat > high82.py <<'PY82'
from pathlib import Path as P
import json,hashlib,sys
def read(p,h):
 a=P(p).read_bytes(); actual=hashlib.sha256(a).hexdigest()
 if actual!=h:raise RuntimeError((p,h,actual))
 print('OK',str(p),actual,len(a),flush=True)
 return a
base=P('/home/thsxw/mtr_formal_241/throughput06_20261206/')
pins={
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal/HEADER.json": "33ff5eaaa3a522d71d5765d85faf23bcc15d5e18bc2c8f355d68af1f7cd6c932",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal/LEDGER.jsonl": "808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal/READBACK.json": "2641fff5b186eb0d5a7a8e752de28fdd3b1d154ab8901dc2a2b64edd6a18e5d7",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal/RUN_IDENTITY.json": "0f81d9197123a7ce04205ac533a505de42b2621c64d0e388ab14c7aadb1bfb27",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate/HEADER.json": "2c8487ea06f20870c8a2a3d9a8f34308b5fc801856a52a74f6be870cd8607308",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate/LEDGER.jsonl": "3a993c2f059edc773ac51edaaf0da4c3279ac0960d1caca4ee271d1a2521aaa2",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate/MERGE.json": "170b43c3675032d2d92eaa3d7d49867422ecb8391d10b2a3287299f4972a2e77",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate/READBACK.json": "12a4cbe5b397abf210e04310b3c187544b6096830d09fc6dc00e02e8a068176b",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate/RUN_IDENTITY.json": "aa5c9239612ffc718dc402654f6dff917edf18324ee1ae981601c723a30044af",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/code/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/editor.py": "048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/code/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/entry.py": "3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/code/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/mtr_adapter.py": "34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/code/derived/womd_production_s06.py": "c982acf726d8bd61f37ea6aa67f76a863f8bfff925fc8fc8cd6f6d7f1afed692",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/code/derived/womd_throughput_gpu0.py": "f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/attention_reference.py": "a8e63d0bc4322a36ef6e060ceceee1e90acd6285b4d04cb2f927a7ced5b0255a",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_budget.py": "98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_checkpoint.py": "c5ce221f379f8e5a28cd6f409c57f4f38a3a00c6783f159fbb939cd489180ead",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_config.py": "e2c900f0eceea096fbc2bad2240709a4d9f6c9a0d9df03f665799f1b48306548",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_determinism.py": "54e99293bec350ea6803cebbb2dce0008cc7d7240e23239bfea3c4c5a93eae4f",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_env.py": "697e7b5e0c89fe89274e66473db830b979d849eb5f833d4679790b8aea2cd841",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_launcher.py": "f397678f654e4e553a3c2ada444dc054820b6b7fc4d28078b3c45e51fb57f746",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_ledger.py": "829c778746aaa1b54842d6d4d29cb3165316c2b8a4ba81778ccd553c57c52988",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_lr_adapter.py": "eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_samples.py": "3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_stop.py": "6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/entry_verification.py": "69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/lineage_check.py": "0143da89810f0b29b5606c746b82535e88f6ce921056fe651281869ba1f9c7b0",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/mtr_ordered_data.py": "b1782431fa7a9cdbb224ec60a92b7e12fd05bad9a72fb045fe3dbfaae4fb5830",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/mtr_runtime.py": "272b2b2ba1197093ecde28139e8d28e42f7f011024e0af8cc3dfa759eb995b5f",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/replica_protocol.py": "86440fc248bc9321386ae7065ef74a80236bd74838e468ba5e65531880a8d6d1",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/train_entry.py": "2330bcf6591eff78f3ec946e66f831439a63be10ea90da54f70f8850fddb86af",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/code/cl722_mtr_trial_dispatch/trial_eval.py": "db9f0eee607d9383ce1f8adfb6023417453ed6eec0321093450b90a5a9a1e298",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/code/cl131_post_seed2_tools/tools/cl131/common.py": "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209/INPUT.json": "a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209/SELECTION.json": "630de8a26781af773940f4c108bb6bab512b44056e968cdc1b889b0d5084b34e",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209/BUILD_RECEIPT.json": "6aeb1dc8d69339a3246481814bd9a5b42da130bc94ef4d8eb7f79308b982dced",
 "/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/MTR_WOMD_S20261006_NAS.json": "efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548",
 "/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0016/checkpoints/epoch=040-bc48603ed12b14ec1.ckpt": "37d9a05ed8f5405be951cd0afd3c4fdd3b0aee9eb7f7b412c3d86d9562b487b9",
 "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/run.sh": "61c1c194bd888a3e1e6c7e83c766b32f5e236c59a3b32fb565304ab8e5f41390",
 "/home/thsxw/cl870_mtr_5090_short/venv/bin/python": "181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8"
}
indexes={}
for p,h in pins.items():
 a=read(p,h)
 if p.endswith('LEDGER.jsonl'): indexes[p]=[json.loads(x) for x in a.splitlines()]
 if p.endswith('INPUT.json'): inputs=json.loads(a)['windows']
 if p.endswith('RUN_IDENTITY.json'):
  z=json.loads(a)
  print('model',z['model']['seed'],z['model']['device'],z['model']['torch'],z['model']['matmul_precision'],z['model']['checkpoint_sha256'])
 if p.endswith('MTR_WOMD_S20261006_NAS.json'):
  print('config',list(json.loads(a).keys()))
 if p.endswith('MERGE.json'):assert json.loads(a)['parts'][0]['range_zero_based']==[0,718] and json.loads(a)['parts'][0]['host']=='241'
del a
draw=[300,471,260,292,125,399,25,105,553,669,214,210,654,626,10,564,132,78,327,546,712,342,666,326,681,192,212,470,352,586,613,93]

import time,os,io
from pathlib import Path
sys.path[0]=str(base/'code/derived')
import womd_production_s06 as prod
b=prod.b
T,np=b.torch,b.np
s='06'
RUN_SHA,CKPT_SHA,RUNTIME,GPU=prod.RUN_SHA,prod.CKPT_SHA,prod.RUNTIME,prod.GPU
def say(key,**kw):print(key,json.dumps(kw,allow_nan=False),flush=True)
def require(ok,what):
    if not ok:raise RuntimeError(str(what))
def load(p):return json.loads(P(p).read_bytes())
def sha(data):return hashlib.sha256(data).hexdigest()

require(__debug__ and sys.version_info[:3]==(3,10,22) and T.__version__=='2.11.0+cu128' and T.version.cuda=='12.8' and T.backends.cudnn.version()==91900 and np.__version__=='2.2.6','build')
inputs=base/'inputs_full_s06_20261209'
manifest,selection,digests=prod.load_inputs(inputs)
spec={"certificate":{"pins":{"HEADER.json":"2c8487ea06f20870c8a2a3d9a8f34308b5fc801856a52a74f6be870cd8607308","LEDGER.jsonl":"3a993c2f059edc773ac51edaaf0da4c3279ac0960d1caca4ee271d1a2521aaa2","MERGE.json":"170b43c3675032d2d92eaa3d7d49867422ecb8391d10b2a3287299f4972a2e77","READBACK.json":"12a4cbe5b397abf210e04310b3c187544b6096830d09fc6dc00e02e8a068176b","RUN_IDENTITY.json":"aa5c9239612ffc718dc402654f6dff917edf18324ee1ae981601c723a30044af"},"root":"/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate"},"ck":"37d9a05ed8f5405be951cd0afd3c4fdd3b0aee9eb7f7b412c3d86d9562b487b9","formal":{"pins":{"HEADER.json":"33ff5eaaa3a522d71d5765d85faf23bcc15d5e18bc2c8f355d68af1f7cd6c932","LEDGER.jsonl":"808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87","READBACK.json":"2641fff5b186eb0d5a7a8e752de28fdd3b1d154ab8901dc2a2b64edd6a18e5d7","RUN_IDENTITY.json":"0f81d9197123a7ce04205ac533a505de42b2621c64d0e388ab14c7aadb1bfb27"},"root":"/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal"},"host":"241","s":"06"}
ids=[load(P(spec[h]['root'])/'RUN_IDENTITY.json') for h in ('formal','certificate')]
records=[indexes[spec[h]['root']+'/LEDGER.jsonl'] for h in ('formal','certificate')]
require(len(set(draw))==len(draw)==32 and sum(records[0][k]['n_actions'] for k in draw)==21357,'sample')
def build():
    cfg = str(RUNTIME / "MTR_WOMD_S20261006_NAS.json")
    document, values, _ = b.load_run_config(cfg, RUN_SHA)
    expected = dict(values["required_process_env"], CUDA_VISIBLE_DEVICES=GPU)
    if {k: os.environ.get(k) for k in expected} != expected:
        raise b.Refused("production environment or GPU0 UUID differs")
    mods, entry_code = b.import_entry_package(str(RUNTIME / "entry_evo"), values)
    ckpt, receipt = b.resolve_checkpoint(mods, document, values, 40, require_terminal=True)
    if ckpt["checkpoint_sha256"] != CKPT_SHA:
        raise b.Refused("checkpoint digest differs")
    run_record = b.check_run_record(ckpt["run_dir"], values, RUN_SHA)
    model, nms, info = b.build_route_model(mods, values, ckpt["checkpoint_path"], receipt)
    b.torch.cuda.set_device("cuda:0")
    ident = {"seed": b.SEED, "mode": "real", "device": "cuda:0", "torch": b.torch.__version__,
             "matmul_precision": b.torch.get_float32_matmul_precision(), "prediction_entry": "trial_eval.mtr_predictions",
             "entry_sha256": b.sha256_file(str(b.CODE / "cl722_mtr_trial_dispatch/trial_eval.py")),
             "checkpoint_sha256": CKPT_SHA, "checkpoint": ckpt["checkpoint_path"], "epoch": 40,
             "run_identity": b.RUN_IDENTITY, "mtr_source_sha256": info["mtr_source_sha256"],
             "nms_source_sha256": info["nms_source_sha256"], "anchors_sha256": values["mtr"]["anchors"]["sha256"],
             "run_config_sha256": RUN_SHA}
    adapter = b.mtr_adapter.Adapter(model, nms, b.mtr_predictions, ident, "cuda:0")

    require(ident==ids[0]['model']==ids[1]['model'] and entry_code==ids[0]['training_entry'] and run_record==ids[0]['training_record'],'original build')
    return adapter,ident,entry_code
def get_prediction(k,h,r):
    raw=(P(spec[h]['root'])/r['file']).read_bytes()
    require(sha(raw)==r['sha256'],(k,h))
    with np.load(io.BytesIO(raw),allow_pickle=False) as z:
        return json.loads(z['side_json'].tobytes()),{key:z[key] for key in ('traj','probs','top1','kept_ids','kept_traj','a_type','o_slot','i_index')}

adapter,ident,entry_code=build()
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
    else: raise RuntimeError('highest only')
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
        parts.append({f:y[f].copy() for f in fields})
    say('TIMED',seed=s,k=k,batch=sz,mode=mode,ns=elapsed,n=n)
    timings[mode+str(sz)]=elapsed
    if parts:return {f:np.concatenate([z[f] for z in parts]) for f in fields}

def stat(v):
    return [len(v),float(v.max()*1000) if len(v) else None,int((v>1.e-4).sum()),int((v>1.e-3).sum())]
def compare(x,y):
    r=np.arange(n)
    p,q=x['top1'].astype(int),y['top1'].astype(int)
    i,j=x['kept_ids'].astype(int),y['kept_ids'].astype(int)
    require(i.min()>=0 and i.max()<64 and j.min()>=0 and j.max()<64,'kept')
    a=x['traj'].astype(np.float64)
    t=y['traj'].astype(np.float64)
    d=np.abs(a-t).max((2,3))
    u=a[r,p]-t[r,q]
    wm=np.linalg.norm(u,axis=2).mean(1)*1000
    w=stat(np.abs(u).max((1,2)))
    o=stat(np.abs(a[r[:,None],i]-t[r[:,None],j]).max((1,2,3)))
    same=(i[:,:,None]==j[:,None,:]).any(2)
    cross=np.where(same,d[r[:,None],i],-1).max(1)
    order=int((i!=j).any(1).sum())
    sets=int((np.sort(i,axis=1)!=np.sort(j,axis=1)).any(1).sum())
    def gap(z,l):
        a=np.sort(z['probs'][l].astype(np.float64))
        return float(a[-1]-a[-2])
    flips=[[int(l),int(p[l]),int(q[l]),gap(x,l),gap(y,l)] for l in np.flatnonzero(p!=q)]
    return dict(all64=stat(d.max(1)),winner=w,ordered=o,shared=stat(cross[cross>=0]),flips=flips,
                order=order,sets=sets,event=int(bool(flips or order or w[3] or o[3])),Wmax=float(wm.max()),Asum=float(wm.sum()))
start82=time.monotonic()
done=0
for num,k in enumerate(draw,1):
    count=records[0][k]['n_actions']
    hf,hc=[r[k]['sha256'] for r in records]
    item=manifest['windows'][k]
    m,arrays,digest,_=b.load_window(inputs,item)
    acts=list(b.editor.enumerate_actions(m['slot_ids'],m['cand_ids']))
    n=len(acts)
    require(n==int(count) and 0<=k<718,'frame')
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
    for z in (F,H,gold[128],gold[1]):
        require(z['traj'].shape==(n,64,30,2) and z['probs'].shape==(n,64) and z['kept_ids'].shape==(n,6) and np.isfinite(z['traj']).all() and np.isfinite(z['probs']).all() and np.array_equal(z['probs'].argmax(1),z['top1']),'outputs')

    comps={label:compare(x,y) for label,x,y in [('MC',gold[128],gold[1]),('HC',F,H),('FF',F,gold[128]),('CC',H,gold[1])]}
    done+=n
    say('CELL',num=num,k=k,n=n,actions=done,of=21357,utc=b.utc(),seconds=time.monotonic()-start82,ns=timings,comparisons=comps)
require(done==21357,'coverage')
say('FINISHED',windows=len(draw),actions=done,utc=b.utc(),seconds=time.monotonic()-start82)
PY82
cat > run82.sh <<'SH82'
set -eu
umask 077
D=/home/thsxw/cl1282_mtr06_gpu0
trap 'code=$?; echo "EXIT $code $(date -Is)" > "$D/EXIT.txt"' EXIT
cd /home/thsxw/mtr_formal_241/throughput06_20261206
export CUDA_VISIBLE_DEVICES=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
echo "START $(date -Is) GPU0 $CUDA_VISIBLE_DEVICES"
timeout -k 5s 3590s /home/thsxw/cl870_mtr_5090_short/venv/bin/python -B -u "$D/high82.py"
SH82
sha256sum -c - <<'PINS82'
eb5dc08dcd9ee92739d2535d0d4cff33a75982327390295afbf342bd6fd4b311  high82.py
cf51e037bf1f84c45d750b0be7ba7cc513229dc6cd9350490eb157ba28d36f97  run82.sh
PINS82
sha256sum high82.py run82.sh
free0
tmux new-session -d -s cl1282_mtr06_gpu0 -c "$D" "/bin/bash '$D/run82.sh' > '$D/run.log' 2>&1"
date -Is
tmux list-panes -t cl1282_mtr06_gpu0 -F '#{pane_pid} #{pane_current_command}'
