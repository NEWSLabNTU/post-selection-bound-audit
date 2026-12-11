"""CL548 section 3, last item: quote the citing line and open only the file that line names; then prerequisite 1's two content questions on it.
Scope: the ruling record of this task and that one file, named by path here.  No listing, no search.
Same two patterns as checks/s15_prereq1_v1.py (items A and C there).  Expected, fixed here: 3 items, 0 different."""
import hashlib
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
CITING = H / 'RULINGS_2026-11-21_2026_wayformer_training_settings.md'
DIRECTORY = H.parent / 'cl443_wayformer_plan_v0_3' / 'out'  # named by CL548
OLD = re.compile(r'/home/thsxw/wf_train/(frozen|configs|control|logs|daemon_state)|wf_train/(frozen|configs|control)\b')
DIGEST = re.compile(r'binding_config_sha256\W{1,12}([0-9a-f]{64})')

bad = []


def item(name, ok, seen):
    print('%s %s | observed %s' % ('OK  ' if ok else 'DIFF', name, seen))
    if not ok:
        bad.append(name)


rows = [(n, l) for n, l in enumerate(CITING.read_text(encoding='utf-8').replace('\r', '').split('\n'), 1) if 'cl443' in l.lower()]
for n, l in rows:
    print('CITING %s:%d: %s' % (CITING.name, n, l))
named = [m for n, l in rows for m in re.findall(r'cl443[^\\`]*\\([^\\`:]+\.md)', l)]
item('the citing record names exactly one file', len(named) == 1, named)
path = DIRECTORY / named[0]
data = path.read_bytes()
text = data.decode('utf-8')
print('OPENED %s sha256=%s lines=%d' % (path, hashlib.sha256(data).hexdigest(), len(text.splitlines())))
old = [n for n, l in enumerate(text.splitlines(), 1) if OLD.search(l)]
item('the plan names no old write location', not old, old)
digests = [n for n, l in enumerate(text.splitlines(), 1) if DIGEST.search(l)]
item('the plan fixes no binding_config_sha256', not digests, digests)
print('PREREQ1_PLAN items=3 differences=%d' % len(bad))
raise SystemExit(1 if bad else 0)
