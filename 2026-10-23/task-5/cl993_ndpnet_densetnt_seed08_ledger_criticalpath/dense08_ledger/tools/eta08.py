"""DenseTNT 08 training finish estimate and 133 disk margin, read from the two condition records.

Usage: python -B eta08.py <cond118 record> <cond133 record> <out.txt>
Assumes 30 epochs (completion receipt definition) and that the remaining epochs take between the shortest and longest
epoch seconds printed in the 118 record. An estimate, not a measurement of the remaining epochs.
"""
import datetime as dt
import hashlib
import json
import re
import sys

r118, r133, out = sys.argv[1:4]
t118 = open(r118, 'rb').read()
t133 = open(r133, 'rb').read()
s118 = t118.decode('utf-8').replace('\r\n', '\n')
s133 = t133.decode('utf-8').replace('\r\n', '\n')
epochs = [json.loads(l) for l in s118.split('\n') if l.startswith('{"seed": 20261008, "epoch":')]
last = max(e['epoch'] for e in epochs)
secs = [e['seconds'] for e in epochs]
m = re.search(r'^(\S+ \S+) \+0800 \S+formal_20261008\.log$', s118, re.M)
end_last = dt.datetime.strptime(m.group(1)[:26], '%Y-%m-%d %H:%M:%S.%f')
remaining = 30 - last
lo = end_last + dt.timedelta(seconds=remaining * min(secs))
hi = end_last + dt.timedelta(seconds=remaining * max(secs))
disk = re.search(r'^/dev/\S+ +(\d+) +(\d+) +(\d+) +\d+% /mnt/p5plus$', s133, re.M)
avail = int(disk.group(3))
d07 = int(re.search(r'^(\d+)\t\S+/ledger_densetnt_20261007$', s133, re.M).group(1))
d06 = int(re.search(r'^(\d+)\t\S+/ledger_densetnt_20261006$', s133, re.M).group(1))
gpu_pids = re.findall(r'^GPU-d009f623-6933-aef3-659f-46d609b322b8, (\d+), (\S+), (\d+) MiB$', s133, re.M)
lines = [
    f'cond118 sha256 {hashlib.sha256(t118).hexdigest()}',
    f'cond133 sha256 {hashlib.sha256(t133).hexdigest()}',
    f'epoch lines read {len(epochs)}; last finished epoch {last}; log mtime {end_last:%Y-%m-%d %H:%M:%S} +0800',
    f'epoch seconds min {min(secs):.1f} max {max(secs):.1f}; remaining epochs {remaining} of 30',
    f'estimated training end {lo:%m-%d %H:%M} to {hi:%m-%d %H:%M} (+0800), before the completion receipt is written',
    f'/mnt/p5plus available {avail} B; ledger_densetnt_20261007 {d07} B; ledger_densetnt_20261006 {d06} B; available minus 07 ledger {avail - d07} B; ratio {avail / d07:.3f}',
    f'133 GPU0 compute processes {len(gpu_pids)}: ' + '; '.join(f'pid {p} {exe} {mib} MiB' for p, exe, mib in gpu_pids),
]
open(out, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
