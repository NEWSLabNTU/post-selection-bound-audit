#!/usr/bin/env bash
# CL1118 M-4, 241, read-only, nice 19: the input shards from list position 5126 on, which the first reading did not reach in its 100 s.
nice -n 19 python3 -B - /home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209 5126 <<'PY'
import hashlib, json, os, sys, time
d, a = sys.argv[1], int(sys.argv[2]); now = lambda: time.strftime("%Y-%m-%dT%H:%M:%S%z"); t = now()
raw = open(os.path.join(d, "INPUT.json"), "rb").read(); W = json.loads(raw)["windows"]; n = bad = by = 0
for x in W[a:]:
    b = open(os.path.join(d, x["file"]), "rb").read(); n += 1; by += len(b); bad += hashlib.sha256(b).hexdigest() != x["sha256"]
print("INPUT_SHA_REST", json.dumps({"list_sha256": hashlib.sha256(raw).hexdigest(), "first": a, "checked": n, "of": len(W), "differing": bad, "bytes": by}, sort_keys=True), "from", t, "to", now())
PY
echo REST_RC $?
