# -*- coding: utf-8 -*-
"""Works marked for opening whose body was not obtained; with 'close' print those whose abstract names both an input-side and an output-side word."""
import json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J = lambda f: json.load(open(H + "/records/" + f, encoding="utf-8"))
W = {w["uid"]: w for w in J("items_dom.json")}; X = J("reads_raw.json"); C = J("screen_codes.json")["code"]; F = {}; O = J("open_list.json")
for l in open(H + "/records/fetch_status.jsonl", encoding="utf-8"): j = json.loads(l); F[j["uid"]] = j if j["ok"] or j["uid"] not in F else F[j["uid"]]
same = {x[0] for x in J("read_same.json")}; dup = {x[0] for x in J("read_dup.json")}
U = [u for u in O if u not in X and u not in same and u not in dup]; print("marked for opening", len(O), "| read", len([u for u in O if u in X]), "| same as first delivery", len(same), "| duplicates", len(dup), "| no body", len(U), "| of these with an abstract", sum(bool(W[u]["abs"]) for u in U))
I = re.compile(r"early.?fusion|input|select|filter(?:ing|ed)? (?:the )?(?:agents|neighbo)|neighbo|prompt|retriev|condition|impute|repair|mask|context", re.I); Q = re.compile(r"late.?fusion|refin|correct|post.?process|residual|calibrat|re-?rank|guid(?:ance|ed)|ensembl|compensat|bias|fus(?:e|ion)|Kalman", re.I)
for u in U:
    a = W[u]["abs"]; c = bool(I.search(a) and Q.search(a))
    if len(sys.argv) > 1 and sys.argv[1] == "close":
        if c: print("\n%s %s [%s] %s %s | %s\n   %s" % (u, W[u]["year"][:4], C.get(u, "-"), W[u]["by"], W[u]["title"][:120], W[u]["ids"][0], re.sub(r"\s+", " ", a)[:int(sys.argv[2])]))
    elif not a: print(u, W[u]["year"][:4], W[u]["by"][:20], "|", (W[u]["title"] or "-")[:110], "|", W[u]["ids"][0][:60], "|", F.get(u, {}).get("how", "?")[:40])
