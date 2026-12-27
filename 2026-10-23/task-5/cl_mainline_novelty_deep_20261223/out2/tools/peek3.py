import json, collections, os, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J = lambda f: json.load(open(H + "/records/" + f, encoding="utf-8")); X = J("readings.json"); L = J("second_lists.json"); FR = J("reads_raw.json"); SEC = J("second_raw.json")
for k, l in enumerate(L, 1): print(k, len(l), collections.Counter((FR[u]["verdict"], FR[u]["sides"]) for u in l if u in FR))
print("changed one-sided", [(u, FR[u]["verdict"], SEC[u]["verdict"], SEC[u]["level"]) for l in L[5:] for u in l if FR[u]["verdict"] != SEC[u]["verdict"]])
A = J("arxiv_by_title.json"); nob = [e for e in X if e["verdict"] == "不判" and e["uids"] != ["named"]]; print("arxiv_by_title", type(A).__name__, len(A)); keys = set(A) if isinstance(A, dict) else {a.get("uid") for a in A}
miss = [e for e in nob if not (set(e["uids"]) & keys)]; print("no title lookup", len(miss), "of", len(nob)); [print("  ", e["uids"], e["title"][:80], e["ids"][:2], e.get("why_no_body")) for e in miss[:60]]
for w in J("items_dom.json"):
    if any(k in i for i in w["ids"] for k in ("23266553", "23137015")): print("ITEM", w["uid"], w["ids"], w["title"][:100], w["dom"], w["merged_key"], w.get("abstract_only_before"), w["seen"])
print([ (e["uids"], e["title"], e["ids"], e["status"]) for e in X if e["title"] in ("Main Content",) or e["title"].startswith("Figure ")])
