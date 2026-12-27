"""Check T of the noise registration (addendum 01, item T), in full and without a forward pass: every try of N1 and N1b at 0.1,
0.3, 1.0 and 3.0 m and every N2 action at 0.01 and 0.1 m; and item P with the same code at amplitude 0: inputs equal to S0. CPU, label-free inputs; the result does not depend on the seed.
usage (cwd = a curve folder, environment as the driver sets it, CURVE_SEED set, CUDA_VISIBLE_DEVICES=""):
  runtime/bin/python -B tools/t_full.py full LO HI OUT.json       windows LO <= k < HI of the manifest
  runtime/bin/python -B tools/t_full.py control OUT.json          12 replaceable windows; four faults that must be found
  runtime/bin/python -B tools/t_full.py s0 OUT.json DIR [DIR..]   stored S0 against tensor_sha256[0] of every shard of formal ledgers
  python -I -B t_full.py sum INPUT.json OUT.json [OUT.json ..]    coverage and totals of the `full` parts
In the output the amplitude 0.0 rows are item P. full runs the production functions noise_try_window and noise_n2_window (noise_reg.py, noise_curve.py, the 12-09 entry) with
a stand-in for the adapter that receives each batch exactly where the model would, and compares every field of every row bit
for bit with inputs made here from the registration text alone:
  stream   Generator(PCG64(SeedSequence([20261117, experiment, amplitude index, window index]))), angle 2*pi*random()
  N1       occupied non-target slots ascending, within a slot tries 0..L-1, that one object moved
  N1b      31 L tries, per try one angle per slot ascending, all 31 objects moved
  N2       one angle per occupied non-target slot ascending, then per outside candidate in cand_ids order, once per window;
           an action's rows are looked up by object: native, delete o, replace (o, i), so a candidate that enters is the moved one
  moving   x and y of the valid frames of obj_trajs and obj_trajs_pos and of obj_trajs_last_pos: float64(source) + float64 step, cast once
Also per window: the stored S0 and candidate arrays hash the same before and after all of this.
"""
import hashlib
import json
import sys
import time

import numpy as np

AMPS, EPS = (0.1, 0.3, 1.0, 3.0), (0.01, 0.1)


def summarize(manifest, parts):
    items = json.loads(open(manifest, encoding="utf-8").read())["windows"]
    L = [len(i["meta"]["cand_ids"]) for i in items]
    nv = [sum(s is not None for s in i["meta"]["slot_ids"]) for i in items]
    want = {"%s %s" % (k, a): 31 * sum(L) for k in ("n1", "n1b") for a in AMPS + (0.0,)}
    want.update({"n2 %s" % e: sum(nv) + 31 * sum(L) for e in EPS + (0.0,)})
    got, bad, cover, hashes, code = {}, 0, [], 0, set()
    for p in parts:
        r = json.loads(open(p, encoding="utf-8").read())
        cover += list(range(*r["range"]))
        hashes += r["windows_hash_unchanged"]
        code.add(json.dumps(r["code"], sort_keys=True))
        for k, v in r["rows"].items():
            got[k] = got.get(k, 0) + v["rows"]
            bad += v["rows_differing"]
    ok = sorted(cover) == list(range(len(items))) and got == want and bad == 0 and hashes == len(items) and len(code) == 1
    for k in want:
        print("T_ROWS %s expected %d checked %d" % (k, want[k], got.get(k, 0)))
    print("T_FULL", "PASS" if ok else "FAIL", "windows %d rows %d rows_differing %d windows_hash_unchanged %d code_versions %d" %
          (len(set(cover)), sum(got.values()), bad, hashes, len(code)), flush=True)
    return 0 if ok else 3


if sys.argv[1] == "sum":
    sys.exit(summarize(sys.argv[2], sys.argv[3:]))

argv, sys.argv = sys.argv, sys.argv[:1]
import noise_reg as r
sys.argv = argv
b, c = r.b, r.c
FIELDS = ("obj_trajs", "obj_trajs_pos", "obj_trajs_last_pos", "obj_trajs_mask")
assert set(FIELDS) == set(b.AGENT_FIELDS)
EXP = {"n1": 1, "n2": 2, "n1b": 3}


def angles(kind, idx, meta, n):
    g = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261117, EXP[kind], idx, meta["noise_window_index"]])))
    return 2 * np.pi * g.random(n)


