"""Administrative check of the received status export (as admin_sum2.py d057aeec) (research 11, 2026-12-22). Prints digests only, never content.
Checks: the event folder and the numbered ssh_log folder hold exactly the expected files, all owner-only (owner_only.py);
sha256(statx.json) equals the accepted digest; b'STAT ' + statx.json + b'\\n' equals the logged stdout bytes and its
digest equals meta.json stdout_sha256; request.sh equals request.txt and the sent digest; stderr empty; meta rc 0.
usage (from T5): python -I -B cl1329_keyan11/dense_t1_sum/admin_stat.py <n> <accepted sha256>"""
import hashlib, importlib.util, json, sys
from pathlib import Path

T = Path(r'D:\Codex\2026-10-23\task-5')
HERE = T / 'cl1329_keyan11/dense_t1_sum'
EVENT = HERE / 'DenseTNT-CL1330-T1-a01-statx-r1'
n, accepted = int(sys.argv[1]), sys.argv[2]
LOGD = T / 'cl131_post_seed2_tools/phase_b/ssh_log' / ('%04d_10.4.42.241' % n)
sha = lambda b: hashlib.sha256(b).hexdigest()
src = (T / 'cl1330_keyan10/t1/exit_custody/owner_only.py').read_bytes()
assert sha(src) == '25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064'
spec = importlib.util.spec_from_file_location('acl_admin', T / 'cl1330_keyan10/t1/exit_custody/owner_only.py')
acl = importlib.util.module_from_spec(spec)
exec(compile(src, spec.origin, 'exec'), acl.__dict__)
rows = []


def line(name, observed, expected):
    rows.append((name, observed == expected, observed, expected))


ev = sorted(p.name for p in EVENT.iterdir())
lg = sorted(p.name for p in LOGD.iterdir())
line('event files', ev, ['request.sh', 'sent', 'statx.json'])
line('log files', lg, ['meta.json', 'request.txt', 'stderr.txt', 'stdout.txt'])
private = []
for p, folder in [(EVENT, True), (LOGD, True)] + [(EVENT / x, False) for x in ev] + [(LOGD / x, False) for x in lg]:
    try:
        acl.private(p, folder)
        private.append(True)
    except Exception:
        private.append(False)
line('owner-only ACL on 2 folders and %d files' % (len(ev) + len(lg)), all(private), True)
body = (EVENT / 'statx.json').read_bytes()
meta = json.loads((LOGD / 'meta.json').read_bytes())
req = (EVENT / 'request.sh').read_bytes()
line('sha256(statx.json)', sha(body), accepted)
line('stdout.txt equals STAT + statx.json + newline', (LOGD / 'stdout.txt').read_bytes() == b'STAT ' + body + b'\n', True)
line('meta stdout_sha256', meta['stdout_sha256'], sha(b'STAT ' + body + b'\n'))
line('meta rc', meta['rc'], 0)
line('stderr bytes', len((LOGD / 'stderr.txt').read_bytes()), 0)
line('request.sh equals request.txt', req == (LOGD / 'request.txt').read_bytes(), True)
line('sent equals sha256(request)', (EVENT / 'sent').read_bytes().decode('ascii'), sha(req))
line('meta request_sha256', meta['request_sha256'], sha(req))
line('meta n', meta['n'], n)
for name, ok, obs, exp in rows:
    print('%s | %s | observed %s | expected %s' % ('ok' if ok else 'MISMATCH', name, obs, exp))
print('times', meta['start'], meta['end'], '| request', sha(req), '| bytes', len(body))
print('RESULT: ' + ('PASS' if all(r[1] for r in rows) else 'FAIL'))
