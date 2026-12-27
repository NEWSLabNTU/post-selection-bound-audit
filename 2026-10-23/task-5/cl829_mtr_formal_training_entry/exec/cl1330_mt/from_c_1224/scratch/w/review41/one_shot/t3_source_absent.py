"""The label source cannot be opened: no byte of a label was read. And: the truth was read, the annotations cannot be opened."""
import copy
from kit import *
for label, what in (('the truth file is not where the release says', 'truth'), ('the truth is read, the annotation file is not where the release says', 'annotations')):
    print('==', label)
    here = new('absent')
    wrong = copy.deepcopy(parts)
    e = wrong['labels']['seeds']['20261006'][what]
    right = e['path']
    e['path'] = str(here / 'mount' / Path(right).name)
    path, sha = issue(here, parts=wrong)
    root = here / 'root'
    call(path, sha, 'check')
    prelabelled(path, sha)
    p = run41.entry(path, sha, 'all')
    until(root / 'admin/HOLD_20261006_01.json')
    h = J(root / 'admin/HOLD_20261006_01.json')
    print('     HOLD:', h['state'], '| fault', h['fault']['category'], h['fault']['where'][-2:], '| allowed', h['allowed'])
    (here / 'mount').mkdir()
    (here / 'mount' / Path(right).name).write_bytes(Path(right).read_bytes())
    print('     the file is there now; the person asks for the stage once more')
    order(root, '20261006', 1, 'stage')
    time.sleep(3)
    print('     process still waiting:', p.poll() is None, '| holds', [q.name for q in (root / 'admin').glob('HOLD*')])
    order(root, '20261006', 1, 'end')
    p.communicate()
    print('     exit of the entry', p.returncode)
    opened(here)
    call(path, sha, 'all')
