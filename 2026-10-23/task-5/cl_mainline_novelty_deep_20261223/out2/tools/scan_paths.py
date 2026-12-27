# -*- coding: utf-8 -*-
"""Own scan of every saved tool call of this supplement (main session and subagents): T5 folders touched, destructive commands, servers, installs."""
import collections, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = [json.loads(l) for l in open(H + "/records/commands_all.jsonl", encoding="utf-8")]; print("calls", len(R), "keys", sorted(R[0])[:12])
OK = ("cl_mainline_novelty_deep_20261223", "cl_mainline_novelty_gate_20261223"); d = collections.defaultdict(list)
for i, r in enumerate(R):
    s = json.dumps(r, ensure_ascii=False).replace("\\\\", "/").replace("\\", "/"); s = re.sub(r"/+", "/", s)
    for m in re.finditer(r"(?:task-5|T5|\.\./\.\.)/([A-Za-z0-9_.\-]+)", s):
        if m.group(1) not in OK: d["T5 " + m.group(1)].append(i)
    c = r.get("command") or s
    for n, p in (("delete", r"(?<![\w-])(?:rm|rmdir|del|unlink|shred|Remove-Item)\s|os\.remove|shutil\.rmtree|unlink\("), ("move", r"(?<![\w-])mv\s|os\.rename|os\.replace|shutil\.move"), ("git", r"(?<![\w-])git\s+(?:push|reset|clean|checkout|commit)"), ("server", r"(?<![\w.-])(?:ssh|scp|sftp|rsync|plink|rasdial)\s|10\.4\.\d+\.\d+"), ("install", r"pip3?\s+install|npm\s+i|conda\s+install|apt(?:-get)?\s+install"), ("kill", r"(?<![\w-])(?:kill|pkill|taskkill|Stop-Process)\s"), ("wsl", r"wsl(?:\.exe)?\s")):
        if re.search(p, c): d[n].append(i)
for k in sorted(d):
    print("\n%s: %d" % (k, len(d[k])))
    for i in d[k][:int(sys.argv[1]) if len(sys.argv) > 1 else 5]:
        r = R[i]; c = (r.get("command") or json.dumps(r, ensure_ascii=False)); k2 = k.split()[-1]; j = max(0, c.find(k2)) if k.startswith("T5") else (re.search(r"rm\s|rmdir|del\s|remove|rmtree|unlink|mv\s|rename|replace|ssh|scp|10\.4|install|kill|wsl|git\s", c) or re.match("", c)).start(); print("  ", i, r.get("time") or r.get("ts"), r.get("who") or r.get("src"), "|", c[max(0, j - 70):j + 110].replace("\n", " "))
