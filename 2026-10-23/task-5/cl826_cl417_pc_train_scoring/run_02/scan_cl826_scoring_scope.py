"""Verify the CL826 Codex operation projection and original SSH transport receipts."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


RUN = Path(__file__).resolve().parent
T5 = RUN.parents[1]
SSH_LOG = T5 / "cl131_post_seed2_tools/phase_b/ssh_log"
REMOTE = re.compile(r"^\[ssh_log\] #(\d+) host=(10[.]4[.]42[.](?:241|243)) rc=(\S+)\s*$")
DELETE = re.compile(r"(?:^|[\n;&|])\s*(?:&\s+)?(?:rm|rmdir|Remove-Item|unlink|del)\s", re.IGNORECASE)
WRITERS = {
    "stage_241_cl826.wrapper.stdout.txt": "241 first CL826 root, source and P1 checks",
    "stage_241_cl826_r2.wrapper.stdout.txt": "241 revised CL826 root, source, P1 and synthetic checks",
    "stage_243_cl826_r2.wrapper.stdout.txt": "243 CL826 root, source and synthetic checks",
    "launch_243_cl826_capture_once_r2.wrapper.stdout.txt": "243 CL826 capture and control paths",
    "launch_241_cl826_score_once.wrapper.stdout.txt": "241 revised CL826 score and control paths",
}
SUPPORTS = {
    "read_243_cl826_inputs.wrapper.stdout.txt": "P2 route and cache, 243 capacity",
    "read_241_cl826_inputs.wrapper.stdout.txt": "P1 arm identities and capacity",
    "read_241_cl826_transport_options.wrapper.stdout.txt": "241 route availability and transport disposition",
    "stage_241_cl826.wrapper.stdout.txt": "first implementation failure",
    "read_241_cl826_stage_first.wrapper.stdout.txt": "first traceback and anchor field reason",
    "stage_241_cl826_r2.wrapper.stdout.txt": "P1 and P3–P5 241 preflight",
    "stage_243_cl826_r2.wrapper.stdout.txt": "P2 synthetic route and alias negatives",
    "launch_243_cl826_capture_once_r2.wrapper.stdout.txt": "P2 actual capture start",
    "launch_241_cl826_score_once.wrapper.stdout.txt": "P1–P5 actual score start",
    "export_241_cl826_closeout.wrapper.stdout.txt": "P1–P5 scoring originals",
    "export_243_cl826_closeout.wrapper.stdout.txt": "P2 original capture and preflight",
}


def digest(path):
    result = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(4 * 1024 * 1024), b""):
            result.update(chunk)
    return result.hexdigest()


def emit(name, **row):
    print(name, json.dumps(row, ensure_ascii=False, sort_keys=True))


def scan_local(path):
    raw = json.loads(path.read_bytes())
    emit("SCOPE_SOURCE", thread=raw["thread_id"], turn=raw["turn_id"], source=raw["source"])
    deletes = []
    unexpected_writes = []
    commands = changes = 0
    for item in raw["items"]:
        if item["type"] == "commandExecution":
            commands += 1
            if DELETE.search(item["command"]):
                deletes.append(item["id"])
        elif item["type"] == "fileChange":
            for change in item["changes"]:
                changes += 1
                path = Path(change["path"]).resolve()
                if not path.is_relative_to(RUN):
                    unexpected_writes.append(str(path))
                if change["kind"] == "delete":
                    deletes.append(item["id"])
                emit("CODEX_FILE", item=item["id"], path=str(path), operation=change["kind"])
    emit("SCOPE_COUNTS", commands=commands, file_changes=changes, delete_matches=deletes,
         outside_file_changes=unexpected_writes)
    if deletes or unexpected_writes:
        raise ValueError("operation outside CL826 delivery scope")


def scan_wrappers():
    records = {}
    for capture in sorted((RUN / "records").glob("*.wrapper.stdout.txt")):
        with capture.open(encoding="utf-8") as stream:
            match = None
            for line in stream:
                entry = REMOTE.fullmatch(line)
                if entry is not None:
                    if match is not None:
                        raise ValueError("ambiguous wrapper output " + capture.name)
                    match = entry
        if match is None:
            raise ValueError("no SSH receipt in " + capture.name)
        number, host, rc = int(match[1]), match[2], match[3]
        original = SSH_LOG / f"{number:04d}_{host}"
        metadata = json.loads((original / "meta.json").read_bytes())
        if (metadata["n"], metadata["host"], str(metadata["rc"])) != (number, host, rc) or number in records:
            raise ValueError("SSH receipt identity differs")
        streams = {}
        for name in ("stdout", "stderr"):
            path = original / (name + ".txt")
            if digest(path) != metadata[name + "_sha256"]:
                raise ValueError(f"SSH receipt bytes differ {number} {name}")
            with path.open("rb") as stream:
                lines = sum(1 for _ in stream)
            streams[name] = {"path": str(path), "lines": [1, lines] if lines else [], "sha256": metadata[name + "_sha256"]}
        scope = WRITERS.get(capture.name)
        purpose = SUPPORTS.get(capture.name, "scoped process or artifact readback")
        records[number] = (capture.name, dict(number=number, host=host, rc=rc, scope=scope, purpose=purpose,
                           start=metadata["start"], end=metadata["end"], request_sha256=metadata["request_sha256"],
                           meta=str(original / "meta.json"), **streams))
    for _, row in (value for _, value in sorted(records.items())):
        emit("SCOPE_SSH", **row)
    names = {name for name, _ in records.values()}
    if not WRITERS.keys() <= names:
        raise ValueError("write request missing from scope projection")
    return len(records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("projection", type=Path)
    args = parser.parse_args()
    scan_local(args.projection)
    wrapped = scan_wrappers()
    transfer = json.loads((RUN / "records/transfer_cl826_targets.meta.json").read_bytes())
    if transfer["rc"] != 0 or len(transfer["files"]) != 3:
        raise ValueError("transfer proof differs")
    emit("SCOPE_TRANSFER", **transfer)
    emit("CL826_SCOPE_PASS", wrapper_receipts=wrapped, scoped_write_requests=len(WRITERS), transfers=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
