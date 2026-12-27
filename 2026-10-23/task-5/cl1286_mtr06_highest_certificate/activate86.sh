set -euC
umask 077
D=/home/thsxw/cl1286_mtr06_gpu0
F=/home/thsxw/cl1284_mtr06_gpu0
date -Is
test "$(hostname)" = newslab-server-241
test "$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)" = GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
test "$(nvidia-smi -i 0 --query-gpu=driver_version --format=csv,noheader)" = 610.57.04
test "$(df -B1 --output=avail /home/thsxw | tail -1)" -gt 130000000000
test ! -e "$D"
test -s "$F/run.log"
if test -s "$F/EXIT.txt"; then grep -E '^EXIT 0 ' "$F/EXIT.txt"; else tmux has-session -t '=cl1284_mtr06_gpu0'; fi
cd "$F"
sha256sum -c - <<'PRODUCER'
8289da8cbabb0eeb109626ecaba59f35ca877e2a3879ee5791d1a0aa0cb085da  produce84.py
64194b34e9d601cc7e98f087036b199c23d04bd2b130f451d89bcedb524bd323  run84.sh
PRODUCER
echo "EXCLUSIVE $D"
mkdir -m 700 "$D"
cd "$D"
mkdir -m 700 commits pieces diagnostics certificate certificate/w
cat > downstream.py <<'E86_0'
"""CL1114 MTR K31. One production window at a time, no source or label access."""
import json, io
from hashlib import sha256
from pathlib import Path
import numpy as np

class Reject(ValueError):
    pass

def need(ok, reason):
    if not ok:
        raise Reject(reason)

def sha(data):
    return sha256(data).hexdigest()

def digest_json(item):
    return sha(json.dumps(item, ensure_ascii=False, separators=(',', ':'), sort_keys=True).encode())

def keys(meta):
    slots, cand = meta['slot_ids'], meta['cand_ids']
    nv = sum(x is not None for x in slots)
    objects = slots[:nv]+cand
    need(len(slots)==32 and nv>=1 and slots[0]==meta['target_id'] and
         slots[nv:]==[None]*(32-nv) and (not cand or nv==32) and
         all(isinstance(v,str) for v in objects) and len(set(objects))==len(objects), 'membership')
    return [(0,-1,-1)]+[(1,o,-1) for o in range(1,nv)]+[
        (2,o,i) for o in range(1,nv) for i in range(len(cand))]

def check_arrays(x, side, meta):
    acts = keys(meta)
    n = len(acts)
    for j,(f,dt) in enumerate(zip(('a_type','o_slot','i_index'),('int8','int16','int32'))):
        need(x[f].dtype==dt and np.array_equal(x[f],[a[j] for a in acts]),'action '+f)
    need(len(side['post_ids'])==len(side['post_ids_sha256'])==len(side['tensor_sha256'])==n,'length')
    for k,(kind,o,i) in enumerate(acts):
        after = meta['slot_ids'].copy()
        if kind:
            after.pop(o)
            after.append(meta['cand_ids'][i] if kind==2 else None)
        need(after==side['post_ids'][k] and digest_json(after)==side['post_ids_sha256'][k],'post')
    p,q,r=x['probs'],x['traj'],x['kept_ids']
    need(p.shape==(n,64) and q.shape==(n,64,30,2) and r.shape==(n,6)
         and x['kept_traj'].shape==(n,6,30,2),'query dimensions')
    need(p.dtype.kind==q.dtype.kind=='f' and np.isfinite(q).all() and
         np.isfinite(p).all() and (p>=0).all() and
         np.allclose(p.sum(1),1,atol=1e-6,rtol=0),'prediction')
    need(r.dtype.kind in 'iu' and (r>=0).all() and (r<64).all() and
         (np.diff(np.sort(r.astype(np.int64)),axis=1)>0).all() and
         np.array_equal(q[np.arange(n)[:,None],r],x['kept_traj']),'returned six')
    need(x['top1'].dtype=='int16' and np.array_equal(x['top1'],p.argmax(1)),'winner')

def read_shard(blob, row, item, selected, head):
    need(sha(blob)==row['sha256'],'shard digest')
    with np.load(io.BytesIO(blob),allow_pickle=False) as z:
        x={k:z[k] for k in z.files}
    raw=x.pop('side_json')
    need(raw.ndim==1 and raw.dtype==np.uint8,'side_json')
    side=json.loads(raw.tobytes())
    meta=item['meta']
    n=len(keys(meta))
    need(all(meta[k]==side[k] for k in meta) and side['input_sha256']==item['sha256']==selected['npz_sha256']
         and side['window_id']==row['window_id']==selected['window_id']
         and side['frame']==head['frame'] and side['seed']==head['model']['seed']
         and side['checkpoint_sha256']==head['model']['checkpoint_sha256'],'window identity')
    need(n==side['n_actions']==row['n_actions']==selected['n_actions'] and
         selected['L_mtr']==len(meta['cand_ids']) and selected['n_valid']==sum(v is not None for v in meta['slot_ids'])
         and selected['noise_window_index']==meta['noise_window_index'],'counts')
    groups=[min(128,n-i) for i in range(0,n,128)]
    need(selected['formal_batches']==groups and head['packing']==side['packing'] and
         side['batches']==(groups if head['packing']=='formal' else [1]*n),'batches')
    check_arrays(x,side,meta)
    return x,side

