"""CL1057 coordinator diff: old candidate vs new candidate, body and claims block apart.

Usage: python -B -X utf8 own_diff.py OLD NEW OUT
Body = lines before the first line that is exactly ```claims. Claim tags [Cnn]/[Nnn] are
removed from body lines before comparing, so a renumbered tag is not reported as a change;
the line numbers printed are those of the real files. The claims block is compared as a
set of 'kind | target | value' strings with the tag id removed.
"""
import difflib
import hashlib
import re
import sys
from pathlib import Path

TAG = re.compile(r"\s*\[[CN]\d+\]")


def split(path):
    raw = Path(path).read_bytes()
    lines = raw.decode("utf-8").split("\n")
    cut = next((i for i, l in enumerate(lines) if l.strip() == "```claims"), len(lines))
    return hashlib.sha256(raw).hexdigest(), lines[:cut], lines[cut:]


def main(old, new, out):
    so, bo, co = split(old)
    sn, bn, cn = split(new)
    res = []
    res.append("OLD %s %s body_lines %d" % (so, Path(old).name, len(bo)))
    res.append("NEW %s %s body_lines %d" % (sn, Path(new).name, len(bn)))
    a = [TAG.sub("", l).rstrip() for l in bo]
    b = [TAG.sub("", l).rstrip() for l in bn]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    nchg = 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        nchg += 1
        res.append("")
        res.append("@@ %s old %d-%d new %d-%d" % (op, i1 + 1, i2, j1 + 1, j2))
        for k in range(i1, i2):
            res.append("- M%d: %s" % (k + 1, a[k]))
        for k in range(j1, j2):
            res.append("+ M%d: %s" % (k + 1, b[k]))
    res.append("")
    res.append("BODY_CHANGE_BLOCKS %d" % nchg)

    def claims(block):
        s = {}
        for l in block:
            m = re.match(r"^([CN]\d+) \| (.*)$", l.strip())
            if m:
                s.setdefault(m.group(2), []).append(m.group(1))
        return s

    ko, kn = claims(co), claims(cn)
    gone = sorted(set(ko) - set(kn))
    added = sorted(set(kn) - set(ko))
    res.append("CLAIMS old %d new %d removed %d added %d" % (len(ko), len(kn), len(gone), len(added)))
    for g in gone:
        res.append("- CLAIM %s: %s" % (",".join(ko[g]), g))
    for g in added:
        res.append("+ CLAIM %s: %s" % (",".join(kn[g]), g))
    Path(out).write_text("\n".join(res) + "\n", encoding="utf-8")
    print(res[0]); print(res[1])
    print("BODY_CHANGE_BLOCKS %d" % nchg)
    print("CLAIMS old %d new %d removed %d added %d" % (len(ko), len(kn), len(gone), len(added)))


if __name__ == "__main__":
    main(*sys.argv[1:4])
