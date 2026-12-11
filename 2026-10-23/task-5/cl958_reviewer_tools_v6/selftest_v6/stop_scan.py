"""Extract two original local tool responses and an inventory of this chat through the stop."""
import json
from pathlib import Path

here = Path(__file__).resolve().parents[1]
records = here / "records"
transcript = Path(r"C:\Users\12254\.codex\sessions\2026\12\05\rollout-2026-12-05T11-41-37-01a2444b-0660-7dc0-9509-f69c04f38bf0.jsonl")
ids = {"call_eabee76a1ce84b039c73ded57ba96146":"bash_sandbox",
       "call_7d2c3d2d801d463aa1279e50f486ae16":"bash_platform_approval"}
calls = []
seen = set()
for raw in transcript.open(encoding="utf-8"):
    item = json.loads(raw)
    if item.get("ordinal", 0) > 286:
        break
    p = item.get("payload",{})
    if item.get("type") != "response_item":
        continue
    if p.get("type") in ("function_call","custom_tool_call"):
        calls.append({k:p.get(k) for k in ("name","call_id","arguments","input") if k in p})
    if p.get("type") != "custom_tool_call_output" or p["call_id"] not in ids:
        continue
    name = ids[p["call_id"]]
    with (records/(name+".json")).open("x",encoding="utf-8") as f:
        f.write(raw)
    seen.add(name)
with (records/"stop_tool_calls.json").open("x",encoding="utf-8") as f:
    json.dump(calls,f,ensure_ascii=False,indent=2)
print("raw responses observed",sorted(seen),"expected",sorted(ids.values()))
assert seen == set(ids.values())
print("local Codex tool calls through response ordinal 286:",len(calls))
print("subagent or SSH tool calls:",[c["name"] for c in calls if "spawn_agent" in c["name"] or "ssh" in c["name"]])
