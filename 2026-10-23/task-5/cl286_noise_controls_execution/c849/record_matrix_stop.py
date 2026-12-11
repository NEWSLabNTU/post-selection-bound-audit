"""Read-only source inventory and scoped tool metadata for the stopped local unit branch."""
import difflib
import hashlib
import json
from pathlib import Path

out = Path(__file__).resolve().parent
old = out.parent / "amendment04_revision11_candidate"
new = out.parent / "amendment04_revision12_candidate"
session = Path("C:/Users/12254/.codex/sessions/2026/12/01/rollout-2026-12-01T01-21-26-01a22d79-cc29-75a1-ba68-f33dba416cfc.jsonl")

def members(root):
    return {p.relative_to(root).as_posix(): p for name in ("amendment04", "amendment04_authority")
            for p in (root / name).rglob("*") if p.is_file()}

def sha(body):
    return hashlib.sha256(body).hexdigest()

def save(path, body):
    with path.open("xb") as stream:
        stream.write(body)
    print(str(path), sha(body))

old_files, new_files = members(old), members(new)
blocks = []
manifest = []
for name in sorted(old_files.keys() | new_files.keys()):
    before = old_files[name].read_bytes() if name in old_files else b""
    after = new_files[name].read_bytes() if name in new_files else b""
    if name in new_files:
        manifest.append(f"{sha(after)}  {name}\n")
    if before != after:
        blocks.extend(difflib.diff_bytes(difflib.unified_diff, before.splitlines(True), after.splitlines(True),
                      ("revision11/" + name if name in old_files else "/dev/null").encode(),
                      ("revision12/" + name if name in new_files else "/dev/null").encode()))
save(new / "CANDIDATE_SHA256SUMS_REV12_STOP.txt", "".join(manifest).encode())
save(out / "CANDIDATE_REV12_STOP.diff", b"".join(blocks))
fixture = out / "unit_01/C_low"
items = [{"relative": p.relative_to(fixture).as_posix(), "kind":"file" if p.is_file() else "directory",
          "file_bytes": p.stat().st_size if p.is_file() else None} for p in sorted(fixture.rglob("*"))]
save(out / "C_LOW_RETAINED_PATHS.json", (json.dumps({"root":str(fixture), "entries":items}, indent=2)+"\n").encode())

calls = []
with session.open("rb") as log:
    for i, raw in enumerate(log, 1):
        event = json.loads(raw)
        payload = event.get("payload", {})
        if event.get("type") != "response_item" or payload.get("type") not in ("function_call", "custom_tool_call"):
            continue
        content = payload.get("arguments", payload.get("input", ""))
        if not calls:
            if "CL849 容量与恢复条件" not in content:
                continue
        calls.append({"line": i, "timestamp": event.get("timestamp"), "name": payload.get("name"),
                      "call_id": payload.get("call_id"), "argument_sha256": sha(content.encode()),
                      "arguments": content})
scope = {"thread_id":"01a22d79-cc29-75a1-ba68-f33dba416cfc", "local_session":str(session),
         "tool_calls_through_self_scan":calls, "call_count":len(calls),
         "scope_exception":{"command":"Get-ChildItem -Name -LiteralPath 'cl286_noise_controls_execution/amendment04_revision11_prelaunch' -Filter '*scope*'",
                            "matched_names":["scope_close","scan_cl842_scope.py"],
                            "content_read":False, "use":"none"}}
save(out / "MATRIX_TOOL_SCOPE_STOP.json", (json.dumps(scope,ensure_ascii=False,indent=2)+"\n").encode())
