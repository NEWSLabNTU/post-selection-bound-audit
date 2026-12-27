"""CL1073 one-window CPU graph probe, strict repeat entry, and exact N1 reader."""
from collections import Counter
from contextlib import closing
from pathlib import Path
import hashlib, importlib.util, json, math, os, sqlite3, struct, sys

ENTRY_SHA = "2104c2ad220ba3a43d172c8810939c160b9cb9f7125742f9b56b46f4b1ae15c1"
WINDOW = "637f20cafde22ff8"
ROOT = Path("/home/thsxw/ndpnet_noise_CL1017_33_a01")
OUT = ROOT / "diag_cl1073"

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def load(entry):
    assert entry == ROOT / "n0_ledger_r3.py" and sha(entry) == ENTRY_SHA
    spec = importlib.util.spec_from_file_location("cl1073_bound_entry", entry)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def graph_probe(cfg):
    assert os.environ.get("CUDA_VISIBLE_DEVICES") == ""
    m = load(Path(cfg["entry"]))
    assert not m.torch.cuda.is_initialized()
    m.torch.set_num_threads(1); m.torch.manual_seed(20261006); m.np.random.seed(20261006)
    idx = Path(cfg["input_index"])
    assert sha(idx) == m.WINDOWS_SHA
    rows = [json.loads(v) for v in idx.read_text().splitlines()]
    indices = m.window_indices(rows)
    row, = (r for r in rows if r["window_id"] == WINDOW)
    probe = OUT / "q1"
    probe.mkdir(exist_ok=False)
    ndp = m.Ndp(None, probe)
    raw = m.gzip.decompress((idx.parent / row["payload"]).read_bytes())
    assert hashlib.sha256(raw).hexdigest() == row["payload_sha256"]
    ctx = ndp.window(raw, row)
    base = ndp.digest(ctx)
    woff, actions = m.plan(row, "N1", 0., indices[row["scenario_id"]])
    assert not woff and len(actions) == 899
    key, roster, _, _, offsets = actions[0]

    def freeze(value):
        if m.torch.is_tensor(value):
            assert value.device.type == "cpu"
            v = value.detach().contiguous()
            return ("tensor", str(v.dtype), tuple(v.shape), v.reshape(-1).view(m.torch.uint8).numpy().tobytes())
        if isinstance(value, m.np.ndarray):
            assert not value.dtype.hasobject
            return ("ndarray", value.dtype.str, value.shape, value.tobytes())
        if isinstance(value, m.np.generic):
            return ("scalar", value.dtype.str, value.tobytes())
        if isinstance(value, dict):
            return ("dict", tuple((k, freeze(v)) for k, v in value.items()))
        if isinstance(value, (tuple, list)):
            return (type(value).__name__, tuple(freeze(v) for v in value))
        if isinstance(value, float):
            return ("float", struct.pack("<d", value))
        if value is None or type(value) in (int, bool, str, bytes):
            return (type(value).__name__, value)
        raise TypeError(f"unsupported graph field: {type(value)}")

    def snap():
        with m.torch.inference_mode():
            graph = ndp.make_input(ctx, roster, offsets)
            assert graph["agent"].id.tolist() == roster
            return [ (s._key, {k:freeze(v) for k,v in s.items()}) for s in graph.stores ]
    a, b = snap(), snap()
    assert ndp.digest(ctx) == base and not m.torch.cuda.is_initialized()
    if [x[0] for x in a] != [x[0] for x in b]:
        result = {"window": WINDOW, "action": key, "store_keys_equal": False}
    else:
        diff = [(repr(ka), k) for (ka, sa), (_, sb) in zip(a,b)
                for k in sorted(sa.keys() | sb.keys()) if sa.get(k) != sb.get(k)]
        result = {"window": WINDOW, "action": key, "stores": [repr(k) for k,_ in a],
                  "fields": sum(len(v) for _,v in a), "different_fields": diff,
                  "byte_equal": not diff, "torch": m.torch.__version__}
    (probe / "graph_probe.json").write_text(json.dumps(result,indent=2),encoding="utf8")
    print("CL1073_Q1",json.dumps(result),flush=True)

def exact(table):
    return len(set(table.values()))

