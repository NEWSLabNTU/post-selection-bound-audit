"""Output tool inputs from the four exact CL849 rollout segments, at a fixed snapshot."""
from pathlib import Path
import collections
import hashlib
import json
import re

out = Path(__file__).resolve().parent
base = Path("C:/Users/12254/.codex/sessions/2026")
sessions = {
    "hq": ("11/24/rollout-2026-11-24T18-17-28-01a20be8-89b2-7193-bcf0-693a18d388ca_01a20d0f-7cae-7722-825b-57295984723b.jsonl", 9056, "2026-12-01T08:05:27.098Z"),
    "implementation": ("12/01/rollout-2026-12-01T01-21-26-01a22d79-cc29-75a1-ba68-f33dba416cfc.jsonl", 942, "2026-12-01T08:06:53.478Z"),
    "remote": ("12/01/rollout-2026-12-01T01-21-21-01a22d79-b7d3-7bc0-b1cf-bce7a7c7151a.jsonl", 1275, "2026-12-01T08:07:10.217Z"),
    "regression": ("12/01/rollout-2026-12-01T01-21-32-01a22d79-e26d-7580-a997-f94e84408806.jsonl", 718, "2026-12-01T08:07:21.587Z"),
}

def store(name, value):
    with (out/name).open("x",encoding="utf-8") as f:
        json.dump(value,f,ensure_ascii=False,indent=2)

def digest(data):
    return hashlib.sha256(data).hexdigest()

calls=[]
index={}
path_index=collections.defaultdict(list)
risky=re.compile(r"\b(?:remove-item|move-item|stop-process|kill|rmdir|unlink|rename|replace|os\.kill|ssh|wsl\.exe)\b|(?:^|\s)(?:rm|mv)\s",re.I)
path_pattern=re.compile(r"""(?i)(?<![\w.])(?:(?:[a-z]:[/\\]|/mnt/[a-z]/|/home/|T5[/\\]|\.{1,2}[/\\])?(?:[\w.-]+[/\\])+[\w.-]+\.(?:py|jsonl?|txt|md|diff|sh|rc|stdout|stderr)|[\w.-]+\.(?:py|jsonl?|txt|md|diff|sh|stdout|stderr))(?![\w.])""")
for role,(file,start,ts) in sessions.items():
    path=base/file
    foot=hashlib.sha256()
    count=0
    types=collections.Counter()
    with path.open("rb") as f:
        limit=path.stat().st_size
        n=0
        while f.tell()<limit:
            b=f.readline();n+=1
            if f.tell()>limit:break
            if n<start:continue
            r=json.loads(b); p=r.get("payload",{})
            if n==start:
                assert r["timestamp"]==ts and p["type"]=="task_started"
            foot.update(b);end=n;end_time=r["timestamp"]
            if r["type"]!="response_item" or not isinstance(p,dict):continue
            t=p.get("type")
            if t not in ("function_call","custom_tool_call"):continue
            raw=p.get("arguments",p.get("input",""))
            item=dict(agent=role,line=n,at=r["timestamp"],type=t,
                      name=p["name"],call_id=p.get("call_id"),raw_input=raw)
            calls.append(item);types[t]+=1;count+=1
            for token in sorted(set(path_pattern.findall(raw))):
                path_index[token].append([role,n])
    index[role]=dict(source=str(path),start_line=start,start_time=ts,
                      end_line=end,end_time=end_time,source_prefix_byte_limit=limit,
                      scoped_bytes_sha256=foot.hexdigest(),direct_calls=count,types=dict(types))
store("raw_tool_inputs.json",calls)
store("coverage.json",index)
store("literal_path_mentions.json",dict(sorted(path_index.items())))
store("command_review_candidates.json",[
    {"agent":c["agent"],"line":c["line"],"name":c["name"],
     "matched_tokens":sorted(set(risky.findall(c["raw_input"])))} for c in calls if risky.search(c["raw_input"])
])
print(json.dumps({k:[v["start_line"],v["end_line"],v["direct_calls"]] for k,v in index.items()}))
