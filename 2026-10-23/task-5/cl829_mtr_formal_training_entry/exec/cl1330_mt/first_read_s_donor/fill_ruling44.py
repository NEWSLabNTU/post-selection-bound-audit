"""Takes the place of fill_ruling43.py. The last four fields of the release of the first read of MTR WOMD, out of the owner's first-read ruling: its path and
digest, and the period, 72 hours from the minute of the ruling (coordinator, 12-24 13:17 and 15:19). To be used once, after the ruling is there and has been
read in full. Nothing else is touched. Two things are asked of the text, that it says MTR WOMD and that it names this candidate by digest or file name; what
it rules is for a person to read, so its lines that speak of hours or of approving are printed.
Usage: -B -X utf8 fill_ruling44.py <candidate> <its sha256> <ruling> <its sha256 out of the order> "<YYYY-MM-DD HH:MM>, UTC+08:00" <new release.json>"""
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path, PurePosixPath

sys.dont_write_bytecode = True                            # a __pycache__ in code/ would be refused by the release check
sys.path.insert(0, str(Path(__file__).resolve().parent / 'code'))
import release41 as r
from store41 import digest, need, read_json, wire

HOURS = 72
H = lambda p: sha256(Path(p).read_bytes()).hexdigest()
source, pin, ruling, told, at, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), sys.argv[4], sys.argv[5], Path(sys.argv[6])
d = read_json(source, pin)
need(digest(told) and H(ruling) == told, 'ruling')
need(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', ruling.name) and r.OPEN not in ruling.name, 'name_of_the_ruling')
need(ruling.name in os.listdir(ruling.parent), 'name_of_the_ruling_in_another_case')      # 241 tells the cases apart, this PC does not
signed = [PurePosixPath(x) for x in (d['science_lock']['path'], d['registration']['page']['path'], d['registration']['signature']['path'])]
need(ruling.name not in [p.name for p in signed], 'name_of_another_signed_file')
text = ruling.read_text('utf-8')
need('MTR WOMD' in text, 'ruling_does_not_say_MTR_WOMD')
need(pin in text or source.name in text, 'ruling_does_not_name_this_candidate')
m = re.fullmatch(r'(\d{4}-\d\d-\d\d \d\d:\d\d), UTC\+08:00', at)
need(m and m[1] in text, 'time_not_in_the_ruling')
start, now = datetime.strptime(m[1], '%Y-%m-%d %H:%M').replace(tzinfo=timezone(timedelta(hours=8))), datetime.now(timezone.utc)
end = start + timedelta(hours=HOURS)
need(start <= now, 'ruling_in_the_future')
need(now < end, 'period_is_over')
need([d['valid_from_ns'], d['expires_ns'], d['owner_ruling']] == [r.OPEN, r.OPEN, dict(path=r.OPEN, sha256=r.OPEN)], 'fields_not_open')
ns = int(start.timestamp()) * 10 ** 9
d.update(valid_from_ns=ns, expires_ns=ns + HOURS * 3600 * 10 ** 9, owner_ruling=dict(path=str(signed[0].parent / ruling.name), sha256=H(ruling)))
need(r.OPEN.encode() not in wire(d), 'still_open')
with open(out, 'xb') as f:
    f.write(wire(d))
print('from', m[1], 'to', end.strftime('%Y-%m-%d %H:%M'), 'UTC+08:00 | %.1f hours left |' % ((end - now).total_seconds() / 3600), d['valid_from_ns'], d['expires_ns'])
print('ruling', d['owner_ruling'])
print('release', H(out), 'from the candidate', H(source))
for line in text.splitlines():
    if re.search('小时|批|UTC|hour', line):
        print('TO BE READ BY A PERSON:', line.strip())
