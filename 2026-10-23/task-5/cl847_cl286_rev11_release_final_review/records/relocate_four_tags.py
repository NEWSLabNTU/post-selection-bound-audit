"""Produce a tag-only edition while preserving the dispatch-bound original."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re

folder = Path(__file__).resolve().parents[1]
original = folder / "REVIEW_CL847_REV11_RELEASE.md"
revised = folder / "REVIEW_CL847_REV11_RELEASE_r2.md"
before = original.read_bytes()
assert sha256(before).hexdigest() == "4009b4ed526ea8f92a6ed7676004917d48e9f1a17df9fe7e7cd00d082a402a10"
lines = before.splitlines(keepends=True)
changes = [(23, b"[C23]", b"consume the result"), (57, b"[C38]", b"slice and ack intact"),
           (77, b"[C42]", b"order and multiplicity"), (99, b"[C44]", b"values were compared here")]
tags = rb"\[C\d+\]"
for number, tag, end in changes:
    line = lines[number - 1]
    assert line.count(tag) == line.count(end) == 1
    lines[number - 1] = line.replace(tag, b"").replace(end, end + tag)
    assert Counter(re.findall(tags, line)) == Counter(re.findall(tags, lines[number - 1]))
after = b"".join(lines)
assert re.sub(tags, b"", before) == re.sub(tags, b"", after)
changed = [n for n, (a, b) in enumerate(zip(before.splitlines(True), lines), 1) if a != b]
assert changed == [23, 57, 77, 99]
with revised.open("xb") as out:
    out.write(after)
assert revised.read_bytes() == after
print("changed lines", changed, "non-tag bytes identical; same tags per line")
print("original", sha256(before).hexdigest(), "r2", sha256(after).hexdigest())
