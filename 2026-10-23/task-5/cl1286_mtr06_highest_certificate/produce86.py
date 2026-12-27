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
