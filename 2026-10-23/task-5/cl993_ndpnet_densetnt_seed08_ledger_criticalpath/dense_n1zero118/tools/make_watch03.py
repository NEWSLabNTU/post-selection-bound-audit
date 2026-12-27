"""watch118_03.py = watch118_02.py with the free-space alarm moved from 45 GB to 35 GB, and nothing else.
45 GB was passed as planned on 2026-12-14 00:12. The job itself stops before a shard below 30 GB; this watch only reads."""
from pathlib import Path
H = Path(__file__).resolve().parent; s = (H / 'watch118_02.py').read_bytes().decode().replace('\r\n', '\n')
for a, b in (('free < 45_000_000_000', 'free < 35_000_000_000'), ('under 45 GB free', 'under 35 GB free')):
    assert s.count(a) == 1, a; s = s.replace(a, b)
(H / 'watch118_03.py').open('xb').write(s.encode()); print('written')
