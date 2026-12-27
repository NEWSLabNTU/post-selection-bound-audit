#!/usr/bin/env bash
# CL1118 M-1 to M-5 on 133: read-only, nice 19, writes no file. Made by make_facts_r1.py from facts_body_r1.py.
nice -n 19 python3 -B - '{"budget_s": 70, "folders": [{"tag": "s08_certificate_B", "path": "/var/tmp/thsxw_mtr_womd08_133_20261212/production/certificate_B", "files": ["HEADER.json", "RUN_IDENTITY.json", "SHA256SUMS.txt", "PART_PROGRESS.jsonl"], "header_of": ["first"], "copy": ["HEADER.json", "RUN_IDENTITY.json"]}, {"tag": "s08_part_B_nas", "path": "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_certificate_coord_20261212/part_B", "files": ["HEADER.json", "RUN_IDENTITY.json", "SHA256SUMS.txt", "PART_PROGRESS.jsonl"]}, {"tag": "s08_coord", "path": "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_certificate_coord_20261212", "files": ["B_COPY_VERIFIED.json", "B_EVENTS.jsonl"], "w": false, "text": ["B_COPY_VERIFIED.json"]}, {"tag": "noise_n1", "path": "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_reg_20261212/reg_0p1m/seg_3000_3750/n1", "files": ["LEDGER.jsonl", "HEADER.json"], "header_of": ["first"]}, {"tag": "noise_n1b", "path": "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_reg_20261212/reg_0p1m/seg_3000_3750/n1b", "files": ["LEDGER.jsonl", "HEADER.json"], "header_of": ["first"]}, {"tag": "noise_n2", "path": "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_reg_20261212/reg_0p1m/seg_3000_3750/n2", "files": ["LEDGER.jsonl", "HEADER.json"], "header_of": ["first"]}], "list": ["/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_reg_20261212/reg_0p1m/seg_3000_3750", "/var/tmp/thsxw_mtr_womd08_133_20261212"], "sha": ["/var/tmp/thsxw_mtr_womd08_133_20261212/production_s08.py", "/var/tmp/thsxw_mtr_womd08_133_20261212/s08_parts.py"]}' <<'FACTS_PY'
"""CL1118 items M-1 to M-5, server side, read-only, standard library only: opens files for reading, prints lines, writes nothing. argv[1] = JSON config.
No predicted value is printed: of an .npz only the npy headers are read; side_json is parsed for its key names and value types alone."""
import ast, base64, gzip, hashlib, json, os, struct, sys, time, zipfile
C = json.loads(sys.argv[1]); P = lambda *a: print(*a, flush=True); J = lambda o: json.dumps(o, sort_keys=True, ensure_ascii=False); T0 = time.time()
now = lambda: time.strftime("%Y-%m-%dT%H:%M:%S%z")
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 22), b""): h.update(c)
    return h.hexdigest()
def fact(p):
    s = os.stat(p); return {"bytes": s.st_size, "mtime": time.strftime("%Y-%m-%dT%H:%M:%S", time.localtime(s.st_mtime)), "sha256": sha(p)}
def wdir(d):
    n = b = o = 0; names = set()
    with os.scandir(d) as it:
        for e in it:
            n += 1; b += e.stat().st_size; names.add("w/" + e.name); o += not e.name.endswith(".npz")
    return {"entries": n, "bytes": b, "not_npz": o}, names
def copy(tag, p):
    z = base64.b64encode(gzip.compress(open(p, "rb").read(), 9)).decode(); P("COPY", tag, sha(p), z)
def header(path, want):
    got = sha(path); r = {"file": path, "sha256": got, "equals_ledger_row": None if want is None else got == want, "bytes": os.path.getsize(path), "members": []}
    with zipfile.ZipFile(path) as z:
        for i in z.infolist():
            with z.open(i) as f:
                m = f.read(8); assert m[:6] == b"\x93NUMPY"; n = struct.unpack("<H", f.read(2))[0] if m[6] == 1 else struct.unpack("<I", f.read(4))[0]
                h = ast.literal_eval(f.read(n).decode("latin1")); r["members"].append({"name": i.filename[:-4], "dtype": h["descr"], "shape": list(h["shape"]), "fortran_order": h["fortran_order"], "npy_version": "%d.%d" % (m[6], m[7]), "stored": i.compress_type == 0})
                if i.filename == "side_json.npy" and C.get("side_keys", True):
                    o = json.loads(f.read().decode()); r["side_json_keys"] = {k: type(v).__name__ + ("[%d]" % len(v) if isinstance(v, (list, dict)) else "") for k, v in sorted(o.items())}
    return r
