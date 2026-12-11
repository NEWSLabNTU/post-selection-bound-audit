import argparse
import base64
import hashlib
import json
import re
import shlex
from pathlib import Path


HERE = Path(__file__).resolve().parent
RECORDS = HERE / "records"
T5 = HERE.parent.parent
DISPATCH_MARK = "eb7c31dd7e533472d9e62abae115a3797125945f1962f348bf2a2a0e0e4eef04"
REMOTE = "/home/thsxw/cl820"
LAB = "/home/thsxw/labdrive_home/cl820_sample1024"
REMOTE_DEST = {"118": "thsxw@10.2.15.118", "142": "thsxw@10.2.15.142"}
SSH_LOGS = (
    ("step1_nvidia_smi.txt", "COMMAND", "118", None),
    ("preflight_118.txt", "COMMAND", "118", "preflight_118.py"),
    ("source_142_ssh.txt", "COMMAND", "142", "read_142_source.py"),
    ("setup_118_ssh.txt", "COMMAND", "118", "setup_118.py"),
    ("transfer_142_to_118.txt", "READ_CMD", "142", "read_subset_142.py"),
    ("transfer_142_to_118.txt", "RECEIVE_CMD", "118", "receive_subset_118.py"),
    ("benchmark_118_ssh.txt", "COMMAND", "118", "install_benchmark_118.py"),
)
FAILURES = {
    "353e06": ("first Windows fixture", "RuntimeError: P5 fixture"),
    "555dfd": ("first relay command", "script digest differs:"),
    "7b0a43": ("second relay command", "script digest differs:"),
    "d572a3": ("first benchmark plan freeze", "Acceptance plan binding differs"),
}
COMMAND_STRING = re.compile(r'\bcmd:\s*("(?:\\.|[^"\\])*")')
FILE_PATH = re.compile(r"[\w./\\:-]+\.(?:py|ps1|jsonl|json|md|txt|sh|diff|tsv|h5|pkl)\b", re.I)
PATCH = re.compile(r"^\*\*\* (Add|Update|Delete) File: ([^\r\n]+)$", re.M)
BANNED = re.compile(
    r"(?im)(^\s*|[;|&]\s*)(rm|rmdir|remove-item|del|erase|rd|mv|move-item|sudo|mount|umount|"
    r"kill|pkill|killall|stop-process|shutdown|reboot|format|mkfs)(?:\.exe)?(?=\s|$)")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def raw_lines(name):
    return (RECORDS / name).read_text(encoding="utf-8").splitlines()


def write_record(entries, host, path, reason, kind="command-write"):
    row = {"host": host, "path": str(path), "kind": kind, "evidence": reason}
    if row not in entries:
        entries.append(row)


def event_rows(name):
    for number, line in enumerate(raw_lines(name), 1):
        if line.startswith("{") and '"event"' in line[:22]:
            yield number, json.loads(line)


def verify_ssh(raw, host, script):
    argv = json.loads(raw)
    if argv[-2] != REMOTE_DEST[host] or "ForwardAgent=no" not in argv or "StrictHostKeyChecking=yes" not in argv:
        return False
    remote = shlex.split(argv[-1])
    if remote[:2] != ["env", "CUDA_VISIBLE_DEVICES="]:
        return False
    if script is None:
        return remote[6:] == ["nvidia-smi"]
    if "-c" in remote:
        code = remote[remote.index("-c") + 1]
        match = re.fullmatch(r"import base64; exec\(compile\(base64\.b64decode\('([A-Za-z0-9+/=]+)'\), '([^']+)', 'exec'\)\)", code)
        return bool(match and match[2] == script and base64.b64decode(match[1], validate=True)
                    == (HERE / script).read_bytes().replace(b"\r\n", b"\n"))
    return remote[-1] == "-" and remote[6:7] in (["python3"], ["/home/thsxw/cl464/venv310/bin/python"])