def order(head,rows,items,selected,ids):
    need(ids and len(ids)==len(set(ids)) and
         head['window_order']==ids==[r['window_id'] for r in rows]==
         [i['meta']['window_id'] for i in items]==[s['window_id'] for s in selected],'ordered windows')

def stream(root, input_path, selection_path, receipt, ids, sensitivity=False):
    # External receipt includes per-file hashes, run ID, epoch-40 checkpoint and seed.
    # READBACK and training-consumption sign-off remain external to this adapter.
    def bound(path):
        data=Path(path).read_bytes()
        need(sha(data)==receipt[Path(path).name+'_sha256'],'binding '+Path(path).name)
        return data
    root=Path(root)
    head=json.loads(bound(root/'HEADER.json'))
    role='certificate' if sensitivity else 'formal'
    need(head['version']=='mtr-query-ledger-1' and head['packing']==role and
         head['batch_size']==(1 if sensitivity else 128),'ledger role')
    run=json.loads(bound(root/'RUN_IDENTITY.json'))
    if 'merged_parts' in run:
        a,b=run['part_A'],run['part_B']
        need(sensitivity and a['part']=='A' and b['part']=='B' and
             all(a[k]==b[k] for k in ('input_sha256','selection_sha256','launch_code')) and
             {k:v for k,v in a['model'].items() if k!='checkpoint'}==
             {k:v for k,v in b['model'].items() if k!='checkpoint'},'merged identities')
        run=a
    data=bound(input_path)
    sel=bound(selection_path)
    need(run['model']==head['model'] and run['launch_code']==head['code'] and
         run['input_sha256']==sha(data)==head['cache_header_sha256'] and
         run['selection_sha256']==sha(sel) and head['model']['epoch']==40 and
         all(head['model'][k]==receipt[k] for k in ('seed','checkpoint_sha256','run_identity')),'run')
    rows=[json.loads(z) for z in bound(root/'LEDGER.jsonl').splitlines()]
    items=json.loads(data)['windows']
    selected=json.loads(sel)['windows']
    order(head,rows,items,selected,ids)
    for row,item,s in zip(rows,items,selected):
        need(row['file']=='w/'+sha(row['window_id'].encode())[:24]+'.npz','filename')
        yield read_shard((root/row['file']).read_bytes(),row,item,s,head)

def primitives(x,side,target,*,sensitivity=False):
    """In-memory metrics in metres on an already eligible target. Never persist frame data."""
    need(side['packing']==('certificate' if sensitivity else 'formal'),'ledger role')
    target=np.asarray(target,dtype=np.float64)
    need(target.shape==(30,2) and np.isfinite(target).all(),'target')
    p=x['probs'].astype(np.float64)
    q=x['traj'].astype(np.float64)
    r=x['kept_ids']
    n=len(p)
    top=p.argmax(1)
    ade=np.linalg.norm(q-target,axis=-1).mean(axis=-1)
    kept=np.linalg.norm(x['kept_traj'].astype(np.float64)-target,axis=-1).mean(axis=-1)
    minimum=kept.min(1)
    best=np.where(kept==minimum[:,None],r,64).min(1)
    return dict(packing=side['packing'],top=top,switch=top!=top[0],top_ade=ade[np.arange(n),top],
                weighted_ade=(ade*p).sum(1),weighted_xy=np.einsum('iq,iqtd->itd',p,q),
                minADE6=minimum,best_kept=best)
E86_0
cat > produce86.py <<'E86_1'
"""CL829 seed 06 WOMD formal and single-action certificate; no labels or scoring."""
import argparse
import io
import json
import os
from pathlib import Path

import sys
sys.path.insert(0, "/home/thsxw/mtr_formal_241/throughput06_20261206/code/derived")
import womd_throughput_gpu0 as b

WINDOWS = 5858
ACTIONS = 3150786
GPU = "GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f"
RUN_SHA = "efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548"
CKPT_SHA = "37d9a05ed8f5405be951cd0afd3c4fdd3b0aee9eb7f7b412c3d86d9562b487b9"
RUNTIME = Path("/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16")


def load_inputs(root):
    receipt = json.loads((root / "BUILD_RECEIPT.json").read_text())
    if (receipt["windows_matched"], receipt["windows_failed"], receipt["prefix_windows"],
        receipt["prefix_actions"], receipt["mtr_actions_formula_all_windows"]) != (WINDOWS, 0, WINDOWS, ACTIONS, ACTIONS):
        raise b.Refused("full input population or action total does not match registration")
    files = root / "INPUT.json", root / "SELECTION.json"
    digests = [b.sha256_file(str(f)) for f in files]
    if digests != [receipt["input_manifest_sha256"], receipt["selection_sha256"]]:
        raise b.Refused("input digest differs from full build receipt")
    manifest, selection = [json.loads(f.read_text()) for f in files]
    items = manifest["windows"]
    windows = selection["windows"]
    pairs = [(i["meta"]["window_id"], i["sha256"]) for i in items]
    if len(pairs) != WINDOWS or len({v[0] for v in pairs}) != WINDOWS or pairs != [
        (w["window_id"], w["npz_sha256"]) for w in windows]:
        raise b.Refused("ordered windows or shard digests differ")
    return manifest, windows, digests


