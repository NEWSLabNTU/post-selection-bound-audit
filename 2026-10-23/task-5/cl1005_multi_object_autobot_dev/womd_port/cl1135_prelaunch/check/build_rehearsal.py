"""Rehearsal copies of the launcher and the release maker: the formal bytes with only literal lines replaced.
Writes stage/ (what is deployed) and records/DIFF_*.txt.  Every replacement must hit exactly once."""
import base64
import difflib
import hashlib
import io
import json
import os
import tarfile

W = '/home/thsxw/cl131/cl1005_multiobj/womd'
R = W + '/cl1135/reh'
SHA = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
rd = lambda p: open(p, 'rb').read().replace(b'\r\n', b'\n')  # noqa: E731
os.makedirs('stage')
files = {n: rd('code/' + n) for n in ('preflight_b.py', 'launch_formal.sh', 'make_release.py', 'shared_log_start.py', 'shared_log_end.py')}
src = rd('../results/v4/cfg_v4/config_standin.json')
assert SHA(src).startswith('e1616983'), SHA(src)
c = json.loads(src)
c.update(access_log=R + '/formal/ACCESS_LOG_WOMD_MULTI.jsonl', test={'forward_scenes': 60})
files['config_reh.json'] = (json.dumps(c, indent=1, sort_keys=True, ensure_ascii=False) + '\n').encode()
cs = SHA(files['config_reh.json'])


def variant(src, dst, rep):
    t = files[src].decode()
    for old, new in rep:
        assert t.count(old) == 1, (src, old, t.count(old))
        t = t.replace(old, new)
    files[dst] = t.encode()
    d = ''.join(difflib.unified_diff(files[src].decode().splitlines(True), t.splitlines(True), src, dst, n=0))
    open('records/DIFF_%s.txt' % dst, 'x', encoding='utf-8', newline='\n').write(d)


lit = [('MODE=real\n', 'MODE=standin\n'), ('CONFIG=%s/cfg_v4/config_real.json\n' % W, 'CONFIG=%s/cl1135/config_reh.json\n' % W),
       ('CONFIG_SHA=071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77\n', 'CONFIG_SHA=%s\n' % cs), ('HOLD=%s/formal\n' % W, 'HOLD=%s/formal\n' % R),
       ('ACCESS_LOG=%s/formal/' % W, 'ACCESS_LOG=%s/formal/' % R), ('EV=%s/formal_launch\n' % W, 'EV=%s/formal_launch\n' % R), ('SESSION=wmo_formal_cl1135\n', 'SESSION=wmo_reh_cl1135\n')]
variant('launch_formal.sh', 'launch_rehearsal.sh', lit)
variant('launch_rehearsal.sh', 'launch_rehearsal_high_gate.sh', [('MIN_FREE_MIB=8192\n', 'MIN_FREE_MIB=40000\n')])
variant('make_release.py', 'make_release_rehearsal.py', [("CONFIG = '%s/cfg_v4/config_real.json'" % W, "CONFIG = '%s/cl1135/config_reh.json'" % W),
                                                         ("RUN_ROOT = '%s/formal/root'" % W, "RUN_ROOT = '%s/formal/root'" % R), ("OUT = '%s/formal_release/RELEASE.json'" % W, "OUT = '%s/formal_release/RELEASE.json'" % R)])
files['check_release.py'] = rd('check/check_release.py')
files['chain_cl1135.sh'] = rd('remote/chain_cl1135.sh')
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w') as t:
    for n in sorted(files):
        open('stage/' + n, 'xb').write(files[n])
        i = tarfile.TarInfo(n); i.size = len(files[n]); i.mode = 0o600
        t.addfile(i, io.BytesIO(files[n]))
open('stage/deploy_cl1135.tar', 'xb').write(buf.getvalue())
s = rd('remote/c_deploy.template.sh').decode().replace('__TARSHA__', SHA(buf.getvalue())).replace('__B64__', base64.b64encode(buf.getvalue()).decode())
open('remote/c_deploy.sh', 'x', encoding='utf-8', newline='\n').write(s)
for n in sorted(files) + ['deploy_cl1135.tar']:
    print(SHA(open('stage/' + n, 'rb').read()), n)