def walk_ssh(out, writes, unexpected):
    for name, prefix, host, script in SSH_LOGS:
        rows = raw_lines(name)
        matches = [(index, row.split("=", 1)[1]) for index, row in enumerate(rows, 1) if row.startswith(prefix + "=")]
        if len(matches) != 1 or not verify_ssh(matches[0][1], host, script):
            unexpected.append(f"Unverified SSH endpoint or script: {name} {prefix}")
        stamps = [row for row in rows if row.startswith(("START_TAIPEI=", "END_TAIPEI=", "SSH_EXIT=", "SOURCE_EXIT=", "RECEIVER_EXIT="))]
        print(f"SSH {host} | records/{name}:1–{len(rows)} | {prefix} line {[m[0] for m in matches]} | "
              f"{script or 'nvidia-smi'} | {' | '.join(stamps)}", file=out)
        if script in ("preflight_118.py", "read_142_source.py"):
            expected = f"INPUT_SCRIPT={script} SHA256={digest(HERE / script)}"
            if expected not in rows:
                unexpected.append(f"Unverified SSH stdin script: {name}")
        if host == "142":
            print(f"142 command scope | {script} | metadata and .py receipt or single read-only data stream", file=out)
    root = RECORDS / "setup_118_ssh.txt"
    for line, event in event_rows(root.name):
        evidence = f"records/{root.name}:{line}"
        if event["event"] == "created":
            write_record(writes, "118", event["path"], evidence)
        if event["event"] == "setup_command":
            argv = event["argv"]
            print(f"118 setup | {evidence} | {json.dumps(argv)}", file=out)
            write_record(writes, "118", event["temporary_directory"], evidence)
            if event["name"] == "venv create":
                write_record(writes, "118", argv[-1], evidence)
            elif argv[0] != REMOTE + "/venv/bin/python":
                unexpected.append(f"Setup command outside task venv: {evidence}")
        if event.get("name", "").startswith("142/118 Python source SHA-256 "):
            write_record(writes, "118", REMOTE + "/src/" + event["name"].split(" ", 4)[-1], evidence)
        if event.get("name") in ("trial_data.py SHA-256", "trial_import_route_r4.py SHA-256"):
            write_record(writes, "118", REMOTE + "/tools/" + event["name"].split()[0], evidence)
    for name in ("versions_142.json", "setup_complete.json", "cache", "config"):
        write_record(writes, "118", REMOTE + "/" + name, "setup_118.py task-local marker or cache")
    for line, event in event_rows("transfer_118_stdout.jsonl"):
        evidence = f"records/transfer_118_stdout.jsonl:{line}"
        if event["event"] in ("created", "copy_readback"):
            write_record(writes, "118", event["path"], evidence)
        if event["event"] == "transfer_complete":
            write_record(writes, "118", REMOTE + "/input_bindings.json", evidence)
    for name in ("transfer_142_stderr.txt", "transfer_118_stdout.jsonl", "transfer_118_stderr.txt"):
        rows = raw_lines(name)
        print(f"SSH stream records/{name}:1–{len(rows)}", file=out)
    for line, event in event_rows("benchmark_118_ssh.txt"):
        evidence = f"records/benchmark_118_ssh.txt:{line}"
        if event["event"] == "installed":
            write_record(writes, "118", event["path"], evidence)
        if event["event"] in ("benchmark_launch", "loader_started"):
            argv = event.get("argv") or event["command"]
            print(f"118 benchmark | {evidence} | {json.dumps(argv)}", file=out)
            if argv[:4] != [REMOTE + "/venv/bin/python", "-I", "-B", REMOTE + "/tools/benchmark_118.py"]:
                unexpected.append(f"Unexpected benchmark argv: {evidence}")
        if event["event"] == "ipc_check" and event["phase"] == "entire benchmark":
            print(f"118 final PID-scoped residual IPC | {evidence} | {json.dumps(event['observed'])}", file=out)
    for path in ("/dev/shm/sem.cl820-0-<native>", "/dev/shm/torch_0_<native>"):
        write_record(writes, "118", path, "native loader IPC permission pattern; symbolic task PID 0", "native-loader-ipc")


def text_from_output(payload):
    output = payload.get("output", "")
    if isinstance(output, str):
        return output
    if isinstance(output, dict):
        return output.get("text", json.dumps(output))
    return "\n".join(item.get("text", "") if isinstance(item, dict) else str(item) for item in output)


