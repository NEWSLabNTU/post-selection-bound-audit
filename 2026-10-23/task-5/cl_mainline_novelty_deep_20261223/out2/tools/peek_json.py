import json, os, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for f in sys.argv[1:]:
    t = open(H + "/records/" + f, encoding="utf-8").read(); x = [json.loads(l) for l in t.splitlines()] if f.endswith("l") else json.loads(t); print("##", f, type(x).__name__, len(x))
    if isinstance(x, dict): [print("   ", k, "->", json.dumps(v, ensure_ascii=False)[:420]) for k, v in list(x.items())[:4]]
    else: [print("   ", json.dumps(v, ensure_ascii=False)[:420]) for v in x[:3]]
