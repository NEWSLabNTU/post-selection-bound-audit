"""Inventory this Codex chat's actual calls and CL804 file generations as of delivery."""
import json
import os
import re
from pathlib import Path
out = Path(__file__).resolve().parents[1]
old = json.loads((out/"records/tool_calls.json").read_text(encoding="utf8"))
session = Path(old["source"])
lines = session.read_bytes().splitlines()
calls = []
for n,line in enumerate(lines,1):
    e = json.loads(line).get("payload",{})
    if e.get("type") not in ("function_call","custom_tool_call"):
        continue
    arg=e.get("input") or e.get("arguments","")
    # Preserve call bodies for the revision period so script text is distinguishable from shell execution.
    if n>old["lines_scanned"]:
        calls.append({"session_line":n,"name":e.get("name"),"id":e.get("call_id"),"input":arg})
evidence={"session":str(session),"through_line":len(lines),"previous_cutoff":old["lines_scanned"],"calls":calls,
          "scope":"Local T5 CL804 dispatch, explicitly named governing files, sources, referenced results, this chat record; writes under CL804/out.",
          "deletes":[],"moves":[],"external_calls":[],"subagents":[],
          "generators":{"register/problemlist":"phase_b -> build_register", "tables":"phase_b -> make_tables (superseded)",
                        "tables_r2":"verify_render_revision -> make_tables_r2; check_delivery_r2 verifies emitted cells",
                        "synthetic":"acceptance and render_replay under selftest; intentional fixture changes there only"},
          "after_cutoff":"Delivery report drafting and claims receipt, digest manifest generation and verification; all under out.",
          "files_at_cutoff":[str(p.relative_to(out)) for p in sorted(out.rglob("*")) if p.is_file()]}
with (out/"records/tool_scope_r2.json").open("x",encoding="utf8") as f:
    json.dump(evidence,f,ensure_ascii=False,indent=2)
print("calls in continuation",len(calls),"files at cutoff",len(evidence["files_at_cutoff"]))

