"""CL1046 reviewer check: compare two markdown files body-to-body after removing claim tags.

Usage: check_strip_compare.py OLD NEW
Body = lines before the first line starting with ```claims.
A claim tag is the token [Cnnn] or [Nnn]. Tags are removed from BOTH files, then lines are
compared exactly (no whitespace normalisation). Every differing line is printed in full from
both sides. Also prints, per file, the number of tags in the body and the body line count.
"""
import re
import sys

TAG = re.compile(r"\[[CN]\d+\]")


def body(path):
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.read().split("\n")
    out = []
    for ln in lines:
        if ln.startswith("```claims"):
            break
        out.append(ln)
    return out


def main():
    old, new = body(sys.argv[1]), body(sys.argv[2])
    print("OLD body lines", len(old), "tags", sum(len(TAG.findall(x)) for x in old))
    print("NEW body lines", len(new), "tags", sum(len(TAG.findall(x)) for x in new))
    n = max(len(old), len(new))
    diff = 0
    ws_only = 0
    for i in range(n):
        a = TAG.sub("", old[i]) if i < len(old) else "<absent>"
        b = TAG.sub("", new[i]) if i < len(new) else "<absent>"
        if a != b:
            diff += 1
            if "".join(a.split()) == "".join(b.split()):
                ws_only += 1
                print("LINE", i + 1, "DIFFERS ONLY IN WHITESPACE")
            else:
                print("LINE", i + 1, "DIFFERS")
                print("  OLD:", a)
                print("  NEW:", b)
    print("DIFFERING LINES", diff, "of which whitespace-only", ws_only)


if __name__ == "__main__":
    main()
