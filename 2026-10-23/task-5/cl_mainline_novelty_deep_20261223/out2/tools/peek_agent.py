import json, sys, glob
sys.stdout.reconfigure(encoding="utf-8")
S = "C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/872c300e-77fd-4ac5-8c01-f3f32c6c5c7e/subagents/workflows/"
print(glob.glob(S + "*/")[:9]); f = sorted(glob.glob(S + "wf_04eddd91-50e/agent-*.jsonl"))[0]
for i, l in enumerate(open(f, encoding="utf-8")):
    j = json.loads(l); c = (j.get("message") or {}).get("content"); print(i, j.get("type"), j.get("timestamp"), type(c).__name__, (c if isinstance(c, str) else json.dumps(c, ensure_ascii=False) if c else json.dumps(j.get("attachment"), ensure_ascii=False))[:330])
    if i > 9: break
