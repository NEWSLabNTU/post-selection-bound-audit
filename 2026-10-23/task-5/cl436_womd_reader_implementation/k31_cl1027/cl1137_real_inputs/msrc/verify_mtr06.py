"""CL1137, R6–R8. CPU only. From the 241 work root: python -B msrc/verify_mtr06.py
All mutations are in memory. No target data, fitting or scoring. JSON to stdout only.
"""
import time
START = time.monotonic()
import os
import sys
import resource
import json
from pathlib import Path
from collections import Counter
from hashlib import sha256
import numpy as np
import adapter as A

HERE = Path(__file__).resolve().parent
ROOT = Path("/mnt/evo/thsxw/cl1137_reader_real_inputs")
I = ROOT / "inputs"
BASE = Path("/home/thsxw/mtr_formal_241/throughput06_20261206")
L = BASE / "production_s06_gpu0_20261209/formal"
M = BASE / "inputs_full_s06_20261209"
N = 5858
NACT = 3150786
NBYTES = 55019428180

# CL1118 M1_M5_FACTS_20261213.tsv (06 formal, 06 INPUT and formal 07/08 headers).
BIND = {
    L/"HEADER.json": "33ff5eaaa3a522d71d5765d85faf23bcc15d5e18bc2c8f355d68af1f7cd6c932",
    L/"LEDGER.jsonl": "808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87",
    L/"READBACK.json": "2641fff5b186eb0d5a7a8e752de28fdd3b1d154ab8901dc2a2b64edd6a18e5d7",
    L/"RUN_IDENTITY.json": "0f81d9197123a7ce04205ac533a505de42b2621c64d0e388ab14c7aadb1bfb27",
    M/"INPUT.json": "a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390",
    M/"SELECTION.json": "630de8a26781af773940f4c108bb6bab512b44056e968cdc1b889b0d5084b34e",
    M/"BUILD_RECEIPT.json": "6aeb1dc8d69339a3246481814bd9a5b42da130bc94ef4d8eb7f79308b982dced",
    HERE/"139__s07_formal__HEADER.json": "485f81ce513c9e65e416981e58d62a8e79804bf91dd8aa440ca102ebaede5798",
    HERE/"139__s08_formal__HEADER.json": "d02f57099d30aa57d5f7d9c672601778e8837b43fb86c34cd7387b6db5d11ee8",
    HERE/"adapter.py": "a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca",
    I/"indexes/stage0/windows.jsonl": "968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac",
    I/"indexes/cache/WINDOWS.jsonl": "cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f",
    I/"indexes/EXCLUDED_INPUT_WINDOWS.jsonl": "ae4127bfed3b81f47ea854a3d04efeae5c83fdc7f4dcc147f2329000dd9b7d7d",
    I/"windows.jsonl": "7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90",
}
def log(tag, **kw):
    print(json.dumps(dict(stage=tag,elapsed_seconds=round(time.monotonic()-START,6),
                          maxrss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                          **kw),sort_keys=True),flush=True)

def expect(ok, reason):
    if not ok:
        raise A.Reject(reason)

def bound(p):
    expect(p.resolve(strict=True)==p, "noncanonical input "+p.name)
    b=p.read_bytes()
    expect(A.sha(b)==BIND[p], "input hash "+p.name)
    log('bound', path=str(p), sha256=BIND[p], size=len(b))
    return b

def lines(p):
    for line in bound(p).splitlines():
        yield json.loads(line)

def negative(test, reason, f):
    try:
        f()
    except A.Reject as e:
        if str(e)!=reason:
            raise
        log("negative", test=test,expected=reason,observed=str(e))
    else:
        raise AssertionError("incorrectly accepted "+test)

