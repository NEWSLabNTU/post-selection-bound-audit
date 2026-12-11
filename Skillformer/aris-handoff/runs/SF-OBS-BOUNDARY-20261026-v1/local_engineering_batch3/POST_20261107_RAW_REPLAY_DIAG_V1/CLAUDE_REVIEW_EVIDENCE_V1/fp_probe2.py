"""Claude local probe 2: block-0 self-attention inputs and logits, fp32 vs fp64 (CPU, synthetic, fresh init)."""
import copy, json, sys, math
from pathlib import Path
HERE = Path(sys.argv[1]).resolve()
TOOLS = HERE.parents[3] / "tools"
sys.path[:0] = [str(HERE), str(TOOLS)]
import numpy as np, torch
from torch import nn
from formal_native_model_v2 import SceneModel, native_types, pack_inputs
torch.set_num_threads(1)
upload = json.loads((HERE / "DRAFTS_V1/REPLAY_BUNDLE_UPLOAD_DRAFT_V1.json").read_bytes())
files = upload["payload"]["files"]
request = json.loads((HERE / "DRAFTS_V1/TRAINING_REQUEST_DRAFT_V1.json").read_bytes())
pins = {k: dict(files[i["path"].rsplit("/", 1)[-1]]) for k, i in request["model_sources"].items()}
for v in pins.values(): v["path"] = v["path"].replace("\\", "/").replace("D:/", "/mnt/d/", 1)
ns, config = native_types(pins, codec_only=False)
torch.manual_seed(1001)
state = copy.deepcopy(SceneModel(ns, config, "full", "raw_waypoint", None).state_dict())
rng = np.random.default_rng(1001)
row = {"agents": rng.normal(size=(20, 20, 9)).astype(np.float32), "matrix": rng.normal(size=(60, 20, 32)).astype(np.float32),
       "agent_valid_mask": np.ones((20, 20), dtype=np.bool_), "map_valid_mask": np.ones((60, 20), dtype=np.bool_)}
packed = pack_inputs([row], torch.device("cpu"))
res = {}
for dtype in (torch.float32, torch.float64):
    m = SceneModel(ns, config, "full", "raw_waypoint", None).to(dtype=dtype).eval(); m.load_state_dict(state)
    attn = m.backbone.encoder.blocks[0].tfm_layer.self_attn
    cap = {}
    def pre(mod, args, kwargs):
        q = args[0] if args else kwargs["query"]
        k = args[1] if len(args) > 1 else kwargs["key"]
        cap["q_in"] = q.detach().double().clone(); cap["k_in"] = k.detach().double().clone()
        cap["kwargs"] = {key: (v.shape, v.dtype) if torch.is_tensor(v) else v for key, v in kwargs.items()}
        cap["batch_first"] = mod.batch_first
        am = kwargs["attn_mask"]; u = torch.unique(am); cap["mask_unique"] = [float(x) for x in u[:6]] + [int(u.numel())]; cap["mask_raw"] = am.detach().clone()
        W, b = mod.in_proj_weight.detach().double(), mod.in_proj_bias.detach().double()
        E = mod.embed_dim; H = mod.num_heads; d = E // H
        qq = q.detach().double() @ W[:E].T + b[:E]; kk = k.detach().double() @ W[E:2*E].T + b[E:2*E]
        if not mod.batch_first: qq, kk = qq.transpose(0, 1), kk.transpose(0, 1)
        B, L, _ = qq.shape; S = kk.shape[1]
        qh = qq.reshape(B, L, H, d).transpose(1, 2); kh = kk.reshape(B, S, H, d).transpose(1, 2)
        logits = qh @ kh.transpose(-1, -2) / math.sqrt(d)
        cap["logit_absmax"] = float(logits.abs().max()); cap["q_absmax"] = float(q.abs().max())
        p = logits.softmax(-1); cap["pmax_median"] = float(p.amax(-1).median())
    h = attn.register_forward_pre_hook(pre, with_kwargs=True)
    out = {}
    h2 = attn.register_forward_hook(lambda mod, a, o: out.update(o=o[0].detach().double().clone()))
    p_ = tuple(v.to(dtype) if v.is_floating_point() else v for v in packed)
    pred, _ = m.predict(p_)
    h.remove(); h2.remove()
    res[str(dtype)] = (cap, out["o"])
c32, o32 = res["torch.float32"]; c64, o64 = res["torch.float64"]
rel = lambda a, b: float((a - b).norm() / b.norm())
print("attn kwargs", c64["kwargs"], "batch_first", c64["batch_first"])
print("q_in shape", tuple(c64["q_in"].shape), "rel diff q_in", rel(c32["q_in"], c64["q_in"]), "q absmax", c64["q_absmax"])
print("logit absmax fp64", c64["logit_absmax"], "softmax max-prob median", c64["pmax_median"])
print("attn out rel diff", rel(o32, o64))

print('mask unique fp32', c32['mask_unique'], 'fp64', c64['mask_unique'])
print('mask identical', bool(torch.equal(c32['mask_raw'], c64['mask_raw'])))
import torch.nn.functional as F
E=256
