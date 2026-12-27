"""CL1137 shared K31 history only. Run from the designated 241 root, Python -B."""
import ast, gzip, hashlib, json, os, resource, subprocess, sys, tarfile, time
from pathlib import Path
from types import SimpleNamespace as NS

os.environ["CUDA_VISIBLE_DEVICES"] = ""
for key in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np
import google.protobuf
from google.protobuf import descriptor_pb2, descriptor_pool, message_factory
import history_k31 as h
from history_k31 import need, sha, digest

ROOT = Path("/mnt/evo/thsxw/cl1137_reader_real_inputs")
need(Path.cwd() == ROOT, "wrong work root")
SRC = ROOT/"ksrc"
INPUT = ROOT/"inputs"
TAR = INPUT/"native_history_stream_v1.tar"
WIN = INPUT/"windows.jsonl"
STG = INPUT/"indexes/stage0/windows.jsonl"
DESC = INPUT/"scenario_descriptor_set.pb"
BIND = {TAR: "83db559aaeb17960ea9e345d8c14c1fd52449a1a7119bb7d71e3578bd71aa794",
        WIN: "7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90",
        STG: "968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac",
        DESC: "3b305b7c8d28dfa5ee60618d7cd48c5c91aeb5c242f633ef50392776c5bf309a"}
OUT = {t: ROOT/("k31_"+t+".jsonl") for t in ("a", "b")}

def emit(tag, **fields):
    print(json.dumps(dict(tag=tag, **fields), sort_keys=True, allow_nan=False), flush=True)

def protection(tag):
    """After library/code loading, allow exactly the pinned data inputs and this process's outputs."""
    outputs = list(OUT.values()) if tag == "audit" else [OUT[tag]]
    files = list(BIND)+outputs
    need(all(p.resolve() == p for p in files), "path alias")
    opened = set()
    def guard(event, args):
        if event != "open":
            return
        name, mode, flags = args
        if isinstance(name, int):
            return
        p = Path(os.path.abspath(os.fsdecode(name)))
        if p in files:
            need(not (flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC))
                 or (p in outputs and tag != "audit"), "write outside output")
            opened.add(str(p))
        elif p.suffix not in {".py", ".pyc", ".so"} or flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC):
            raise PermissionError("unplanned data open: "+str(p))
    sys.addaudithook(guard)
    return opened

def reject(case, fn, message):
    try:
        fn()
    except ValueError as exc:
        if str(exc) != message:
            raise
        emit("negative_pass", case=case, reason=message)
    else:
        raise AssertionError("accepted "+case)

def verify_desc(raw):
    need(sha(raw) == BIND[DESC], "R1 descriptor")

def verify_payload(raw, m):
    need(sha(raw) == m["payload_sha256"], "R1 payload")

def cutoff(scene):
    need(len(scene.timestamps_seconds) == 21 and len(scene.dynamic_map_states) <= 21 and
         all(len(t.states) == 21 for t in scene.tracks) and
         not scene.tracks_to_predict and not scene.objects_of_interest, "R2 cutoff")

def inputs():
    for p, expected in BIND.items():
        need(digest(p) == expected, "R1 binding "+p.name)
    verify_desc(DESC.read_bytes())
    decode = h.decoder(DESC, BIND[DESC])
    with WIN.open("rb") as f:
        rows = [json.loads(b) for b in f]
    by = {"native_v1/"+m["payload"]:m for m in rows}
    need(len(by) == len(rows) == len({m["window_id"] for m in rows}) == 5858, "R1 coverage")
    lookup = {m["window_id"]:m for m in rows}
    matched = set()
    valid = {}
    with STG.open("rb") as f:
        for b in f:
            row = json.loads(b)
            sid = row["scenario_id"]
            if sid not in lookup:
                continue
            m = lookup[sid]
            actors = row["context"]+row["outside"]
            ids = [int(row["sdc_id"])]+[int(t["track_id"]) for t in actors]
            need(sid not in matched and ids[:32] == m["roster"] and ids[32:] == m["outside"]
                 and len(actors) == row["N"], "R1 original order")
            valid[sid] = [(t["current_valid"], t["history_valid_frames"]) for t in actors]
            matched.add(sid)
    need(matched == set(lookup), "R1 stage0 join")
    return decode, by, valid

