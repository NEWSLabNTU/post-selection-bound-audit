"""One logged read-only call of s89_partition for one partition; output in records/review_pos_SEED_METHOD_A/ (new dir).

usage: fetch_partition.py SEED METHOD A      seed 20261008, or 20261006 to rehearse on stored wave-1 results
No comparison here.  Exit 1 on an incomplete call; no retry.
"""
import hashlib
import pathlib
import re
import subprocess
import sys

OK = {'N1': '0123', 'N1b': '0123', 'N2': '01'}
if len(sys.argv) != 4 or sys.argv[1] not in ('20261006', '20261008') or sys.argv[2] not in OK or sys.argv[3] not in tuple(OK[sys.argv[2]]):
    sys.exit('usage')
seed, method, a = sys.argv[1:]
W = pathlib.Path(__file__).resolve().parent.parent
D = W / 'records' / ('review_pos_%s_%s_%s' % (seed, method, a))
D.mkdir()
body = (W / 'resume01' / 's89_partition.template.sh').read_bytes()
print('template sha256', hashlib.sha256(body).hexdigest())
for k, v in (('@SEED@', seed), ('@METHOD@', method), ('@A@', a), ('@GATES@', 'gates' if seed == '20261008' else 'gates_wave1')):
    body = body.replace(k.encode(), v.encode())
with open(D / 'REQUEST.sh', 'xb') as f:
    f.write(body)
print('instance sha256', hashlib.sha256(body).hexdigest(), flush=True)
p = subprocess.run([sys.executable, str(W / 'ssh' / 'run_ssh.py'), str(D / 'REQUEST.sh'), '--timeout', '300'],
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
with open(D / 'RAW.txt', 'xb') as f:
    f.write(p.stdout)
text = p.stdout.decode('utf-8', 'replace').replace('\r', '')
print('raw sha256', hashlib.sha256(p.stdout).hexdigest())
for line in text.split('\n'):
    if re.match(r'\[ssh_log\]|REFUSED|NOW |=== end', line):
        print(line)
sys.exit(0 if re.search(r'^\[ssh_log\] #\d+ host=\S+ rc=0$', text, re.M) and '=== end' in text else 1)
