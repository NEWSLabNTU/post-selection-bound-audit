"""Puts the two small S0 files of seed 07 (from 243, digests checked there and here) into the new folder dense_checks118_20261214/ndp07_inputs on 118 and reads their digests back. Record: n0_entry/records/cl1187_ndp07_put_s0"""
import datetime, hashlib, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; sys.path.insert(0, str(CP.parent / 'cl820_labdrive_loader/exec')); from transport import ssh  # noqa: E402
Q = '/home/thsxw/dense_checks118_20261214/ndp07_inputs'; now = lambda: datetime.datetime.now().astimezone().isoformat()
with (CP / 'n0_entry/records/cl1187_ndp07_put_s0').open('x', encoding='utf-8') as rec:
    say = lambda *a: (print(*a), print(*a, file=rec, flush=True)); say('PC_START', now())
    for i, n in enumerate(('formal_s0_20261007.npz', 'formal_s0_20261007.json')):
        raw = (H / 'data' / n).read_bytes(); d = hashlib.sha256(raw).hexdigest(); pre = f'mkdir {Q} && ' if i == 0 else ''
        r = subprocess.run(ssh('118', ['bash', '-c', f'{pre}test ! -e {Q}/{n} && cat > {Q}/{n} && sha256sum {Q}/{n} && date -Is']), input=raw, capture_output=True, timeout=600); out = r.stdout.decode() + r.stderr.decode(); say(n, len(raw), d, 'rc', r.returncode, 'SAME' if d in out else 'DIFFERS', out.strip()); assert r.returncode == 0 and d in out
    say('PC_END', now(), 'EXIT 0')
