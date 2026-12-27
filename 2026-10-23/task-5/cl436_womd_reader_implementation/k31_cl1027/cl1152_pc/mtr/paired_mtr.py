"""PC wiring. No label IO, no fitting, no launch entry.
The O reader and CL1133 evidence producer supply normalized in-memory fields.
Input and authorization bindings are supplied externally, never inferred from a path.
"""
from dataclasses import dataclass
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec
from hashlib import sha256
from itertools import zip_longest
import numpy as np

source = Path(__file__).resolve().parents[2] / "cl1114_h/mtr/adapter.py"
if sha256(source.read_bytes()).hexdigest() != "a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca":
    raise RuntimeError("adapter pin")
spec = spec_from_file_location("mtr_reader_cl1114", source)
A = module_from_spec(spec)
spec.loader.exec_module(A)
need = A.need

@dataclass(frozen=True)
class Phase:
    root: Path
    inp: Path
    selection: Path
    binding: dict          # CL1114 stream receipt + READBACK.json_sha256
    order_sha: str         # external digest of normalized order/host evidence
    evidence: dict
    order_windows: object  # factory, in the signed window order

def host_gate(phase, role):
    """CL1133 normalized interface. Exact source receipt parsing awaits the producers."""
    e = phase.evidence
    bind = phase.binding
    need(A.digest_json(e) == phase.order_sha, "order receipt pin")
    need(e["packing"] == role and e["seed"] == bind["seed"] and
         e["checkpoint_sha256"] == bind["checkpoint_sha256"] and
         e["input_sha256"] == bind["INPUT.json_sha256"] and
         e["reference_header"] == bind["HEADER.json_sha256"], "reference")
    env = e["run"]
    need(all(env.get(k) for k in ("host","card","env_sha256","checkpoint_sha256","config_sha256"))
         and env == e["probe"] and env["checkpoint_sha256"] == bind["checkpoint_sha256"], "host check")
    need(e["readback"] == "PASS" and e["passed_before_launch"] is True and
         e["mismatches"] == 0 and e["negative_controls"] == [True, True] and
         e["verified_keys"] == e["expected_keys"] > 0, "host result")
    probe = e["reference_windows"] == 32 and e["method"] == role
    full = role == "formal" and e["method"] == "Z-1" and e["full_coverage"] is True
    need(probe or full, "probe scope")
    need(A.sha((phase.root/"READBACK.json").read_bytes()) == bind["READBACK.json_sha256"], "main readback pin")

def ordered(side, packet):
    """Join on occupied physical identity, including last occupied slot, never padding."""
    role = side["packing"]
    wid = side["window_id"]
    slots = tuple(v for v in side["slot_ids"] if v is not None)
    keys = tuple((wid, j, obj) for j,obj in enumerate(slots) if j)
    n = len(keys)
    need(packet["packing"] == role and packet["seed"] == side["seed"] and
         packet["input_sha256"] == side["input_sha256"] and
         packet["window_id"] == wid and packet["frame"] == side["frame"] and
         packet["checkpoint_sha256"] == side["checkpoint_sha256"], "order identity")
    need(tuple(packet["keys"]) == keys, "order keys")
    need(packet["batches"] == ([1]*n if role == "certificate" else ([n] if n else [])), "order packing")
    need(packet["post_occupied"] == [slots[:j]+slots[j+1:]+(obj,) for _,j,obj in keys], "order edit")
    y = packet["arrays"]
    p,t,r = y["probs"],y["traj"],y["kept_ids"]
    need(p.shape == (n,64) and t.shape == (n,64,30,2) and r.shape == (n,6)
         and p.dtype == t.dtype == np.float32 and r.dtype == np.int64, "order schema")
    need(np.isfinite(p).all() and np.isfinite(t).all() and (p>=0).all() and
         np.allclose(p.sum(1),1,atol=1e-6,rtol=0) and
         (r>=0).all() and (r<64).all() and (np.diff(np.sort(r),axis=1)>0).all(), "order predictions")
    top = p.argmax(1)
    kept = t[np.arange(n)[:,None],r]
    need(np.array_equal(top,y["top1"]) and np.array_equal(kept,y["kept_traj"]), "order winners")
    # Bind normalized blocks, not a file format assumed for future O ledgers.
    digest = A.digest_json([keys]+[A.sha(a.tobytes(order="C")) for a in (p,t,r)])
    return keys, digest

def collect(phase, role, ids, get_target, emit, formal=None):
    """Call once per packing, with an in-memory target provider from the same process."""
    cert = role == "certificate"
    need(role in ("formal","certificate") and cert == (formal is not None), "phase order")
    host_gate(phase, role)
    stream = A.stream(phase.root,phase.inp,phase.selection,phase.binding,ids,sensitivity=cert)
    rows = {}
    keys_all = []
    hashes = []
    for pair,packet in zip_longest(stream,phase.order_windows()):
        need(pair is not None and packet is not None, "order coverage")
        x,side = pair
        wid = side["window_id"]
        okeys,digest = ordered(side,packet)
        mkeys = tuple(A.keys(side))
        keys = (mkeys,okeys)
        keys_all.append((wid,keys))
        hashes.append(digest)
        if cert:
            need(formal[wid]["keys"] == keys, "paired keys")
        target = get_target(wid)
        if cert:
            need((target is not None) == formal[wid]["supported"], "paired support")
        row = dict(keys=keys, supported=target is not None)
        if target is not None:
            main = A.primitives(x,side,target,sensitivity=cert)
            order = A.primitives(packet["arrays"],side,target,sensitivity=cert)
            # All paired selections are made later. Never substitute the certificate winner
            # for a choice made on the formal side. Each role has its own S0.
            row["main_gain_m"] = main["top_ade"][0] - main["top_ade"]
            row["order_gain_m"] = main["top_ade"][0] - order["top_ade"]
        rows[wid] = row
    need(A.digest_json(hashes) == phase.evidence["order_blocks_sha256"], "order block digest")
    need(list(rows) == ids, "coverage")
    receipt = dict(role=role,seed=phase.binding["seed"],windows=len(rows),
                   main_actions=sum(len(k[0]) for _,k in keys_all),
                   order_actions=sum(len(k[1]) for _,k in keys_all),
                   keys_sha256=A.digest_json(keys_all), order_sha256=phase.order_sha,
                   main_sha256=A.digest_json(phase.binding))
    need(emit(receipt) is True, "receipt acknowledgment")
    return rows

def paired(formal, certificate, ids, get_target, emit):
    """No exception handler can retract the acknowledged formal receipt."""
    f = collect(formal,"formal",ids,get_target,emit)
    b,c = formal.binding,certificate.binding
    need(all(b[k]==c[k] for k in ("seed","run_identity","checkpoint_sha256",
                                "INPUT.json_sha256","SELECTION.json_sha256")), "paired inputs")
    g = collect(certificate,"certificate",ids,get_target,emit,f)
    return f,g

def apply_formal_choices(formal,certificate,choices):
    """Resolve one caller-supplied formal action per supported window. No fitting."""
    need(set(choices)=={w for w,r in formal.items() if r["supported"]}, "choice support")
    def read(w,kind,key):
        need(kind in ("main","order"), "choice role")
        keys = formal[w]["keys"][kind=="order"]
        need(key in keys, "choice key")
        i = keys.index(key)
        gains = tuple(float(rows[w][kind+"_gain_m"][i]) for rows in (formal,certificate))
        return gains
    return {w:read(w,*choices[w]) for w in formal if w in choices}
