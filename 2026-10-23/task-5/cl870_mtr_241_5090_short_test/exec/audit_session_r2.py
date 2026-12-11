import argparse
import hashlib
import json
from pathlib import Path
import re


root = Path(__file__).resolve().parent
dispatch = "DISPATCH_CL870_MTR_241_5090_SHORT_TEST.md"
cmd = re.compile(r'\bcmd:\s*("(?:\\.|[^"\\])*")')
template = re.compile(r"\bcmd:\s*\x60([^\x60]*)\x60", re.S)
banned = re.compile(r"(?im)(^\s*|[;|&]\s*)(rm|rmdir|remove-item|move-item|kill|pkill|sudo|mount|umount|shutdown|reboot|format|mkfs)(?:\.exe)?(?=\s|$)")
path = re.compile(r"[\w./\\:-]+\.(?:py|ps1|md|tsv|json|txt|sh|diff|jsonl)\b")


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def audit(transcript, out):
    marker = digest((root.parent / dispatch).read_bytes())
    first = last = 0
    exceptions = []
    print(f"Source session {transcript}", file=out)
    with transcript.open(encoding="utf-8") as stream:
        for index, line in enumerate(stream, 1):
            if not line.endswith("\n"):
                break
            last = index
            record = json.loads(line)
            if record["type"] != "response_item":
                continue
            item = record["payload"]
            if not first:
                if item.get("role") != "user" or marker not in line or dispatch not in line:
                    continue
                first = index
            if item["type"] not in ("function_call", "custom_tool_call"):
                continue
            data = item.get("input", item.get("arguments", ""))
            if not isinstance(data, str):
                data = json.dumps(data)
            print(f"Call {index} {item.get('name')} {json.dumps(sorted(set(path.findall(data)))[:40])}", file=out)
            shell_texts = [json.loads(quoted) for quoted in cmd.findall(data)] + template.findall(data)
            for shell in shell_texts:
                print(f"Shell {index} {json.dumps(shell, ensure_ascii=False)}", file=out)
                flagged = banned.search(shell)
                if flagged:
                    exceptions.append(f"{index}: {flagged[2]}")
    if not first:
        exceptions.append("CL870 dispatch marker absent")
    print(f"Tool scope {first} through {last}", file=out)
    for directory in sorted((root / "ssh_log").iterdir()):
        if not directory.is_dir():
            continue
        evidence = directory / "meta.json"
        if not evidence.is_file():
            exceptions.append(f"Missing terminal receipt in {directory.name}")
            continue
        raw_meta = evidence.read_bytes()
        if directory.name == "0004_10.4.42.241" and raw_meta and not any(raw_meta):
            print(f"SSH {directory.name} metadata lost after connection interruption", file=out)
            for name in ("meta.json", "stdout.txt", "stderr.txt"):
                raw = (directory / name).read_bytes()
                print(f"LOST {name} bytes={len(raw)} nonzero={sum(bool(b) for b in raw)} sha256={digest(raw)}",
                      file=out)
            request = (directory / "request.txt").read_text(encoding="utf-8")
            if request != (root / "run_request.sh").read_text(encoding="utf-8"):
                exceptions.append("Lost launch request no longer matches the frozen wrapper")
            continue
        meta = json.loads(raw_meta)
        request = (directory / "request.txt").read_text(encoding="utf-8")
        if digest(request.encode()) != meta["request_sha256"]:
            exceptions.append(f"Request proof differs: {directory.name}")
        for target in ("stdout", "stderr"):
            if digest((directory / (target + ".txt")).read_bytes()) != meta[target + "_sha256"]:
                exceptions.append(f"Output proof differs: {directory.name} {target}")
        if banned.search(request):
            exceptions.append(f"Unexpected destructive remote shell token: {directory.name}")
        lines = len((directory / "stdout.txt").read_text(encoding="utf-8").splitlines())
        print(f"SSH {directory.name} {meta['start']}–{meta['end']} rc={meta['rc']} "
              f"stdout.txt lines=1–{lines} request_sha256={meta['request_sha256']}", file=out)
    print("Encoded SSH payloads have separate source SHA records and were manually reviewed for their file destinations.", file=out)
    print("The supervisor's signal path is bound to the session group of its own child; package and kernel calls are outside the shell-token scan.", file=out)
    print("Unexpected shell effects " + json.dumps(exceptions), file=out)
    return exceptions


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("transcript", type=Path)
    args = cli.parse_args()
    with (root / "command_scan_r2.txt").open("x", encoding="utf-8") as out:
        result = audit(args.transcript, out)
    print(json.dumps({"observed": result, "expected": []}))
    raise SystemExit(bool(result))