def mapping(ids, selected, meta, build):
    # Use only ID, index and SDC; never follow paths stored in index records.
    p=I/"indexes"
    stage=[(r["scenario_id"],r["superset_index"],str(r["sdc_id"])) for r in lines(p/"stage0/windows.jsonl")]
    ex=[(r["scenario_id"],r["superset_index"]) for r in lines(p/"EXCLUDED_INPUT_WINDOWS.jsonl")]
    cache=[(r["scenario_id"],r["superset_index"],r["window_id"],r["status"]) for r in lines(p/"cache/WINDOWS.jsonl")]
    native=[(r["scenario_id"],r["window_id"]) for r in lines(I/"windows.jsonl")]
    index={sid:i for sid,i,_ in stage}
    sdc={sid:t for sid,i,t in stage}
    excluded={sid for sid,i in ex}
    kept=[sid for sid,i,wid,status in cache]
    expect(len(index)==len(stage)==5867 and sorted(index.values())==list(range(5867)),
           "stage0 bijection")
    expect(len(excluded)==len(ex)==9 and all(index[sid]==i for sid,i in ex),"excluded map")
    expect(len(cache)==len(set(kept))==N and set(kept)==set(index)-excluded and
           all(sid==wid and index[sid]==i and status=="cached" for sid,i,wid,status in cache),"cache map")
    expect(native==[(sid,sid) for sid in kept],"native history order")
    expect(build["windows_jsonl_sha256"]==BIND[p/"cache/WINDOWS.jsonl"],"builder cache provenance")
    def join(ls):
        expect(not excluded.intersection(ls),"excluded in MTR")
        expect(len(ls)==len(set(ls))==N and set(ls)==set(kept),"MTR cache bijection")
    join(ids)
    negative("R7 replace a retained scene with one excluded scene","excluded in MTR",
             lambda:join([ex[0][0]]+ids[1:]))
    expect(all(s["superset_index"]==index[sid] and m["target_id"]==sdc[sid]
               for sid,s,m in zip(ids,selected,meta)),"MTR index or target")
    unsigned={v:i for i,v in enumerate(sorted(kept,key=lambda s:s.encode("utf-8")))}
    pos={sid:i for i,sid in enumerate(kept)}
    noise=[s["noise_window_index"] for s in selected]
    expect(all(s["noise_window_index"]==m["noise_window_index"] for s,m in zip(selected,meta)),
           "noise identity")
    relation=[[sid,index[sid],pos[sid],unsigned[sid],i,noise[i]] for i,sid in enumerate(ids)]
    log("R7",stage0=len(stage),cache=len(cache),excluded=len(ex),actual=len(ids),
        cache_equals_filtered_stage_order=kept==[sid for sid,i,_ in stage if sid not in excluded],
        stage_index_matches_position=all(i==j for j,(sid,i,t) in enumerate(stage)),
        menu_same_order_as_cache=ids==kept,noise_index_matches_cached_utf8_rank=noise==[unsigned[s] for s in ids],
        map_columns=["id","superset_index","cache_position_0","cache_utf8_rank_0","MTR_position_0","noise_window_index"],
        map_sha256=A.digest_json(relation),source_identity_revisit=False)

def folds(head,ids):
    # D8, Annex W line 301: exact UTF-8, unsigned full SHA-256, big-endian.
    def make(ls):
        return [(s,int.from_bytes(sha256(("womd-fold-v1|"+s).encode("utf-8")).digest(),"big")%5) for s in ls]
    baseline=[(s,int(A.sha(("womd-fold-v1|"+s).encode()),16)%5) for s in ids]
    def check(ls):
        rows=make(ls)
        expect(rows==baseline,"scene/fold order")
        return rows
    hs=[head]+[json.loads(bound(HERE/("139__s%02d_formal__HEADER.json"%n))) for n in (7,8)]
    for seed,h in enumerate(hs,20261006):
        expect(h["model"]["seed"]==seed and h["packing"]=="formal" and
               h["cache_header_sha256"]==BIND[M/"INPUT.json"],"seed source")
        rows=check(h["window_order"])
        log("R8",seed=seed,source="241 live header" if seed==20261006 else "CL1118 PC header copy",
            ordered_ids_sha256=A.digest_json(h["window_order"]),ordered_pairs_sha256=A.digest_json(rows),
            counts=dict(Counter(f for _,f in rows)))
    # Keep the fold fixed to prove ID checking, even in a modulo collision.
    wrong=ids[0]
    while True:
        wrong+="x"
        if make([wrong])[0][1]==baseline[0][1] and wrong not in ids:
            break
    negative("R8 one ID changed, same fold","scene/fold order",lambda:check([wrong]+ids[1:]))

