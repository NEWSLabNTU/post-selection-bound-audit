import json, os, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); X = json.load(open(H + "/records/reads_raw.json", encoding="utf-8")); done = set(sys.argv[1:])
for u, p in X.items():
    if (p["verdict"] == "做了" or p["c1"] in ("是", "部分")) and u not in done: print("\n## %s %s | %s %s %s | %s | c %s | %s %s\n IN: %s\n OUT: %s\n NUM: %s\n NOTE: %s" % (u, p["title"][:110], p["first_author"], p["year"], p["venue"], p["reader"], "/".join(p["c%d" % i] for i in range(1, 6)), p["verdict"], p["level"], p["input_side"], p["output_side"], p["numbers"], p["note"]))
