"""Fills the templates and writes stage/.  Nothing is run.  records/DIFF_*.txt list every line by which variants differ."""
import difflib
import hashlib
import json
import os

W = '/home/thsxw/cl131/cl1005_multiobj/womd'
D = W + '/cl1135/s05'
H = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
rd = lambda p: open(p, 'rb').read().replace(b'\r\n', b'\n')  # noqa: E731
os.makedirs('stage')
F = {}


def fill(t, kv):
    for k, v in kv.items():
        assert t.count('@@%s@@' % k) == 1, k
        t = t.replace('@@%s@@' % k, v)
    assert '@@' not in t
    return t


def diff(a, b):
    open('records/DIFF_%s__%s.txt' % (a, b), 'x', encoding='utf-8', newline='\n').write(''.join(difflib.unified_diff(F[a].decode().splitlines(True), F[b].decode().splitlines(True), a, b, n=0)))


def variant(src, dst, pairs):
    t = F[src].decode()
    for a, b in pairs:
        assert t.count(a) == 1, (dst, a, t.count(a))
        t = t.replace(a, b)
    F[dst] = t.encode()
    diff(src, dst)


for n in sorted(os.listdir('src')):
    if not n.endswith('.in'):
        F[n] = rd('src/' + n)
F['wmo_start_common.sh'] = fill(rd('src/wmo_start_common.sh.in').decode(), {'EVID_SHA': H(F['wmo_evidence.py'])}).encode()
F['NOT_A_RULING.txt'] = b'rehearsal with synthetic labels: this is not a ruling and releases nothing\n'
F['env_fails.sh'] = b'return 7\n'

# configs: the stand-in config with the access log of each run folder and the stand-in switches
base = json.loads(rd('../../results/v4/cfg_v4/config_standin.json'))
assert H(rd('../../results/v4/cfg_v4/config_standin.json')).startswith('e1616983')


def config(name, folder, test):
    c = dict(base, access_log='%s/%s/formal/ACCESS_LOG_WOMD_MULTI.jsonl' % (D, folder), test=test)
    F[name] = (json.dumps(c, indent=1, sort_keys=True, ensure_ascii=False) + '\n').encode()


config('config_reh.json', 'reh', {'forward_scenes': 60})
config('config_term.json', 't_term', {'forward_scenes': 60})
config('config_stop.json', 't_stop', {'forward_scenes': 60, 'fail_at': 'inputs'})
config('config_stop2.json', 't_stop2', {'forward_scenes': 60, 'fail_at': 'start_line_written'})

