import json, sys, os
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for l in open(H + "/records/commands_all.jsonl", encoding="utf-8"):
    j = json.loads(l)
    if j["tool"] == "__brief__":
        ok = [f for f in os.listdir(H + "/records/briefs") if open(H + "/records/briefs/" + f, encoding="utf-8").read().strip() in j["text"]]; print(j["who"][-20:], ok, repr(j["text"][500:760]) if not ok else "")
