import json, os, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); X = json.load(open(H + "/records/reads_raw.json", encoding="utf-8")); side = sys.argv[1].split(",")
for u, p in sorted(X.items()):
    if p["verdict"] != "做了" and p["sides"] in side: print("%s|%s|%s %s|%s|%s| %s" % (u, p["title"][:72], p["first_author"].split()[-1] if p["first_author"] else "", p["year"], p["verdict"][:4], "".join(p["c%d" % i][0] for i in range(1, 6)), p["note"]), ("IN: %s OUT: %s" % (p["input_side"][:150], p["output_side"][:150])) if len(sys.argv) > 2 else "")