P("READ_START", now(), os.uname().nodename, "nice", os.nice(0))
for f in C.get("folders", []):
    d, tag = f["path"], f["tag"]; P("FOLDER", tag, d, "exists" if os.path.isdir(d) else "ABSENT")
    if not os.path.isdir(d): continue
    P("LIST", tag, J(sorted(os.listdir(d)))); L = None
    for n in f["files"]:
        p = os.path.join(d, n); P("FILE", tag, n, J(fact(p)) if os.path.isfile(p) else "ABSENT")
    for name in ("LEDGER.jsonl", "PART_PROGRESS.jsonl"):
        p = os.path.join(d, name)
        if os.path.isfile(p):
            L = [json.loads(x) for x in open(p, encoding="utf-8") if x.endswith("\n")]; break
    if f.get("w", True) and os.path.isdir(os.path.join(d, "w")):
        t = now(); s, names = wdir(os.path.join(d, "w")); P("SHARDS", tag, J(s), "read", t, now())
        if L:
            r = {"rows": len(L), "actions": sum(x.get("n_actions", x.get("n_rows", 0)) for x in L), "distinct_windows": len({x["window_id"] for x in L}), "rows_without_file": len({x["file"] for x in L} - names), "files_without_row": len(names - {x["file"] for x in L}), "row_keys": sorted(L[0])}
            if "ordinal" in L[0]: o = sorted(x["ordinal"] for x in L); r.update(ordinal_min=o[0], ordinal_max=o[-1], contiguous=o == list(range(o[0], o[-1] + 1)))
            P("LEDGER", tag, name, J(r)); P("WINDOW_ORDER", tag, hashlib.sha256("\n".join(x["window_id"] for x in L).encode()).hexdigest())
    for w in f.get("header_of", []):
        x = L[0] if w == "first" else next(y for y in L if y["window_id"] == w); P("SHARD_ROW", tag, J({k: v for k, v in x.items() if not k.startswith("t_") and k != "cum_actions"})); P("SHARD_HEAD", tag, J(header(os.path.join(d, x["file"]), x["sha256"])))
    for n in f.get("copy", []):
        if os.path.isfile(os.path.join(d, n)): copy(tag + "__" + n, os.path.join(d, n))
    for n in f.get("text", []):
        p = os.path.join(d, n); P("TEXT", tag, n, open(p, encoding="utf-8").read(6000).replace("\n", "\\n") if os.path.isfile(p) else "ABSENT")
for f in C.get("inputs", []):
    d, tag = f["path"], f["tag"]; P("INPUT_FOLDER", tag, d, "real", os.path.realpath(d), "exists" if os.path.isdir(d) else "ABSENT"); P("LIST", tag, J(sorted(os.listdir(d))))
    for n in ("INPUT.json", "SELECTION.json", "BUILD_RECEIPT.json", "POPULATION.jsonl"):
        p = os.path.join(d, n); P("FILE", tag, n, J(fact(p)) if os.path.isfile(p) else "ABSENT")
    copy(tag + "__BUILD_RECEIPT.json", os.path.join(d, "BUILD_RECEIPT.json"))
    M = json.load(open(os.path.join(d, "INPUT.json"), encoding="utf-8")); S = json.load(open(os.path.join(d, "SELECTION.json"), encoding="utf-8")); W = M["windows"]; s, names = wdir(os.path.join(d, "w"))
    P("INPUT_W", tag, J(s)); P("INPUT_LIST", tag, J({"version": M["version"], "producer": M["producer"], "windows": len(W), "missing_files": len({x["file"] for x in W} - names), "extra_files": len(names - {x["file"] for x in W}), "row_keys": sorted(W[0]), "meta_keys": sorted(W[0]["meta"]), "selection_keys": sorted(k for k in S), "selection_row_keys": sorted(S["windows"][0]), "same_order_and_digest_as_selection": [(x["meta"]["window_id"], x["sha256"]) for x in W] == [(x["window_id"], x["npz_sha256"]) for x in S["windows"]]}))
    P("WINDOW_ORDER", tag, hashlib.sha256("\n".join(x["meta"]["window_id"] for x in W).encode()).hexdigest()); P("SHARD_HEAD", tag, J(header(os.path.join(d, W[0]["file"]), W[0]["sha256"])))
    t = now(); n = bad = by = 0
    for x in W:
        if time.time() - T0 > C["budget_s"]: break
        raw = open(os.path.join(d, x["file"]), "rb").read(); by += len(raw); n += 1; bad += hashlib.sha256(raw).hexdigest() != x["sha256"]
    P("INPUT_SHA", tag, J({"checked": n, "of": len(W), "differing": bad, "bytes": by}), "from", t, "to", now())
for p in C.get("list", []): P("NAMES", p, J(sorted(os.listdir(p))) if os.path.isdir(p) else "ABSENT")
for p in C.get("sha", []): P("SHA", p, J(fact(p)) if os.path.isfile(p) else "ABSENT")
P("READ_END", now(), "seconds", round(time.time() - T0, 1))
FACTS_PY
echo FACTS_RC $?
