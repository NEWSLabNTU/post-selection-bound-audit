"""How the sealed records are read by read53.py and its test: written from the layout, not with the program's own reader."""
import json
from pathlib import Path

import numpy as np


def record(p):
    b = Path(p).read_bytes()
    i = b.index(b'\n') + 1
    h, out = json.loads(b[:i]), {}
    for k, s in h['arrays']:
        n = int(np.prod(s))
        out[k] = np.frombuffer(b, '<f8', n, i).reshape(s)
        i += 8 * n
    assert i == len(b)
    return h, out


def last(folders, arm):
    """The last name written counts, as in staged_r11.kept()."""
    x = [p for f in folders for p in Path(f).iterdir() if p.name == arm or p.name.startswith(arm + '_') and p.name[len(arm) + 1:].isdigit()]
    return max(x, key=lambda p: (len(p.name), p.name), default=None)
