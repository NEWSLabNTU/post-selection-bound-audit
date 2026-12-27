# -*- coding: utf-8 -*-
"""Own scan for the report: shell commands of the main session and of the 30 subagents since the supplement arrived. Prints every match with its text."""
import collections, json, os, re, sys, datetime
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = [json.loads(l) for l in open(H + "/records/commands_all.jsonl", encoding="utf-8")]; B = [r for r in R if r["tool"] in ("Bash", "PowerShell")]
print("scanned at", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "| tool calls", len(R), "| shell commands", len(B), "| by tool", dict(collections.Counter(r["tool"] for r in R)), "| last call", R[-1]["time"])
RULES = (("delete", r"(?:^|[\s;&|(])(?:rm|rmdir|shred|Remove-Item)\s+-?\w|os\.remove|shutil\.rmtree|os\.unlink"), ("move or rename", r"(?:^|[\s;&|(])mv\s|os\.rename|os\.replace|shutil\.move"), ("git write", r"git\s+(?:push|reset|clean|checkout|commit)"), ("server", r"(?:^|[\s;&|(])(?:ssh|scp|sftp|rsync|plink|rasdial)\s+\S|10\.4\.\d+\.\d+"), ("install", r"pip3?\s+install|npm\s+i\w*\s|conda\s+install|apt(?:-get)?\s+install"), ("stop process", r"(?:^|[\s;&|(])(?:kill|pkill|taskkill|Stop-Process)\s"), ("wsl", r"(?:^|[\s;&|(])wsl(?:\.exe)?\s"), ("other T5 folder", r"task-5[\\/]+(?!cl_mainline_novelty_deep_20261223|cl_mainline_novelty_gate_20261223)[A-Za-z]\w+|\.\./\.\./(?!cl_mainline_novelty_gate_20261223)[A-Za-z]\w+"))
for n, p in RULES:
    h = [(r, m) for r in B for m in [re.search(p, r["text"])] if m]; print("\n%s: %d" % (n, len(h)))
    for r, m in h: print("   ", r["time"][:19], r["who"], "|", r["text"][max(0, m.start() - 60):m.end() + 100].replace("\\n", " ").replace("\n", " "))
