from pathlib import Path
from difflib import unified_diff, SequenceMatcher
from step0 import dispatch, here, root
import re

def rows(n):
    rel = re.search(r"^C%02d \| sha \| T5\\([^|]+?) \|" % n, dispatch.read_text(encoding="utf-8-sig"), re.M)[1]
    p = root / rel
    return p.name, p.read_text(encoding="utf-8-sig").splitlines()

a, old = rows(13)
b, new = rows(12)
_, supplied = rows(14)
fresh = list(unified_diff(old, new, a, b, n=0, lineterm=""))
for op, i, j, k, l in SequenceMatcher(None, fresh, supplied, autojunk=False).get_opcodes():
    if op != 'equal':
        print(op, "generated", i, j, repr(fresh[i:j]), "supplied", k, l, repr(supplied[k:l]))
