"""Join the three label-free parts of the seed-06 certificate ledger into one new folder (241, CPU only).

usage: python -I -B join_s06_cert_r1.py CONFIG.json OUT_ROOT      (real; OUT_ROOT must not exist)
       python -I -B join_s06_cert_r1.py selftest TMPDIR           (stand-in ledgers, one good case, seven that must refuse)
Parts: windows [0,718) computed on 241 (the original certificate folder, read only), [718,5108) and [5108,5858) computed on
133 with the same checkpoint, inputs and code (NAS archives with SEGMENT.jsonl and SEGMENT_RESULT.json).
OUT_ROOT/certificate receives: the original HEADER.json, RUN_IDENTITY.json and NVME_RESUME.json unchanged; every shard,
copied and hashed (parts of 133 against their SEGMENT.jsonl; the prefix has no ledger line yet and gets its digest here);
LEDGER.jsonl in manifest order; MERGE.json with the producer of every range. Each shard's side record must carry the
window, input digest, action count, seed, packing and checkpoint of the registered selection, and batches of one.
Acceptance is a separate step: womd_production_s06.py verify_certificate on OUT_ROOT. No labels, no model, nothing deleted.
"""
import hashlib
import io
import json
import os
import sys
import time
from pathlib import Path

import numpy as np


class Refused(Exception):
    pass


sha = lambda b: hashlib.sha256(b).hexdigest()
canon = lambda o: json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def put(path, raw):
    with open(path, "xb") as f:
        f.write(raw); f.flush(); os.fsync(f.fileno())


