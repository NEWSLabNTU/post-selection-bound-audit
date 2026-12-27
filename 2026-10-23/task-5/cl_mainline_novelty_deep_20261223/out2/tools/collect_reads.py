# -*- coding: utf-8 -*-
"""Collect the readers' entries from the workflow journals into records/reads_raw.json; report missing or double uids and inconsistent entries. usage: collect_reads.py WF [WF ...]"""
import collections, json, os, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = "C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/872c300e-77fd-4ac5-8c01-f3f32c6c5c7e/subagents/workflows/"
want = {}; X = {}; bad = []
for n in ("read", "read2"):
    if os.path.exists(H + "/records/%s_lists.json" % n):
        for k, l in enumerate(json.load(open(H + "/records/%s_lists.json" % n))):
            for u in l: want[u] = "%s_%d" % (n, k + 1)
for w in sys.argv[1:]:
    d = H + "/records/workflows/" + w; os.makedirs(d, exist_ok=True); t = open(S + w + "/journal.jsonl", encoding="utf-8").read(); open(d + "/journal.jsonl", "w", encoding="utf-8", newline="\n").write(t)
    for l in t.splitlines():
        j = json.loads(l)
        if j.get("type") == "result":
            for p in j["result"]["papers"]:
                if p["uid"] in X: bad.append(("double", p["uid"]))
                p["reader"] = want.get(p["uid"], "?"); X[p["uid"]] = p
json.dump(X, open(H + "/records/reads_raw.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("entries", len(X), "| wanted", len(want), "| missing", sorted(set(want) - set(X)), "| not asked for", sorted(set(X) - set(want)), bad); print(collections.Counter((p["status"], p["verdict"], p["level"]) for p in X.values())); print(collections.Counter((p["predictor"], p["sides"]) for p in X.values()))
print("not a body:", [(u, p["note"][:110]) for u, p in X.items() if p["status"] != "read"])
