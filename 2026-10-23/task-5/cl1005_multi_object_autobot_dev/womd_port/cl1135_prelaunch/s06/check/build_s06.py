"""Fills the templates and writes stage/ (as build_s05.py, without the cases that are not run again).  Nothing is run."""
import difflib
import hashlib
import json
import os

W = '/home/thsxw/cl131/cl1005_multiobj/womd'
D = W + '/cl1135/s06'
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


def diff(a, b, x, y, out):
    open('records/%s' % out, 'a', encoding='utf-8', newline='\n').write(''.join(difflib.unified_diff(x.decode().splitlines(True), y.decode().splitlines(True), a, b, n=0 if out == 'DIFF_VARIANTS.txt' else 2)))


def variant(src, dst, pairs):
    t = F[src].decode()
    for a, b in pairs:
        assert t.count(a) == 1, (dst, a, t.count(a))
        t = t.replace(a, b)
    F[dst] = t.encode()
    diff(src, dst, F[src], F[dst], 'DIFF_VARIANTS.txt')


for n in sorted(os.listdir('src')):
    if not n.endswith('.in'):
        F[n] = rd('src/' + n)
F['wmo_start_common.sh'] = fill(rd('src/wmo_start_common.sh.in').decode(), {'EVID_SHA': H(F['wmo_evidence.py'])}).encode()
F['NOT_A_RULING.txt'] = b'rehearsal with synthetic labels: this is not a ruling and releases nothing\n'
base = json.loads(rd('../../results/v4/cfg_v4/config_standin.json'))
assert H(rd('../../results/v4/cfg_v4/config_standin.json')).startswith('e1616983')
F['config_reh.json'] = (json.dumps(dict(base, access_log=D + '/reh/formal/ACCESS_LOG_WOMD_MULTI.jsonl', test={'forward_scenes': 60}), indent=1, sort_keys=True, ensure_ascii=False) + '\n').encode()
real = '071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77'
t, cs, rs = rd('src/caller.sh.in').decode(), H(F['wmo_start_common.sh']), H(F['config_reh.json'])
F['call_formal.sh'] = fill(t, {'MODE': 'real', 'CONFIG': W + '/cfg_v4/config_real.json', 'CONFIG_SHA': real, 'RUN_DIR': W + '/formal', 'COMMON_SHA': cs}).encode()
F['call_rehearsal.sh'] = fill(t, {'MODE': 'standin', 'CONFIG': D + '/config_reh.json', 'CONFIG_SHA': rs, 'RUN_DIR': D + '/reh/formal', 'COMMON_SHA': cs}).encode()
diff('call_formal.sh', 'call_rehearsal.sh', F['call_formal.sh'], F['call_rehearsal.sh'], 'DIFF_VARIANTS.txt')
run = lambda x: ('RUN_DIR=%s/reh/formal\n' % D, 'RUN_DIR=%s/%s/formal\n' % (D, x))  # noqa: E731
wrong = ('CONFIG_SHA=%s\n' % rs, 'CONFIG_SHA=%s\n' % real)                            # the label process leaves at once, before it makes a folder
variant('call_rehearsal.sh', 'call_reh_low.sh', [('wmo_begin "$@"\n', 'smi() { echo 100; }; wmo_begin "$@"\n')])
variant('call_rehearsal.sh', 'call_t_config.sh', [run('t_config'), wrong])
variant('call_rehearsal.sh', 'call_t_race1.sh', [run('t_race1'), wrong, ('wmo_before\n', 'wmo_before; sleep 8\n')])
variant('call_rehearsal.sh', 'call_t_race2.sh', [run('t_race2'), wrong, ('wmo_gate\n', 'wmo_gate; sleep 8\n')])
out2 = "OUT = '%s/reh/formal_release_2/RELEASE.json'" % D
place = [("CONFIG = '%s/cfg_v4/config_real.json'" % W, "CONFIG = '%s/config_reh.json'" % D), ("RUN_ROOT = '%s/formal/root'" % W, "RUN_ROOT = '%s/reh/formal/root'" % D),
         ("RULING_SHA256 = 'NOT_APPROVED_YET'", "RULING_SHA256 = '%s'" % H(F['NOT_A_RULING.txt']))]
out = "OUT = '%s/formal_release/RELEASE.json'" % W
variant('make_release.py', 'make_release_rehearsal.py', place + [(out, "OUT = '%s/reh/formal_release/RELEASE.json'" % D)])
variant('make_release.py', 'make_release_rehearsal_2.py', place + [(out, out2)])
variant('shared_log.py', 'shared_log_rehearsal.py', [("MODE = 'real'\n", "MODE = 'standin'\n"), ("RUN_ROOT = '%s/formal/root'\n" % W, "RUN_ROOT = '%s/reh/formal/root'\n" % D), ("CONFIG_SHA256 = '%s'\n" % real, "CONFIG_SHA256 = '%s'\n" % rs)])
for n in ('call_formal.sh', 'wmo_start_common.sh', 'wmo_evidence.py', 'shared_log.py', 'make_release.py', 'fill_ruling_sha.py', 'verify_release.py'):
    old = open('../s05/stage/' + n, 'rb').read()
    with open('records/DIFF_r3_r4.txt', 'a', encoding='utf-8', newline='\n') as f:
        f.write('==== %s\nr3 %s\nr4 %s%s\n' % (n, H(old), H(F[n]), '   (same bytes)' if old == F[n] else ''))
    diff('r3/' + n, 'r4/' + n, old, F[n], 'DIFF_r3_r4.txt')
for n in ('shared_log.py', 'make_release.py', 'fill_ruling_sha.py', 'verify_release.py'):
    assert F[n] == open('../s05/stage/' + n, 'rb').read(), n
for n in sorted(F):
    with open('stage/' + n, 'xb') as f:
        f.write(F[n])
    print(H(F[n]), n)
