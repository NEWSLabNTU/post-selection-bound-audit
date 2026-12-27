"""CL1124 properties O-1 to O-5 on a finished order-comparison ledger, from the stored files and the stored inputs alone (numpy and json;
imports nothing of the production code).
Usage: runtime/bin/python -I -B verify_order.py INPUTS LEDGER_DIR SEED FORMAL_HEADER FORMAL_SHARD_FIELDS.json
Per window the expected input of every row is made here by a permutation of the native slots (0, .., o-1, o+1, .., nv-1, o, then the
padding); its digest must be the one the ledger recorded for the tensor it fed.
  O-1  that permutation moves object o to the last occupied slot nv-1 and leaves every other pair of objects in their order
  O-2  the rows of the expected input are the rows of the native input (history, mask and both position fields of an object together), as a multiset
  O-3  batches are 128, .., tail of the window's own rows; checkpoint, model sources, entry, editor and adapter equal those of the formal HEADER
  O-4  keys (window, o_slot) equal the list made from the input manifest, once each; order_object_ids and post_ids name the objects
  O-5  shard fields, dtypes and shapes as in the formal shard (FORMAL_SHARD_FIELDS.json, its npy headers); six kept trajectories are the raw
       ones of the kept ids; Top-1 is the largest of 64 probabilities, lowest id first
Writes SHA256SUMS.txt and ORDER_VERIFIED.json into LEDGER_DIR; refuses when the latter exists. Exit 0 pass, 3 refused or failed.
"""
import hashlib
import io
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

INPUT_SHA = "9ae3a58590e66d7fb4b7919849fe0389a6a9c24234f38fc604c3228773510423"
AGENT = ("obj_trajs", "obj_trajs_mask", "obj_trajs_pos", "obj_trajs_last_pos")
SAME_CODE = ("entry.py", "editor.py", "mtr_adapter.py", "womd_throughput_gpu0.py")
SAME_MODEL = ("checkpoint_sha256", "epoch", "mtr_source_sha256", "nms_source_sha256", "anchors_sha256", "run_config_sha256", "entry_sha256", "matmul_precision", "torch", "seed")
SKIP = {"SHA256SUMS.txt", "ORDER_VERIFIED.json", "ORDERCERT_VERIFIED.json"}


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


def permutation(nv, o):
    return [s for s in range(nv) if s != o] + [o] + list(range(nv, 32))


def object_bytes(x, s):
    return b"".join(np.ascontiguousarray(x[f][s]).tobytes() for f in AGENT)


def row_digest(x):
    h = hashlib.sha256()
    for f in AGENT:
        h.update(f.encode() + str(x[f].dtype).encode() + str(x[f].shape).encode())
        h.update(np.ascontiguousarray(x[f]).tobytes())
    return h.hexdigest()


def check_input_row(native, nv, o, row):
    """O-1 and O-2 for one row of a fed (or expected) input."""
    if sorted(object_bytes(row, s) for s in range(32)) != sorted(object_bytes(native, s) for s in range(32)):
        raise Bad("O-2: the set of objects differs from the native input (slot %d)" % o)
    if object_bytes(row, nv - 1) != object_bytes(native, o):
        raise Bad("O-1: the object of slot %d is not in the last occupied slot" % o)
    rest = [object_bytes(native, s) for s in range(32) if s != o and s < nv] + [object_bytes(native, s) for s in range(nv, 32)]
    if [object_bytes(row, s) for s in range(32) if s != nv - 1] != rest:
        raise Bad("O-1: the other objects are not in their native order (slot %d)" % o)