def diff(a,b):
    assert a.keys() == b.keys() and a
    counts = Counter()
    maxima = [0.,0.]
    for k,(t,x,s) in a.items():
        u,y,q=b[k]
        counts["top"] += t != u
        for j,(v,w) in enumerate(((x,y),(s,q))):
            counts[("xy","score")[j]] += v != w
            assert len(v)==len(w) and len(v)%8==0
            if v!=w:
                z=max(abs(f[0]-g[0]) for f,g in zip(struct.iter_unpack("<d",v),struct.iter_unpack("<d",w)))
                assert math.isfinite(z)
                maxima[j]=max(maxima[j],z)
    return dict(rows=len(a),top_diff=counts["top"],xy_diff=counts["xy"],score_diff=counts["score"],
                max_abs_xy_m=maxima[0],max_abs_score=maxima[1])

def read(p, original=False):
    with closing(sqlite3.connect(Path(p).resolve().as_uri()+"?mode=ro",uri=True)) as c:
        c.execute("PRAGMA query_only=ON")
        rows=c.execute("SELECT action,top_index,xy60,scores FROM predictions WHERE window_id=? AND action='S0'",(WINDOW,)) if original else c.execute("SELECT key,top_index,xy30,scores FROM rows WHERE window_id=?",(WINDOW,))
        data={k:(t, b"".join(x[i*960:i*960+480] for i in range(6)) if original else x,s) for k,t,x,s in rows}
    assert len(data)==(1 if original else 899) and all(len(x)==2880 and len(s)==48 for t,x,s in data.values())
    return data

def fixture():
    a={"one":(0,b"\0"*16,b"\0"*8), "two":(0,b"\0"*16,b"\0"*8)}
    b=dict(a)
    assert exact(a)==1 and diff(a,b)["score_diff"]==0
    b["two"]=(0,b"\0"*16,b"\1"+b"\0"*7)
    assert exact(b)==2 and diff(a,b)["score_diff"]==1 and diff(a,b)["xy_diff"]==0
    print("CL1073_SYNTHETIC_EQUAL_AND_ONE_SCORE_BYTE_PASS")

def strict(cfg,out):
    from datetime import datetime
    assert out.parent == OUT and out.name in ("q2","q3") and not out.exists()
    assert os.environ.get("CUBLAS_WORKSPACE_CONFIG") == ":4096:8"
    m=load(Path(cfg["entry"]))
    m.torch.use_deterministic_algorithms(True,warn_only=False)
    m.torch.backends.cudnn.deterministic=True
    m.torch.backends.cudnn.benchmark=False
    seed=cfg["seeds"][0]
    assert seed["seed"]==20261006
    wf=Path(cfg["runtime"])/"seed20261006_zero_0001.txt"
    assert wf.read_text().splitlines()==[WINDOW]
    print("CL1073_STRICT_SETTINGS",json.dumps(dict(torch=m.torch.__version__, cuda=m.torch.version.cuda,
          torch_deterministic=m.torch.are_deterministic_algorithms_enabled(), warn_only=False,
          cudnn_deterministic=m.torch.backends.cudnn.deterministic,cudnn_benchmark=m.torch.backends.cudnn.benchmark,
          cublas=os.environ["CUBLAS_WORKSPACE_CONFIG"])),flush=True)
    sys.argv=[cfg["entry"],"--model","ndpnet","--seed",str(seed["seed"]),"--checkpoint",seed["checkpoint"],
              "--inputs",str(Path(cfg["input_index"]).parent),"--output",str(out),"--arms","N1:0",
              "--windows",str(wf),"--device","cuda:0"]
    m.main()

if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="fixture":fixture()
    elif mode in ("q1","strict"):
        cp=Path(sys.argv[2])
        assert sha(cp)=="5e5ea03aa26c669f6d341e49e8ee7ce3d2dc8ee3aa3c9dcb8e006e0419f0f242"
        cfg=json.loads(cp.read_bytes())
        if mode=="q1":graph_probe(cfg)
        else:strict(cfg,Path(sys.argv[3]))
    elif mode=="report":
        a=read(sys.argv[2])
        r={"rows":len(a),"unique_joint":exact(a),"unique_positions":len({x for _,x,_ in a.values()}),
           "unique_scores":len({x for _,_,x in a.values()}),"unique_top":len({t for t,_,_ in a.values()})}
        if len(sys.argv)>3:
            (s0,)=read(sys.argv[3],original=True).values()
            r["vs_original_S0"]=diff(a,{k:s0 for k in a})
        if len(sys.argv)>4:r["between_processes"]=diff(a,read(sys.argv[4]))
        print("CL1073_N1",json.dumps(r,sort_keys=True,allow_nan=False),flush=True)
    else: raise ValueError(mode)
