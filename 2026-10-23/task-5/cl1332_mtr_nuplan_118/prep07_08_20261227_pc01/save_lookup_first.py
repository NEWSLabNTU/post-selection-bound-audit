"""Original call, result and path expression only. No job lookup or evaluation."""
from pathlib import Path
from hashlib import sha256
import json, re

W = Path(__file__).resolve().parent
L = Path(r"C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl")
K = W.parent / "exec/kit08/check_gpu0_jobs.py"
calls = {}
target = None
records = W / 'records'
with (records / 'lookup_diagnostic.txt').open('x', encoding='utf-8') as f:
    def log(*args):
        print(*args, file=f, flush=True)
    log("source", L, "own session only, starting UTC 2026-12-27T15:25:00")
    log("scan up to first failed lookup output; command heads before embedded file bodies")
    with L.open('rb') as fs:
        for i, line in enumerate(fs,1):
            if b'"response_item"' not in line[:180] or not line.endswith(b'\n'):
                continue
            msg = json.loads(line)
            if msg.get("timestamp","") < "2026-12-27T15:25:00":
                continue
            a = msg["payload"]
            kind = a.get("type")
            key = a.get("call_id")
            if kind in ("custom_tool_call", "function_call"):
                s = str(a.get("input", a.get("arguments","")))
                cmd = s.split('String.raw')[0]
                hits = re.findall(r'(?i)(?:^|[;&| \x60\n])(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b',cmd)
                log("tool", i, msg['timestamp'], a.get('name'), sha256(s.encode()).hexdigest(), 'hits', hits)
                if "jobs_w2 -Name" in s and "compare_ledgers.py" in s and "save_lookup_first" not in s:
                    calls[key]=(i,msg['timestamp'],line)
            if kind in ("custom_tool_call_output","function_call_output") and key in calls:
                j,t,call = calls[key]
                raw = call + line
                target = records / 'source_lookup_first.jsonl'
                with target.open("xb") as out:
                    out.write(raw)
                log("raw source lines", j, i, "UTC", t, msg["timestamp"], "id", key, "bytes", len(raw), "sha256", sha256(raw).hexdigest())
                values = a.get('output',[])
                for x in values if isinstance(values,list) else [values]:
                    for ln in str(x.get('text','') if isinstance(x,dict) else x).splitlines():
                        if 'jobs_w2' in ln or 'Get-ChildItem:' in ln or ln == '0':
                            log(ln)
                break
    log("source output stored", target)
    body=K.read_bytes()
    log("source", K, "sha256", sha256(body).hexdigest())
    for n, line in enumerate(body.decode("utf-8-sig").splitlines()[:10],1):
        log(n,line)
