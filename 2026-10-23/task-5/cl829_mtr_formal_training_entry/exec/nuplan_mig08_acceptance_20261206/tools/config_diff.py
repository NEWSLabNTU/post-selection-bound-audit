"""Print the flattened JSON differences between two config files (path, left, right).

Usage: config_diff.py LEFT.json RIGHT.json
Values longer than 200 characters are shown with their length and sha256 prefix.
"""
import hashlib
import json
import sys
from pathlib import Path


def flat(obj, prefix=''):
    out = {}
    if isinstance(obj, dict):
        if not obj:
            out[prefix] = {}
        for k, v in obj.items():
            out.update(flat(v, f'{prefix}/{k}'))
    elif isinstance(obj, list):
        if not obj:
            out[prefix] = []
        for i, v in enumerate(obj):
            out.update(flat(v, f'{prefix}[{i}]'))
    else:
        out[prefix] = obj
    return out


def show(v):
    s = json.dumps(v, ensure_ascii=False)
    if len(s) > 200:
        return f'<len {len(s)} sha {hashlib.sha256(s.encode()).hexdigest()[:12]}>'
    return s


def main():
    left, right = map(Path, sys.argv[1:3])
    a = flat(json.loads(left.read_bytes()))
    b = flat(json.loads(right.read_bytes()))
    print(f'LEFT {left} keys={len(a)}')
    print(f'RIGHT {right} keys={len(b)}')
    n = 0
    for k in sorted(set(a) | set(b)):
        if a.get(k, '<absent>') != b.get(k, '<absent>'):
            n += 1
            print(f'DIFF {k} | {show(a.get(k, "<absent>"))} | {show(b.get(k, "<absent>"))}')
    print(f'TOTAL differing_paths={n}')


if __name__ == '__main__':
    main()
