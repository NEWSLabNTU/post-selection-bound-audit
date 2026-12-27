"""Which programs a stored output comes from: one digest over code/ and rehearsal/, then the digest of each program written for the parent.
Usage: programs41.py"""
import hashlib
import json
from pathlib import Path

Q = Path(__file__).resolve().parent.parent


def text():
    all_ = {p.relative_to(Q).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for x in ('code', 'rehearsal') for p in (Q / x).rglob('*.py')}
    one = hashlib.sha256(json.dumps(all_, sort_keys=True).encode()).hexdigest()
    return 'programs %s  %d files' % (one, len(all_)) + ''.join('\n  %s  %s' % (all_[k], k) for k in sorted(all_) if k.endswith('41.py'))


if __name__ == '__main__':
    print(text())
