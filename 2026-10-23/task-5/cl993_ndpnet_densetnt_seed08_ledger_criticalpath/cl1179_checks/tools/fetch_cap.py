"""Copies the three count files from 118 to data/cap (read only there) and checks their digests against the log of cpu_job.sh."""
import hashlib, re, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(H.parents[1] / 'cl820_labdrive_loader/exec'))
from transport import ssh  # noqa: E402
want = dict((n, d) for d, n in re.findall(r'^([0-9a-f]{64})  \S+/cap/(part_\d\.jsonl)$', (H.parent / 'n0_entry/records/cl1179_read_cpu_01').read_text(encoding='utf-8'), re.M)); assert len(want) == 3
(H / 'data/cap').mkdir()
for n, d in want.items():
    b = subprocess.run(ssh('118', ['cat', f'/home/thsxw/cl1148_ctrain/cl1179/cap/{n}']), capture_output=True, timeout=120, check=True).stdout; assert hashlib.sha256(b).hexdigest() == d, n; (H / 'data/cap' / n).write_bytes(b); print('OK', n, len(b))