def scenes(negatives=False):
    decode, by, valid = inputs()
    seen = set()
    meta = set()
    with tarfile.open(TAR, mode="r|") as archive:
        for member in archive:
            key = member.name
            need(member.isfile() and key not in seen and key not in meta, "R1 member")
            if key in ("native_v1/windows.jsonl", "native_v1/summary.json"):
                if key.endswith("windows.jsonl"):
                    need(sha(archive.extractfile(member).read()) == BIND[WIN], "R1 embedded table")
                meta.add(key)
                continue
            need(key in by, "R1 unexpected member")
            m = by[key]
            raw = gzip.decompress(archive.extractfile(member).read())
            verify_payload(raw, m)
            if negatives and not seen:
                reject("R1_one_byte", lambda: verify_payload(bytes([raw[0]^1])+raw[1:], m), "R1 payload")
            scene = decode(raw)
            cutoff(scene)
            need(len(scene.map_features) == m["map_features"] and len(scene.dynamic_map_states) == m["signal_steps"],
                 "R1 scene counts")
            by_id = {t.id:t for t in scene.tracks}
            ids = m["roster"][1:]+m["outside"]
            need([(by_id[i].states[20].valid, sum(z.valid for z in by_id[i].states))
                  for i in ids] == valid[m["window_id"]], "R1 history validity")
            yield m, scene
            seen.add(key)
    need(seen == set(by) and len(meta) == 2, "R1 incomplete")

def stats(record):
    need(all(record.get(k,0) > 0 for k in ("seconds","cpu_seconds","rss_peak_kib","bytes","allocated_bytes")),
         "R5 measurement")

def generate(tag):
    need(not OUT[tag].exists(), "output exists")
    opened = protection(tag)
    start, cpu = time.perf_counter(), time.process_time()
    count = eligible = nout = actions = 0
    projection = write = 0.
    with OUT[tag].open("xb") as f:
        for m, scene in scenes():
            t0 = time.perf_counter()
            row = h.project(m, scene)
            t1 = time.perf_counter()
            f.write(json.dumps(row, allow_nan=False, sort_keys=True, separators=(",",":")).encode()+b"\n")
            projection += t1-t0
            write += time.perf_counter()-t1
            count += 1
            eligible += int(row["eligible_context"])
            nout += row["L"]
            actions += m["actions"]
            if count % 1000 == 0:
                emit("progress", phase=tag, rows=count, bytes=f.tell())
        f.flush()
        os.fsync(f.fileno())
    need((count, eligible, nout, actions) == (5858,3247,96660,3299254), "R1 counts")
    st = OUT[tag].stat()
    pin = digest(OUT[tag])
    result = dict(rows=count, eligible=eligible, outside=nout, actions=actions,
                  path=str(OUT[tag]), sha256=pin, bytes=st.st_size, allocated_bytes=st.st_blocks*512,
                  seconds=time.perf_counter()-start, cpu_seconds=time.process_time()-cpu,
                  projection_seconds=projection, serialize_write_seconds=write,
                  rss_peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                  data_opened=sorted(opened), pid=os.getpid())
    stats(result)
    emit("generated_"+tag, **result)

def consumer():
    # Only the unlabelled feature function is needed. Do not initialize training or policy fitting.
    path = SRC/"policies.py"
    need(digest(path) == "23fa02647aa2c3fc865d7d3c90c65d8f9f347d82ad8f598907323a9829b4b455", "policy source")
    tree = ast.parse(path.read_bytes(), filename=str(path))
    tree.body = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in ("check","features")]
    env = dict(np=np, K=31, fx=h.fx)
    exec(compile(tree, str(path), "exec"), env)
    return env["features"]

def check_ids(m, history):
    need(history["slot_ids"] == m["roster"] and history["cand_ids"] == m["outside"], "R3 roster order")

def check_mask(mask, expected):
    need(mask.dtype == bool and np.array_equal(mask, expected), "R4 valid bit")

