"""Save the drill's raw output and result from ssh_log call 1514; both digests must equal those computed on 241."""
import hashlib
import pathlib
import sys

D = pathlib.Path(__file__).resolve().parent.parent
raw = (D.parent.parent / 'cl131_post_seed2_tools/phase_b/ssh_log/1514_10.4.42.241/stdout.txt').read_bytes()
remote = {}
for line in raw.decode('utf-8').splitlines():
    parts = line.split('  ')
    if len(parts) == 2 and len(parts[0]) == 64:
        remote[parts[1].rsplit('/', 1)[-1]] = parts[0]
ok = True
out = {}
for name, tag in (('DRILL_OUTPUT.txt', b'RAW OUTPUT'), ('DRILL_RESULT.json', b'RESULT')):
    body = raw.split(b'=== ' + tag + b' BEGIN\n', 1)[1].split(b'=== ' + tag + b' END\n', 1)[0]
    same = hashlib.sha256(body).hexdigest() == remote.get(name)
    print('SAME' if same else 'DIFFERENT', name, remote.get(name))
    ok &= same
    out[name] = body
if not ok:
    sys.exit(1)
for name, body in out.items():
    with open(D / 'records' / ('LAUNCHER_' + name), 'xb') as f:
        f.write(body)
