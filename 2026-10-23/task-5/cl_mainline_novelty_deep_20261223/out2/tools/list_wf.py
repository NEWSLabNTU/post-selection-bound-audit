import json, os, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = [json.loads(l) for l in open(H + "/records/commands_all.jsonl", encoding="utf-8")]
for i, r in enumerate(R):
    if r["tool"] in ("Workflow", "__brief__"): print(i, r["time"], r["who"], r["tool"], r["text"][:110].replace("\n", " "))
