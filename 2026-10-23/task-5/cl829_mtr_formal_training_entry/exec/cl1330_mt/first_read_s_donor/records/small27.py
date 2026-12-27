"""Four small things of edit 19: the brake for the disk, the question about free memory before the three label-free passes, what the label-free pass says
when the three quantities per window cannot be taken, and that a passing refusal of memory starts nothing.
Usage: small27.py <folder with code/ and rehearsal/> <parts.json> <rehearsal root>"""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path
from types import SimpleNamespace as NS

Q, W, bad = Path(sys.argv[1]).resolve(), Path(sys.argv[3]).resolve(), 0
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import common41
import issue41
import ledger41
import parent41
from store41 import Refused
H, J = lambda b: hashlib.sha256(b).hexdigest(), lambda p: json.loads(Path(p).read_bytes())
k = 1
while (W / ('small27_%02d' % k)).exists():
    k += 1
here = W / ('small27_%02d' % k)
here.mkdir(mode=0o700)


def check(name, got, want):
    global bad
    bad += got != want
    print('ok  ' if got == want else 'FAIL', name, '\n       observed', got, '\n       expected', want, flush=True)


data = os.urandom(4_000_000)
(here / 'four_mb').write_bytes(data)


def seconds():
    f, t = ledger41.Files(), time.perf_counter()
    assert f.get(here / 'four_mb', H(data)) == data
    return time.perf_counter() - t, f.seconds


pace = here / 'pace'
os.environ.pop('FIRST_READ_PACE', None)
check('no name of a pace file: no pause', seconds()[0] < .4, True)
os.environ['FIRST_READ_PACE'] = str(pace)
check('the file is not there: no pause', seconds()[0] < .4, True)
for text, low, high in (('8', .5, .9), ('4', 1., 1.4), ('0', 0, .4), ('-3', 0, .4), ('fast', 0, .4), ('nan', 0, .4)):
    pace.write_text(text)
    s, alone = seconds()
    check('pace %s MB/s, 4 MB: seconds of the call within %s to %s, the reading itself measured without the pause' % (text, low, high), (low <= s <= high, alone < .3), (True, True))
check('the steps get the name', parent41.environment().get('FIRST_READ_PACE'), str(pace))
del os.environ['FIRST_READ_PACE']
check('and none where there is none', 'FIRST_READ_PACE' in parent41.environment(), False)

r = NS(path=lambda kind, s: here / ('%s_%s' % (kind, s)))
started, parent41.start, parent41.finish = [], lambda r, name, *a: started.append(name), lambda r, x: 0
right = common41.available_gb
for mode, gb, there, want in (('real', 21.9, (), ('memory', 0)), ('real', 22.1, (), ('started', 3)), ('real', 16.1, (20261006,), ('started', 2)), ('real', 15.9, (20261006,), ('memory', 0)), ('made-up', 1., (), ('started', 3))):
    common41.available_gb = lambda: gb
    for s in common41.SEEDS:
        if r.path('PRELABEL', s).exists():
            r.path('PRELABEL', s).rename(here / ('was_%d_%d' % (s, len(list(here.iterdir())))))
        if s in there:
            r.path('PRELABEL', s).write_bytes(b'')
    started.clear()
    try:
        parent41.step(r, NS(mode=mode), 'prelabel', ())
        word = 'started'
    except Refused as e:
        word = str(e)
    check('%s, %.1f GB free, %d receipts there' % (mode, gb, len(there)), (word, len(started)), want)
common41.available_gb = right

hooks = Q / 'rehearsal/hooks41.py'
release, sha = issue41.issue(here / 'issue', Q / 'code', J(sys.argv[2]), root=str(here / 'root'), run='small', rehearsal=dict(
    root=str(W), files='disk', module=dict(path=str(hooks), sha256=H(hooks.read_bytes())), args=dict(faults={'prelabel_20261006': ['undecided']}, generated='none', note=str(here / 'opened_labels.txt'))))
rc = subprocess.run([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(release), sha, 'prelabel'], capture_output=True).returncode
admin = here / 'root/admin'
said = [json.loads(sorted(admin.glob('prelabel_%d_*.out' % s))[-1].read_bytes().splitlines()[-1]) for s in common41.SEEDS]
check('the three quantities of 06 cannot be taken: the pass goes on, receipt and last line name it', (rc, [J(admin / ('PRELABEL_%d.json' % s))['unrecorded'] for s in common41.SEEDS], [x['unrecorded'] for x in said]),
      (0, [{'F_decision': 'ValueError', 'F_decision_2': 'ValueError'}, {}, {}], [{'F_decision': 'ValueError', 'F_decision_2': 'ValueError'}, {}, {}]))
print('failed=%d' % bad)
sys.exit(bad > 0)
