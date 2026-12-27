import json, collections, os, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J = lambda f: json.load(open(H + "/records/" + f, encoding="utf-8")); X = J("readings.json"); A = J("arxiv_by_title.json")
print({k: (type(v).__name__, len(v), str(v)[:200]) for k, v in A.items()}); O = J("oa_links.json"); print(type(O).__name__, len(O), str(O)[:300])
nob = [e for e in X if e["verdict"] == "不判" and e["uids"] != ["named"]]
for k, v in A.items():
    s = json.dumps(v); print(k, "nobody uids mentioned:", sum(any('"%s"' % u in s for u in e["uids"]) for e in nob), "of", len(nob))
for e in X:
    if "W2048" in e["uids"] or "W1940" in e["uids"]: print(json.dumps(e, ensure_ascii=False)[:700])
F = [json.loads(l) for l in open(H + "/records/fetch_status.jsonl", encoding="utf-8")]; print([f for f in F if f["uid"] in ("W2048", "W1940")])
