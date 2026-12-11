"""Classify tool items exported from this Codex turn for the delivery audit."""

import json
import re
import sys
from pathlib import Path


DELETE = re.compile(r"(?im)^\s*(?:Remove-Item|rm|rmdir|unlink|del)\s|\.unlink\(|shutil\.rmtree\(")
REMOTE = re.compile(r"(?im)^\s*(?:ssh|scp|rsync)\s|^\s*(?:&\s*)?(?:python3?|\$\w+)\s+[^\n]*ssh_log\.py\b")
WRITE = re.compile(r"(?i)New-Item|WriteAllText|RedirectStandardOutput|RedirectStandardError|\.open\([^)]+[\"']x")
PROCESS = re.compile(r"(?i)Start-Process|^\s*&\s|subprocess\.run\(", re.MULTILINE)


def main(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    print(f"SOURCE Codex desktop read_thread thread={data['thread_id']} turn={data['turn_id']}")
    print(f"SCOPE One turn through export, tool items only, {len(data['items'])} items, {data['pages']} pages")
    deletes, remote, writes, truncated = [], [], [], []
    for item in data["items"]:
        item_id = item["id"]
        if item["type"] == "fileChange":
            for change in item["changes"]:
                kind = change["kind"]
                print(f"EDIT {item_id} status={item.get('status')} {kind} {change['path']}")
                writes.append(item_id)
                if kind == "delete":
                    deletes.append(item_id)
        elif item["type"] == "commandExecution":
            command = item["command"]
            labels = []
            for group, pattern, matches in (("delete", DELETE, deletes), ("remote", REMOTE, remote),
                                            ("write", WRITE, writes)):
                if pattern.search(command):
                    labels.append(group)
                    matches.append(item_id)
            if PROCESS.search(command):
                labels.append("process")
            if item.get("commandTruncated"):
                truncated.append(item_id)
            print(f"COMMAND {item_id} rc={item.get('exitCode')} labels={','.join(labels) or 'read'} {command.splitlines()[0]}")
        else:
            print(f"APP_TOOL {item_id} {item.get('server', '')} {item.get('tool', '')}")
    print(f"MATCHES write_items={len(set(writes))} delete={deletes} remote={remote} truncated={truncated}")
    print("LIMITS Lexical command scan. Review process and patch records for writes within child scripts. Closeout gate, this audit and checksum writes may follow export.")
    if deletes or remote or truncated:
        sys.exit(1)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
