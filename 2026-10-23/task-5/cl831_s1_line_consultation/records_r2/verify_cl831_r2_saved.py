#!/usr/bin/env python3
"""CL831 r2: after the one send, check that fable_response.md equals the newline-join of the text blocks of
fable_response.json, and print model, stop_reason, usage, block types and the reservation value. Reads only; does not
open or print the answer text beyond its digest and length.
usage: python verify_cl831_r2_saved.py   (exit 1 if any row differs)"""
import hashlib, json, sys
from pathlib import Path

HERE = Path(r"D:\Codex\2026-10-23\task-5\cl831_s1_line_consultation")
bad = 0


def row(name, observed, expected):
    global bad
    ok = observed == expected
    bad += not ok
    print(f"{'OK  ' if ok else 'DIFF'} {name}: observed {observed!r} expected {expected!r}")


present = [n for n in ("fable.reserved", "fable_response.json", "fable_response.md", "fable_error.txt") if (HERE / n).exists()]
row("files present", present, ["fable.reserved", "fable_response.json", "fable_response.md"])
raw = (HERE / "fable_response.json").read_bytes()
obj = json.loads(raw)
joined = "\n".join(b["text"] for b in obj["content"] if b["type"] == "text").encode("utf-8")
md = (HERE / "fable_response.md").read_bytes()
row("md bytes equal joined text blocks", md == joined, True)
row("model", obj.get("model"), "claude-fable-5-2")
print("stop_reason", obj.get("stop_reason"))
print("usage", obj.get("usage"))
print("block types", [b["type"] for b in obj["content"]])
print("reserved", (HERE / "fable.reserved").read_text())
print("json sha256", hashlib.sha256(raw).hexdigest(), "bytes", len(raw))
print("md sha256", hashlib.sha256(md).hexdigest(), "bytes", len(md), "words", len(md.decode("utf-8").split()))
print(f"ROWS_DIFFERENT={bad}")
sys.exit(1 if bad else 0)
