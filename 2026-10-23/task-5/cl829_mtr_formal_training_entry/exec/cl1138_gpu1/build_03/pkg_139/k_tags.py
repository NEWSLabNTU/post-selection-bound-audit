"""CL1123 property Z-5, registration check K: the round trip of the keys, without a model and without a card.

Every planned input row of an arm has a number (its tag): its place in the list of planned rows made here from the registration text
(windows in manifest order; N1: object slot ascending, within a slot tries 0..L-1; N1b: tries 0..31L-1; N2: S0, D(o), R(o, i)).
run   calls the main() that computes the arm on the servers (noise_reg.py, noise_curve.py or noise_share.py) for one planned segment. Only the
      model is exchanged: the stand-in looks at the content of each row it is given (the positions of all 32 objects in all 21 frames), finds
      the planned row with exactly that content and returns its tag in every output field. Batches, concatenation, shard and ledger
      writing are the production code's.
read  reads the stored shards back (nothing of the production code is imported) and compares key -> tag with the list, all rows.
sum   coverage and totals of the read parts of one arm.
Planned rows of one window whose content is byte for byte the same get their tags in planned order; their number is reported.
The stand-in returns small arrays (one number per row and field) instead of 64 trajectories; stored with the same calls.
usage (run: environment as the driver of the arm sets it, CUDA_VISIBLE_DEVICES=""):
  runtime/bin/python -B k_tags.py run PROGRAM RUNTIME OUT_SEG SEED SET AMP LO HI [FAULT]     PROGRAM noise_reg | noise_curve | noise_share
  runtime/bin/python -I -B k_tags.py read INPUTS OUT_SEG SEED SET AMP LO HI RESULT.json
  python -I -B k_tags.py sum INPUT.json RESULT.json [RESULT.json ..]
FAULT (controls that must be found): swap = two rows of one batch exchanged in the answer; tail = the last, partial batch is never asked for.
"""
import hashlib
import io
import json
import sys
import time
from pathlib import Path

import numpy as np

EXP = {"n1": 1, "n2": 2, "n1b": 3}
# arm set -> (kind, amplitude index in the registered list, metres)
ARMS = {"0p1m": (("n1", 0, 0.1), ("n1b", 0, 0.1), ("n2", 1, 0.1)), "n2_0p01m": (("n2", 0, 0.01),),
        "1": (("n1", 1, 0.3), ("n1b", 1, 0.3)), "2": (("n1", 2, 1.0), ("n1b", 2, 1.0)), "3": (("n1", 3, 3.0), ("n1b", 3, 3.0))}
FIELDS = ("traj", "probs", "kept_ids", "top1")


def occupied(meta):
    return sum(s is not None for s in meta["slot_ids"])


def rows_in(kind, meta):
    L = len(meta["cand_ids"])
    return 31 * L + (occupied(meta) if kind == "n2" else 0)


def offsets(items, kind):
    """Tag of the first planned row of every window."""
    n = [rows_in(kind, i["meta"]) for i in items]
    return np.concatenate([[0], np.cumsum(n)]).astype(np.int64)


def moved(base, valid, dx, dy):
    """base (21, 3) float32 of one object; the valid frames moved by (dx[q], dy[q]): (n, 21, 3)."""
    out = np.repeat(base[None], len(dx), axis=0)
    for axis, d in ((0, dx), (1, dy)):
        out[:, valid, axis] = (base[valid, axis].astype(np.float64)[None] + d[:, None]).astype(base.dtype)
    return out


