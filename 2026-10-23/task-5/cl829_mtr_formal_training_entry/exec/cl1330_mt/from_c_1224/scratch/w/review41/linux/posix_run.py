"""Review only: the whole entry with POSIX = True on stand-ins. Usage: posix_run.py <case>
  good      root in a 0700 folder, a spare root, F_product fails four times (stage and first finish()), so finish() runs twice
  run41     root in a folder made as rehearsal/run41.py makes it: here.mkdir()"""
import json, os, shutil, subprocess, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
READY = HERE.parents[1] / 'run41/v2/varied_ppp/parts.json'
code = HERE / 'code_posix'
if not code.exists():
    shutil.copytree(Q / 'code', code)
    p = code / 'store41.py'
    text = p.read_text('utf-8')
    assert text.count("POSIX = os.name == 'posix'") == 1
    p.write_text(text.replace("import json\nimport os\n", "import posix_standin\nimport json\nimport os\n", 1).replace("POSIX = os.name == 'posix'", 'POSIX = True'), 'utf-8', newline='\n')
    shutil.copy(HERE / 'posix_standin.py', code / 'posix_standin.py')
sys.path[:0] = [str(code)]
import release41, store41                                # the changed copy, before issue41 looks for it
sys.path.append(str(Q / 'rehearsal'))
import issue41, hashlib
case = sys.argv[1]
k = 1
while (HERE / ('%s_%02d' % (case, k))).exists():
    k += 1
here = HERE / ('%s_%02d' % (case, k))
here.mkdir() if case == 'run41' else here.mkdir(mode=0o700)
hooks = Q / 'rehearsal/hooks41.py'
parts = json.loads(READY.read_bytes())
spare = here / 'spare'
spare.mkdir(mode=0o700)
release, sha = issue41.issue(here / 'issue', code, parts, root=str(here / 'root'), run=case, spare_root=str(spare), rehearsal=dict(
    root=str(HERE.parents[1]), files='disk', module=dict(path=str(hooks), sha256=hashlib.sha256(hooks.read_bytes()).hexdigest()),
    args=dict(faults={'seed_20261006': ['write:F_product:4']} if case == 'good' else {}, generated='none', note=str(here / 'opened_labels.txt'))))
t = time.time()
r = subprocess.run([sys.executable, '-B', '-s', str(code / 'parent41.py'), str(release), sha, 'all'], capture_output=True)
print('exit', r.returncode, '%.0f s' % (time.time() - t))
print(r.stdout.decode()[-2500:], r.stderr.decode()[-1500:])
root = here / 'root'
if (root / 'admin').exists():
    for p in sorted(root.rglob('*')) + sorted(spare.rglob('*')):
        m = os.lstat(p).st_mode
        ok = m & 0o7777 == (0o700 if p.is_dir() else 0o600)
        if not ok:
            print('mode %o' % (m & 0o7777), p.relative_to(here))
    for p in (root / 'admin').glob('*.err'):
        if p.stat().st_size:
            print(p.name, p.read_text()[-800:])
    for p in sorted((root / 'admin').glob('HANDED_*.json')):
        x = json.loads(p.read_bytes())
        print(p.name, x['acceptance'], x['folders'], x['handed']['unrecorded'], x['peak_mb'])
    for p in sorted((root / 'admin').glob('EXIT_*.json')) + sorted((root / 'admin').glob('JOINT*.json')):
        x = json.loads(p.read_bytes())
        print(p.name, {k: x[k] for k in ('rc', 'peak_mb', 'acceptance', 'status') if k in x})
    print('labels opened', len((here / 'opened_labels.txt').read_text().splitlines()))