def move(dst, src, frames, dx, dy):
    """dst[..., frame, 0:2] for one object; dx, dy scalars or (n,) columns."""
    for axis, d in ((0, dx), (1, dy)):
        s = src[frames, axis].astype(np.float64)
        dst[..., frames, axis] = (s + (d if np.ndim(d) == 0 else np.asarray(d)[:, None])).astype(src.dtype)


class TryRows:
    def __init__(self, kind, idx, meta, raw):
        self.kind, self.raw, self.L, self.amp = kind, raw, len(meta["cand_ids"]), AMPS[idx]
        t = angles(kind, idx, meta, 31 * self.L * (1 if kind == "n1" else 31))
        self.dx, self.dy = self.amp * np.cos(t), self.amp * np.sin(t)
        self.frames = [np.flatnonzero(raw["s0_obj_trajs_mask"][s]) for s in range(32)]
        self.total = 31 * self.L

    def rows(self, lo, hi):
        n, out = hi - lo, {}
        for f in FIELDS:
            out[f] = np.empty((n,) + self.raw["s0_" + f].shape, self.raw["s0_" + f].dtype)
            out[f][:] = self.raw["s0_" + f]
        obj, pos, last = (self.raw["s0_" + f] for f in FIELDS[:3])
        if self.kind == "n1":
            for j, q in enumerate(range(lo, hi)):
                s = 1 + q // self.L
                move(out["obj_trajs"][j, s], obj[s], self.frames[s], self.dx[q], self.dy[q])
                move(out["obj_trajs_pos"][j, s], pos[s], self.frames[s], self.dx[q], self.dy[q])
                for axis, d in ((0, self.dx[q]), (1, self.dy[q])):
                    out["obj_trajs_last_pos"][j, s, axis] = np.float64(last[s, axis]) + d
        else:
            for s in range(1, 32):
                dx, dy = self.dx[31 * lo + s - 1:31 * hi:31], self.dy[31 * lo + s - 1:31 * hi:31]
                move(out["obj_trajs"][:, s], obj[s], self.frames[s], dx, dy)
                move(out["obj_trajs_pos"][:, s], pos[s], self.frames[s], dx, dy)
                for axis, d in ((0, dx), (1, dy)):
                    out["obj_trajs_last_pos"][:, s, axis] = (np.float64(last[s, axis]) + d).astype(last.dtype)
        return out


class SameRows:
    """Amplitude 0: every try equals the stored S0."""
    def __init__(self, meta, raw):
        self.raw, self.total = raw, 31 * len(meta["cand_ids"])

    def rows(self, lo, hi):
        return {f: np.repeat(self.raw["s0_" + f][None], hi - lo, axis=0) for f in FIELDS}


class ActionRows:
    def __init__(self, idx, meta, raw):
        nv, L = sum(s is not None for s in meta["slot_ids"]), len(meta["cand_ids"])
        t, eps = angles("n2", 0 if idx is None else idx, meta, nv - 1 + L), None if idx is None else EPS[idx]
        self.table = {f: np.concatenate([np.zeros_like(raw["s0_" + f][:1]), raw["s0_" + f][:nv], raw["cand_" + f]]) for f in FIELDS}
        source = {f: v.copy() for f, v in self.table.items()}
        for k, row in enumerate(range(2, 1 + nv + L) if eps is not None else ()):  # row 0 padding, row 1 target, then slots 1.., then candidates
            dx, dy, fr = eps * np.cos(t[k]), eps * np.sin(t[k]), np.flatnonzero(source["obj_trajs_mask"][row])
            move(self.table["obj_trajs"][row], source["obj_trajs"][row], fr, dx, dy)
            move(self.table["obj_trajs_pos"][row], source["obj_trajs_pos"][row], fr, dx, dy)
            for axis, d in ((0, dx), (1, dy)):
                self.table["obj_trajs_last_pos"][row, axis] = np.float64(source["obj_trajs_last_pos"][row, axis]) + d
        slots = list(range(1, nv + 1))
        acts = [(slots, (b.editor.A_S0, -1, -1))] + [(slots[:o] + slots[o + 1:], (b.editor.A_DEL, o, -1)) for o in range(1, nv)]
        acts += [(slots[:o] + slots[o + 1:] + [1 + nv + i], (b.editor.A_REP, o, i)) for o in range(1, nv) for i in range(L)]
        self.index = np.array([a + [0] * (32 - len(a)) for a, _ in acts])
        self.keys = [k for _, k in acts]
        self.total = len(acts)

    def rows(self, lo, hi):
        return {f: self.table[f][self.index[lo:hi]] for f in FIELDS}


