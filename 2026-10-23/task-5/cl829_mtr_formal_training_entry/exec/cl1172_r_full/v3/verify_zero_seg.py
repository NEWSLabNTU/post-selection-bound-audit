"""CL1123 properties Z-1, Z-2, Z-3, Z-4 on one finished segment of zero_share.py, from the stored files alone (numpy and json; imports
nothing of the production code; structure of verify_reg_seg.py).
Usage: runtime/bin/python -I -B verify_zero_seg.py INPUTS SEG_DIR SEED FORMAL_LEDGER
  Z-2  per window the stored keys (a_type, o_slot, i_index) are S0, D(1..nv-1), then R(o, i) for every o and candidate, once each, and
       the stored rows and actions per window are those of the formal index; windows are the range's, each once
  Z-1  the formal shard of the window is rebuilt from the stored N2 shard (traj, probs, kept ids, Top-1, action keys, input digests), the
       input shard and the registered action list; its SHA-256 equals the one the formal LEDGER.jsonl records: every byte is equal
  Z-3  every stored N1 row against the S0 row of that N2 shard: x and y of the 30 stored steps for the six returned modes and for all 64
       queries; full-64 Top-1. A Top-1 that differs in a full batch of 128 rows fails the segment; in the last batch it is counted. R passes a window when Top-1 is the same and the six modes differ by <= 1e-3 m; any other window does
       not stop the check, it is counted and stands in R_WINDOWS.jsonl (one line per window: rows of the last batch, differences, flags, differences of the full batches)
  Z-4  batches of 128 and the tail, amplitude 0, checkpoint of the formal ledger, code digests of the START receipt equal those of EXPECT_CODE
Writes R_WINDOWS.jsonl, SHA256SUMS.txt and SEG_VERIFIED.json; refuses when SEG_VERIFIED.json exists. Exit 0 pass, 3 refused or failed.
"""
import hashlib
import io
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

FORMAL = {"06": "808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87", "07": "3fb6de34ffcbdc414f468ba5ae400173bacaae84564c1003ffdc7fd57f01c2a4",
          "08": "0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55"}
INPUT_SHA = "a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390"
# the files that computed the positive arms (E\\mtr_133_gap_20261211\\reg_s35 and curves_s28) and the entry of the formal ledgers
EXPECT_CODE = {"noise_reg.py": "4c395815a3ad01fd16bf8749870ac3c1fbe22cf8881e2abd475d823b69749a89", "noise_curve.py": "589912ffd0216ca53ad926561bc203d58fe7ab3080653ba1b52d9663b5257d18",
               "womd_throughput_gpu0.py": "f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2", "entry.py": "3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe",
               "editor.py": "048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259", "mtr_adapter.py": "34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5"}
SKIP = {"SHA256SUMS.txt", "SEG_VERIFIED.json", "NAS_COPY_VERIFIED.json"}
FIXED = ("map_polylines", "map_polylines_mask", "map_polylines_center", "track_index_to_predict", "center_objects_world", "map_center")


class Bad(Exception):
    pass


