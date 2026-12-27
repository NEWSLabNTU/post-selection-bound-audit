# -*- coding: utf-8 -*-
"""Property 1: select the scope-1 keyword searches that never got an answer, from the delivered search log (nothing is typed by hand)."""
import collections, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(os.path.dirname(HERE), "out", "SEARCH_LOG_NOVELTY_DEEP_20261223.json")
DST = os.path.join(HERE, "records", "selected.json")
norm = lambda q: re.sub(r"\s+", " ", q or "").strip().lower()
R = json.load(open(LOG, encoding="utf-8"))["records"]
answered = {norm(r["query"]) for r in R if r["type"] == "keyword_search" and r["hits"] is not None}
g = collections.OrderedDict()
for r in R:
    if r["type"] == "keyword_search" and str(r["scope"]) == "1" and r["hits"] is None and norm(r["query"]) not in answered:
        g.setdefault(norm(r["query"]), []).append(r)
out = []
for k, (q, rs) in enumerate(sorted(g.items()), 1):
    out.append({"sel": "Q%02d" % k, "norm": q, "query": rs[0]["query"], "original_records": [{x: r[x] for x in ("n", "time", "by", "channel", "status", "date_range")} for r in rs],
                "syntax": "arxiv" if re.search(r"\b(?:abs|ti|all|id|au|cat):", rs[0]["query"]) else "free"})
if os.path.exists(DST): sys.exit("exists: " + DST)
json.dump(out, open(DST, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("selected", len(out), collections.Counter(o["syntax"] for o in out), collections.Counter((x["channel"], x["status"]) for o in out for x in o["original_records"]))
print("with a date range:", [o["sel"] for o in out if any(x["date_range"]["from"] or x["date_range"]["to"] for x in o["original_records"])])
for o in out: print(o["sel"], o["syntax"], o["query"])
