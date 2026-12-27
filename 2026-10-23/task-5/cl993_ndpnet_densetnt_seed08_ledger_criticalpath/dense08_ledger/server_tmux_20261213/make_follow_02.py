"""Writes follow133_real_r2.json, deploy133_follow_02.sh and MANIFEST_02.txt (new files) for the 133 follow-up. Usage: <python> -B make_follow_02.py"""
import base64, hashlib, json, re
from pathlib import Path
H = Path(__file__).resolve().parent; D = H.parent
N = '/var/tmp/thsxw_dense08_root_20261211'; T = N + '/follow_tmux_20261213'


def lf(p):
    return p.read_bytes().replace(b'\r\n', b'\n')


def sha(b):
    return hashlib.sha256(b).hexdigest()


chain = json.loads((D / 'server_waiter/gen/chain133_real.json').read_text())
read_raw = lf(D / 'scripts_r2/read08_root.sh')
assert sha(read_raw) == chain['read']['sha256'], 'the read script bound by the chain'
m = re.search(r"len\(set\(ids\)\) == (\d+) and prefix\[-1\] == (\d+)", read_raw.decode())
back = lf(D / 'scripts_r2/readback08_root.sh')
cfg = dict(seed=20261008, runtime_dir=chain['runtime_dir'], chain_log=chain['log'], out_dir=T + '/readings', log=T + '/follow133_real.log',
           read=dict(chain['read']), readback=dict(path=T + '/readback08_root.sh', sha256=sha(back)),
           read_args=['solo', '600'], final_read_args=['solo', '60'], windows=int(m.group(1)), rows=int(m.group(2)),
           check_s=60, wait_log_s=1800, first_readback_after_s=900, first_read_after_s=5400, read_every_s=3600, script_timeout_s=1200,
           cap_launch='2026-12-14T13:00:00+08:00')
files = {'follow133_08.py': lf(H / 'follow133_08.py'), 'rehearse_follow_02.py': lf(H / 'rehearse_follow_02.py'),
         'readback08_root.sh': back, 'follow133_real_r2.json': (json.dumps(cfg, indent=2) + '\n').encode()}
with open(H / 'follow133_real_r2.json', 'xb') as f:
    f.write(files['follow133_real_r2.json'])
s = ['nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader', '# Deploy the read-only follow-up (2026-12-13) to ' + T + '; made by make_follow_02.py.',
     '# An existing file must be byte-identical; nothing is overwritten or started.', 'set -eu', 'umask 077', 'T=' + T, 'mkdir -p "$T"', 'cd "$T"', 'echo "START $(date -Is)"']
for n, b in files.items():
    s += ["base64 -d > '.%s.new' <<'B64'" % n, *re.findall('.{1,100}', base64.b64encode(b).decode()), 'B64',
          "echo '%s  .%s.new' | sha256sum -c --quiet" % (sha(b), n),
          "if test -e '%s'; then cmp '%s' '.%s.new' && echo 'SAME %s'; else mv -n '.%s.new' '%s' && echo 'PLACED %s'; fi" % ((n,) * 7)]
s += ['sha256sum ' + ' '.join(files), 'sha256sum ' + chain['read']['path'], 'echo "END $(date -Is)"']
(H / 'deploy133_follow_02.sh').open('x', encoding='ascii', newline='\n').write('\n'.join(s) + '\n')
man = ''.join('%s  %s\n' % (sha(b), n) for n, b in files.items()) + '%s  deploy133_follow_02.sh\n' % sha((H / 'deploy133_follow_02.sh').read_bytes())
(H / 'MANIFEST_02.txt').open('x', newline='\n').write(man)
print(man, end=''); print(json.dumps(cfg, indent=1))
