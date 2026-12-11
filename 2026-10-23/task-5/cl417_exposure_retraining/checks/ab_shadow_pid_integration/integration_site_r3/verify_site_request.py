"""Locally bind the exact outer, inner, and syntax-only bytes before the single SSH."""

import base64
import hashlib
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[4]
PINS = {
    'CL417_AB_SITE_TRANSPORT_241.sh': '282c0dc7438010807b25417a867f2b3c103f7f574da9bee04f0fe4ac961f1436',
    'CL417_AB_SITE_READONLY_241.sh': 'f077340510c0b98f0bb9bd368d98d39a0e0cebc7d062ad6b3309052d2a7e5837',
    'cl131_post_seed2_tools/phase_b/ssh_log.py': 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2',
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def verify(name, observed, expected):
    print(json.dumps(dict(item=name, observed=observed, expected=expected)), flush=True)
    if observed != expected:
        raise SystemExit(1)


def main():
    for name, expected in PINS.items():
        verify(name, sha((ROOT / name).read_bytes()), expected)
    outer = (ROOT / 'CL417_AB_SITE_TRANSPORT_241.sh').read_bytes()
    inner = (ROOT / 'CL417_AB_SITE_READONLY_241.sh').read_bytes()
    leader, mark, tail = outer.partition(b"exec bash --noprofile --norc -s <<'CL417_BOUND_BODY'\n")
    end = b'CL417_BOUND_BODY\n'
    verify('one complete here-document', bool(mark and tail.endswith(end) and tail.count(end) == 1), True)
    payload = tail[:-len(end)]
    verify('exact C01 bytes from the here-document', sha(payload), sha(inner))
    verify('single-byte corruption is rejected', sha(payload[:-1] + b' ') == sha(inner), False)
    verify('first external command is bound nvidia-smi on index 1', leader.splitlines()[3].decode(),
           'gpu=$(nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1)')
    pattern = rb"^printf '%s' '([A-Za-z0-9+/=]+)' \| base64 -d \| env -u BASH_ENV /bin/bash --noprofile --norc -n$"
    match = re.search(pattern, inner, re.M)
    verify('one syntax-only pipe', bool(match), True)
    syntax = base64.b64decode(match[1], validate=True)
    verify('exact embedded start script', sha(syntax), '05f6940312203f27f25ad1ea181d51cdc92c2513f98f05ac2c899a0d75d9e9b6')


if __name__ == '__main__':
    main()