import tempfile, re, hashlib, math
import importlib.util
np=b.np
D=Path('/home/thsxw/cl1286_mtr06_gpu0')
FF=Path('/home/thsxw/cl1284_mtr06_gpu0')/'formal'
scratch=D/'pieces'
cert=D/'certificate'
loader=importlib.util.spec_from_file_location("cl1114_86",D/'downstream.py')
A=importlib.util.module_from_spec(loader)
loader.loader.exec_module(A)
require=A.need

def encoded(obj):
    return (b.canonical_json(obj)+'\n').encode()

def syn(directory):
    fd=os.open(str(directory),os.O_RDONLY|os.O_DIRECTORY)
    try: os.fsync(fd)
    finally: os.close(fd)

def put(path,data):
    if not path.exists():
        with tempfile.NamedTemporaryFile(mode='wb',dir=scratch,delete=False) as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.link(f.name,path)
        syn(path.parent)
    require(path.read_bytes()==data, 'conflict '+str(path))

def jsonfile(p):
    return json.loads(p.read_bytes())

def check_previous(chosen,digests):
    logs=(FF.parent/'run.log').read_text().splitlines()
    require((FF.parent/'EXIT.txt').read_text().split()[:2]==['EXIT','0'] and
            logs[-1].startswith('F_VERIFIED ') and
            logs.count('READBACK_PASS formal 5858 3150786')==1,'F terminal')
    pins={}
    for name in ('RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json'):
        path=FF/name
        h=b.sha256_file(str(path))
        require(logs.count(h+'  '+str(path))==1,'F sha '+name)
        pins[name]=h
    head=jsonfile(FF/'HEADER.json')
    run=jsonfile(FF/'RUN_IDENTITY.json')
    rd=jsonfile(FF/'READBACK.json')
    rows=[json.loads(x) for x in (FF/'LEDGER.jsonl').read_bytes().splitlines()]
    require(head['packing']==rd['packing']=='formal' and head['batch_size']==128 and
            head['version']=='mtr-query-ledger-1' and rd['labels_read'] is False and
            head['model']==run['model']==rd['model'] and
            head['code']==run['launch_code'] and head['code']['produce84.py']=='8289da8cbabb0eeb109626ecaba59f35ca877e2a3879ee5791d1a0aa0cb085da' and
            run['input_sha256']==digests[0]==head['cache_header_sha256'] and
            run['selection_sha256']==digests[1] and run['s4b']['verdict']=='pass','F identity')
    require([w['window_id'] for w in chosen]==[x['window_id'] for x in rd['windows']]==head['window_order']==[r['window_id'] for r in rows] and
            [w['n_actions'] for w in chosen]==[x['actions'] for x in rd['windows']]==[r['n_actions'] for r in rows] and
            [w['formal_batches'] for w in chosen]==[x['batches'] for x in rd['windows']] and
            sum(r['n_actions'] for r in rows)==ACTIONS,'F coverage')
    put(D/'formal_pins.json',encoded(pins))
    print('F_READBACK_BOUND',b.utc(),pins,flush=True)
    return head,rows

def schema(x,n):
    # M2 06. adapter.read_shard validates uint8 vector side_json before popping it.
    spec={"traj":("<f4",(n,64,30,2)), "probs":("<f4",(n,64)), "kept_ids":("<i8",(n,6)),
          "kept_traj":("<f4",(n,6,30,2)), "top1":("<i2",(n,)),
          "a_type":("|i1",(n,)), "o_slot":("<i2",(n,)), "i_index":("<i4",(n,)),
          "w_center_objects_world":("<f4",(10,)), "w_map_center":("<f4",(3,)),
          "w_track_index_to_predict":("<i8",())}
    require(set(x)==set(spec),"field set")
    for k,(d,shape) in spec.items():
        require((x[k].dtype.str,x[k].shape)==(d,shape),"dtype or shape "+k)

def stat(v):
    return [len(v),float(v.max()*1000) if len(v) else None,int((v>1.e-4).sum()),int((v>1.e-3).sum())]
def compare(x,y):
    n=len(x["top1"])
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

def outliers(x,y):
    q=x['traj'].astype(np.float64)
    s=y['traj'].astype(np.float64)
    d=np.abs(q-s)
    ans=[]
    for j in np.flatnonzero(d.max(axis=(1,2,3))>1e-3):
        w1,w2=int(x['top1'][j]),int(y['top1'][j])
        r1,r2=x['kept_ids'][j],y['kept_ids'][j]
        mode,t,coord=(int(v) for v in np.unravel_index(d[j].argmax(),d[j].shape))
        hits=np.flatnonzero(d[j].max((1,2))>1e-3).tolist()
        ans.append(dict(action0=int(j),key=[int(x[u][j]) for u in ('a_type','o_slot','i_index')],
            peak_mm=1000*float(d[j,mode,t,coord]),mode0=mode,t0=t,xy='xy'[coord],affected=hits,
            touches_top=any(v in (w1,w2) for v in hits),touches_six=any(v in r1 or v in r2 for v in hits),
            winner_mm=1000*float(np.max(np.abs(q[j,w1]-s[j,w2]))),
            six_mm=1000*float(np.max(np.abs(q[j,r1]-s[j,r2])))))
    return ans

