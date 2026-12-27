"""How many times each window of each ledger is opened by the label-free pass and by the read of one seed, on the 25-window set, and what that is
in GB for the real ledgers (sizes of the ledgers as measured on disk, GB: F 55.02, C 55.03; O and O_CERT 2.54 each, computed).
Usage: passes41.py <parts.json> <base folder of the set> <new folder>"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

Q = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import issue41

H = lambda b: hashlib.sha256(b).hexdigest()
parts, base, here = json.loads(Path(sys.argv[1]).read_bytes()), Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
here.mkdir(mode=0o700)
hook = Path(__file__).with_name('passes_hook41.py')
release, sha = issue41.issue(here / 'issue', Q / 'code', parts, root=str(here / 'root'), run='passes', rehearsal=dict(root=str(base), files='disk', module=dict(path=str(hook), sha256=H(hook.read_bytes())),
    args=dict(faults={}, generated='none', note=str(here / 'opened.txt'), count=str(here / 'count.jsonl'), hooks41=str(Q / 'rehearsal/hooks41.py'))))
rc = subprocess.run([sys.executable, '-B', '-s', str(Q / 'code/parent41.py'), str(release), sha, 'all'], stdout=subprocess.DEVNULL).returncode
print('exit', rc)
size = dict(F=55.02, C=55.03, O=2.54, O_CERT=2.54)
for line in (here / 'count.jsonl').read_text().splitlines():
    x = json.loads(line)
    n = {k: v / parts['counts'][0] for k, v in x['opened'].items() if k in size}
    if n:
        print(x['step'], 'times each window is opened', {k: round(v, 2) for k, v in sorted(n.items())}, '| real ledgers GB', round(sum(size[k] * v for k, v in n.items())), '| all', x['opened'])
sys.exit(rc)
