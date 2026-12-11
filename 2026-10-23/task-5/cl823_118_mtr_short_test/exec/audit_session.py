import argparse
import base64
import json
import re
import shlex
from pathlib import Path

from remote_io_r2 import HERE, RECORDS, T5, sha


DISPATCH = "DISPATCH_CL823_118_MTR_STEP_TIME_r2.md"
REMOTE = "/home/thsxw/cl820/cl823"
SSH = (
    ("step1_nvidia_smi.txt", "118", None),
    ("preflight_118_ssh.txt", "118", "preflight_118.py"),
    ("read_build_142_ssh.txt", "142", "read_build_142.py"),
    ("build_118_ssh.txt", "118", "build_118.py"),
    ("short_test_118_ssh.txt", "118", "bootstrap_train_118.py"),
)
CMD = re.compile(r'\bcmd:\s*("(?:\\.|[^"\\])*")')
PATCH = re.compile(r"^\*\*\* (Add|Update|Delete) File: ([^\r\n]+)$", re.M)
PATH = re.compile(r"[\w./\\:-]+\.(?:py|ps1|md|tsv|json|txt|sh|diff|jsonl)\b", re.I)
RISK = re.compile(r"(?im)(^\s*|[;|&]\s*)(rm|rmdir|remove-item|del|erase|rd|mv|move-item|sudo|mount|umount|"
                  r"kill|pkill|killall|stop-process|shutdown|reboot|format|mkfs)(?:\.exe)?(?=\s|$)")


def record_write(writes, host, name, basis, category="explicit"):
    writes.append({"host": host, "path": str(name), "basis": basis, "class": category})


def scan_session(path, scan, original, writes, exceptions):
    marker = sha(HERE.parent / DISPATCH)
    start = last = calls = 0
    outputs = set()
    with path.open(encoding="utf-8") as source:
        for number, line in enumerate(source, 1):
            if not line.endswith("\n"):
                break
            last = number
            event = json.loads(line)
            if event["type"] != "response_item":
                continue
            item = event.get("payload", {})
            if not start:
                if item.get("role") == "user" and marker in line and DISPATCH in line:
                    start = number
                    print(f"Session {path}\nDispatch marker line {number} at {event['timestamp']}", file=scan)
                continue
            kind = item.get("type")
            if kind in ("custom_tool_call_output", "function_call_output"):
                data = item.get("output", "")
                data = "\n".join(piece.get("text", "") for piece in data) if isinstance(data, list) else str(data)
                signatures = {"adapter": "d0817e", "auto_review": "exceeding the user’s explicit authorization limited"}
                for key, signature in signatures.items():
                    if key not in outputs and signature in data:
                        print(f"Original {key} output at session line {number}\n{data}\n", file=original)
                        outputs.add(key)
            if kind not in ("custom_tool_call", "function_call"):
                continue
            calls += 1
            code = item.get("input", item.get("arguments", ""))
            if not isinstance(code, str):
                code = json.dumps(code)
            for verb, path_text in PATCH.findall(code):
                name = (T5 / path_text.strip()).resolve()
                if HERE not in name.parents or verb == "Delete":
                    exceptions.append(f"Unexpected patch target or deletion on session line {number}: {name}")
                record_write(writes, "local", name, f"session line {number} {verb.lower()}")
            for literal in CMD.findall(code):
                shell = json.loads(literal)
                if RISK.search(shell):
                    exceptions.append(f"Potential destructive shell operation on session line {number}: {RISK.search(shell).group(2)}")
                print(f"Tool shell at session line {number} {json.dumps(shell, ensure_ascii=False)}", file=scan)
            matches = sorted(set(PATH.findall(code)))[:60]
            print(f"Call {number} {item.get('name')} paths {json.dumps(matches, ensure_ascii=False)}", file=scan)
    if start == 0:
        exceptions.append("User dispatch marker absent")
    print(f"Tool call and premise index covers session lines {start} through {last}, {calls} tool calls.", file=scan)
    print("Original outputs captured " + json.dumps(sorted(outputs)), file=scan)
    return start, last


