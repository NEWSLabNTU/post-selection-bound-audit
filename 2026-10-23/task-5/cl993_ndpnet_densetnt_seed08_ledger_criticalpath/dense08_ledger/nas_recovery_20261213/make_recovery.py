"""Writes the recovery files (new). Usage: <python> -B make_recovery.py
  real/       PREPARED, NOT DEPLOYED: configs and the two release scripts (deploy + start in tmux), to be run only after
              the original handoff ended with EXIT 1 ERROR and the coordinator released it.
  rehearsal/  deploy scripts that put the program and the stand-in drivers in rehearsal folders only."""
import base64, hashlib, json, re
from pathlib import Path
H = Path(__file__).resolve().parent; D = H.parent; G = D / 'server_waiter/gen'
B = '/home/thsxw/ndpnet_densetnt_dense_linux_20261202/dense08_handoff_20261212'
NASB = '/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203'
N = '/var/tmp/thsxw_dense08_root_20261211'; FINAL = 'dense08_handoff_r2_20261213'


def lf(p):
    return p.read_bytes().replace(b'\r\n', b'\n')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def js(o):
    return (json.dumps(o, indent=2) + '\n').encode()


h = json.loads((G / 'handoff118_real.json').read_text()); c = json.loads((G / 'chain133_real.json').read_text())
orig = dict(path=B + '/handoff118_08.py', sha256=sha(lf(D / 'server_waiter/handoff118_08.py')))
assert h['handoff_dir'] == c['handoff_dir'] and h['expected'] == c['expected']
rec = dict(log=B + '/recover_20261213/recover118_real.log', original_script=orig, original_log=h['log'], original_handoff_dir=h['handoff_dir'],
           source_weight=h['source_weight'], source_receipt=h['source_receipt'], expected=h['expected'], final_dir=NASB + '/' + FINAL,
           retry_s=60, cap='2026-12-14T11:30:00+08:00')
c2 = dict(c, name='recovery', log=N + '/server_waiter/chain133_recover.log', handoff_dir=rec['final_dir'])
assert sorted(k for k in c if c[k] != c2[k]) == ['handoff_dir', 'log', 'name'] and c.keys() == c2.keys()
f = json.loads((D / 'server_tmux_20261213/follow133_real_r2.json').read_text()); T = N + '/follow_tmux_20261213'
f2 = dict(f, chain_log=c2['log'], out_dir=T + '/readings_r2', log=T + '/follow133_recover.log')
tmpl = dict(expected=h['expected'], original_script=orig, nas_rehearsal_root=NASB + '/dense08_handoff_rehearsal_20261212/recover_01',
            real_weight_bytes=5907239, nas_real_parent=NASB, real_final_name=FINAL)


def deploy(folder, files, tail=()):
    s = ['nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader', 'set -eu', 'umask 077', 'mkdir -p "%s"' % folder, 'cd "%s"' % folder, 'echo "START $(date -Is)"']
    for n, b in files.items():
        s += ["if test -e '%s'; then echo 'REFUSED: %s exists'; exit 1; fi" % (n, n), "base64 -d > '.%s.new' <<'B64'" % n,
              *re.findall('.{1,100}', base64.b64encode(b).decode()), 'B64', "echo '%s  .%s.new' | sha256sum -c --quiet" % (sha(b), n), "mv -n '.%s.new' '%s'" % (n, n)]
    return ('\n'.join(s + ['sha256sum ' + ' '.join(files)] + list(tail)) + '\n').encode('ascii')


def tmux(session, cmd, log):
    return ['if tmux has-session -t %s 2>/dev/null; then echo "REFUSED: session exists"; exit 1; fi' % session, 'if test -e %s; then echo "REFUSED: log exists"; exit 1; fi' % log,
            'tmux new-session -d -s %s "%s"' % (session, cmd), 'sleep 6', 'tmux ls | grep -F %s || echo "session ended already"' % session, 'cut -c1-600 %s | head -12' % log, 'echo "END $(date -Is)"']


guard118 = ['# Guard: the original handoff must have ended with EXIT 1 ERROR (the program checks this again).',
            "tail -n 1 %s | grep -qE ' EXIT 1 ERROR$' || { echo 'REFUSED: the original handoff did not end with EXIT 1 ERROR'; exit 1; }" % h['log']]
rp, r133 = B + '/recover_20261213', N + '/server_waiter'
real118 = deploy(rp, {'recover118_08.py': lf(H / 'recover118_08.py'), 'recover118_real.json': js(rec)},
                 tmux('dense08_recover118', 'python3 -B %s/recover118_08.py %s/recover118_real.json' % (rp, rp), rec['log']))
real118 = ('\n'.join(real118.decode().split('\n')[:1] + guard118) + '\n').encode() + real118.split(b'\n', 1)[1]
real133 = deploy(r133, {'chain133_recover.json': js(c2)}, tmux('dense08_chain133_r2', 'python3 -B %s/chain133_08.py %s/chain133_recover.json' % (r133, r133), c2['log']))
follow133 = deploy(T, {'follow133_recover.json': js(f2)}, tmux('dense08_follow133_r2', 'python3 -B %s/follow133_08.py %s/follow133_recover.json' % (T, T), f2['log']))
reh118 = deploy(B + '/reh_recover_01', {'recover118_08.py': lf(H / 'recover118_08.py'), 'rehearse_recover118.py': lf(H / 'rehearse_recover118.py'), 'reh_template.json': js(tmpl)},
                ['python3 -B rehearse_recover118.py'])
reh133 = deploy(N + '/dryrun/recover_rehearsal_01', {'rehearse_recover133.py': lf(H / 'rehearse_recover133.py'), 'reh_template.json': js(tmpl)}, ['python3 -B rehearse_recover133.py'])
out = {'real/recover118_real.json': js(rec), 'real/chain133_recover.json': js(c2), 'real/follow133_recover.json': js(f2), 'real/release118_recover.sh': real118,
       'real/release133_recover.sh': real133, 'real/release133_follow_if_ended.sh': follow133, 'rehearsal/reh_template.json': js(tmpl),
       'rehearsal/rehearse118_01.sh': reh118, 'rehearsal/rehearse133_01.sh': reh133}
for n, b in out.items():
    p = H / n; p.parent.mkdir(exist_ok=True)
    with p.open('xb') as g:
        g.write(b)
man = ''.join('%s  %s\n' % (sha(b), n) for n, b in [(x, lf(H / x)) for x in ('recover118_08.py', 'rehearse_recover118.py', 'rehearse_recover133.py')] + list(out.items()))
with (H / 'MANIFEST_RECOVERY.txt').open('x', newline='\n') as g:
    g.write(man)
print(man, end='')
print('chain133_recover.json differs from chain133_real.json only in: handoff_dir, log, name')
