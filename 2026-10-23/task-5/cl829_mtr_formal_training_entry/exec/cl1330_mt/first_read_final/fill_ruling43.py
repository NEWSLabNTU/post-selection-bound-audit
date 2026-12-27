"""The last four fields of the release of the first read of MTR WOMD, out of the owner's first-read ruling: its path and digest, and the period, 72 hours from
the minute of the ruling (coordinator, 12-24 13:17 and again with records/RULING_20261224_1519.txt). To be used once, after the ruling is there. Nothing else is touched. It reads the ruling's
bytes, it does not judge what the ruling says. The time is given by hand and has to stand in the ruling with date and minute.
Usage: fill_ruling43.py <candidate> <its sha256> <ruling> <its sha256 out of the order> "<YYYY-MM-DD HH:MM>, UTC+08:00" <new release.json>"""
import re
import sys
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path, PurePosixPath

sys.path.insert(0, str(Path(__file__).resolve().parent / 'code'))
import release41 as r
from store41 import digest, need, read_json, wire

HOURS = 72
H = lambda p: sha256(Path(p).read_bytes()).hexdigest()
source, pin, ruling, told, at, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), sys.argv[4], sys.argv[5], Path(sys.argv[6])
d = read_json(source, pin)
need(digest(told) and H(ruling) == told, 'ruling')
need(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', ruling.name), 'name_of_the_ruling')
m = re.fullmatch(r'(\d{4}-\d\d-\d\d \d\d:\d\d), UTC\+08:00', at)
need(m and m[1] in ruling.read_text('utf-8'), 'time_not_in_the_ruling')
start = datetime.strptime(m[1], '%Y-%m-%d %H:%M').replace(tzinfo=timezone(timedelta(hours=8)))
need(start <= datetime.now(timezone.utc), 'ruling_in_the_future')
need([d['valid_from_ns'], d['expires_ns'], d['owner_ruling']] == [r.OPEN, r.OPEN, dict(path=r.OPEN, sha256=r.OPEN)], 'fields_not_open')
ns = int(start.timestamp()) * 10 ** 9
d.update(valid_from_ns=ns, expires_ns=ns + HOURS * 3600 * 10 ** 9,
         owner_ruling=dict(path=str(PurePosixPath(d['science_lock']['path']).parent / ruling.name), sha256=H(ruling)))
need(r.OPEN.encode() not in wire(d), 'still_open')
with open(out, 'xb') as f:
    f.write(wire(d))
print('from', m[1], 'to', (start + timedelta(hours=HOURS)).strftime('%Y-%m-%d %H:%M'), 'UTC+08:00 |', d['valid_from_ns'], d['expires_ns'])
print('ruling', d['owner_ruling'])
print('release', H(out), 'from the candidate', H(source))
