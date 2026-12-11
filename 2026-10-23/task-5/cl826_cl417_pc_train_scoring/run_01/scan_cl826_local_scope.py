"""Index actual local CL826 Codex operations through the P6 decision."""

import argparse
import json
from pathlib import Path
import re
import sys


DESTRUCTIVE = re.compile(r"(?:^|[\n;&|])\s*(?:&\s+)?(?:rm|rmdir|Remove-Item|unlink|del)\s", re.IGNORECASE)
REMOTE = re.compile(r"(?:^|[\n;&|])\s*(?:&\s+)?(?:ssh|scp|sftp)(?:\.exe)?\s|ssh_log\.py", re.IGNORECASE)
READ_OR_HASH = re.compile(r"Get-Content|Get-FileHash|Test-Path|\brg\b", re.IGNORECASE)
WRITE = re.compile(r"Set-Content|New-Item|CreateNew|\s[12]?>\s", re.IGNORECASE)
RUN = Path(__file__).resolve().parent


def emit(event, **data):
    print(event, json.dumps(data, ensure_ascii=False, sort_keys=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("projection", type=Path)
    args = parser.parse_args()
    data = json.loads(args.projection.read_bytes())
    emit("SCOPE_SOURCE", thread=data["thread_id"], turn=data["turn_id"], source=data["source"])
    commands = edits = 0
    destructive = []
    remote = []
    for row in data["items"]:
        item = row["id"]
        if row["type"] == "fileChange":
            for change in row["changes"]:
                edits += 1
                path = Path(change["path"])
                emit("SCOPE_FILE", item=item, action=change["kind"], path=str(path))
                if change["kind"] == "delete" or not path.resolve().is_relative_to(RUN):
                    destructive.append(item)
            continue
        commands += 1
        command = row["command"]
        if DESTRUCTIVE.search(command):
            destructive.append(item)
        if REMOTE.search(command):
            remote.append(item)
        emit("SCOPE_COMMAND", item=item, working_directory=row.get("cwd"), rc=row.get("exitCode"),
             file_query=bool(READ_OR_HASH.search(command)), write_syntax=bool(WRITE.search(command)))
    emit("SCOPE_COUNTS", commands=commands, file_changes=edits, remote=remote, destructive=destructive)
    return 1 if remote or destructive else 0


if __name__ == "__main__":
    sys.exit(main())