def check_shard(meta, native, a, side, fields, size=128):
    nv = sum(s is not None for s in meta["slot_ids"])
    want = list(range(1, nv))
    got = a["o_slot"].tolist()
    if len(set(got)) != len(got):
        raise Bad("O-4: a key is stored twice in window %s" % meta["window_id"])
    if got != want or a["i_index"].tolist() != [-1] * len(want) or a["a_type"].tolist() != [3] * len(want):
        raise Bad("O-4: keys of window %s differ from the list, %d missing, %d extra" % (meta["window_id"], len(set(want) - set(got)), len(set(got) - set(want))))
    n = len(want)
    if side["batches"] != [size] * (n // size) + ([n % size] if n % size else []) or side["n_actions"] != n:
        raise Bad("O-3: batches of window %s are %s for %d rows" % (meta["window_id"], side["batches"], n))
    if len(side["tensor_sha256"]) != n:
        raise Bad("O-4: digests of window %s" % meta["window_id"])
    native_rows = 0
    for j, o in enumerate(want):
        p = permutation(nv, o)
        row = {f: native[f][p] for f in AGENT}
        check_input_row(native, nv, o, row)
        if row_digest(row) != side["tensor_sha256"][j]:
            raise Bad("O-1/O-2: the fed input of window %s slot %d is not the expected one" % (meta["window_id"], o))
        ids = [meta["slot_ids"][s] for s in p]
        if side["order_object_ids"][j] != meta["slot_ids"][o] or side["post_ids"][j] != ids or side["post_ids_sha256"][j] != sha(canon(ids)):
            raise Bad("O-4: object of window %s slot %d" % (meta["window_id"], o))
        native_rows += o == nv - 1
    if set(a) | {"side_json"} != set(fields):
        raise Bad("O-5: fields of window %s differ: %s" % (meta["window_id"], sorted((set(a) | {"side_json"}) ^ set(fields))))
    for k, v in a.items():
        dtype, shape = fields[k]
        if v.dtype.str != dtype or list(v.shape) != ([n] + shape[1:] if not k.startswith("w_") else shape):
            raise Bad("O-5: %s of window %s is %s %s" % (k, meta["window_id"], v.dtype.str, v.shape))
    if n and (not np.array_equal(a["traj"][np.arange(n)[:, None], a["kept_ids"]], a["kept_traj"]) or not np.array_equal(a["probs"].argmax(-1), a["top1"])
              or not all(len(set(r)) == 6 for r in a["kept_ids"].tolist()) or not np.isfinite(a["traj"]).all()):
        raise Bad("O-5: kept six or Top-1 of window %s" % meta["window_id"])
    return n, native_rows


def same_setup(header, formal):
    """O-3: what must be equal between the two HEADER.json files."""
    for k in SAME_CODE:
        if header["code"].get(k) != formal["code"].get(k):
            raise Bad("O-3: program %s differs from the formal ledger" % k)
    for k in SAME_MODEL:
        if header["model"].get(k) != formal["model"].get(k):
            raise Bad("O-3: model entry %s differs from the formal ledger" % k)
    for k in ("batch_size", "packing", "cache_header_sha256", "window_order", "frame", "input_producer"):
        if header[k] != formal[k]:
            raise Bad("O-3: header entry %s differs from the formal ledger" % k)


def verify(inputs, d, seed, formal_header, fields_path, input_sha=INPUT_SHA, size=128, receipt="ORDER_VERIFIED.json", more=None):
    """size 1 and receipt ORDERCERT_VERIFIED.json: the certificate twin; formal_header is then the HEADER of the main certificate. more(meta, arrays, side)
    adds checks of the twin, window by window, before the receipt is written."""
    if (d / receipt).exists():
        raise Bad(receipt + " already exists")
    if sha_file(inputs / "INPUT.json") != input_sha:
        raise Bad("input manifest has another digest")
    header, fields = json.loads((d / "HEADER.json").read_text()), json.loads(Path(fields_path).read_text())
    same_setup(header, json.loads(Path(formal_header).read_text()))
    if header["model"]["seed"] != 20261000 + int(seed) or not (d / "READBACK.json").is_file():
        raise Bad("seed or missing readback")
    items = json.loads((inputs / "INPUT.json").read_text())["windows"]
    lines = [json.loads(x) for x in (d / "LEDGER.jsonl").read_text().splitlines()]
    if [x["window_id"] for x in lines] != [i["meta"]["window_id"] for i in items]:
        raise Bad("O-4: windows of the ledger are not those of the input manifest, in order, once each")
    if {"w/" + p.name for p in (d / "w").iterdir()} != {x["file"] for x in lines}:
        raise Bad("O-4: shards on disk and in the ledger differ")
    tot = {"windows": 0, "windows_without_context_object": 0, "actions": 0, "actions_equal_to_the_native_input": 0}
    for item, x in zip(items, lines):
        meta, raw = item["meta"], (d / x["file"]).read_bytes()
        if sha(raw) != x["sha256"]:
            raise Bad("shard digest differs from its ledger line: %s" % x["file"])
        with np.load(io.BytesIO(raw), allow_pickle=False) as q:
            a = {k: q[k] for k in q.files}
        side = json.loads(bytes(a.pop("side_json")).decode("utf-8"))
        raw = (inputs / item["file"]).read_bytes()
        if sha(raw) != item["sha256"] or side["input_sha256"] != item["sha256"] or side["window_id"] != meta["window_id"]:
            raise Bad("input shard of window %s" % meta["window_id"])
        if side["checkpoint_sha256"] != header["model"]["checkpoint_sha256"] or side["seed"] != header["model"]["seed"] or side["packing"] != header["packing"]:
            raise Bad("O-3: checkpoint, seed or packing of window %s" % meta["window_id"])
        with np.load(io.BytesIO(raw), allow_pickle=False) as q:
            native = {f: q["s0_" + f] for f in AGENT}
        n, native_rows = check_shard(meta, native, a, side, fields, size)
        if more:
            more(meta, a, side)
        if n != x["n_actions"]:
            raise Bad("O-4: row count of window %s" % meta["window_id"])
        tot["windows"] += 1
        tot["windows_without_context_object"] += n == 0
        tot["actions"] += n
        tot["actions_equal_to_the_native_input"] += native_rows
    files = sorted(p for p in d.rglob("*") if p.is_file() and p.name not in SKIP and not p.name.endswith((".tmp", ".part")))
    sums = "".join("%s  %s\n" % (sha_file(p), p.relative_to(d).as_posix()) for p in files)
    atomic(d / "SHA256SUMS.txt", sums)
    out = {"seed": header["model"]["seed"], "totals": tot, "files": len(files), "bytes": sum(p.stat().st_size for p in files), "sha256sums_sha256": sha(sums.encode()),
           "digests": {n: sha_file(d / n) for n in ("LEDGER.jsonl", "HEADER.json", "READBACK.json", "RUN_IDENTITY.json")}, "checkpoint_sha256": header["model"]["checkpoint_sha256"],
           "verified_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    atomic(d / receipt, json.dumps(out, sort_keys=True) + "\n")
    return out


def main():
    try:
        out = verify(Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4]), Path(sys.argv[5]))
    except (Bad, KeyError, OSError, ValueError) as exc:
        print("ORDER_VERIFY_FAILED", type(exc).__name__, exc, flush=True)
        return 3
    print("ORDER_VERIFIED", json.dumps(out, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
