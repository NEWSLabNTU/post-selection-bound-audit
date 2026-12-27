"""Synthetic world for the PC tests of CL1123 and CL1124 (no server, no model, no real input).
build(ROOT)  makes ROOT/tree (the code layout of a runtime folder, copies of the same files) and ROOT/rt (inputs of 5858 windows that
             share a few small shards, a formal ledger of the first windows or of all of them made by the formal writer's own lines)
python pc_world.py call PROGRAM FAULT RT ARGS..   runs PROGRAM.main() in that layout with a stand-in model; FAULT: none or a name below
"""
import hashlib
import importlib
import io
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
E = HERE.parent
G = E / "mtr_133_gap_20261211"
DEP = E / "label_free_throughput_20261206/nuplan/deploy_1/tree"
WORK = "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work"
AMP = {"OMP_NUM_THREADS": "2", "PYTHONIOENCODING": "utf-8:backslashreplace", "CURVE_SEED": "06", "CUDA_VISIBLE_DEVICES": "GPU-A"}


def tree(root):
    t = root / "tree"
    (t / "tools").mkdir(parents=True)
    for p in (E / "label_free_throughput_20261206/womd/gpu0_a0016_20261209/womd_throughput_gpu0.py", G / "curves_s28/zero_n2_s06.py", G / "curves_s28/noise_curve.py",
              G / "reg_s35/noise_reg.py", G / "share_s34/noise_share.py", HERE / "zero_share.py", HERE / "k_tags.py", E / "cl1124_order/order_ledger.py", E / "cl1132_ordercert/cert_check.py", E / "cl1132_ordercert/host_check.py", E / "cl1132_ordercert/zero32.py",
              HERE / "pc_world_r2.py"):
        if p.exists():
            shutil.copyfile(p, t / "tools" / p.name)
    shutil.copytree(DEP / "label_free_entry/work", t / WORK)
    shutil.copytree(DEP / "cl722_mtr_trial_dispatch", t / "cl722_mtr_trial_dispatch")
    shutil.copytree(DEP / "cl131_post_seed2_tools", t / "cl131_post_seed2_tools")
    return t


