"""Capture this chat's tool scope, input delivery names and the preserved gate refusal."""
import collections
import datetime
import hashlib
import json
import os
import re
from pathlib import Path

O = Path(__file__).resolve().parents[1]
TASK = O.parent
R = O / "records"


def save(path, content):
    with path.open("x", encoding="utf8") as f:
        f.write(content)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    session = Path(os.environ["USERPROFILE"]) / ".codex/sessions/2026/11/30/rollout-2026-11-30T15-18-11-01a22b51-8031-7ef1-bc6f-b94e11fb2a99.jsonl"
    records = session.read_bytes().splitlines()
    calls = []
    for number, raw in enumerate(records, 1):
        e = json.loads(raw).get("payload", {})
        if e.get("type") not in ("function_call","custom_tool_call"):
            continue
        command = e.get("input") or e.get("arguments","")
        calls.append(dict(line=number, name=e.get("name"), call_id=e.get("call_id"), input=command))
    save(R / "tool_calls.json", json.dumps({"source":str(session),"lines_scanned":len(records),"calls":calls},
                                           ensure_ascii=False,indent=2))
    # Only observe existence of the two submitted filenames in known safe source folders.
    import stat
    import sys
    sys.path.insert(0,str(O))
    import build_register as b
    folder = TASK / "sources"
    sessions = {}
    for p in b.entries(b.ROOT,folder):
        if p.is_dir():
            sessions[p.name] = [f for f in ("RESULT_SOURCES.csv","NOTES.md") if b.guard(b.ROOT,b.ref(b.ROOT,p / f)).is_file()]
    count = collections.Counter(n for files in sessions.values() for n in files)
    receipt = O / "CLAIMS_ACCEPTANCE_PLAN.txt"
    lines = receipt.read_text(encoding="utf8").splitlines()
    evidence = {"observed_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
                "sessions":sessions,"delivery_file_counts":dict(count),
                "A_run_record_present":(R/"A_before.json").exists(),"B_register_present":(O/"RESULTS_REGISTER.csv").exists(),
                "gate_result":lines[-1],"gate_flags":[s for s in lines if s.startswith("line ")],
                "gate_matches":sum(s.endswith("| MATCH") for s in lines),"receipt_sha256":digest(receipt)}
    save(R / "stop_inventory.json",json.dumps(evidence,ensure_ascii=False,indent=2))
    print(json.dumps(evidence,ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()

