"""PC candidate only. No predictor, truth, network, scoring or formal launch.
Input is a pinned historical projection, never a raw validation shard.
"""
from pathlib import Path
import json,hashlib,tarfile,gzip,sys,time,importlib.util
import numpy as np

HERE=Path(__file__).resolve().parent
T5=HERE.parents[2]
FX=T5/"cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r3/code/cl162/features_v1.py"
def need(value,why):
    if not value: raise ValueError(why)

def sha(b):return hashlib.sha256(b).hexdigest()

def digest(p):
    h=hashlib.sha256()
    with p.open("rb") as src:
        for block in iter(lambda:src.read(1<<20),b""):h.update(block)
    return h.hexdigest()

def load_features():
    need(digest(FX)=="7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af","CL162 digest")
    spec=importlib.util.spec_from_file_location("fixed_CL162",FX)
    lib=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lib)
    need((lib.K,lib.PAST,lib.COL_TYPE,lib.COL_SIN,lib.COL_COS)==(31,21,(6,7,8),33,34),"layout")
    return lib
fx=load_features()

def decoder(descriptor,expected):
    from google.protobuf import descriptor_pb2,descriptor_pool,message_factory
    raw=descriptor.read_bytes()
    need(sha(raw)==expected,"descriptor")
    pool=descriptor_pool.DescriptorPool()
    for f in descriptor_pb2.FileDescriptorSet.FromString(raw).file: pool.Add(f)
    desc=pool.FindMessageTypeByName("waymo.open_dataset.Scenario")
    cls=message_factory.GetMessageClass(desc) if hasattr(message_factory,"GetMessageClass") else message_factory.MessageFactory(pool).GetPrototype(desc)
    return cls.FromString

def fold(key):
    return int(sha(("womd-fold-v1|"+key).encode()),16)%5

def project(m,s):
    w=m["window_id"]
    need(m["scenario_id"]==w==s.scenario_id.split("|")[0] and m["anchor"]==20,"window")
    need(len(s.timestamps_seconds)==21 and len(s.dynamic_map_states)<=21 and
         not s.tracks_to_predict and not s.objects_of_interest and
         all(len(t.states)==21 for t in s.tracks),"history only")
    need(0<=s.sdc_track_index<len(s.tracks) and s.tracks[s.sdc_track_index].id==m["sdc_id"],"SDC")
    by={t.id:t for t in s.tracks}
    slots=m["roster"];cand=m["outside"]; ids=slots+cand
    n=len(slots)-1;L=len(cand)
    need(0<=n<=31 and (not L or n==31) and m["actions"]==1+2*n+31*L,"menu")
    need(slots[0]==m["sdc_id"] and len(by)==len(s.tracks)==m["tracks"] and
         len(ids)==len(set(ids)) and set(ids)=={k for k,t in by.items() if any(z.valid for z in t.states)},"pool")
    pose=by[ids[0]].states[20]
    need(pose.valid and [pose.center_x,pose.center_y,pose.heading]==m["pose"],"pose")
    # Native manifest is authoritative, including ruled invalid-anchor ties. No sort.
    track=[by[i] for i in ids]
    mask=np.asarray([[z.valid for z in t.states] for t in track],bool)
    raw=np.asarray([[(z.center_x,z.center_y,z.heading,z.velocity_x,z.velocity_y)
                     for z in t.states] for t in track],np.float32)
    need(np.isfinite(raw[mask]).all(),"finite history")
    raw[~mask]=0
    yaw=raw[0,20,2]
    c,d=np.cos(-yaw),np.sin(-yaw)
    R=np.array([[c,d],[-d,c]],np.float32)
    # Sparse CL162 consumer layout. Other columns are unused, not reconstructed measurements.
    f=np.zeros((len(ids),21,39),np.float32)
    f[:,:,:2]=(raw[:,:,:2]-raw[0,20,:2])@R
    for i,t in enumerate(track):
        if t.object_type in (1,2,3):f[i,:,5+t.object_type]=1.
    f[:,:,33]=np.sin(raw[:,:,2]-yaw)
    f[:,:,34]=np.cos(raw[:,:,2]-yaw)
    f[:,:,35:37]=raw[:,:,3:5]@R
    f[~mask]=0.
    need(np.isfinite(f).all(),"transformed")
    speed=float(np.hypot(*f[0,20,35:37].astype(float)))
    full=np.zeros((32,21,39),np.float32); valid=np.zeros((32,21),bool)
    full[:n+1]=f[:n+1];valid[:n+1]=mask[:n+1]
    # Eligible-only design. Padding is solely for CL1114's fixed-width transport.
    context=fx.ctx_vec(full,valid) if L else np.zeros(18)
    history=dict(slot_ids=slots,cand_ids=cand,s0_obj_trajs=full.tolist(),s0_obj_trajs_mask=valid.tolist(),
                 cand_obj_trajs=f[n+1:].tolist(),cand_obj_trajs_mask=mask[n+1:].tolist())
    return dict(id=w,fold=fold(w),speed=speed,context=context.tolist(),history=history,
                eligible_context=bool(L),N=n+L,L=L)

def convert(bundle,index_bytes,archive_sha,index_sha,decode,out):
    start=time.perf_counter()
    need(sha(index_bytes)==index_sha and digest(bundle)==archive_sha,"input digest")
    rows=[json.loads(line) for line in index_bytes.splitlines()]
    lookup={"native_v1/"+m["payload"]:m for m in rows}
    need(len(lookup)==len(rows)==len({m["window_id"] for m in rows})>0,"duplicate")
    seen=set();meta=set();eligible=0;times=[0.,0.,0.]
    with tarfile.open(bundle,mode="r|") as archive,out.open("xb") as dest:
        for item in archive:
            key=item.name
            need(item.isfile() and key not in seen and key not in meta,"member")
            if key in ("native_v1/windows.jsonl","native_v1/summary.json"):
                meta.add(key)
                if key.endswith("windows.jsonl"): need(sha(archive.extractfile(item).read())==index_sha,"embedded table")
                continue
            need(key in lookup,"unexpected member")
            m=lookup[key]
            before=time.perf_counter()
            raw=gzip.decompress(archive.extractfile(item).read())
            need(sha(raw)==m["payload_sha256"],"payload")
            scene=decode(raw)
            parsed=time.perf_counter()
            row=project(m,scene);eligible+=int(row["eligible_context"])
            done=time.perf_counter()
            dest.write(json.dumps(row,allow_nan=False,sort_keys=True,separators=(",",":")).encode()+b"\n")
            seen.add(key)
            times[0]+=parsed-before;times[1]+=done-parsed;times[2]+=time.perf_counter()-done
        need(seen==set(lookup) and "native_v1/windows.jsonl" in meta,"incomplete")
    return dict(rows=len(rows),eligible=eligible,bytes=out.stat().st_size,sha256=digest(out),seconds=time.perf_counter()-start,
                decode_s=times[0],projection_s=times[1],write_s=times[2],numpy=np.__version__,python=sys.version.split()[0],
                input_sha=archive_sha,roster_sha=index_sha,fx_sha=digest(FX),generator_sha=digest(Path(__file__)))