def walk_transcript(session, out, originals, writes, unexpected):
    start = last = calls = 0
    found = set()
    with session.open(encoding="utf-8") as stream:
        for line, raw in enumerate(stream, 1):
            if not raw.endswith("\n"):
                break
            last = line
            entry = json.loads(raw)
            if entry.get("type") != "response_item":
                continue
            item = entry.get("payload", {})
            if not start:
                if item.get("role") == "user" and "DISPATCH_CL820_LABDRIVE_REAL_LOADER_118_r2.md" in raw and DISPATCH_MARK in raw:
                    start = line
                    print(f"Source {session}\nDispatch marker line {start} at {entry['timestamp']}", file=out)
                continue
            tag = item.get("type")
            if tag in ("function_call_output", "custom_tool_call_output"):
                body = text_from_output(item)
                for ident, (label, fragment) in FAILURES.items():
                    if ident not in found and ident in body and fragment in body:
                        print(f"Transcript line {line} | {label}\n{body}\n", file=originals)
                        found.add(ident)
            if tag not in ("function_call", "custom_tool_call"):
                continue
            calls += 1
            kind = item.get("name", "")
            source = item.get("input", item.get("arguments", ""))
            if not isinstance(source, str):
                source = json.dumps(source)
            patches = PATCH.findall(source)
            for verb, path in patches:
                destination = (T5 / path.strip()).resolve()
                write_record(writes, "windows", destination, f"transcript {line} {verb.lower()} patch")
                if verb == "Delete" or (destination != HERE and HERE not in destination.parents):
                    unexpected.append(f"Unexpected {verb} patch {path} at transcript {line}")
            cmdlines = [json.loads(m) for m in COMMAND_STRING.findall(source)]
            for command in cmdlines:
                print(f"Shell | transcript {line} | {json.dumps(command, ensure_ascii=False)}", file=out)
                matches = [match[1] for match in BANNED.finditer(command)]
                if matches:
                    unexpected.append(f"Destructive/scope command tokens {matches} at transcript {line}")
                for target in re.findall(r"(?:^|\s)>\s*['\"]?(cl820_labdrive_loader[/\\]exec[/\\][^\s'\"]+)", command):
                    write_record(writes, "windows", (T5 / target).resolve(), f"transcript {line} shell redirection")
            paths = sorted(set(FILE_PATH.findall(source)))
            if patches or paths or not cmdlines:
                print(f"Call | transcript {line} | {kind} | paths {json.dumps(paths[:48], ensure_ascii=False)} | "
                      f"patch count {len(patches)}", file=out)
    if not start:
        unexpected.append("The user-supplied dispatch marker was absent")
    print(f"Covered Codex lines {start}–{last}, tool calls {calls}.", file=out)
    print(f"Original local rejection output IDs captured: {sorted(found)}.", file=out)
    print(f"Expected local rejection output IDs: {sorted(FAILURES)}.", file=out)
    if set(FAILURES) != found:
        print("Local rejection output gaps require manual transcript annotation.", file=out)
    return start, last


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("session", type=Path)
    args = parser.parse_args()
    writes = []
    unexpected = []
    with (RECORDS / "codex_session_scan.txt").open("x", encoding="utf-8") as out, \
            (RECORDS / "local_preflight_failures.txt").open("x", encoding="utf-8") as failures:
        limits = walk_transcript(args.session, out, failures, writes, unexpected)
        walk_ssh(out, writes, unexpected)
        for name in ("records", "records/scope_inventory.json", "<temporary relay spool>"):
            write_record(writes, "windows", HERE / name, "CL820 local wrapper or generated record")
        print(f"Classified filesystem destinations: {len(writes)}; unexpected command effects: {unexpected}", file=out)
        print("Coverage: shell command strings in Codex exec calls, patch targets, pinned SSH endpoints, setup/transfer/timing logs.", file=out)
        print("Manual review: inferred transitive pip and Python effects, task spool, runtime cache paths and native IPC.", file=out)
    data = {"session": str(args.session), "range": limits, "expected_ssh_launches": len(SSH_LOGS),
            "writes": writes, "unexpected_effects": unexpected}
    with (RECORDS / "scope_inventory.json").open("x", encoding="utf-8") as result:
        json.dump(data, result, indent=2)
    print(json.dumps({"transcript_lines": limits, "classified_destinations": len(writes), "expected_unexpected": [],
                      "observed_unexpected": unexpected}))
    if unexpected:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
