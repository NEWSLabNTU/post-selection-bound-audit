"""The entry parent41.py ... prelabel with a label-free release, one child at a time: 07 and 08 are made first, so the entry has only 06 left.
Then the entry again: nothing is started. And with a 06 that asks for the label source: the entry ends with the exit of the child.
Usage: test_parent_one.py <tree> <varied_ppp> <new folder>"""
import json
import subprocess
import sys
from pathlib import Path

TREE, DATA, OUT = (Path(x).resolve() for x in sys.argv[1:4])
sys.argv = ['x']
sys.path[:0] = [str(TREE / 'rehearsal'), str(TREE / 'code')]
import free41
import issue41
import parent41

OUT.mkdir(mode=0o700)
for name, faults in (('good', []), ('asks', ['asks']), ('opens', ['opens'])):
    here = OUT / name
    here.mkdir(mode=0o700)
    release, pin = free41.issue(here, DATA, ['nothing'])
    doc = json.loads(release.read_bytes())
    doc['rehearsal']['args']['faults'] = {'prelabel_20261006': faults}
    release, pin = issue41.save(issue41.new(here / 'issue'), doc)
    r = parent41.prepare(parent41.c.release(str(release), pin), release)
    for s in (20261007, 20261008):
        p = subprocess.run([sys.executable, '-B', '-s', str(TREE / 'code/prelabel41.py'), str(release), pin, str(s)], capture_output=True, env=parent41.environment())
        free41.check('%s: %d alone' % (name, s), p.returncode, 0)
    rc, said = free41.entry(release, pin, 'prelabel')
    free41.check(name + ': the entry, 06 only', (rc, [x['state'] for x in said], r.path('PRELABEL', 20261006).exists()), ((11, ['started', 'ended'], False) if faults else (0, ['started', 'ended', 'complete'], True)))
    if not faults:
        rc, said = free41.entry(release, pin, 'prelabel')
        free41.check('good: the entry again', (rc, [x['state'] for x in said]), (0, ['already done', 'complete']))
print('checks=%d failed=%d' % (len(free41.LOG), free41.LOG.count(False)))
sys.exit(1 if free41.LOG.count(False) else 0)