def total(rows):
    z=dict(windows=len(rows),actions=sum(r['all64'][0] for r in rows),
           winner_changes=sum(len(r['flips']) for r in rows),
           order_changes=sum(r['order'] for r in rows),set_changes=sum(r['sets'] for r in rows))
    for k in ('winner','ordered','shared','all64'):
        z[k]=[sum(r[k][0] for r in rows),max((r[k][1] for r in rows if r[k][0]),default=None),
              sum(r[k][2] for r in rows),sum(r[k][3] for r in rows)]
    z.update(A_mm=math.fsum(r['Asum'] for r in rows)/z['actions'],
             W_mm=math.fsum(r['Wmax'] for r in rows)/z['windows'])
    return z


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=("certificate","verify_certificate"))
    ap.add_argument("inputs", type=Path)
    ap.add_argument("root", type=Path)
    args = ap.parse_args()
    require(args.root==D and args.inputs==Path('/home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209'),'scope')
    verification = args.step.startswith("verify_")
    packing = args.step[7:] if verification else args.step
    size = 128 if packing == "formal" else 1
    folder = args.root / packing
    manifest, chosen, digests = load_inputs(args.inputs)
    fh,fr=check_previous(chosen,digests)
    if verification:
        result = b.entry.readback(folder)
        if result["labels_read"] or len(result["windows"]) != WINDOWS or sum(w["actions"] for w in result["windows"]) != ACTIONS:
            raise b.Refused("full ledger readback denominator differs")
        require(result['packing']=='certificate' and result['model']==fh['model'] and
                [u['window_id'] for u in result['windows']]==fh['window_order'] and
                all(u['batches']==[1]*u['actions'] for u in result['windows']),'certificate readback')
        put(folder/"READBACK.json",encoded(result))
        print(f"READBACK_PASS {packing} {WINDOWS} {ACTIONS}", flush=True)
        return
    if packing == "certificate" and not (FF / "READBACK.json").is_file():
        raise b.Refused("formal must pass the existing readback before certificate")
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
    source = Path('/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal/RUN_IDENTITY.json')
    orig = json.loads(source.read_bytes())
    if (orig['model'] != ident or entry_code != orig['training_entry'] or run_record != orig['training_record']
        or os.getenv('TORCH_ALLOW_TF32_CUBLAS_OVERRIDE') == '1'):
        raise b.Refused('identity mismatch before precision intervention')
    t = b.torch
    t.backends.cuda.matmul.allow_tf32 = False
    t.backends.cudnn.allow_tf32 = False
    t.set_float32_matmul_precision('highest')
    modes = [t.get_float32_matmul_precision(), t.backends.cuda.matmul.allow_tf32, t.backends.cudnn.allow_tf32,
             t.are_deterministic_algorithms_enabled(), t.backends.cudnn.benchmark]
    if modes != ['highest', False, False, True, False]:
        raise b.Refused('precision or determinism mismatch')
    ident['matmul_precision'] = modes[0]
    print('HIGH', b.utc(), t.__version__, t.version.cuda, t.backends.cudnn.version(), b.np.__version__, modes, flush=True)
    adapter = b.mtr_adapter.Adapter(model, nms, b.mtr_predictions, ident, "cuda:0")
    m, a, _, _ = b.load_window(args.inputs, manifest["windows"][0])
    s4b = b.s4b_check(adapter, m, a)
    if s4b['verdict'] != 'pass':
        raise b.Refused('existing S4b equivalence check did not pass')
    require(fh['model']==ident and fh['frame']==b.entry.FRAME,'F/C construction')
    code = {p.name: b.sha256_file(str(p)) for p in
            (Path(__file__), Path(b.__file__), b.WORK / "entry.py", b.WORK / "editor.py", b.WORK / "mtr_adapter.py")}
    run_file=folder/"RUN_IDENTITY.json"
    started=jsonfile(run_file)['started_utc'] if run_file.exists() else b.utc()
    put(run_file,encoded(dict(model=ident,launch_code=code,input_sha256=digests[0],selection_sha256=digests[1],
        training_entry=entry_code,training_record=run_record,s4b=s4b,started_utc=started)))
    ch=dict(version="mtr-query-ledger-1",packing=packing,batch_size=size,cache_header_sha256=digests[0],
        model=ident,frame=b.entry.FRAME,window_order=[w["window_id"] for w in chosen],code=code,
        input_producer=manifest["producer"],scientific_ledger=False)
    put(folder/'HEADER.json',encoded(ch))
    require(ch['window_order']==fh['window_order'] and ch['packing']=='certificate' and size==1,'C role')
    rows,metrics=[],[]
    old={int(k):v for k,v in jsonfile(D/'sample_HC.json').items()}
    updates=[]
    count=0
    for k,(item,w) in enumerate(zip(manifest['windows'],chosen)):
        rel="w/"+b.shard_key(w['window_id'])+".npz"
        require(rel==fr[k]['file']=='w/'+hashlib.sha256(w['window_id'].encode()).hexdigest()[:24]+'.npz','F/C path')
        info_path=D/'commits'/f'{k:04}.json'
        dst=folder/rel
        if not info_path.exists():
            require(not dst.exists(),'uncommitted final')
            meta,arrays,digest,_=b.load_window(args.inputs,item)
            out,side=b.entry.run_window(adapter,meta,arrays,size)
            n=len(out['a_type'])
            require(n==w['n_actions'] and side['batches']==[1]*n,'registered single rows')
            side.update(input_sha256=digest,seed=b.SEED,packing=packing,checkpoint_sha256=CKPT_SHA)
            payload=io.BytesIO()
            np.savez(payload,side_json=np.frombuffer(b.canonical_json(side).encode(),dtype=np.uint8),**out)
            blob=payload.getvalue()
            row=dict(window_id=meta['window_id'],file=rel,sha256=A.sha(blob),n_actions=n)
            with tempfile.NamedTemporaryFile(mode='wb',dir=scratch,delete=False) as part:
                part.write(blob)
                part.flush()
                os.fsync(part.fileno())
            syn(scratch)
            put(info_path,encoded(dict(row=row,part=Path(part.name).name,k=k)))
            del blob,out,payload,side
            if not count: print('FIRST_NEW',k,b.utc(),flush=True)
            count+=1
        commit=jsonfile(info_path)
        row=commit['row']
        part=scratch/commit['part']
        require(commit['k']==k and part.parent==scratch and row['file']==rel and row['window_id']==w['window_id'],'checkpoint key')
        if not dst.exists():
            os.link(part,dst)
            syn(dst.parent)
        y,v=A.read_shard(dst.read_bytes(),row,item,w,ch)
        x,u=A.read_shard((FF/rel).read_bytes(),fr[k],item,w,fh)
        for pred in (x,y): schema(pred,w['n_actions'])
        require(all(u[t]==v[t] for t in ('tensor_sha256','post_ids','fixed_window_fields_sha256')),'input identities')
        require(all(np.array_equal(x[t],y[t]) for t in ('a_type','o_slot','i_index','w_center_objects_world','w_map_center','w_track_index_to_predict')),'common inputs')
        if k==0:
            print('DOWNSTREAM_C_FIRST_PASS',b.utc(),k,row['n_actions'],row['sha256'],ch['batch_size'],flush=True)
        g=compare(x,y)
        details=outliers(x,y) if g['all64'][3] else []
        require(g['all64'][3]==len(details),'detail count')
        rec=dict(k=k,counts=g,above1=details)
        if k in old:
            rec['same_CL1282']=g==old[k]
            if not rec['same_CL1282']: updates.append(k)
            if details or old[k]['all64'][3]:
                print('ORIGINAL_SAMPLE_COMPARISON',b.canonical_json(rec),flush=True)
        put(D/'diagnostics'/f'{k:04}.json',encoded(rec))
        rows.append(row)
        metrics.append(g)
        if k in (0,214,326,654,max(old),WINDOWS-1) or not (k+1)%50:
            print('C_PROGRESS',len(rows),WINDOWS,sum(r['n_actions'] for r in rows),ACTIONS,'new',count,b.utc(),flush=True)
    require(sum(r['n_actions'] for r in rows)==ACTIONS and len(rows)==WINDOWS,'coverage')
    put(folder/'LEDGER.jsonl',b''.join(encoded(r) for r in rows))
    summary=dict(all_windows=total(metrics),sample_now=total([metrics[i] for i in old]),
                 sample_then=total(list(old.values())),windows_changed=updates)
    put(D/'comparison.json',encoded(summary))
    print('FULL_COMPARISON',b.canonical_json(summary),flush=True)