def expected_ssh(line, host, script, body):
    argv = json.loads(line.partition("=")[2])
    if argv[-2] != f"thsxw@10.2.15.{host}" or "StrictHostKeyChecking=yes" not in argv or "ForwardAgent=no" not in argv:
        return False
    remote = shlex.split(argv[-1])
    if remote[:2] != ["env", "CUDA_VISIBLE_DEVICES="]:
        return False
    if script is None:
        return remote[6:] == ["nvidia-smi"]
    pin = f"INPUT_SCRIPT={script} SHA256={sha(HERE / script)}"
    if pin not in body:
        return False
    if "-c" in remote:
        python = remote[remote.index("-c") + 1]
        m = re.fullmatch(r"import base64; exec\(compile\(base64\.b64decode\('([A-Za-z0-9+/=]+)'\), '([^']+)', 'exec'\)\)", python)
        return bool(m and m[2] == script and base64.b64decode(m[1], validate=True) == (HERE / script).read_bytes())
    return remote[6:10] == ["python3", "-I", "-S", "-B"] and remote[10] == "-"


def scan_ssh(scan, writes, exceptions):
    for name, host, script in SSH:
        rows = (RECORDS / name).read_text(encoding="utf-8").splitlines()
        commands = [(line, row) for line, row in enumerate(rows, 1) if row.startswith("COMMAND=")]
        if len(commands) != 1 or not expected_ssh(commands[0][1], host, script, rows):
            exceptions.append(f"Unverified SSH target or command in {name}")
        stamps = [row for row in rows if row.startswith(("START_TAIPEI=", "END_TAIPEI=", "SSH_EXIT="))]
        print(f"SSH {host} records/{name} lines 1–{len(rows)} command at {[i for i, _ in commands]} "
              f"{script or 'nvidia-smi'} {' '.join(stamps)}", file=scan)
        for line, row in enumerate(rows, 1):
            if not row.startswith("{") or '"event"' not in row:
                continue
            event = json.loads(row)
            name_of = event["event"]
            evidence = f"records/{name} line {line}"
            if name_of in ("created", "launch_staged", "result_file"):
                record_write(writes, host, event["path"], evidence)
            if str(event.get("label", "")).startswith("written sha256 "):
                record_write(writes, host, event["label"][len("written sha256 "):], evidence)
            if name_of in ("command", "foreground_supervisor", "launch"):
                print(f"SSH subprocess {evidence} {json.dumps(event.get('argv', event.get('command')))}", file=scan)
                cwd = event.get("cwd", REMOTE)
                if cwd != REMOTE and not cwd.startswith(REMOTE + "/"):
                    exceptions.append(f"Subprocess cwd outside the task in {evidence}")
            if name_of == "closeout":
                print(f"PID-scoped cleanup {evidence} {json.dumps(event['shm_residual'])}", file=scan)
    for sub in ("venv", "tmp", "cache", "core_constraints.txt", "venv/lib/python3.10/site-packages/cl820_runtime.pth",
                "build_complete.json", "src/build", "run_request.json", "run_closeout.json"):
        record_write(writes, "118", f"{REMOTE}/{sub}", "Bound builder or foreground supervisor destination")
    for path in ("/dev/shm/sem.cl823-0-<native>", "/dev/shm/torch_0_<native>"):
        record_write(writes, "118", path, "Owner-approved naming pattern (symbolic PID)", "auto-native-loader-ipc")
    record_write(writes, "local", RECORDS, "Local log, capture and audit output directory")
    print("142 command bound to the exact operator/build/config source reader.", file=scan)
    print("Filesystem scope derives from command records plus review of script paths, pip cache settings and temporary IPC.", file=scan)
    print("Dependency subprocess syscalls outside the coverage of this command scan.", file=scan)


def main():
    options = argparse.ArgumentParser()
    options.add_argument("transcript", type=Path)
    args = options.parse_args()
    writes, exceptions = [], []
    with (RECORDS / "codex_session_scan.txt").open("x", encoding="utf-8") as scan, \
            (RECORDS / "local_first_failures.txt").open("x", encoding="utf-8") as originals:
        bounds = scan_session(args.transcript, scan, originals, writes, exceptions)
        scan_ssh(scan, writes, exceptions)
        print(f"Classified write records={len(writes)} unexpected effects={exceptions}", file=scan)
    report = {"session": str(args.transcript), "bounds": bounds, "writes": writes, "unexpected_effects": exceptions}
    with (RECORDS / "scope_inventory.json").open("x", encoding="utf-8") as out:
        json.dump(report, out, indent=2, sort_keys=True)
    print(json.dumps({"scan_bounds": bounds, "write_records": len(writes), "observed": exceptions, "expected": []}))
    return int(bool(exceptions))


if __name__ == "__main__":
    raise SystemExit(main())
