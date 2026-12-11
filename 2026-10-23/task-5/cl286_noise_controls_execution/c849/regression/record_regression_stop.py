"""Read first-run records and extract this agent's own CL849 tool-call inputs only."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

here=Path(__file__).resolve().parent
records=here/"records"
def load(path):
    return json.loads(path.read_bytes())
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def store(name,value):
    with (here/name).open("x",encoding="utf8") as stream:
        json.dump(value,stream,indent=2,ensure_ascii=False)

session=Path("C:/Users/12254/.codex/sessions/2026/12/01/rollout-2026-12-01T01-21-32-01a22d79-e26d-7580-a997-f94e84408806.jsonl")
calls=[]
with session.open("rb") as stream:
    for n,line in enumerate(stream,1):
        if n<718:
            continue
        r=json.loads(line)
        if n==718:
            assert r["timestamp"]=="2026-12-01T08:07:21.587Z" and r["payload"]["type"]=="task_started"
        v=r.get("payload",{})
        if r["type"]=="response_item" and v.get("type") in ("custom_tool_call","function_call"):
            calls.append(dict(line=n,at=r["timestamp"],name=v.get("name"),id=v.get("call_id"),
                              arguments=v.get("arguments",v.get("input"))))
store("tool_inputs.json",dict(source=str(session),first_line=718,last_snapshot_line=n,calls=calls,
      limits="This agent's direct tool inputs to the snapshot only. Outputs and other agents excluded. Matrix imports and reads have per-process scope_*.jsonl for started matrix code. System-level or uninstrumented indirect effects are not established by this inventory."))
unit={}
for label in ["child_exit_24","journal_two_generations"]:
    item=load(records/(label+".result.json"))
    out=records/(label+".out")
    unit[label]=dict(rc=item["rc"],expected=item["expected_returncode"],output_sha256=sha(out),
                     output_lines=len(out.read_bytes().splitlines()),argv=item["argv"])
case=here/"matrix_cases/rev07_old"
store("STOP.json",dict(at=datetime.now(timezone.utc).isoformat(),before_sha256=sha(here/"before.json"),
      completed=unit,reason="HQ/matrix reported the separate S1 C_low acceptance discrepancy and ordered a stop.",
      matrix_cases_started=[p.name for p in (here/"matrix_cases").iterdir() if p.name!="cross_scorer"],
      first_result_present=(case/"FIRST_RESULT.json").exists(),pass_present=(case/"PASSED.json").exists(),
      last_observation=json.loads((case/"observations.jsonl").read_bytes().splitlines()[-1]),
      case_stdout_sha=sha(records/"matrix_rev07_old.stdout.txt"),case_stderr_sha=sha(records/"matrix_rev07_old.stderr.txt"),
      execution_limit="Only the two scheduler processes were explicitly signalled after matching their full argv. The active rev07/old case later had no PID 15 or terminal result. Its scope and stdout/stderr are partial. No other matrix case, payload comparison, writer-fault matrix or receipt-text suite was started. No rerun."))
print(sha(here/"STOP.json"),sha(here/"tool_inputs.json"),len(calls),n)
