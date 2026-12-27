import sys, os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace("\\", "/")
p = H + "/tools/mk_read.py"; s = open(p, encoding="utf-8").read()
a = s.index("want = None if"); b = s.index('print("bodies to read"')
s = s[:a] + '''want = None if sys.argv[3] == "all" else set(json.load(open(sys.argv[3]))); U = []; same = []; dup = []; seen = {}
for u, j in F.items():
    if not j["ok"] or (want is not None and u not in want): continue
    t = W[u]["title"]; x = open("%s/fulltext/%s/%s" % (H, j["key"], body(j["key"])[1]), encoding="utf-8").read(); t0 = tk(x[:4000]); hit = next((v for k, v in MT.items() if len(k) > 25 and (tk(t)[:45] == k or k in tk(t) or k in t0[:1500])), None)
    if hit: same.append((u, t[:80], hit)); continue
    h = tk(x)[2000:12000]; q = seen.get(h) or (len(tk(t)) > 25 and seen.get(tk(t)[:60]))
    if q: dup.append((u, q)); continue
    seen[h] = u; seen[tk(t)[:60]] = u; U.append((min(body(j["key"])[0], 90000), u, j["key"], body(j["key"])[1]))
json.dump(dup, open(H + "/records/%s_dup.json" % NAME, "w")); print("same text or title as another entry", dup)
''' + s[b:]
s += '''    P = """You are reader %d of %d. Your full brief is the file %s/records/briefs/%s_%d.md . Read it whole with the Read tool before anything else and do exactly what it says; it is part of this task text. Two rules hold from your first action on:
- %s
- %s
Return the structured output described in the brief, one entry for each of its %d papers.""" % (k + 1, N, H, NAME, k + 1, RULE, D, len(b))
    open("%s/records/briefs/%s_%d_sent.md" % (H, NAME, k + 1), "w", encoding="utf-8", newline="\\n").write(P)
'''
open(p, "w", encoding="utf-8", newline="\n").write(s)
p = H + "/tools/build_commands.py"; s = open(p, encoding="utf-8").read()
s = s.replace('R = list(rows(p)); f = next((r for r in R if r.get("type") == "user"), None)', 'R = list(rows(p)); f = next((r for r in R if r.get("type") == "user" and "computed task]" in text((r.get("message") or {}).get("content"))[:200]), None)')
s = s.replace('"text": text(f["message"]["content"])})', '"text": "\\n".join(l[2:] if l.startswith("  ") else l for l in text(f["message"]["content"]).split("\\n"))})')
open(p, "w", encoding="utf-8", newline="\n").write(s)