real = '071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77'
t, cs = rd('src/caller.sh.in').decode(), H(F['wmo_start_common.sh'])
F['call_formal.sh'] = fill(t, {'MODE': 'real', 'CONFIG': W + '/cfg_v4/config_real.json', 'CONFIG_SHA': real, 'RUN_DIR': W + '/formal', 'COMMON_SHA': cs}).encode()
F['call_rehearsal.sh'] = fill(t, {'MODE': 'standin', 'CONFIG': D + '/config_reh.json', 'CONFIG_SHA': H(F['config_reh.json']), 'RUN_DIR': D + '/reh/formal', 'COMMON_SHA': cs}).encode()
diff('call_formal.sh', 'call_rehearsal.sh')
run = lambda x: ('RUN_DIR=%s/reh/formal\n' % D, 'RUN_DIR=%s/%s/formal\n' % (D, x))  # noqa: E731
env = '. %s/v4/env.sh ||' % W
wrong = ('CONFIG_SHA=%s\n' % H(F['config_reh.json']), 'CONFIG_SHA=%s\n' % real)          # the label process leaves at once, before it makes a folder
cfg = lambda n: [('CONFIG=%s/config_reh.json\n' % D, 'CONFIG=%s/%s\n' % (D, n)), ('CONFIG_SHA=%s\n' % H(F['config_reh.json']), 'CONFIG_SHA=%s\n' % H(F[n]))]  # noqa: E731
host = lambda r, h: ('wmo_begin "$@"\n', 'T_READ=%d; T_HOLD=%d; . %s/t_host.sh; wmo_begin "$@"\n' % (r, h, D))  # noqa: E731
noisy = ('python -B wmo_label.py --mode', '/usr/bin/python3 -B %s/noisy.py --mode' % D)
variant('call_rehearsal.sh', 'call_t_env_fails.sh', [run('t_env_fails'), (env, '. %s/env_fails.sh ||' % D)])
variant('call_rehearsal.sh', 'call_t_env_absent.sh', [run('t_env_absent'), (env, '. %s/env_absent.sh ||' % D)])
variant('call_rehearsal.sh', 'call_t_common.sh', [(cs, cs[:-1] + ('0' if cs[-1] != '0' else '1'))])
variant('call_rehearsal.sh', 'call_t_config.sh', [run('t_config'), wrong])
variant('call_rehearsal.sh', 'call_t_p6.sh', [run('t_p6'), wrong])
variant('call_rehearsal.sh', 'call_t_tmux.sh', [run('t_tmux'), wrong, ('wmo_begin "$@"\n', 'tmux() { return 1; }; wmo_begin "$@"\n')])
variant('call_rehearsal.sh', 'call_t_stop.sh', [run('t_stop')] + cfg('config_stop.json'))
variant('call_rehearsal.sh', 'call_t_stop2.sh', [run('t_stop2')] + cfg('config_stop2.json'))
variant('call_rehearsal.sh', 'call_t_term.sh', [run('t_term'), host(15, 60)] + cfg('config_term.json'))
variant('call_rehearsal.sh', 'call_t_block_r3.sh', [run('t_block_r3'), host(0, 40), noisy])
# P-7: an evidence program that fails after its first file, with the common file that names it
variant('wmo_evidence.py', 'wmo_evidence_fails.py', [('    lines, whole = rows(log)\n    if lines is None:\n', "    raise RuntimeError('injected: fails after the first file')\n    lines, whole = rows(log)\n    if lines is None:\n")])
variant('wmo_start_common.sh', 'wmo_start_common_fails.sh', [('EVID=%s/wmo_evidence.py\n' % D, 'EVID=%s/wmo_evidence_fails.py\n' % D), (H(F['wmo_evidence.py']), H(F['wmo_evidence_fails.py']))])
variant('call_rehearsal.sh', 'call_t_evfail.sh', [run('t_evfail'), wrong, ('COMMON=%s/wmo_start_common.sh\n' % D, 'COMMON=%s/wmo_start_common_fails.sh\n' % D), (cs, H(F['wmo_start_common_fails.sh']))])
# P-5, the same case on the second version: its caller with another run folder, the same terminal host and the same noisy program
F['r2_call_rehearsal.sh'] = rd('../s01/stage_r2/call_rehearsal.sh')
assert H(F['r2_call_rehearsal.sh']) == '6264d87d6b2f624bf8669c50058362e8360895b53faa5d4ead2bba305d98e6d6'
variant('r2_call_rehearsal.sh', 'call_t_block_r2.sh', [('RUN_DIR=%s/cl1135/s02/reh/formal\n' % W, 'RUN_DIR=%s/t_block_r2/formal\n' % D), host(0, 40), noisy])
del F['r2_call_rehearsal.sh']
# release maker and log script for the rehearsal
place = [("CONFIG = '%s/cfg_v4/config_real.json'" % W, "CONFIG = '%s/config_reh.json'" % D), ("RUN_ROOT = '%s/formal/root'" % W, "RUN_ROOT = '%s/reh/formal/root'" % D),
         ("OUT = '%s/formal_release/RELEASE.json'" % W, "OUT = '%s/reh/formal_release/RELEASE.json'" % D)]
variant('make_release.py', 'make_release_unfilled.py', place)
variant('make_release.py', 'make_release_rehearsal.py', place + [("RULING_SHA256 = 'NOT_APPROVED_YET'", "RULING_SHA256 = '%s'" % H(F['NOT_A_RULING.txt']))])
variant('shared_log.py', 'shared_log_rehearsal.py', [("MODE = 'real'\n", "MODE = 'standin'\n"), ("RUN_ROOT = '%s/formal/root'\n" % W, "RUN_ROOT = '%s/reh/formal/root'\n" % D), ("CONFIG_SHA256 = '%s'\n" % real, "CONFIG_SHA256 = '%s'\n" % H(F['config_reh.json']))])
for n in ('make_release.py', 'fill_ruling_sha.py', 'verify_release.py'):
    assert F[n] == rd('../s01/stage_r2/' + n), n
for n in sorted(F):
    with open('stage/' + n, 'xb') as f:
        f.write(F[n])
    print(H(F[n]), n)
