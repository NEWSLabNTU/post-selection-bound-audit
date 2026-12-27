import json, collections, os, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = json.load(open(H + "/records/readings.json", encoding="utf-8")); print(collections.Counter((e.get("why_no_body") or "")[:80] for e in R if e["verdict"] == "不判").most_common(25)); print(sum("|" in (e["title"] or "") for e in R), [e["title"][:80] for e in R if "`" in (e["title"] or "") or len(e["title"] or "") < 15])
print(collections.Counter(type(e["url"]).__name__ for e in R), [ (e["key"], e["url"], e["ids"][:2]) for e in R[:4]])
for u in "W0464 W0323 W0552 W0648 W0667 W0652 W0701 W0784 W0313 W0468 W0259 W0647 W0503 W1940 W0315 W0793 W1993".split():
    e = next(e for e in R if u in e["uids"]); print(u, e["status"], "|", e["title"][:140], "|", e["first_author"], e["year"], e["venue"], e["ids"][:2])