def join(c, out, log=print):
    man_raw, sel_raw = (Path(c["inputs"]) / "INPUT.json").read_bytes(), (Path(c["inputs"]) / "SELECTION.json").read_bytes()
    if (sha(man_raw), sha(sel_raw)) != (c["input_sha256"], c["selection_sha256"]):
        raise Refused("input manifest or selection digest differs")
    items, sel = json.loads(man_raw)["windows"], json.loads(sel_raw)["windows"]
    if len(items) != c["windows"] or [i["meta"]["window_id"] for i in items] != [w["window_id"] for w in sel]:
        raise Refused("registered windows differ")
    orig = Path(c["prefix"])
    if (orig / "LEDGER.jsonl").exists() or (orig / "READBACK.json").exists():
        raise Refused("the original certificate folder is already final")
    head_raw = (orig / "HEADER.json").read_bytes(); head = json.loads(head_raw)
    if head["window_order"] != [w["window_id"] for w in sel] or (head["packing"], head["batch_size"]) != ("certificate", 1) \
            or head["model"]["checkpoint_sha256"] != c["checkpoint_sha256"] or head["cache_header_sha256"] != c["input_sha256"]:
        raise Refused("original header differs from the registered selection")
    parts = []
    at = 0
    for p in c["parts"]:
        d = Path(p["path"]); lo, hi = p["range"]
        if lo != at or hi <= lo:
            raise Refused("parts leave a gap or overlap at %d" % at)
        at = hi
        info = {"range_zero_based": [lo, hi], "host": p["host"], "path": str(d)}
        if p["host"] == "241":
            have = {f.name for f in (d / "w").glob("*.npz")}
            if len(have) != hi - lo:
                raise Refused("prefix has %d shards, expected %d" % (len(have), hi - lo))
            rows = None
        else:
            lr, rr = (d / "SEGMENT.jsonl").read_bytes(), (d / "SEGMENT_RESULT.json").read_bytes()
            rows, res = [json.loads(x) for x in lr.splitlines()], json.loads(rr)
            if res["range_zero_based"] != [lo, hi] or res["windows"] != hi - lo or len(rows) != hi - lo or res["batch_size"] != 1 \
                    or (res["packing"], res["checkpoint_sha256"], res["input_manifest_sha256"], res["selection_sha256"]) != (
                        "certificate", c["checkpoint_sha256"], c["input_sha256"], c["selection_sha256"]):
                raise Refused("segment result differs: " + str(d))
            info.update(segment_jsonl_sha256=sha(lr), segment_result_sha256=sha(rr), entry_sha256=res["entry_sha256"],
                        gpu_uuid=res["gpu_uuid"], torch=res["torch"], actions=res["actions"])
        parts.append((lo, hi, d, rows, info))
    if at != c["windows"]:
        raise Refused("parts end at %d" % at)
    cert = Path(out) / "certificate"
    Path(out).mkdir(); cert.mkdir(); (cert / "w").mkdir()
    ledger, seen, t0 = [], set(), time.monotonic()
    for lo, hi, d, rows, info in parts:
        n_part = 0
        for k in range(lo, hi):
            w = sel[k]; wid = w["window_id"]
            rel = "w/" + c["_key"](wid) + ".npz"
            raw = (d / rel).read_bytes(); h = sha(raw)
            if rows is not None:
                r = rows[k - lo]
                if (r["window_id"], r["file"], r["sha256"], r["n_actions"]) != (wid, rel, h, w["n_actions"]):
                    raise Refused("window %d differs from its segment line" % k)
            with np.load(io.BytesIO(raw), allow_pickle=False) as z:
                side = json.loads(bytes(z["side_json"]).decode()); n = len(z["a_type"])
            if (side["window_id"], side["input_sha256"], side["n_actions"], side["seed"], side["packing"], side["checkpoint_sha256"]) != (
                    wid, items[k]["sha256"], w["n_actions"], c["seed"], "certificate", c["checkpoint_sha256"]) \
                    or side["batches"] != [1] * w["n_actions"] or n != w["n_actions"]:
                raise Refused("window %d: side record differs from the registered window" % k)
            if rel in seen:
                raise Refused("shard name used twice: " + rel)
            seen.add(rel); put(cert / rel, raw); n_part += n
            ledger.append({"window_id": wid, "file": rel, "sha256": h, "n_actions": n})
            if len(ledger) % 500 == 0:
                log("JOIN_PROGRESS %d/%d %.0fs" % (len(ledger), c["windows"], time.monotonic() - t0), flush=True)
        if info.setdefault("actions", n_part) != n_part:
            raise Refused("action total of a part differs")
    total = sum(r["n_actions"] for r in ledger)
    if total != c["actions"] or len(ledger) != c["windows"]:
        raise Refused("joined totals differ: %d windows %d actions" % (len(ledger), total))
    for name in ("HEADER.json", "RUN_IDENTITY.json", "NVME_RESUME.json"):
        if (orig / name).exists():
            put(cert / name, (orig / name).read_bytes())
    put(cert / "MERGE.json", json.dumps({
        "what": "seed-06 certificate joined from three label-free parts; HEADER.json and RUN_IDENTITY.json are the files of the 241 run and describe the windows of host 241 only; the other ranges were computed on 133 as listed",
        "parts": [p[4] for p in parts], "windows": len(ledger), "actions": total, "header_sha256": sha(head_raw),
        "cross_host_evidence": c.get("evidence"), "join_program_sha256": sha(Path(__file__).read_bytes()),
        "joined_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}, indent=1).encode())
    led = "".join(canon(r) + "\n" for r in ledger).encode()
    put(cert / "LEDGER.jsonl", led)
    log("JOIN_OK windows %d actions %d ledger %s seconds %.0f" % (len(ledger), total, sha(led), time.monotonic() - t0), flush=True)


def selftest(tmp):
    tmp = Path(tmp); tmp.mkdir()
    key = lambda s: hashlib.sha256(s.encode()).hexdigest()
    ck = "c" * 64

    def build(name, mutate=None):
        r = tmp / name; (r / "in").mkdir(parents=True)
        sel = [{"window_id": "w%02d" % i, "n_actions": 2 + i % 3, "npz_sha256": key("in%d" % i)} for i in range(9)]
        items = [{"meta": {"window_id": w["window_id"]}, "sha256": w["npz_sha256"]} for w in sel]
        a, b = json.dumps({"windows": items}).encode(), json.dumps({"windows": sel}).encode()
        (r / "in/INPUT.json").write_bytes(a); (r / "in/SELECTION.json").write_bytes(b)
        c = dict(inputs=str(r / "in"), input_sha256=sha(a), selection_sha256=sha(b), windows=9, actions=sum(w["n_actions"] for w in sel),
                 seed=6, checkpoint_sha256=ck, prefix=str(r / "p0"), _key=lambda s: key(s)[:16],
                 parts=[dict(path=str(r / "p0"), range=[0, 3], host="241"), dict(path=str(r / "p1"), range=[3, 7], host="133"), dict(path=str(r / "p2"), range=[7, 9], host="133")])
        for p in c["parts"]:
            d = Path(p["path"]); (d / "w").mkdir(parents=True); rows = []
            for k in range(*p["range"]):
                w = sel[k]; n = w["n_actions"]; buf = io.BytesIO()
                side = dict(window_id=w["window_id"], input_sha256=w["npz_sha256"], n_actions=n, seed=6, packing="certificate", checkpoint_sha256=ck, batches=[1] * n)
                np.savez(buf, side_json=np.frombuffer(canon(side).encode(), dtype=np.uint8), a_type=np.zeros(n, np.int8))
                rel = "w/" + key(w["window_id"])[:16] + ".npz"; (d / rel).write_bytes(buf.getvalue())
                rows.append(dict(window_id=w["window_id"], file=rel, sha256=sha(buf.getvalue()), n_actions=n))
            if p["host"] == "133":
                (d / "SEGMENT.jsonl").write_text("".join(canon(x) + "\n" for x in rows))
                (d / "SEGMENT_RESULT.json").write_text(json.dumps(dict(range_zero_based=p["range"], windows=len(rows), batch_size=1, packing="certificate", checkpoint_sha256=ck,
                    input_manifest_sha256=c["input_sha256"], selection_sha256=c["selection_sha256"], entry_sha256="e", gpu_uuid="g", torch="t", actions=sum(x["n_actions"] for x in rows))))
        (r / "p0/HEADER.json").write_text(json.dumps(dict(window_order=[w["window_id"] for w in sel], packing="certificate", batch_size=1, model=dict(checkpoint_sha256=ck), cache_header_sha256=c["input_sha256"])))
        (r / "p0/RUN_IDENTITY.json").write_text("{}")
        if mutate:
            mutate(c, r, key)
        return c, r / "out"

    def edit(f, g):
        f.write_bytes(g(f.read_bytes()))

    def seed_in_prefix(c, r, key):
        f = r / "p0/w" / (key("w01")[:16] + ".npz")
        with np.load(f) as z: s = json.loads(bytes(z["side_json"]).decode()); a = z["a_type"]
        s["seed"] = 7; np.savez(open(f, "wb"), side_json=np.frombuffer(canon(s).encode(), dtype=np.uint8), a_type=a)
    cases = [("good", None, None),
             ("byte_changed", lambda c, r, k: edit(next((r / "p1/w").glob("*.npz")), lambda b: b[:-1] + bytes([b[-1] ^ 1])), "differs from its segment line"),
             ("gap", lambda c, r, k: c["parts"].pop(1), "gap or overlap"),
             ("overlap", lambda c, r, k: c["parts"][1].update(range=[2, 7]), "gap or overlap"),
             ("other_seed_in_prefix", seed_in_prefix, "side record differs"),
             ("prefix_short", lambda c, r, k: next((r / "p0/w").glob("*.npz")).unlink(), "prefix has 2 shards"),
             ("segment_of_other_checkpoint", lambda c, r, k: edit(r / "p2/SEGMENT_RESULT.json", lambda b: b.replace(b"cccc", b"dddd")), "segment result differs"),
             ("total", lambda c, r, k: c.update(actions=1), "joined totals differ")]
    ok = True
    for name, mut, want in cases:
        c, out = build(name, mut)
        try:
            join(c, out, log=lambda *a, **k: None); got = None
        except Refused as e:
            got = str(e)
        good = (got is None and (out / "certificate/LEDGER.jsonl").is_file() and len((out / "certificate/LEDGER.jsonl").read_text().splitlines()) == 9) if want is None \
            else (got is not None and want in got and not (out / "certificate/LEDGER.jsonl").exists())
        ok &= good; print("CASE %s %s %s" % (name, "PASS" if good else "FAIL", got))
    print("SELFTEST_ALL_PASS" if ok else "SELFTEST_FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    if sys.argv[1] == "selftest":
        sys.exit(selftest(sys.argv[2]))
    conf = json.loads(Path(sys.argv[1]).read_text())
    sys.path[:0] = [conf["cl131_tools"]]
    from cl131.common import shard_key
    conf["_key"] = shard_key
    try:
        join(conf, sys.argv[2])
    except Refused as e:
        print("JOIN_REFUSED", e); sys.exit(3)
