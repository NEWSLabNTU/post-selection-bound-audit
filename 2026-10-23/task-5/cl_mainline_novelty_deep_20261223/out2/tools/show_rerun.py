# -*- coding: utf-8 -*-
"""Table of the rerun: per selected search and channel, hits / returned or the failure status."""
import glob, json, os, sys, collections
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(H + "/records/selected.json", encoding="utf-8")); R = [json.loads(l) for p in sorted(glob.glob(H + "/records/searchlog/rerun_*.jsonl")) for l in open(p, encoding="utf-8")]
for s in S:
    c = ["%s%s:%s" % (r["mode"], "+%d" % r["start"] if r["start"] else "", "%s/%s" % (r["hits"], r["returned"]) if r["hits"] is not None else "NO(%s)" % r["status"]) for r in R if r["sel"] == s["sel"]]
    print(s["sel"], s["syntax"], " | ".join(c), "" if any(r["hits"] is not None for r in R if r["sel"] == s["sel"]) else "<< none")
print(collections.Counter((r["channel"], r["status"]) for r in R))