class Receiver:
    """Stands where the model adapter stands; compares what it is given."""
    def __init__(self, expect, spoil=None):
        self.expect, self.at, self.differ, self.spoil = expect, 0, 0, spoil

    def forward(self, x, window, meta):
        n = len(x["obj_trajs"])
        want = self.expect.rows(self.at, self.at + n)
        if self.spoil is not None and self.at <= self.spoil < self.at + n:
            x["obj_trajs_pos"][self.spoil - self.at, 7, 3].view(np.uint32)[1] ^= 1
        bad = np.zeros(n, bool)
        for f in FIELDS:
            if x[f].dtype != want[f].dtype or x[f].shape != want[f].shape:
                bad[:] = True
                continue
            u = np.uint32 if x[f].dtype == np.float32 else np.uint8
            assert x[f].dtype in (np.float32, np.bool_)
            bad |= (np.ascontiguousarray(x[f]).view(u) != np.ascontiguousarray(want[f]).view(u)).reshape(n, -1).any(axis=1)
        self.at += n
        self.differ += int(bad.sum())
        return {k: np.zeros((n, 1), np.float32) for k in ("traj", "probs", "kept_ids", "top1")}


def one(kind, idx, meta, arrays, raw, spoil=None):
    if idx is None:  # item P: the production functions with the amplitude tables set to 0
        keep = b.N1_AMPLITUDES, b.N2_EPSILONS
        b.N1_AMPLITUDES, b.N2_EPSILONS = (0.0,) * 4, (0.0,) * 2
        try:
            return feed(kind, 0, meta, arrays, ActionRows(None, meta, raw) if kind == "n2" else SameRows(meta, raw), None)
        finally:
            b.N1_AMPLITUDES, b.N2_EPSILONS = keep
    return feed(kind, idx, meta, arrays, ActionRows(idx, meta, raw) if kind == "n2" else TryRows(kind, idx, meta, raw), spoil)


def feed(kind, idx, meta, arrays, expect, spoil):
    rx, budget, rec = Receiver(expect, spoil), b.Budget(1e12, 1e12), {"edit_s": 0.0, "forward_s": 0.0}
    if kind == "n2":
        out, _ = b.noise_n2_window(rx, meta, arrays, idx, budget, rec)
        keys = list(zip(out["a_type"].tolist(), out["o_slot"].tolist(), out["i_index"].tolist()))
        if keys != [tuple(int(v) for v in k) for k in expect.keys]:
            rx.differ += expect.total
    else:
        b.noise_try_window(rx, kind, meta, arrays, idx, budget, rec)
    if rx.at != expect.total:
        rx.differ += abs(rx.at - expect.total) + 1
    return rx.at, rx.differ


def digest(a):
    h = hashlib.sha256()
    for k in sorted(a):
        h.update(k.encode() + str(a[k].dtype).encode() + str(a[k].shape).encode() + np.ascontiguousarray(a[k]).tobytes())
    return h.hexdigest()


def load(inputs, item):
    meta, arrays, _, _ = b.load_window(inputs, item)
    return meta, arrays, {k: v.copy() for k, v in arrays.items()}