if __name__=='__main__':
    main()
E86_1
cat > sample_HC.json <<'E86_2'
{"10": {"Asum": 0.0424271465150197, "Wmax": 0.00018695819295615817, "all64": [466, 0.2117156982421875, 1, 0], "event": 0, "flips": [], "order": 0, "ordered": [466, 0.00858306884765625, 0, 0], "sets": 0, "shared": [466, 0.00858306884765625, 0, 0], "winner": [466, 0.000519677996635437, 0, 0]}, "25": {"Asum": 2.158852911471014, "Wmax": 0.005296100667396648, "all64": [590, 0.606536865234375, 1, 0], "event": 0, "flips": [], "order": 0, "ordered": [590, 0.0324249267578125, 0, 0], "sets": 0, "shared": [590, 0.0324249267578125, 0, 0], "winner": [590, 0.0324249267578125, 0, 0]}, "78": {"Asum": 0.6460773613291575, "Wmax": 0.002565773832846116, "all64": [404, 0.05245208740234375, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [404, 0.019073486328125, 0, 0], "sets": 0, "shared": [404, 0.019073486328125, 0, 0], "winner": [404, 0.0133514404296875, 0, 0]}, "93": {"Asum": 0.02861525257230365, "Wmax": 0.002171549678659, "all64": [16, 0.030517578125, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [16, 0.0133514404296875, 0, 0], "sets": 0, "shared": [16, 0.0133514404296875, 0, 0], "winner": [16, 0.0095367431640625, 0, 0]}, "105": {"Asum": 0.017690646380617465, "Wmax": 0.0011648703162893022, "all64": [25, 0.02384185791015625, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [25, 0.0057220458984375, 0, 0], "sets": 0, "shared": [25, 0.0057220458984375, 0, 0], "winner": [25, 0.003814697265625, 0, 0]}, "125": {"Asum": 0.4688786590227534, "Wmax": 0.0028914598902947905, "all64": [218, 0.041961669921875, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [218, 0.0171661376953125, 0, 0], "sets": 0, "shared": [218, 0.0171661376953125, 0, 0], "winner": [218, 0.0133514404296875, 0, 0]}, "132": {"Asum": 0.22403107881480694, "Wmax": 0.0045945741890400125, "all64": [63, 0.0514984130859375, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [63, 0.030517578125, 0, 0], "sets": 0, "shared": [63, 0.030517578125, 0, 0], "winner": [63, 0.026702880859375, 0, 0]}, "192": {"Asum": 2.414682729973115, "Wmax": 0.003259939766018773, "all64": [1117, 0.49877166748046875, 1, 0], "event": 0, "flips": [], "order": 0, "ordered": [1117, 0.0152587890625, 0, 0], "sets": 0, "shared": [1117, 0.0152587890625, 0, 0], "winner": [1117, 0.0152587890625, 0, 0]}, "210": {"Asum": 0.02256461017856442, "Wmax": 0.0014683037078079518, "all64": [22, 0.0133514404296875, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [22, 0.0040531158447265625, 0, 0], "sets": 0, "shared": [22, 0.0040531158447265625, 0, 0], "winner": [22, 0.0035762786865234375, 0, 0]}, "212": {"Asum": 0.3064108032439458, "Wmax": 0.00019273056790779821, "all64": [3287, 0.11348724365234375, 3, 0], "event": 0, "flips": [], "order": 0, "ordered": [3287, 0.009775161743164062, 0, 0], "sets": 0, "shared": [3287, 0.009775161743164062, 0, 0], "winner": [3287, 0.0005792826414108276, 0, 0]}, "214": {"Asum": 0.585097861001268, "Wmax": 0.004273863754461988, "all64": [187, 1.6536712646484375, 1, 1], "event": 0, "flips": [], "order": 0, "ordered": [187, 0.0247955322265625, 0, 0], "sets": 0, "shared": [187, 0.0247955322265625, 0, 0], "winner": [187, 0.0209808349609375, 0, 0]}, "260": {"Asum": 0.02833662889875244, "Wmax": 0.0022057278216588514, "all64": [17, 0.0324249267578125, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [17, 0.011444091796875, 0, 0], "sets": 0, "shared": [17, 0.011444091796875, 0, 0], "winner": [17, 0.011444091796875, 0, 0]}, "292": {"Asum": 0.0029304299586605754, "Wmax": 0.0009002815047749404, "all64": [5, 0.02193450927734375, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [5, 0.0026226043701171875, 0, 0], "sets": 0, "shared": [5, 0.0026226043701171875, 0, 0], "winner": [5, 0.002384185791015625, 0, 0]}, "300": {"Asum": 0.3169259514691256, "Wmax": 0.0010214834311283228, "all64": [807, 0.7450580596923828, 1, 0], "event": 0, "flips": [], "order": 0, "ordered": [807, 0.006198883056640625, 0, 0], "sets": 0, "shared": [807, 0.006198883056640625, 0, 0], "winner": [807, 0.0026226043701171875, 0, 0]}, "326": {"Asum": 4.296494363584317, "Wmax": 0.014342655965286622, "all64": [900, 70.343017578125, 3, 1], "event": 0, "flips": [], "order": 0, "ordered": [900, 0.06866455078125, 0, 0], "sets": 0, "shared": [900, 0.06866455078125, 0, 0], "winner": [900, 0.0457763671875, 0, 0]}, "327": {"Asum": 0.20760588551094356, "Wmax": 0.0005019413726950429, "all64": [1365, 0.036716461181640625, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [1365, 0.00476837158203125, 0, 0], "sets": 0, "shared": [1365, 0.00476837158203125, 0, 0], "winner": [1365, 0.0017285346984863281, 0, 0]}, "342": {"Asum": 0.001882296550610333, "Wmax": 0.00010310656848901366, "all64": [29, 0.0514984130859375, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [29, 0.004291534423828125, 0, 0], "sets": 0, "shared": [29, 0.004291534423828125, 0, 0], "winner": [29, 0.00028312206268310547, 0, 0]}, "352": {"Asum": 0.06078490020819979, "Wmax": 0.0007507843986424324, "all64": [404, 0.1297593116760254, 1, 0], "event": 0, "flips": [], "order": 0, "ordered": [404, 0.01239776611328125, 0, 0], "sets": 0, "shared": [404, 0.01239776611328125, 0, 0], "winner": [404, 0.0023245811462402344, 0, 0]}, "399": {"Asum": 0.26215191699180207, "Wmax": 0.0006928178108689434, "all64": [1365, 0.047206878662109375, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [1365, 0.005245208740234375, 0, 0], "sets": 0, "shared": [1365, 0.005245208740234375, 0, 0], "winner": [1365, 0.0011920928955078125, 0, 0]}, "470": {"Asum": 3.229459967653286, "Wmax": 0.007758407879487682, "all64": [652, 0.0820159912109375, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [652, 0.049591064453125, 0, 0], "sets": 0, "shared": [652, 0.049591064453125, 0, 0], "winner": [652, 0.049591064453125, 0, 0]}, "471": {"Asum": 4.982362486997628, "Wmax": 0.0017014698297849863, "all64": [5643, 0.03337860107421875, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [5643, 0.01239776611328125, 0, 0], "sets": 0, "shared": [5643, 0.01239776611328125, 0, 0], "winner": [5643, 0.008106231689453125, 0, 0]}, "546": {"Asum": 0.014345907881026368, "Wmax": 0.00019164762108776334, "all64": [156, 0.0629425048828125, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [156, 0.006198883056640625, 0, 0], "sets": 0, "shared": [156, 0.006198883056640625, 0, 0], "winner": [156, 0.0004991888999938965, 0, 0]}, "553": {"Asum": 0.0017052833139184168, "Wmax": 0.0001659048493993338, "all64": [25, 0.033855438232421875, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [25, 0.005245208740234375, 0, 0], "sets": 0, "shared": [25, 0.005245208740234375, 0, 0], "winner": [25, 0.000476837158203125, 0, 0]}, "564": {"Asum": 0.12745659858943256, "Wmax": 0.0008911046434700613, "all64": [900, 0.5777478218078613, 1, 0], "event": 0, "flips": [], "order": 0, "ordered": [900, 0.007033348083496094, 0, 0], "sets": 0, "shared": [900, 0.007033348083496094, 0, 0], "winner": [900, 0.0023692846298217773, 0, 0]}, "586": {"Asum": 0.009882929924034653, "Wmax": 0.0008760636743008265, "all64": [14, 0.034332275390625, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [14, 0.00667572021484375, 0, 0], "sets": 0, "shared": [14, 0.00667572021484375, 0, 0], "winner": [14, 0.00476837158203125, 0, 0]}, "613": {"Asum": 0.03795497318033988, "Wmax": 0.004187230285463643, "all64": [11, 0.0762939453125, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [11, 0.026702880859375, 0, 0], "sets": 0, "shared": [11, 0.026702880859375, 0, 0], "winner": [11, 0.0152587890625, 0, 0]}, "626": {"Asum": 0.0402175460336551, "Wmax": 0.002142338031265164, "all64": [22, 0.05626678466796875, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [22, 0.011444091796875, 0, 0], "sets": 0, "shared": [22, 0.011444091796875, 0, 0], "winner": [22, 0.011444091796875, 0, 0]}, "654": {"Asum": 1.020904547388216, "Wmax": 0.0021951696972164524, "all64": [2574, 2.498149871826172, 5, 2], "event": 0, "flips": [], "order": 0, "ordered": [2574, 0.060558319091796875, 0, 0], "sets": 0, "shared": [2574, 0.060558319091796875, 0, 0], "winner": [2574, 0.007152557373046875, 0, 0]}, "666": {"Asum": 0.018388841439904716, "Wmax": 0.001158748332818728, "all64": [29, 0.01430511474609375, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [29, 0.003814697265625, 0, 0], "sets": 0, "shared": [29, 0.003814697265625, 0, 0], "winner": [29, 0.00286102294921875, 0, 0]}, "669": {"Asum": 0.0014050223777215462, "Wmax": 7.354970833899496e-05, "all64": [30, 0.02288818359375, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [30, 0.002384185791015625, 0, 0], "sets": 0, "shared": [30, 0.002384185791015625, 0, 0], "winner": [30, 0.00017695128917694092, 0, 0]}, "681": {"Asum": 0.008543598280310446, "Wmax": 0.0025258483083119604, "all64": [4, 0.019073486328125, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [4, 0.0152587890625, 0, 0], "sets": 0, "shared": [4, 0.0152587890625, 0, 0], "winner": [4, 0.011444091796875, 0, 0]}, "712": {"Asum": 0.03826172593454676, "Wmax": 0.005426141313234657, "all64": [10, 0.030517578125, 0, 0], "event": 0, "flips": [], "order": 0, "ordered": [10, 0.02288818359375, 0, 0], "sets": 0, "shared": [10, 0.02288818359375, 0, 0], "winner": [10, 0.02288818359375, 0, 0]}}
E86_2
cat > run86.sh <<'E86_3'
set -euo pipefail
umask 077
D=/home/thsxw/cl1286_mtr06_gpu0
F=/home/thsxw/cl1284_mtr06_gpu0
cd "$D"
exec 9>>"$D/process.lock"
flock -n 9
test ! -e "$D/EXIT.txt"
trap 'code=$?; echo "EXIT $code $(date -Is)" > "$D/EXIT.txt"' EXIT
echo "WAIT_F $(date -Is)"
while ! test -s "$F/EXIT.txt"; do
 if ! tmux has-session -t '=cl1284_mtr06_gpu0' 2>/dev/null; then
   sleep 2
   test -s "$F/EXIT.txt"
 fi
 sleep 15
done
grep -E '^EXIT 0 ' "$F/EXIT.txt"
grep -Fx 'READBACK_PASS formal 5858 3150786' "$F/run.log"
grep -E '^F_VERIFIED ' "$F/run.log"
cd "$F"
sha256sum -c - <<'F86'
8289da8cbabb0eeb109626ecaba59f35ca877e2a3879ee5791d1a0aa0cb085da  produce84.py
64194b34e9d601cc7e98f087036b199c23d04bd2b130f451d89bcedb524bd323  run84.sh
F86
cd "$D"
check_source(){
 sha256sum -c - <<'CL86PINS'
a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca  downstream.py
7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1  produce86.py
8d1e1cd4706993d714fc060d63523bda67e132f7503251e680d7057545713ff9  sample_HC.json
925efd0191fef1e496e63a7f1b8d7177e0f57b9b54f6a6d434ee3d45e9329142  pre84.sh
CL86PINS
}
check_source
test "$(hostname)" = newslab-server-241
export CUDA_VISIBLE_DEVICES=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
PY=/home/thsxw/cl870_mtr_5090_short/venv/bin/python
I=/home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209
run_segment(){
 local step="$1" rc
 while true; do
  check_source
  if [ "$step" = certificate ]; then
    bash "$D/pre84.sh" >> "$D/verified_inputs.log" 2>&1
    tail -9 "$D/verified_inputs.log"
    test "$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)" = "$CUDA_VISIBLE_DEVICES"
    test "$(nvidia-smi -i 0 --query-gpu=driver_version --format=csv,noheader)" = 610.57.04
    test "$(df -B1 --output=avail /home/thsxw | tail -1)" -gt 80000000000
    while true; do
     pids=$(nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader)
     avail=$(nvidia-smi -i 0 --query-gpu=memory.free --format=csv,noheader,nounits)
     if [ -z "$pids" ] && [ "$avail" -ge 24000 ]; then break; fi
     echo "WAIT_GPU0 $(date -Is) $avail"
     sleep 45
    done
    nvidia-smi -i 0 --query-gpu=uuid,driver_version,name,memory.free,utilization.gpu --format=csv
    echo "ENTER_C $(date -Is) GPU0 $CUDA_VISIBLE_DEVICES"
    rc=0
    (cd /home/thsxw/mtr_formal_241/throughput06_20261206 && exec "$PY" -B -u "$D/produce86.py" "$step" "$I" "$D") || rc=$?
  else
    rc=0
    (cd /home/thsxw/mtr_formal_241/throughput06_20261206 && CUDA_VISIBLE_DEVICES= exec nice -n 19 ionice -c 3 "$PY" -B -u "$D/produce86.py" "$step" "$I" "$D") || rc=$?
  fi
  case "$rc" in
    0) return 0 ;;
    129|130|137|143) echo "INTERRUPTED $step rc=$rc $(date -Is) CONTINUE_COMMITTED"; sleep 60 ;;
    *) echo "STOP $step rc=$rc $(date -Is)"; return "$rc" ;;
  esac
 done
}
run_segment certificate
echo "C_END $(date -Is)"
run_segment verify_certificate
sha256sum "$D/certificate/"{RUN_IDENTITY.json,HEADER.json,LEDGER.jsonl,READBACK.json} "$D/comparison.json" "$D/formal_pins.json"
echo "C_VERIFIED $(date -Is)"
E86_3
cat > pre84.sh <<'E86_4'
set -eu
date -Is
hostname
cd /home/thsxw/mtr_formal_241/throughput06_20261206/
CUDA_VISIBLE_DEVICES= /usr/bin/python3 -IBS - <<'END_CL1282_PRE'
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
assert len(inputs)==5858
for item in inputs:
 read(base/'inputs_full_s06_20261209'/item['file'],item['sha256'])
print('READY',len(pins),len(inputs))
END_CL1282_PRE
CUDA_VISIBLE_DEVICES= /home/thsxw/cl870_mtr_5090_short/venv/bin/python -B - <<'END_CL1282_BUILD'
import torch,numpy,sys
print('BUILD',sys.version,torch.__version__,torch.version.cuda,torch.backends.cudnn.version(),numpy.__version__,torch.__file__)
assert sys.version_info[:3]==(3,10,22) and torch.backends.cudnn.version()==91900 and numpy.__version__=='2.2.6'
assert (torch.__version__,torch.version.cuda)==('2.11.0+cu128','12.8')
END_CL1282_BUILD
nvidia-smi -i 0 --query-gpu=index,name,uuid,memory.free --format=csv
nvidia-smi -i 0 --query-compute-apps=gpu_uuid,pid --format=csv
date -Is
E86_4
sha256sum -c - <<'DEPLOYED'
a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca  downstream.py
7cc9ef802c41b2ab5bafc7e70d078c66ed8f6d2d6a22fbd11781fc09c75e12e1  produce86.py
8d1e1cd4706993d714fc060d63523bda67e132f7503251e680d7057545713ff9  sample_HC.json
7222e794e5d9ea642ddaea356ed2df43dd2346417b84bc4677748310f338ae24  run86.sh
925efd0191fef1e496e63a7f1b8d7177e0f57b9b54f6a6d434ee3d45e9329142  pre84.sh
DEPLOYED
sha256sum downstream.py produce86.py sample_HC.json run86.sh pre84.sh
tmux new-session -d -s cl1286_mtr06_gpu0 -c "$D" "/bin/bash '$D/run86.sh' > '$D/run.log' 2>&1"
date -Is
tmux list-panes -t cl1286_mtr06_gpu0 -F '#{pane_pid} #{pane_current_command}'