def verify_row(z, m, scene, features, cases):
    sid = m["window_id"]
    fold = int.from_bytes(hashlib.sha256(("womd-fold-v1|"+sid).encode()).digest(), "big") % 5
    slots, cand = m["roster"], m["outside"]
    l = len(cand)
    n = len(slots)-1
    need((z["id"], z["fold"], z["N"], z["L"], z["eligible_context"]) == (sid,fold,n+l,l,l>0),
         "R4 identity and counts")
    hist = z["history"]
    check_ids(m, hist)
    by = {t.id:t for t in scene.tracks}
    tr = [by[i] for i in slots+cand]
    mask = np.array([[s.valid for s in t.states] for t in tr], bool)
    full = np.array(hist["s0_obj_trajs"])
    valid = np.array(hist["s0_obj_trajs_mask"])
    need(full.shape == (32,21,39) and valid.shape == (32,21) and valid[0,-1], "R4 axes")
    expected = np.zeros((32,21), bool)
    expected[:n+1] = mask[:n+1]
    check_mask(valid, expected)
    if "bit" not in cases:
        wrong = valid.copy()
        wrong[0,-1] ^= True
        reject("R4_flip_valid", lambda: check_mask(wrong, expected), "R4 valid bit")
        cases.add("bit")
    need(np.count_nonzero(full[~valid]) == 0, "R4 invalid and padding")
    if l:
        c = np.array(hist["cand_obj_trajs"])
        q = np.array(hist["cand_obj_trajs_mask"])
        check_mask(q, mask[32:])
        need(c.shape == (l,21,39) and not np.any(c[~q]), "R4 candidate")
        data = np.concatenate((full,c))
    else:
        need(hist["cand_obj_trajs"] == hist["cand_obj_trajs_mask"] == [], "R4 empty candidate")
        data = full[:n+1]
    need(np.isfinite(data).all() and not np.any(data[:,:,[2,3,4,5,*range(9,33),37,38]]), "R4 spare columns")
    # Reconstruct only the consumed columns from decoded states. Match the cache's float32 rotation.
    raw = np.array([[(s.center_x,s.center_y,s.velocity_x,s.velocity_y,s.heading) for s in t.states]
                    for t in tr], np.float32)
    raw[~mask] = 0.
    yaw = raw[0,20,4]
    a,b = np.cos(-yaw),np.sin(-yaw)
    rot = np.array([[a,b],[-b,a]],np.float32)
    pos = (raw[:,:,:2]-raw[0,20,:2]) @ rot
    vel = raw[:,:,2:4] @ rot
    angle = raw[:,:,4]-yaw
    typ = np.array([t.object_type for t in tr])[:,None] == np.array([1,2,3])
    for x,y in ((data[:,:,:2],pos), (data[:,:,35:37],vel), (data[:,:,33],np.sin(angle)),
                (data[:,:,34],np.cos(angle)), (data[:,:,6:9],np.broadcast_to(typ[:,None,:],data[:,:,6:9].shape))):
        need(np.array_equal(x[mask],y[mask]), "R4 consumed columns")
    need(z["speed"] == float(np.hypot(*vel[0,20].astype(float))), "R4 speed")
    expected_context = h.fx.ctx_vec(full.astype(np.float32),valid) if l else np.zeros(18)
    need(len(z["context"]) == 18 and np.isfinite(expected_context).all()
         and np.array_equal(z["context"],expected_context), "R4 context")
    if not l:
        return 0,0
    if "sort" not in cases:
        order = sorted(range(1,32), key=lambda i: -float(np.linalg.norm(full[i,-1,:2])))
        if order != list(range(1,32)):
            wrong = dict(hist, slot_ids=[slots[0]]+[slots[i] for i in order],
                         s0_obj_trajs=full[[0]+order].tolist(), s0_obj_trajs_mask=valid[[0]+order].tolist())
            reject("R3_distance_resort", lambda: check_ids(m, wrong), "R3 roster order")
            cases.add("sort")
    x, d, score, chosen, boundary = features(dict(slots=slots,outside=cand), hist)
    rank = x[:,:5].reshape(31,l,5)
    o = np.arange(1,32)[:,None]
    i = np.arange(l)[None,:]+32
    for col, expect in enumerate((o/31,i/(31+l),(i-o)/(31+l),(31+l)/100,l/100)):
        need(np.all(rank[:,:,col] == expect), "R4 rank")
    ctx = h.fx.ctx_vec(full,valid)
    need(np.all(x[:,69:87] == ctx) and np.all(d[:,19:37] == ctx) and
         np.all(d[:,:3] == np.column_stack([o.ravel()/31,np.full(31,(31+l)/100),np.full(31,l/100)])),
         "R4 policy context")
    eligible = np.flatnonzero(q[:,20])
    ref = None
    if valid[31,20] and len(eligible):
        ref = 30*l+int(eligible[np.argmin(np.linalg.norm(c[eligible,20,:2]-full[0,20,:2],axis=1))])
    need(ref == boundary, "R4 boundary")
    cv = h.fx.hcv_window(full, valid, c, q)
    need((chosen is None and score is None and cv["s_w"] is None) or
         (chosen is not None and 0 <= chosen < 31*l and score == cv["s_w"] and np.isfinite(score) and
          chosen == (cv["o_star"]-1)*l+cv["i_star"]), "R4 Hcv")
    return len(x),float(np.max(np.abs(ctx-expected_context)))

