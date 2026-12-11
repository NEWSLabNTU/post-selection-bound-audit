"""Compose the named CL417 readbacks into one foreground logged request."""

from hashlib import sha256
from pathlib import Path


HERE = Path(__file__).resolve().parent
S1 = HERE.parent / "s1_v3v2_live/handover_3022"
TARGET = HERE / "CL417_241_MX_S1_STATUS_20261126.sh"


def pinned(path, expected):
    data = path.read_bytes()
    digest = sha256(data).hexdigest()
    print(f"{path.name} observed={digest} expected={expected}", flush=True)
    if digest != expected or b"\r" in data:
        raise ValueError(path)
    return data


observe = pinned(HERE / "observe_v3_once.sh",
                 "a05715be4379a7a79ccaa7edbd25d346177a9fa8857499534fe2b305dd9d79ff")
checkpoints = pinned(HERE / "read_checkpoint_progress_once.sh",
                     "1e1da18cf95cf6d311ce4a461f9fefe36d4783b92d71999fb7b0398858819ccd")
s1 = pinned(S1 / "status_direct_241.sh",
            "da605f1dad34dfd0daae33b94448f8998f6ce484180914591f33ca3df5f7dfe6")
old = next(line for line in observe.splitlines() if line.startswith(b'emit({"first":'))
assert b'"my_phase"' in old and b'"my_hold"' in old
mx_only = b'''
hold = read(watch / "ALERT_mx_held", maximum=16384, missing=True)
events = jsonlines(read(watch / "watch.log", maximum=2097152, missing=True))
mx_events = [row for row in events if row.get("arm") == "mx" or row.get("run_id") == run_identity]
watch_end = [{"event": "watch_end", "t": row.get("t")} for row in events if row.get("event") == "watch_end"]
assert Path("/proc/sys/kernel/random/boot_id").read_text().strip() == boot_id
emit({"first": first, "second": second, "boot_id": boot_id, "native_run_id": store.name,
      "terminal": term.get("state"), "terminal_result": (term.get("result") or {}).get("terminal_state"),
      "mx_phase": state["mx"].get("phase"), "mx_why": state["mx"].get("why"),
      "mx_hold": hold is not None, "mx_alert": hold.decode() if hold is not None else None,
      "mx_event_tail": mx_events[-6:], "watch_end": watch_end[-1:]})
'''.strip()
observe = observe.replace(old, mx_only, 1)
pieces = [b'''nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1 </dev/null || exit "$?"
test "$(hostname -s)" = newslab-server-241 || exit 3
test "$(id -u)" = 1000090 || exit 3
''']
for label, script in ((b"MX_STATUS", observe), (b"MX_CHECKPOINTS", checkpoints), (b"S1_STATUS", s1)):
    pieces.extend((b"printf '%s\\n' 'BEGIN " + label + b"'\n(\n", script.rstrip(b"\n") + b"\n",
                   b")\nrc=$?\nprintf '%s\\n' 'END " + label + b" rc='\"$rc\"\n"
                   b"test \"$rc\" -eq 0 || result=1\n"))
pieces.append(b'exit "${result:-0}"\n')
request = b"".join(pieces)
for tag in (b"CL417_FORMAL_MX_OBSERVE", b"PY", b"CL417_S1_DIRECT"):
    start = b"<<'" + tag + b"'\n"
    code = request.split(start, 1)[1].split(b"\n" + tag + b"\n", 1)[0]
    compile(code, tag.decode(), "exec")
assert b'"my_hold"' not in request and b'"my_phase"' not in request and b"release/my" not in request
with TARGET.open("xb") as stream:
    stream.write(request)
print(f"REQUEST_SHA256={sha256(request).hexdigest()}", flush=True)