def sha(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def canon(o):
    return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def atomic(p, text):
    tmp = Path(str(p) + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, p)


def key_list(meta):
    """The registered list of one window: type 0 native, 1 deletion of o, 2 replacement (o, i)."""
    ids = [s for s in meta["slot_ids"] if s is not None]
    k = [(0, -1, -1)] + [(1, o, -1) for o in range(1, len(ids))]
    return k + [(2, o, i) for o in range(1, len(ids)) for i in range(len(meta["cand_ids"]))]


def after(meta, key):
    ids = [s for s in meta["slot_ids"] if s is not None]
    t, o, i = key
    left = ids if t == 0 else ids[:o] + ids[o + 1:] + ([meta["cand_ids"][i]] if t == 2 else [])
    return left + [None] * (32 - len(left))


def chunks(n):
    return [128] * (n // 128) + ([n % 128] if n % 128 else [])


def read_shard(p, want):
    raw = Path(p).read_bytes()
    if sha(raw) != want:
        raise Bad("shard digest differs from its ledger line: %s" % p)
    with np.load(io.BytesIO(raw), allow_pickle=False) as x:
        a = {k: x[k] for k in x.files}
    return a, json.loads(bytes(a.pop("side_json")).decode("utf-8"))


def check_keys(a, meta):
    """Z-2 for one window; returns the number of actions."""
    want = key_list(meta)
    got = list(zip(a["a_type"].tolist(), a["o_slot"].tolist(), a["i_index"].tolist()))
    if len(set(got)) != len(got):
        raise Bad("window %s: a key is stored twice" % meta["window_id"])
    if set(got) != set(want):
        raise Bad("window %s: key set differs, %d missing, %d extra" % (meta["window_id"], len(set(want) - set(got)), len(set(got) - set(want))))
    if got != want:
        raise Bad("window %s: key order differs" % meta["window_id"])
    return len(got)


def formal_sha(a, side, item, raw_input, seed, ckpt):
    """Z-1: the bytes of the formal shard, made from the stored N2 shard and the input shard."""
    meta, keys = item["meta"], key_list(item["meta"])
    with np.load(io.BytesIO(raw_input), allow_pickle=False) as x:
        fixed = {f: x["w_" + f] for f in FIXED}
    post = [after(meta, k) for k in keys]
    full = dict(meta, n_actions=len(keys), post_ids=post, post_ids_sha256=[sha(canon(p)) for p in post], tensor_sha256=side["tensor_sha256"],
                batches=chunks(len(keys)), fixed_window_fields_sha256=sha(canon({f: sha(canon(fixed[f].tolist())) for f in FIXED})),
                input_sha256=item["sha256"], seed=seed, packing="formal", checkpoint_sha256=ckpt)
    n = len(keys)
    out = {"traj": a["traj"], "probs": a["probs"], "kept_ids": a["kept_ids"], "kept_traj": a["traj"][np.arange(n)[:, None], a["kept_ids"]], "top1": a["top1"],
           "a_type": a["a_type"], "o_slot": a["o_slot"], "i_index": a["i_index"]}
    out.update({"w_" + f: fixed[f] for f in ("center_objects_world", "map_center", "track_index_to_predict")})
    buf = io.BytesIO()
    np.savez(buf, side_json=np.frombuffer(canon(full), dtype=np.uint8), **out)
    return sha(buf.getvalue())


def compare_rows(a, s0):
    """Z-3 for one window, in float64."""
    n, six = len(a["top1"]), s0["kept_ids"].astype(np.int64)
    r = {"rows": n, "max_six_m": 0.0, "max_64_m": 0.0, "max_prob": 0.0, "six_above_1e-4": 0, "64_above_1e-4": 0,
         "top1_differs": int(np.count_nonzero(a["top1"] != s0["top1"])), "kept_ids_or_order_differ": int(np.count_nonzero(np.any(a["kept_ids"] != s0["kept_ids"], axis=1)))}
    for lo in range(0, n, 256):
        d = np.abs(np.subtract(a["traj"][lo:lo + 256], s0["traj"][None], dtype=np.float64)).max(axis=(2, 3))
        p = np.abs(np.subtract(a["probs"][lo:lo + 256], s0["probs"][None], dtype=np.float64)).max()
        r["max_64_m"], r["max_six_m"], r["max_prob"] = max(r["max_64_m"], float(d.max())), max(r["max_six_m"], float(d[:, six].max())), max(r["max_prob"], float(p))
        r["six_above_1e-4"] += int((d[:, six] > 1e-4).any(axis=1).sum())
        r["64_above_1e-4"] += int((d > 1e-4).any(axis=1).sum())
    return r


def r_line(k, meta, a, s0, r):
    """The line of one window in R_WINDOWS.jsonl."""
    last = r["rows"] % 128 or 128
    full = compare_rows({q: a[q][:r["rows"] - last] for q in ("traj", "probs", "kept_ids", "top1")}, s0)
    return {"ordinal": k, "window_id": meta["window_id"], "rows": r["rows"], "last_batch_rows": last, "max_six_m": r["max_six_m"], "above_1e-4": r["max_six_m"] > 1e-4, "above_1e-3": r["max_six_m"] > 1e-3,
            "top1_same": r["top1_differs"] == 0, "max_prob": r["max_prob"], "max_64_m": r["max_64_m"], "kept_ids_or_order_differ": r["kept_ids_or_order_differ"], "full_batches_max_six_m": full["max_six_m"],
            "full_batches_max_64_m": full["max_64_m"], "full_batches_top1_differs": full["top1_differs"], "last_batch_top1_differs": r["top1_differs"] - full["top1_differs"],
            "s0_gap_first_second": float(np.diff(np.sort(s0["probs"].astype(np.float64).ravel())[-2:])[0]), "pass": r["top1_differs"] == 0 and r["max_six_m"] <= 1e-3}


def lines_of(p):
    return [json.loads(x) for x in Path(p).read_text(encoding="utf-8").splitlines()] if Path(p).is_file() else []


def verify(inputs, seg, seed, formal_path, formal_sha_wanted, code=EXPECT_CODE, input_sha=INPUT_SHA):
    if (seg / "SEG_VERIFIED.json").exists():
        raise Bad("SEG_VERIFIED.json already exists")
    if sha_file(formal_path) != formal_sha_wanted or sha_file(inputs / "INPUT.json") != input_sha:
        raise Bad("formal index or input manifest has another digest")
    ends = sorted(seg.glob("END_*.json"))
    end = json.loads(ends[-1].read_text()) if ends else {}
    if not end.get("range_complete") or (end["seed"], end["set"], end["amplitude_m"]) != (20261000 + int(seed), "zero", 0.0):
        raise Bad("latest END receipt is not a complete zero run of this seed")
    hosts, unnamed = set(), 0
    for p in sorted(seg.glob("START_*.json")):
        name = json.loads(p.read_text()).get("host")
        hosts, unnamed = hosts | ({name} if name else set()), unnamed + (not name)
        got = json.loads(p.read_text())["code"]
        if {k: got.get(k) for k in code} != code:
            raise Bad("%s records other program digests than the positive arms" % p.name)
    lo, hi = end["range"]
    items = json.loads((inputs / "INPUT.json").read_text())["windows"]
    formal = {r["window_id"]: r for r in lines_of(formal_path)}
    if len(formal) != len(items):
        raise Bad("formal index has %d windows" % len(formal))
    rows, refs = {}, None
    for kind in ("n2", "n1"):
        rows[kind] = {r["ordinal"]: r for r in lines_of(seg / kind / "LEDGER.jsonl")}
        want = [k for k in range(lo, hi) if kind == "n2" or items[k]["meta"]["cand_ids"]]
        if len(lines_of(seg / kind / "LEDGER.jsonl")) != len(want) or sorted(rows[kind]) != want:
            raise Bad("%s ledger covers %d windows, the range has %d" % (kind, len(rows[kind]), len(want)))
        present = {"w/" + p.name for p in (seg / kind / "w").iterdir()}
        if present != {r["file"] for r in rows[kind].values()}:
            raise Bad("%s shards on disk and in the ledger differ" % kind)
    tot = {"V_actions": 0, "V_windows": 0, "V_windows_bitwise_equal": 0, "R_windows": 0, "R_rows": 0}
    worst = {"max_six_m": 0.0, "max_64_m": 0.0, "max_prob": 0.0, "top1_differs": 0, "kept_ids_or_order_differ": 0, "six_above_1e-4": 0, "64_above_1e-4": 0}
    r_lines = []
    for k in range(lo, hi):
        item, meta = items[k], items[k]["meta"]
        if rows["n2"][k]["window_id"] != meta["window_id"]:
            raise Bad("ordinal %d names another window" % k)
        a, side = read_shard(seg / "n2" / rows["n2"][k]["file"], rows["n2"][k]["sha256"])
        raw = (inputs / item["file"]).read_bytes()
        if sha(raw) != item["sha256"]:
            raise Bad("input shard digest differs: %s" % item["file"])
        n, f = check_keys(a, meta), formal[meta["window_id"]]
        if not n == side["n_rows"] == rows["n2"][k]["n_rows"] == f["n_actions"] or side["batches"] != chunks(n) or side["epsilon_m"] != 0.0 or side["seed"] != end["seed"]:
            raise Bad("window %s: rows, batches, amplitude or seed of the N2 shard" % meta["window_id"])
        refs = refs or side["checkpoint_sha256"]
        if side["checkpoint_sha256"] != refs:
            raise Bad("two checkpoints in one segment")
        if formal_sha(a, side, item, raw, end["seed"], refs) != f["sha256"]:
            raise Bad("V: window %s (ordinal %d) is not bitwise equal to the formal ledger" % (meta["window_id"], k))
        tot["V_actions"], tot["V_windows"], tot["V_windows_bitwise_equal"] = tot["V_actions"] + n, tot["V_windows"] + 1, tot["V_windows_bitwise_equal"] + 1
        if not meta["cand_ids"]:
            continue
        s0 = {q: a[q][0] for q in ("traj", "probs", "kept_ids", "top1")}
        a1, side = read_shard(seg / "n1" / rows["n1"][k]["file"], rows["n1"][k]["sha256"])
        L = len(meta["cand_ids"])
        n = 31 * L
        if (side["window_id"], side["n_rows"], side["batches"], side["amplitude_m"], side["seed"], side["checkpoint_sha256"]) != (meta["window_id"], n, chunks(n), 0.0, end["seed"], refs) \
                or a1["o_slot"].tolist() != [1 + q // L for q in range(n)] or a1["try_index"].tolist() != [q % L for q in range(n)] or len(a1["top1"]) != n:
            raise Bad("window %s: draws, batches, amplitude or checkpoint of the N1 shard" % meta["window_id"])
        r = compare_rows(a1, s0)
        tot["R_windows"], tot["R_rows"] = tot["R_windows"] + 1, tot["R_rows"] + r["rows"]
        for q in worst:
            worst[q] = max(worst[q], r[q]) if q.startswith("max") else worst[q] + r[q]
        r_lines.append(r_line(k, meta, a1, s0, r))
        if r_lines[-1]["full_batches_top1_differs"]:
            raise Bad("R: Top-1 of window %s (ordinal %d) in a full batch %s" % (meta["window_id"], k, json.dumps(r, sort_keys=True)))
    atomic(seg / "R_WINDOWS.jsonl", "".join(json.dumps(x, sort_keys=True) + "\n" for x in r_lines))
    worst.update({"windows_not_passed": sum(not x["pass"] for x in r_lines), "windows_top1_differs_in_last_batch": sum(x["last_batch_top1_differs"] > 0 for x in r_lines), "windows_above_1e-4": sum(x["above_1e-4"] for x in r_lines), "last_batch_rows_not_passed": sum(x["last_batch_rows"] for x in r_lines if not x["pass"]),
                  "max_full_batches_six_m": max([x["full_batches_max_six_m"] for x in r_lines], default=0.0)})
    files = sorted(p for p in seg.rglob("*") if p.is_file() and p.name not in SKIP and not p.name.endswith((".tmp", ".part")))
    sums = "".join("%s  %s\n" % (sha_file(p), p.relative_to(seg).as_posix()) for p in files)
    atomic(seg / "SHA256SUMS.txt", sums)
    out = {"segment": seg.name, "seed": end["seed"], "set": "zero", "range": [lo, hi], "end_receipt": ends[-1].name, "checkpoint_sha256": refs, "hosts": sorted(hosts), "start_receipts_without_host": unnamed, "totals": tot, "R": worst, "R_registered": "PASS" if not worst["windows_not_passed"] else "NOT_PASSED",
           "files": len(files), "bytes": sum(p.stat().st_size for p in files), "sha256sums_sha256": sha(sums.encode()), "n2_ledger_sha256": sha_file(seg / "n2" / "LEDGER.jsonl"),
           "n1_ledger_sha256": sha_file(seg / "n1" / "LEDGER.jsonl"), "verified_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    atomic(seg / "SEG_VERIFIED.json", json.dumps(out, sort_keys=True) + "\n")
    return out


def main():
    inputs, seg, seed, formal = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4])
    try:
        out = verify(inputs, seg, seed, formal, FORMAL[seed])
    except (Bad, KeyError, OSError, ValueError) as exc:
        print("SEG_VERIFY_FAILED", type(exc).__name__, exc, flush=True)
        return 3
    print("SEG_VERIFIED", json.dumps(out, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