def world_inputs(rt):
    """24 shards; windows 0..39 and every 400th are full (32 objects, 3 to 9 candidates), the others have 1 to 5 objects."""
    frame = {"coordinates": "native_center_local_xy", "units": "metres", "history_frames": 21, "anchor_history_index": 20, "score_frames": 30, "first_future_seconds": 0.1, "step_seconds": 0.1}
    g, w = np.random.Generator(np.random.PCG64(5)), rt / "full_inputs/w"
    w.mkdir(parents=True)
    kinds = []
    for c in range(24):
        nv, L = (32, 3 + c) if c < 7 else (1 + c % 5, 0)
        a = {}
        for p, n in (("s0_", 32), ("cand_", L)):
            pos = np.cumsum(g.normal(0, .3, (n, 21, 3)), axis=1).astype(np.float32) + g.uniform(-60, 60, (n, 1, 3)).astype(np.float32)
            mask = g.random((n, 21)) < .8
            mask[:, 20] = True
            x = g.normal(0, 1, (n, 21, 39)).astype(np.float32)
            x[..., :3] = pos
            x[~mask], pos[~mask] = 0, 0
            a.update({p + "obj_trajs": x, p + "obj_trajs_mask": mask, p + "obj_trajs_pos": pos, p + "obj_trajs_last_pos": pos[:, 20].copy()})
        for f in ("obj_trajs", "obj_trajs_mask", "obj_trajs_pos", "obj_trajs_last_pos"):
            a["s0_" + f][nv:] = 0
        a.update(w_map_polylines=g.normal(0, 1, (4, 5, 9)).astype(np.float32), w_map_polylines_mask=np.ones((4, 5), bool), w_map_polylines_center=g.normal(0, 1, (4, 3)).astype(np.float32),
                 w_track_index_to_predict=np.array(0), w_center_objects_world=g.normal(0, 1, 10).astype(np.float32), w_map_center=g.normal(0, 1, 3).astype(np.float32))
        buf = io.BytesIO()
        np.savez(buf, **a)
        (w / ("%02d.npz" % c)).write_bytes(buf.getvalue())
        kinds.append((nv, L, hashlib.sha256(buf.getvalue()).hexdigest()))
    names = [hashlib.sha256(b"window %d" % k).hexdigest()[:16] for k in range(5858)]
    rank = {n: k for k, n in enumerate(sorted(names))}
    items = []
    for k, name in enumerate(names):
        c = k % 7 if k < 40 or k % 400 == 0 else 7 + k % 17
        nv, L, digest = kinds[c]
        ids = ["%s-%d" % (name[:6], s) for s in range(nv)]
        items.append({"file": "w/%02d.npz" % c, "sha256": digest, "meta": {"window_id": name, "slot_ids": ids + [None] * (32 - nv), "cand_ids": ["%s-c%d" % (name[:6], i) for i in range(L)],
                      "target_id": ids[0], "frame": frame, "dataset_name": "waymo", "center_objects_type": 1, "noise_window_index": rank[name]}})
    (rt / "full_inputs/INPUT.json").write_text(json.dumps({"version": "mtr-history-membership-1", "producer": "synthetic", "windows": items}))
    sel = []
    for i in items:
        nv, L = sum(s is not None for s in i["meta"]["slot_ids"]), len(i["meta"]["cand_ids"])
        n = nv + (nv - 1) * L
        sel.append({"window_id": i["meta"]["window_id"], "n_actions": n, "formal_batches": [128] * (n // 128) + ([n % 128] if n % 128 else [])})
    (rt / "full_inputs/SELECTION.json").write_text(json.dumps({"windows": sel}))
    (rt / "FULL_INPUTS_VERIFIED_133.json").write_text('{"verdict": "pass"}')


class Model:
    """Stand-in for the adapter: every output depends on the order and content of the row; in a batch of another size than 128 the
    trajectories move by 2e-5 m (what another batch size does to a real model)."""

    def __init__(self, fault="none"):
        self.entry, self.fault, self.calls = None, fault, 0

    def forward(self, agents, window, meta):
        self.calls += 1
        n = len(agents["obj_trajs"])
        key = np.arange(1, 33)
        s = (agents["obj_trajs_pos"][:, :, :, :2].astype(np.float64) * agents["obj_trajs_mask"][..., None]).sum(axis=(2, 3)) @ np.sqrt(key)
        q, t = np.arange(64)[None, :, None], np.arange(1, 31)[None, None, :]
        traj = np.stack([s[:, None, None] * 1e-2 + q * 3.0 + t * .1, np.cos(s)[:, None, None] + q * .1 + t * .01], axis=-1)
        if n != 128:
            traj = traj + 2e-5
        same = n != 128 and n > 1 and (agents["obj_trajs_pos"] == agents["obj_trajs_pos"][:1]).all()   # zero-amplitude N1 rows only
        if self.fault == "two_mm" and same:
            traj = traj + 2e-3
        logits = np.sin(s[:, None] * .01 + np.arange(64)[None] * 1.7)
        p = np.exp(logits - logits.max(axis=1, keepdims=True))
        p = (p / p.sum(axis=1, keepdims=True)).astype(np.float32)
        full = n == 128 and (agents["obj_trajs_pos"] == agents["obj_trajs_pos"][:1]).all()
        if (self.fault == "top1" and same) or (self.fault == "top1_full" and full):
            j, first = np.arange(n), np.argsort(-p, axis=1)
            p[j, first[:, 0]], p[j, first[:, 1]] = p[j, first[:, 1]].copy(), p[j, first[:, 0]].copy()
        if self.fault == "one_bit" and self.calls == 20:   # one bit of one action in one of the windows (the 32-window checks make a little over 32 calls)
            p[-1].view(np.uint32)[9] ^= 1
        kept = np.argsort(-p, axis=1, kind="stable")[:, :6]
        traj = traj.astype(np.float32)
        return {"traj": traj, "probs": p, "kept_ids": kept.astype(np.int64), "kept_traj": traj[np.arange(n)[:, None], kept], "top1": p.argmax(-1).astype(np.int16)}


def patch(program, rt, fault):
    keep, sys.argv = sys.argv, sys.argv[:1]   # noise_curve.py reads argv[3] when imported
    m = importlib.import_module(program)
    sys.argv = keep
    z = m.z if hasattr(m, "z") else importlib.import_module("zero_n2_s06")
    b = z.b
    z.INPUT_SHA, z.SELECTION_SHA = (hashlib.sha256((rt / "full_inputs" / n).read_bytes()).hexdigest() for n in ("INPUT.json", "SELECTION.json"))
    ident = {"seed": b.SEED, "mode": "real", "checkpoint_sha256": z.CKPT_SHA, "epoch": 40, "mtr_source_sha256": "m", "nms_source_sha256": "n", "anchors_sha256": "a", "run_config_sha256": z.RUN_SHA,
             "entry_sha256": "e", "matmul_precision": "medium", "torch": b.torch.__version__}
    z.build_real = lambda runtime: (Model(fault), ident, None)
    return m, b, z, ident


def formal(rt, count):
    """Formal ledger of the first `count` windows (womd_production_s06.py lines 92-110, with the stand-in model)."""
    _, b, z, ident = patch("noise_share", rt, "none")
    d, items, rows = rt / "formal", json.loads((rt / "full_inputs/INPUT.json").read_text())["windows"], []
    (d / "w").mkdir(parents=True)
    code = {p.name: b.sha256_file(str(p)) for p in (Path(b.__file__), b.WORK / "entry.py", b.WORK / "editor.py", b.WORK / "mtr_adapter.py")}
    for item in items[:count]:
        meta, arrays, digest, _ = b.load_window(rt / "full_inputs", item)
        out, side = b.entry.run_window(Model(), meta, arrays, 128)
        side.update(input_sha256=digest, seed=b.SEED, packing="formal", checkpoint_sha256=z.CKPT_SHA)
        payload = io.BytesIO()
        b.np.savez(payload, side_json=b.np.frombuffer(b.canonical_json(side).encode(), dtype=b.np.uint8), **out)
        rel = "w/" + b.shard_key(meta["window_id"]) + ".npz"
        rows.append({"window_id": meta["window_id"], "file": rel, "sha256": b.atomic_write_bytes(str(d / rel), payload.getvalue()), "n_actions": len(out["a_type"])})
    rows += [{"window_id": i["meta"]["window_id"], "file": "", "sha256": "", "n_actions": 0} for i in items[count:]]
    b.atomic_write_bytes(str(d / "LEDGER.jsonl"), "".join(b.canonical_json(r) + "\n" for r in rows).encode())
    b.atomic_write_json(str(d / "HEADER.json"), {"version": "mtr-query-ledger-1", "packing": "formal", "batch_size": 128, "cache_header_sha256": z.INPUT_SHA, "model": ident, "frame": b.entry.FRAME,
                        "window_order": [i["meta"]["window_id"] for i in items], "code": code, "input_producer": "synthetic", "scientific_ledger": False})
    refs(rt, b, z, items)
    with np.load(d / rows[0]["file"]) as x:
        (rt / "FIELDS.json").write_text(json.dumps({k: [x[k].dtype.str, list(x[k].shape)] for k in x.files}))


def refs(rt, b, z, items):
    """The 32 reference windows of the rule, as formal shards (ref_formal) and as main-certificate shards (ref_cert)."""
    for packing, size, folder, name in (("formal", 128, "ref_formal", rt / "ZERO_N2_WINDOWS_32.json"), ("certificate", 1, "ref_cert", rt / "ref_cert/CERT_WINDOWS_32.json")):
        (rt / folder / "w").mkdir(parents=True)
        picks = []
        for k in (q * 5858 // 32 for q in range(32)):
            meta, arrays, digest, _ = b.load_window(rt / "full_inputs", items[k])
            out, side = b.entry.run_window(Model(), meta, arrays, size)
            side.update(input_sha256=digest, seed=b.SEED, packing=packing, checkpoint_sha256=z.CKPT_SHA)
            buf = io.BytesIO()
            np.savez(buf, side_json=np.frombuffer(b.canonical_json(side).encode(), dtype=np.uint8), **out)
            rel = "w/" + b.shard_key(meta["window_id"]) + ".npz"
            picks.append({"file": rel, "n_actions": len(out["a_type"]), "window_id": meta["window_id"], "ordinal": k, "sha256": b.atomic_write_bytes(str(rt / folder / rel), buf.getvalue())})
        name.write_text(json.dumps({"windows": picks}))
    for p in ("runtime/lib", "shared/src"):
        (rt / p).mkdir(parents=True)
        (rt / p / "module.py").write_text("x = 1")


def call(root, program, fault, args, env=None):
    """One program run in its own process; returns (exit code, output)."""
    t = root / "tree"
    e = {**os.environ, **AMP, **(env or {})}
    e["PYTHONPATH"] = str(t / "tools")
    r = subprocess.run([sys.executable, "-B", str(t / "tools/pc_world_r2.py"), "call", program, fault, str(root / "rt")] + [str(x) for x in args], env=e, capture_output=True, text=True, encoding="utf-8",
                       errors="backslashreplace", cwd=str(root))
    return r.returncode, r.stdout + r.stderr


def host_checks(root, name="checks"):
    """The two bitwise checks of CL1133 on the synthetic world and their HOST_CHECK files; returns the two environments of order_ledger.py."""
    rt, d, env = root / "rt", root / name, {}
    d.mkdir()
    for packing, program, args, result in (("formal", "zero32", ["real", rt, rt / "ZERO_N2_WINDOWS_32.json", d / "formal"], "ZERO32_RESULT.json"),
                                           ("certificate", "cert_check", [rt, rt / "ref_cert", d / "certificate", "06"], "CERT32_RESULT.json")):
        rc, text = call(root, program, "none", args)
        rc2, text2 = call(root, "host_check", "none", [rt, d / packing / result, "06", packing, d / ("HOST_CHECK_%s.json" % packing)])
        assert rc == 0 and rc2 == 0, text + text2
        env[packing] = {"ORDER_HOST_CHECK": str(d / ("HOST_CHECK_%s.json" % packing))}
    return env


def build(root, count=40):
    tree(root)
    world_inputs(root / "rt")
    rc, text = call(root, "formal", "none", [count])
    assert rc == 0, text


def _faults(m, b, fault):
    """Faults in the production code itself (for the order ledger)."""
    if fault == "drop_fed_check":
        m.check_row = lambda *a: None
    plain = getattr(m, "order_inputs", None)
    edits = {"history": lambda x, s0, nv: x["obj_trajs"].__setitem__((0, nv - 1, 4, 5), x["obj_trajs"][0, nv - 1, 4, 5] + 1), "keep_place": lambda x, s0, nv: [x[f].__setitem__(slice(None), s0[f][None]) for f in x],
             "object_missing": lambda x, s0, nv: [x[f].__setitem__((0, nv - 1), 0) for f in x], "mask_shift": lambda x, s0, nv: x["obj_trajs_mask"].__setitem__((0, nv - 1), np.roll(x["obj_trajs_mask"][0, nv - 1], 1))}
    name = fault[7:] if fault.startswith("silent_") else fault
    if name in edits:
        def faulty(s0, nv):
            x = plain(s0, nv)
            if nv >= 3:
                edits[name](x, s0, nv)
            return x
        m.order_inputs = faulty
        if fault.startswith("silent_"):
            m.check_row = lambda *a: None


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "call":
    program, fault, rt, args = sys.argv[2], sys.argv[3], Path(sys.argv[4]), sys.argv[5:]
    if program == "formal":
        formal(rt, int(args[0]))
        sys.exit(0)
    if program == "k_run":
        k = importlib.import_module("k_tags")
        patch(args[0], rt, "none")
        sys.exit(k.run(args))
    sys.argv = [program] + args
    m, b, z, _ = patch(program, rt, fault)
    if program == "host_check":
        m.gpu_uuids = lambda: ["GPU-A"]
    if program == "zero_share":
        m.FORMAL_LEDGER_SHA = {"06": hashlib.sha256(Path(os.environ["ZERO_FORMAL_LEDGER"]).read_bytes()).hexdigest()}
        if fault == "live_0p01m":
            keep = m.zero_window
            def live(adapter, kind, meta, arrays, idx, budget, rec):
                return b.noise_n2_window(adapter, meta, arrays, idx, budget, rec) if kind == "n2" else keep(adapter, kind, meta, arrays, idx, budget, rec)
            m.zero_window = live
    _faults(m, b, fault)
    try:
        sys.exit(m.main())
    except b.Refused as exc:
        print("REFUSED", exc)
        sys.exit(3)