def schema(x,n):
    # M2 06. adapter.read_shard validates uint8 vector side_json before popping it.
    spec={"traj":("<f4",(n,64,30,2)), "probs":("<f4",(n,64)), "kept_ids":("<i8",(n,6)),
          "kept_traj":("<f4",(n,6,30,2)), "top1":("<i2",(n,)),
          "a_type":("|i1",(n,)), "o_slot":("<i2",(n,)), "i_index":("<i4",(n,)),
          "w_center_objects_world":("<f4",(10,)), "w_map_center":("<f4",(3,)),
          "w_track_index_to_predict":("<i8",())}
    expect(set(x)==set(spec),"field set")
    for k,(d,shape) in spec.items():
        expect((x[k].dtype.str,x[k].shape)==(d,shape),"dtype or shape "+k)

def main():
    expect(Path.cwd()==ROOT and HERE==ROOT/"msrc" and Path(A.__file__).resolve()==HERE/"adapter.py",
           "working root or module")
    log("begin",python=sys.executable,version=sys.version,numpy=np.__version__,
        code_sha256=A.sha(Path(__file__).read_bytes()),nice=os.nice(0))
    bound(HERE/"adapter.py")
    head=json.loads(bound(L/"HEADER.json"))
    rows=list(lines(L/"LEDGER.jsonl"))
    bound(L/"READBACK.json")
    bound(L/"RUN_IDENTITY.json")
    items=json.loads(bound(M/"INPUT.json"))["windows"]
    selected=json.loads(bound(M/"SELECTION.json"))["windows"]
    build=json.loads(bound(M/"BUILD_RECEIPT.json"))
    meta=[it["meta"] for it in items]
    ids=[s["window_id"] for s in selected]
    receipt={p.name+"_sha256":digest for p,digest in BIND.items() if p.parent in (L,M)}
    receipt.update(seed=20261006,run_identity="cl829-mtr-womd-s20261006-a0016",
                   checkpoint_sha256="37d9a05ed8f5405be951cd0afd3c4fdd3b0aee9eb7f7b412c3d86d9562b487b9")
    expect(len(ids)==N and build["input_manifest_sha256"]==BIND[M/"INPUT.json"] and
           build["selection_sha256"]==BIND[M/"SELECTION.json"],"build identities")
    A.order(head,rows,items,selected,ids)
    files=["w/"+A.sha(s.encode())[:24]+".npz" for s in ids]
    expect(files==[r["file"] for r in rows] and len(set(files))==N,"ledger paths")
    expect((L/"w").resolve(strict=True)==L/"w","w directory")
    actual={"w/"+p.name:p for p in (L/"w").iterdir()}
    def inventory(names):
        expect(len(names)==N and set(names)==set(files),"shard inventory")
    inventory(actual)
    negative("R6 one shard removed","shard inventory",lambda:inventory(list(actual)[:-1]))
    expect(all(not p.is_symlink() and p.is_file() for p in actual.values()),"nonregular shard")
    size=sum(p.stat().st_size for p in actual.values())
    expect(size==NBYTES,"shard byte sum")
    for left,right in [(0,1),(1,0)]:
        negative("R6 swap %d and %d"% (left,right),"shard digest",
                 lambda:A.read_shard(actual[files[right]].read_bytes(),rows[left],items[left],selected[left],head))
    mapping(ids,selected,meta,build)
    folds(head,ids)
    log("R6_start",files=len(actual),bytes=size,ids_joined=len(ids))
    nrows=actions=0
    t=time.monotonic()
    for x,side in A.stream(L,M/"INPUT.json",M/"SELECTION.json",receipt,ids):
        expect(side["window_id"]==ids[nrows],"yield order")
        n=side["n_actions"]
        schema(x,n)
        actions+=n
        nrows+=1
        del x,side
        if nrows%500==0:
            log("R6_progress",shards=nrows,actions=actions)
    expect((nrows,actions)==(N,NACT),"stream coverage")
    log("R6",stream_seconds=round(time.monotonic()-t,6),shards=nrows,actions=actions,
        bytes=size,fields_per_shard=12,checked_top1_first_over_64=actions,
        checked_kept_six_by_raw_query_index=actions,shard_digests_checked=nrows)
    log("PASS",scope="R6 R7 R8",labels=False,scoring=False)

if __name__=="__main__":
    main()
