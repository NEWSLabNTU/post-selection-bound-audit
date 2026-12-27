# -*- coding: utf-8 -*-
"""Write records/commands_all.jsonl: every tool call of the main session since the supplement arrived and of every subagent started since then, plus the brief each subagent received.
Reads only this session's own records."""
import datetime, glob, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = "C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/872c300e-77fd-4ac5-8c01-f3f32c6c5c7e"
loc = lambda t: (datetime.datetime.fromisoformat(t[:19]) + datetime.timedelta(hours=8)).isoformat() + "+08:00" if t else ""
def rows(p):
    for l in open(p, encoding="utf-8"):
        try: yield json.loads(l)
        except ValueError: continue
def text(c): return c if isinstance(c, str) else "\n".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text") if isinstance(c, list) else ""
def calls(p, who, t0=""):
    seen, out, t = set(), [], ""
    for r in rows(p):
        t = r.get("timestamp") or t; c = (r.get("message") or {}).get("content")
        if t < t0 or not isinstance(c, list): continue
        for x in c:
            if isinstance(x, dict) and x.get("type") == "tool_use" and x["id"] not in seen:
                seen.add(x["id"]); i = x["input"]; out.append({"who": who, "time": loc(t), "tool": x["name"], "text": i.get("command") or json.dumps(i, ensure_ascii=False)})
    return out
t0 = None
for r in rows(S + ".jsonl"):
    if r.get("type") == "user" and "SUPP01_NOVELTY_DEEP_TRAJ_SCOPE" in text((r.get("message") or {}).get("content")) and r.get("timestamp"): t0 = r["timestamp"]; break
out = calls(S + ".jsonl", "main", t0); n = 0
for w in sorted(glob.glob(S + "/subagents/workflows/*/")):
    for p in sorted(glob.glob(w + "agent-*.jsonl")):
        R = list(rows(p)); f = next((r for r in R if r.get("type") == "user" and "computed task]" in text((r.get("message") or {}).get("content"))[:200]), None)
        if not f or (f.get("timestamp") or "") < t0: continue
        who = os.path.basename(os.path.dirname(w)) + "/" + os.path.basename(p)[:-6]; n += 1
        out.append({"who": who, "time": loc(f.get("timestamp")), "tool": "__brief__", "text": "\n".join(l[2:] if l.startswith("  ") else l for l in text(f["message"]["content"]).split("\n"))}); out += calls(p, who)
open(H + "/records/commands_all.jsonl", "w", encoding="utf-8", newline="\n").write("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n")
print("since", loc(t0), "| main calls", sum(x["who"] == "main" for x in out), "| subagents", n, "| their calls", sum(x["who"] != "main" and x["tool"] != "__brief__" for x in out))
