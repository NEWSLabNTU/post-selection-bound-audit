import json, sys, os
sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
m = json.load(open(os.path.join(OUT, "records", "merged.json"), encoding="utf-8")); want = sys.argv[1]; full = len(sys.argv) > 2 and sys.argv[2] == "full"
R = ["A","B","C","D","none"]
for t, d in sorted(m["papers"].items(), key=lambda x: (x[1]["opened_by"] or [{"year": "?"}])[0]["year"] or "?"):
    ls = [c["level"] for c in d["cands"]] or [o["level"] for o in d["opened_by"]]
    if min(ls, key=R.index) != want: continue
    o = (d["opened_by"] or [{}])[0]
    print("## %s | %s | %s | %s | sc%s | keys=%s | lv=%s" % (d["title"], o.get("first_author"), o.get("year"), ",".join(sorted(set(d["ids"]))), o.get("scope"), ",".join(sorted(set(d["keys"]))), "/".join("%s:%s" % (c["who"][:2], c["level"]) for c in d["cands"])))
    for c in d["cands"][: (9 if full else 1)]:
        if full: print("  [%s] IN: %s\n   OUT: %s\n   c2: %s\n   c4: %s\n   c5: %s\n   RES: %s\n   DIFF: %s" % (c["who"], c["input_side"], c["output_side"], c["c2_fixed"], c["c4_same_info"], c["c5_purpose"], c["result"], c["difference"]))
        else: print("    " + (o.get("one_line") or "")[:230])
