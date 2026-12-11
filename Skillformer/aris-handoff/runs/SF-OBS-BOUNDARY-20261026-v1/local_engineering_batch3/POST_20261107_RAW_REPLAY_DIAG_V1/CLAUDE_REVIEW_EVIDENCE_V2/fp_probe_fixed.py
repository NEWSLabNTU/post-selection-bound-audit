"""Claude local probe: per-module fp32 vs fp64 divergence on the native model (CPU, synthetic)."""
import copy, json, sys
from pathlib import Path
HERE = Path(sys.argv[1]).resolve()
TOOLS = HERE.parents[3] / "tools"
sys.path[:0] = [str(HERE), str(TOOLS), str(HERE.parent / "POST_20261106_RAW_DIVERGENCE_V1"),
                str(HERE.parent / "POST_20261106_SHARED_GPU_V1"), str(HERE.parent / "POST_20261106_DETACHED_LAUNCH_V1")]
import numpy as np, torch
from torch import nn
from formal_native_model_v2 import SceneModel, native_types, pack_inputs
from raw_replay_observation_v1 import mask_handles
torch.set_num_threads(1)
upload = json.loads((HERE / "DRAFTS_V1/REPLAY_BUNDLE_UPLOAD_DRAFT_V1.json").read_bytes())
files = upload["payload"]["files"]
request = json.loads((HERE / "DRAFTS_V1/TRAINING_REQUEST_DRAFT_V1.json").read_bytes())
pins = {}
for key, item in request["model_sources"].items():
    pin = files[item["path"].rsplit("/", 1)[-1]]
    pins[key] = dict(pin, path=pin["path"].replace("\\", "/").replace("D:/", "/mnt/d/", 1))
ns, config = native_types(pins, codec_only=False)
torch.manual_seed(1001)
base = SceneModel(ns, config, "full", "raw_waypoint", None).eval()
state = copy.deepcopy(base.state_dict())
rng = np.random.default_rng(1001)
full = len(sys.argv) > 2
na, nm = (20, 60) if full else (1, 1)
row = {"agents": rng.normal(size=(na, 20, 9)).astype(np.float32),
       "matrix": rng.normal(size=(nm, 20, 32)).astype(np.float32),
       "agent_valid_mask": np.ones((na, 20), dtype=np.bool_),
       "map_valid_mask": np.ones((nm, 20), dtype=np.bool_)}
packed = pack_inputs([row], torch.device("cpu"))
outs = {}
for dtype in (torch.float32, torch.float64):
    m = SceneModel(ns, config, "full", "raw_waypoint", None).to(dtype=dtype).eval()
    m.load_state_dict(state)
    mh = mask_handles(m)
    rec = {}
    def hook(name):
        def f(mod, inp, out):
            o = out[0] if isinstance(out, tuple) else out
            if torch.is_tensor(o) and o.is_floating_point():
                rec.setdefault(name, []).append(o.detach().double().clone()) if not o.is_nested else None
            if isinstance(mod, nn.LayerNorm):
                x = inp[0].detach().double()
                v = x.var(dim=-1, unbiased=False)
                rec.setdefault(name + "#var", []).append(v)
        return f
    hs = [mod.register_forward_hook(hook(n)) for n, mod in m.named_modules() if n]
    p = tuple(v.to(dtype) if v.is_floating_point() else v for v in packed)
    pred, _ = m.predict(p)
    for h in hs: h.remove()
    outs[str(dtype)] = (pred.double(), rec)
p32, r32 = outs["torch.float32"]; p64, r64 = outs["torch.float64"]
print("pred rel diff", float((p32 - p64).norm() / p64.norm()), "nan32", bool(torch.isnan(p32).any()))
rows = []
for name in r64:
    if name.endswith("#var") or name not in r32: continue
    for k, (a, b) in enumerate(zip(r32[name], r64[name])):
        if a.shape != b.shape: continue
        finite = torch.isfinite(a) & torch.isfinite(b)
        d = float((a[finite] - b[finite]).norm() / (b[finite].norm() + 1e-300))
        rows.append((name, k, d, int((~torch.isfinite(b)).sum())))
first = [r for r in rows if r[2] > 1e-3]
print("modules with rel diff >1e-3:", len(first), "of", len(rows))
for r in first[:15]: print(" ", r)
for name in r64:
    if name.endswith("#var"):
        v = torch.cat([t.flatten() for t in r64[name]])
        print(name, "min var", float(v.min()), "n<1e-6", int((v < 1e-6).sum()), "of", v.numel())