def audit():
    features = consumer()
    opened = protection("audit")
    start = time.perf_counter()
    # Compare both files first. A mismatch must stop the run before any further action.
    with OUT["a"].open("rb") as a, OUT["b"].open("rb") as b:
        while True:
            chunk = a.read(1<<20)
            need(chunk == b.read(1<<20), "R3 byte mismatch")
            if not chunk:
                break
    emit("R3_identical", sha256=digest(OUT["a"]), bytes=OUT["a"].stat().st_size)
    reject("R1_wrong_descriptor", lambda: verify_desc(DESC.read_bytes()+b"x"), "R1 descriptor")
    fake = NS(timestamps_seconds=list(range(21)), dynamic_map_states=[], tracks=[NS(states=list(range(22)))],
              objects_of_interest=[], tracks_to_predict=[])
    reject("R2_extra_frame", lambda: cutoff(fake), "R2 cutoff")
    reject("R5_missing_rss", lambda: stats(dict(seconds=1,cpu_seconds=1,bytes=1,allocated_bytes=1)), "R5 measurement")
    cases = set()
    count = elig = swaps = 0
    max_context_difference = 0.
    with OUT["a"].open("rb") as f:
        for m,scene in scenes(negatives=True):
            z = json.loads(f.readline())
            n,delta = verify_row(z,m,scene,features,cases)
            count += 1
            swaps += n
            elig += int(n > 0)
            max_context_difference = max(max_context_difference,delta)
            if count % 1000 == 0:
                emit("progress", phase="audit", rows=count)
        need(not f.read(1) and (count,elig,swaps) == (5858,3247,2996460) and cases == {"bit","sort"}, "R4 coverage")
    emit("R1_R5_audit_pass", rows=count, eligible=elig, replacements=swaps,
         max_abs_context_policy_f64_vs_cache_f32=max_context_difference,
         seconds=time.perf_counter()-start, rss_peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
         data_opened=sorted(opened), per_seed_geometry="unknown_deferred")

if __name__ == "__main__":
    if len(sys.argv) == 1:
        need(not any(p.exists() for p in OUT.values()), "output exists")
        emit("bindings", python=sys.executable, version=sys.version, numpy=np.__version__,
             protobuf=google.protobuf.__version__, inputs={str(p):s for p,s in BIND.items()},
             scripts={p.name:digest(p) for p in (Path(__file__),SRC/"history_k31.py",SRC/"policies.py",SRC/"features_v1.py")})
        for tag in ("a","b","audit"):
            subprocess.run([sys.executable,"-B","-u",str(Path(__file__).resolve()),tag],check=True)
    elif sys.argv[1] == "audit":
        audit()
    else:
        generate(sys.argv[1])