def main():
    from pathlib import Path
    t0, inputs = time.monotonic(), Path("full_inputs")
    if b.sha256_file("full_inputs/INPUT.json") != r.z.INPUT_SHA:
        raise SystemExit("T_REFUSED input manifest digest")
    items = json.loads((inputs / "INPUT.json").read_text())["windows"]
    code = {n: b.sha256_file(p) for n, p in (("t_full.py", __file__), ("noise_reg.py", r.__file__), ("noise_curve.py", c.__file__), ("entry", b.__file__))}
    plan = [("n1", i) for i in range(4)] + [("n1b", i) for i in range(4)] + [("n2", i) for i in range(2)]
    zero = [("n1", None), ("n1b", None), ("n2", None)]
    name = lambda kind, idx: "%s %s" % (kind, 0.0 if idx is None else EPS[idx] if kind == "n2" else AMPS[idx])
    if sys.argv[1] == "full":
        lo, hi, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        rows, same = {name(*p): {"rows": 0, "rows_differing": 0} for p in plan + zero}, 0
        for k in range(lo, hi):
            meta, arrays, raw = load(inputs, items[k])
            before = digest(arrays)
            for kind, idx in plan + zero:
                if kind != "n2" and not meta["cand_ids"]:
                    continue
                n, d = one(kind, idx, meta, arrays, raw)
                rows[name(kind, idx)]["rows"] += n
                rows[name(kind, idx)]["rows_differing"] += d
            same += digest(arrays) == before
        b.atomic_write_json(out, {"range": [lo, hi], "rows": rows, "windows_hash_unchanged": same, "code": code, "seconds": time.monotonic() - t0})
        print("T_PART", lo, hi, "rows", sum(v["rows"] for v in rows.values()), "rows_differing", sum(v["rows_differing"] for v in rows.values()),
              "seconds %.0f" % (time.monotonic() - t0), flush=True)
    elif sys.argv[1] == "control":
        import importlib.util
        spec = importlib.util.spec_from_file_location("entry_plain", b.__file__)
        plain = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(plain)
        picks = [i for i in items if i["meta"]["cand_ids"]]
        picks = [picks[k * len(picks) // 12] for k in range(12)]
        keep_build, keep_n2, keep_stream, res = b.build_noise_batch, b.n2_perturb, b.noise_stream, {}
        def run(tag, kinds, **kw):
            for kind, idx in kinds:
                n = d = 0
                for item in picks:
                    meta, arrays, raw = load(inputs, item)
                    x, y = one(kind, idx, meta, arrays, raw, **kw)
                    n, d = n + x, d + y
                res["%s %s" % (tag, name(kind, idx))] = [n, d]
        run("right", plan + zero)
        b.build_noise_batch, b.n2_perturb = plain.build_noise_batch, plain.n2_perturb
        run("float32_first", plan)
        b.build_noise_batch, b.n2_perturb = keep_build, keep_n2
        b.noise_stream = lambda kind, idx, w: keep_stream(kind, (idx + 1) % 4, w)
        run("other_stream", [("n1", 0), ("n1b", 0), ("n2", 0), ("n2", 1)])
        b.noise_stream = keep_stream
        run("one_bit", [("n1", 0), ("n1b", 0), ("n2", 0), ("n2", 1)], spoil=20)
        keep_displace = r.displace  # the live guard inside n2_perturb: right input accepted, float32 displacement refused
        def float32_first(rows, theta, eps):
            out = {f: rows[f][None].copy() for f in b.AGENT_FIELDS}
            b.translate(out, np.ones((1, len(theta)), bool), b.unit_vectors(theta, eps)[None])
            return {f: v[0] for f, v in out.items()}
        guard = {}
        for tag, fn in (("accepts", keep_displace), ("refuses", float32_first)):
            r.displace, n = fn, 0
            for item in picks:
                meta, arrays, _ = load(inputs, item)
                for idx in range(2):
                    c.FED.update(meta=meta, arrays=arrays, amp_idx=idx, n2=True)
                    try:
                        b.n2_perturb(meta, arrays, idx, EPS[idx])
                        n += tag == "accepts"
                    except b.Refused:
                        n += tag == "refuses"
                    c.FED.clear()
            guard[tag] = n
        r.displace = keep_displace
        print("T_GUARD", json.dumps(guard), "of", 2 * len(picks))
        for k, v in res.items():
            print("T_CONTROL", k, "rows %d rows_differing %d" % tuple(v))
        ok = all((v[1] == 0) if k.startswith("right") else (v[1] == 12) if k.startswith("one_bit") else v[1] > 0 for k, v in res.items()) and guard["accepts"] == 24 and guard["refuses"] > 0
        b.atomic_write_json(sys.argv[2], {"results": res, "guard": guard, "pass": ok, "code": code})
        print("T_CONTROL_ALL_PASS" if ok else "T_CONTROL_FAIL", flush=True)
        return 0 if ok else 3
    elif sys.argv[1] == "s0":
        from pathlib import Path
        own, res = {}, {}
        for item in items:
            meta, arrays, _ = load(inputs, item)
            own[meta["window_id"]] = b.editor.tensor_digest({f: arrays["s0_" + f] for f in b.AGENT_FIELDS})
        for d in sys.argv[3:]:
            n = same = 0
            for p in sorted(Path(d).glob("*.npz")):
                with np.load(p, allow_pickle=False) as x:
                    side = json.loads(bytes(x["side_json"]).decode("utf-8"))
                n += 1
                same += own[side["window_id"]] == side["tensor_sha256"][0]
            res[d] = [n, same]
            print("T_S0", d, "shards %d equal %d" % (n, same), flush=True)
        ok = all(n == s and n in (32, len(items)) for n, s in res.values())
        b.atomic_write_json(sys.argv[2], {"results": res, "pass": ok, "code": code})
        print("T_S0_ALL_PASS" if ok else "T_S0_FAIL", flush=True)
        return 0 if ok else 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
