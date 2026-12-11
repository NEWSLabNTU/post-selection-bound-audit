"""Summarize this executor's own tool inputs and actual WSL invocation/return linkage."""
from pathlib import Path
import json

here=Path(__file__).resolve().parent
rollout=Path("C:/Users/12254/.codex/sessions/2026/12/01/rollout-2026-12-01T01-21-32-01a22d79-e26d-7580-a997-f94e84408806.jsonl")
calls=[]
inputs={}
returns={}
exact_prefix='text(await tools.exec_command({cmd:"wsl.exe -e /usr/bin/python3 -B cl286_noise_controls_execution/c849/s5_regression_01/run_remaining.py",sandbox_permissions:"require_escalated",justification:'
stdin='text(await tools.write_stdin({session_id:28839,chars:"",yield_time_ms:'
invocations=[]
polls=[]
with rollout.open("rb") as stream:
    cutoff=rollout.stat().st_size
    n=0
    while stream.tell()<cutoff:
        b=stream.readline();n+=1
        if stream.tell()>cutoff:break
        if n<1171:continue
        r=json.loads(b);v=r.get("payload",{})
        if n==1171:assert r["timestamp"]=="2026-12-01T09:41:40.662Z" and v["type"]=="task_started"
        if r["type"]!="response_item" or not isinstance(v,dict):continue
        typ=v.get("type")
        if typ in ("custom_tool_call","function_call"):
            raw=v.get("input",v.get("arguments",""))
            cid=v["call_id"]
            row=dict(line=n,at=r["timestamp"],name=v["name"],type=typ,input=raw,call_id=cid)
            calls.append(row);inputs[cid]=row
            if typ=="custom_tool_call" and v["name"]=="exec":
                actual=raw.splitlines()
                if len(actual)==1 and actual[0].startswith(exact_prefix):invocations.append(cid)
                if actual and actual[-1].startswith(stdin) and all(s.startswith("// @exec:") for s in actual[:-1]):polls.append(cid)
        elif typ in ("custom_tool_call_output","function_call_output"):
            cid=v.get("call_id")
            if cid in invocations or cid in polls:returns[cid]=dict(line=n,at=r["timestamp"],output=v.get("output"))
assert invocations==["call_eb6dd3b9339b4d65891d1e318bade778"]
def text(row):
    output=row["output"]
    if isinstance(output,str):return output
    return "".join(str(block.get("text","")) for block in output)
initial=returns[invocations[0]]
assert '"session_id":28839' in text(initial)
last=polls[-1]
assert last in returns
terminal_text=text(returns[last])
assert '"exit_code":' in terminal_text and '"session_id":' not in terminal_text
def store(name,data):
    with (here/name).open("x",encoding="utf-8") as f:json.dump(data,f,ensure_ascii=False,indent=2)
store("REGRESSION_TOOL_INPUTS.json",dict(source=str(rollout),line_start=1171,last_snapshot_line=n,inputs=calls,
     coverage="Direct tool inputs for this agent only through the indicated snapshot. Script-origin and lexical mentions do not establish invocation. Some per-process matrix filesystem observations are additionally retained in suite/records/scope_*.jsonl. These sources do not capture all indirect operating-system effects."))
store("REGRESSION_WSL_LINKAGE.json",dict(actual_request=inputs[invocations[0]],actual_return=initial,
     terminal_poll=inputs[last],terminal_return=returns[last],session_id=28839,
     cutoff_line=n,poll_count=len(polls),source=str(rollout)))
print("direct calls",len(calls),"polls",len(polls),"request/return",inputs[invocations[0]]["line"],initial["line"],
      "terminal poll/return",inputs[last]["line"],returns[last]["line"])
