#!/bin/bash
# CL996 local WSL smoke of q241b.sh on synthetic HEADER.json files (no real data, nothing sent). Kept under mktemp.
set -u
exec 2>&1
S=/mnt/d/Codex/2026-10-23/task-5/cl996_heldout7b_item08_sizes/exec/scripts
T=$(mktemp -d /tmp/cl996_smoke_b_XXXXXX); echo "== smoke dir $T"
for s in 20261006 20261007 20261008; do mkdir -p "$T/home/thsxw/cl131/formal_s$s/ledger"
  printf '{"format": "x", "shape": {"actions": 1688922, "cols": 12}, "files": [5, 6, 7], "names": ["a", "b"], "ok": true, "deep": {"a": {"b": {"c": {"d": {"e": 1}}}}}}' > "$T/home/thsxw/cl131/formal_s$s/ledger/HEADER.json"; done
CL996_PREFIX=$T CL996_PY=/usr/bin/python3 bash "$S/q241b.sh"; echo "q241b rc $?"
echo "== end; smoke dir kept at $T"
