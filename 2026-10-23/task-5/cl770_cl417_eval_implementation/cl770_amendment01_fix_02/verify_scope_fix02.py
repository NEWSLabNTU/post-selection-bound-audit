"""Check an actual current-turn desktop operation projection for scope drift."""
import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
RECORDS = ROOT / "records"
REMOTE_OR_DESTRUCTIVE = re.compile(
    r"\b(?:ssh|scp|sftp|plink|nvidia-smi|Remove-Item|rmdir|Start-Process|Invoke-Command|Enter-PSSession)\b", re.I
)


def check(label, observed, expected):
    print(json.dumps(dict(label=label, observed=observed, expected=expected), ensure_ascii=False), flush=True)
    if observed != expected:
        raise ValueError(label)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tag", choices=("execution", "handover"))
    args = parser.parse_args()
    source = RECORDS / f"scope_{args.tag}.json"
    raw = source.read_bytes()
    projection = json.loads(raw)
    commands = [row for row in projection["operations"] if row["type"] == "commandExecution"]
    changes = [change for row in projection["operations"] if row["type"] == "fileChange" for change in row["changes"]]
    outside = [change["path"] for change in changes if not Path(change["path"]).resolve().is_relative_to(ROOT)]
    hits = [row["id"] for row in commands if REMOTE_OR_DESTRUCTIVE.search(row["command"])]
    agents = [row["id"] for row in projection["operations"] if row["type"] == "subAgentActivity"]
    check("explicit_worktree_changes_outside_fix02", outside, [])
    check("commands_with_remote_or_destructive_markers", hits, [])
    check("subagent_operations_in_this_turn", agents, [])
    result = dict(projection=source.name, projection_sha256=hashlib.sha256(raw).hexdigest(), turn=projection["turn_id"],
                  commands=len(commands), explicit_changes=len(changes), outside=outside, marker_hits=hits,
                  status="PASS", scope="App operation projection through this snapshot, with script invocations checked against the saved source",
                  indirect_writes=["staged sources and bindings", "new synthetic acceptance fixtures, streams and receipts",
                                   "source lock, diff, document drafts and checks inside fix02"],
                  trailing_local_writes=projection["trailing_local_writes"])
    output = RECORDS / ("SCOPE_AUDIT.json" if args.tag == "execution" else "SCOPE_AUDIT_HANDOVER.json")
    with output.open("x", encoding="utf-8", newline="\n") as handle:
        json.dump(result, handle, ensure_ascii=False, sort_keys=True, indent=2)
        handle.write("\n")
    print("FIX02_SCOPE_PASS", len(commands), len(changes), flush=True)


if __name__ == "__main__":
    main()