def planned_content(kind, idx, amp, meta, arrays):
    """Yields the positions (32, 21, 3) of every planned row of one window, in planned order, in blocks."""
    nv, L = occupied(meta), len(meta["cand_ids"])
    g = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261117, EXP[kind], idx, meta["noise_window_index"]])))
    pos, mask = arrays["s0_obj_trajs_pos"], arrays["s0_obj_trajs_mask"]
    if kind == "n2":
        t = 2 * np.pi * g.random(nv - 1 + L)
        table = np.concatenate([np.zeros_like(pos[:1]), pos[:nv], arrays["cand_obj_trajs_pos"]])
        ok = np.concatenate([np.zeros_like(mask[:1]), mask[:nv], arrays["cand_obj_trajs_mask"]])
        for k in range(nv - 1 + L):   # row 0 padding, 1 the target, then slots 1.., then the candidates
            table[2 + k] = moved(table[2 + k], np.flatnonzero(ok[2 + k]), np.array([amp * np.cos(t[k])]), np.array([amp * np.sin(t[k])]))[0]
        own = list(range(1, nv + 1))
        lists = [own] + [own[:o] + own[o + 1:] for o in range(1, nv)] + [own[:o] + own[o + 1:] + [1 + nv + i] for o in range(1, nv) for i in range(L)]
        index = np.array([a + [0] * (32 - len(a)) for a in lists])
        for lo in range(0, len(index), 256):
            yield table[index[lo:lo + 256]]
        return
    n, per = 31 * L, 1 if kind == "n1" else 31
    t = 2 * np.pi * g.random(n * per).reshape(n, per)
    dx, dy = amp * np.cos(t), amp * np.sin(t)
    for lo in range(0, n, 256):
        hi = min(n, lo + 256)
        x = np.repeat(pos[None], hi - lo, axis=0)
        if kind == "n1":
            for s in sorted({1 + q // L for q in range(lo, hi)}):
                q = np.array([v for v in range(lo, hi) if 1 + v // L == s])
                x[q - lo, s] = moved(pos[s], np.flatnonzero(mask[s]), dx[q, 0], dy[q, 0])
        else:
            for s in range(1, 32):
                x[:, s] = moved(pos[s], np.flatnonzero(mask[s]), dx[lo:hi, s - 1], dy[lo:hi, s - 1])
        yield x


def fingerprint(row):
    return hashlib.blake2b(np.ascontiguousarray(row).tobytes(), digest_size=16).digest()


class TagAdapter:
    """Stands where the model adapter stands. Knows the plan of the current window only; unknown content gets the tag -1."""

    def __init__(self, items, plan, fault=None):
        self.entry, self.fault = None, fault
        self.plan, self.start = plan, {k: offsets(items, k) for k, _, _ in plan}
        self.ordinal = {i["meta"]["window_id"]: k for k, i in enumerate(items)}
        self.inputs, self.window, self.table = None, None, {}
        self.count = {"rows": 0, "unknown": 0, "same_content_as_another_row": 0, "batches": 0, "swapped": 0}

    def open_window(self, meta, arrays):
        """arrays: the stored input of the window, read again by this class (not the arrays the production code handed over)."""
        self.window, self.table = meta["window_id"], {}
        for kind, idx, amp in self.plan:
            if not rows_in(kind, meta):
                continue
            tag = int(self.start[kind][self.ordinal[meta["window_id"]]])
            for block in planned_content(kind, idx, amp, meta, arrays):
                for row in block:
                    q = self.table.setdefault(fingerprint(row), [])
                    self.count["same_content_as_another_row"] += bool(q)
                    q.append((kind, tag))
                    tag += 1

    def forward(self, agents, window, meta):
        n, pos = len(agents["obj_trajs"]), agents["obj_trajs_pos"]
        if meta["window_id"] != self.window and self.inputs is not None:
            self.open_window(meta, self.inputs(meta["window_id"]))
        tags = np.full(n, -1, dtype=np.int64)
        if self.inputs is not None:
            for j in range(n):
                q = self.table.get(fingerprint(pos[j]))
                if q:
                    tags[j] = q.pop(0)[1]
            self.count["rows"] += n
            self.count["batches"] += 1
            self.count["unknown"] += int((tags < 0).sum())
            if self.fault == "swap" and not self.count["swapped"] and n > 90:
                tags[[40, 90]] = tags[[90, 40]]
                self.count["swapped"] = 1
        return {"traj": tags.astype(np.float64).reshape(n, 1, 1, 1), "probs": tags.astype(np.float64).reshape(n, 1), "kept_ids": tags.reshape(n, 1).copy(),
                "kept_traj": tags.astype(np.float64).reshape(n, 1), "top1": tags.copy()}


def run(a):
    program, runtime, seg, seed, name, amp, lo, hi = a[0], Path(a[1]), Path(a[2]), a[3], a[4], a[5], int(a[6]), int(a[7])
    fault = a[8] if len(a) > 8 else None
    ledgers = Path(str(seg) + ".ledgers")
    argv = [program, str(runtime), str(seg), seed, name, amp, str(lo), str(hi), str(seg) + ".STOP"]
    if program == "noise_share":
        ledgers.mkdir()
        argv.append(str(ledgers))
    sys.argv = argv
    import importlib
    m = importlib.import_module(program)
    b, z = m.b, m.z
    items = json.loads((runtime / "full_inputs" / "INPUT.json").read_text())["windows"]
    by_id = {i["meta"]["window_id"]: i for i in items}
    tag = TagAdapter(items, ARMS[name], fault)

    def stored(wid):
        with np.load(io.BytesIO((runtime / "full_inputs" / by_id[wid]["file"]).read_bytes()), allow_pickle=False) as x:
            return {k: x[k] for k in ("s0_obj_trajs_pos", "s0_obj_trajs_mask", "cand_obj_trajs_pos", "cand_obj_trajs_mask")}

    def build(_runtime):
        return tag, {"stand_in": "k_tags.TagAdapter", "seed": b.SEED}, None

    s4b = b.s4b_check

    def s4b_then_open(*args):   # the window loop starts after this check: from here on every row must be a planned one
        out = s4b(*args)
        tag.inputs = stored
        return out

    z.build_real, b.s4b_check = build, s4b_then_open
    if fault == "tail":
        tries = b.noise_tries

        def short(*args):
            t = tries(*args)
            keep = len(t["try_index"]) // 128 * 128
            return {k: v[:keep] for k, v in t.items()} if keep else t
        b.noise_tries = short
    t0 = time.monotonic()
    m.main()
    print("K_RUN", json.dumps({"program": program, "program_sha256": b.sha256_file(m.__file__), "k_tags_sha256": b.sha256_file(__file__), "set": name, "range": [lo, hi],
                               "seed": seed, "fault": fault, "seconds": round(time.monotonic() - t0, 1), **tag.count}, sort_keys=True), flush=True)
    return 0


def expected(kind, meta, start):
    """key -> tag of one window, from the registration text."""
    L, nv = len(meta["cand_ids"]), occupied(meta)
    if kind == "n1":
        keys = [(s, t) for s in range(1, 32) for t in range(L)]
    elif kind == "n1b":
        keys = [(q,) for q in range(31 * L)]
    else:
        keys = [(0, -1, -1)] + [(1, o, -1) for o in range(1, nv)] + [(2, o, i) for o in range(1, nv) for i in range(L)]
    return {k: start + q for q, k in enumerate(keys)}


def read(a):
    inputs, seg, seed, name, amp, lo, hi, out = Path(a[0]), Path(a[1]), a[2], a[3], a[4], int(a[5]), int(a[6]), a[7]
    items = json.loads((inputs / "INPUT.json").read_text())["windows"]
    res = {"set": name, "range": [lo, hi], "seed": seed, "segment": str(seg), "arms": {}}
    for kind, idx, metres in ARMS[name]:
        start = offsets(items, kind)
        lines = [json.loads(x) for x in (seg / kind / "LEDGER.jsonl").read_text().splitlines()]
        want = [k for k in range(lo, hi) if rows_in(kind, items[k]["meta"])]
        r = {"windows": len(lines), "rows": 0, "wrong": 0, "missing_or_extra_keys": 0, "keys_twice": 0, "windows_wrong": int(sorted(x["ordinal"] for x in lines) != want),
             "shards_wrong": 0, "rows_in_later_batches": 0, "rows_in_partial_tails": 0, "fields_disagree": 0, "planned": int(start[hi] - start[lo])}
        h = hashlib.sha256()
        for x in sorted(lines, key=lambda v: v["ordinal"]):
            meta = items[x["ordinal"]]["meta"]
            raw = (seg / kind / x["file"]).read_bytes()
            with np.load(io.BytesIO(raw), allow_pickle=False) as s:
                d = {k: s[k] for k in s.files}
            side = json.loads(bytes(d["side_json"]).decode("utf-8"))
            r["shards_wrong"] += hashlib.sha256(raw).hexdigest() != x["sha256"] or side["window_id"] != meta["window_id"] or side["amp_idx"] != idx \
                or side["epsilon_m" if kind == "n2" else "amplitude_m"] != metres
            cols = {"n1": ("o_slot", "try_index"), "n1b": ("try_index",), "n2": ("a_type", "o_slot", "i_index")}[kind]
            keys = list(zip(*(d[c].tolist() for c in cols)))
            tags = d["kept_ids"].reshape(len(keys)).tolist()
            for f in FIELDS:
                r["fields_disagree"] += int((d[f].reshape(len(keys)).astype(np.float64) != d["kept_ids"].reshape(len(keys))).sum())
            e, got = expected(kind, meta, int(start[x["ordinal"]])), dict(zip(keys, tags))
            r["keys_twice"] += len(keys) - len(got)
            r["missing_or_extra_keys"] += len(set(e) ^ set(got))
            r["wrong"] += sum(got[k] != e[k] for k in got if k in e)
            r["rows"] += len(keys)
            r["rows_in_later_batches"] += sum(side["batches"][1:])
            r["rows_in_partial_tails"] += side["batches"][-1] % 128
            h.update(json.dumps([meta["window_id"], keys, tags]).encode())
        r["key_to_tag_sha256"] = h.hexdigest()
        r["pass"] = r["rows"] == r["planned"] and not any(r[k] for k in ("wrong", "missing_or_extra_keys", "keys_twice", "windows_wrong", "shards_wrong", "fields_disagree"))
        res["arms"]["%s %s" % (kind, metres)] = r
    res["pass"] = all(r["pass"] for r in res["arms"].values())
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(res, sort_keys=True, indent=1) + "\n")
    print("K_READ", "PASS" if res["pass"] else "FAIL", name, lo, hi, json.dumps({k: {q: v[q] for q in ("rows", "planned", "wrong", "missing_or_extra_keys", "keys_twice")} for k, v in res["arms"].items()}, sort_keys=True), flush=True)
    return 0 if res["pass"] else 4


def total(a):
    items, ok = json.loads(Path(a[0]).read_text(encoding="utf-8"))["windows"], True
    parts = [json.loads(Path(p).read_text(encoding="utf-8")) for p in a[1:]]
    for key in sorted({(p["seed"], arm) for p in parts for arm in p["arms"]}):
        mine = [p for p in parts if p["seed"] == key[0] and key[1] in p["arms"]]
        cover = sorted(k for p in mine for k in range(*p["range"]))
        rows, planned = sum(p["arms"][key[1]]["rows"] for p in mine), int(offsets(items, key[1].split()[0])[-1])
        good = cover == list(range(len(items))) and rows == planned and all(p["arms"][key[1]]["pass"] for p in mine)
        ok &= good
        s = {q: sum(p["arms"][key[1]][q] for p in mine) for q in ("wrong", "missing_or_extra_keys", "keys_twice", "rows_in_later_batches", "rows_in_partial_tails")}
        print("K_TOTAL", "PASS" if good else "FAIL", "seed", key[0], "arm", key[1], "parts", len(mine), "rows", rows, "planned", planned, json.dumps(s, sort_keys=True), flush=True)
    print("K_ALL", "PASS" if ok else "FAIL", flush=True)
    return 0 if ok else 4


if __name__ == "__main__":
    sys.exit({"run": run, "read": read, "sum": total}[sys.argv[1]](sys.argv[2:]))
