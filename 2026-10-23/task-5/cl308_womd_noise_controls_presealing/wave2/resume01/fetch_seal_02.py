"""One logged read-only call of s91_seal_accept_02 for one seed; output in records/review_seal_SEED_<local time>/ (new dir).

Supersedes fetch_seal.py (kept unchanged); the only change is the template name (s91_seal_accept_02.template.sh).
For seed 20261008: run only after a watcher reading shows chain_ended (CHAIN_ENDED.json present), not on the acceptance
rc alone: the launcher writes that record up to one 30 s interval after the chain exits (review finding F1).

usage: fetch_seal.py SEED      seed 20261008, or 20261007 to rehearse on the stored wave-1 seal (archived copies)
No comparison here.  Exit 1 on an incomplete call; no retry (exit 4 / 7 / a dropped connection = state unknown).
"""
import datetime
import hashlib
import pathlib
import re
import subprocess
import sys

if len(sys.argv) != 2 or sys.argv[1] not in ('20261007', '20261008'):
    sys.exit('usage')
seed = sys.argv[1]
W = pathlib.Path(__file__).resolve().parent.parent
D = W / 'records' / ('review_seal_%s_%s' % (seed, datetime.datetime.now().strftime('%Y%m%d_%H%M%S')))
D.mkdir()
body = (W / 'resume01' / 's91_seal_accept_02.template.sh').read_bytes()
print('template sha256', hashlib.sha256(body).hexdigest())
for k, v in (('@SEED@', seed), ('@G@', 'gates' if seed == '20261008' else 'gates_wave1')):
    body = body.replace(k.encode(), v.encode())
if b'@' in body.replace(b'"$@"', b''):
    sys.exit('STOP: unfilled placeholder')
with open(D / 'REQUEST.sh', 'xb') as f:
    f.write(body)
print('instance sha256', hashlib.sha256(body).hexdigest(), flush=True)
p = subprocess.run([sys.executable, str(W / 'ssh' / 'run_ssh.py'), str(D / 'REQUEST.sh'), '--timeout', '600'],
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
with open(D / 'RAW.txt', 'xb') as f:
    f.write(p.stdout)
text = p.stdout.decode('utf-8', 'replace').replace('\r', '')
print('dir', D.name)
print('raw sha256', hashlib.sha256(p.stdout).hexdigest())
for line in text.split('\n'):
    if re.match(r'\[ssh_log\]|REFUSED|NOW |=== end', line):
        print(line)
sys.exit(0 if re.search(r'^\[ssh_log\] #\d+ host=\S+ rc=0$', text, re.M) and '=== end' in text else 1)
