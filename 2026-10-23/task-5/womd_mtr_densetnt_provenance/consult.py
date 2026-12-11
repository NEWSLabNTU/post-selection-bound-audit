import json, urllib.request, urllib.error, winreg, sys
from pathlib import Path
p=Path(__file__).resolve().parent
model="claude-opus-5-5"
msgs=[{"role":"user","content":(p/"BRIEF.md").read_text(encoding="utf-8-sig")}]
with winreg.OpenKey(winreg.HKEY_CURRENT_USER,"Environment") as reg:
    key=winreg.QueryValueEx(reg,"ANTHROPIC_API_KEY")[0]
for i in range(1,4):
    # Each call <= 1M context x $4/M + 128k output x $20/M + 14 searches x $0.01.
    # No caching, dynamic filtering, other tools or premium routing requested.
    data={"model":model,"max_tokens":128000,"output_config":{"effort":"high"},"messages":msgs,"tools":[{"type":"web_search_20250305","name":"web_search","max_uses":14}]}
    req=urllib.request.Request("https://api.anthropic.com/v1/messages",data=json.dumps(data).encode(),
        headers={"anthropic-version":"2023-06-01","x-api-key":key,"content-type":"application/json"})
    with (p/f"call_{i}.sent").open("x") as f:f.write("standard global high; web search; max_tokens=128000")
    try:
        with urllib.request.urlopen(req,timeout=1200) as r:raw=r.read()
    except urllib.error.HTTPError as e:
        msg=e.read().decode();(p/f"error_{i}.txt").write_text(msg,encoding="utf8");sys.exit(msg)
    (p/f"response_{i}.json").write_bytes(raw)
    obj=json.loads(raw); blocks=obj["content"]
    answer="\n\n".join(b["text"] for b in blocks if b["type"]=="text")
    (p/f"answer_{i}.md").write_text(answer,encoding="utf8")
    print(i,obj["stop_reason"],obj["usage"],flush=True)
    if obj["stop_reason"]=="end_turn":break
    msgs.append({"role":"assistant","content":blocks})
    if obj["stop_reason"]!="pause_turn":msgs.append({"role":"user","content":"Continue from the saved partial answer; finish the decision and source list without repeating prior sections."})
