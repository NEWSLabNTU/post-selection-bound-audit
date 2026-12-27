"""Fills the templates and writes stage/.  Nothing is run.  records/DIFF_*.txt list every line by which variants differ."""
import difflib, hashlib, json, os
W = '/home/thsxw/cl131/cl1005_multiobj/womd'
D = W + '/cl1135/s01'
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


def variant(src, dst, pairs):
    t = F[src].decode()
    for a, b in pairs:
        assert t.count(a) == 1, (dst, a, t.count(a))
        t = t.replace(a, b)
    F[dst] = t.encode()
    diff(src, dst)


def diff(a, b):
    open('records/DIFF_%s__%s.txt' % (a, b), 'x', encoding='utf-8', newline='\n').write(''.join(difflib.unified_diff(F[a].decode().splitlines(True), F[b].decode().splitlines(True), a, b, n=0)))


for n in ('wmo_evidence.py', 'verify_release.py', 'fill_ruling_sha.py', 'make_release.py', 'select_training_scenes.py', 'preflight_b_r3.py', 't_gate.sh', 't_evidence.sh', 'chain_s01.sh', 'check_release.py'):
    F[n] = rd('src/' + n)
F['wmo_start_common.sh'] = fill(rd('src/wmo_start_common.sh.in').decode(), {'EVID_SHA': H(F['wmo_evidence.py'])}).encode()
c = json.loads(rd('../../results/v4/cfg_v4/config_standin.json'))
assert H(rd('../../results/v4/cfg_v4/config_standin.json')).startswith('e1616983')
c.update(access_log=D + '/reh/formal/ACCESS_LOG_WOMD_MULTI.jsonl', test={'forward_scenes': 60})
F['config_reh.json'] = (json.dumps(c, indent=1, sort_keys=True, ensure_ascii=False) + '\n').encode()
real = '071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77'
t, cs = rd('src/caller.sh.in').decode(), H(F['wmo_start_common.sh'])
F['call_formal.sh'] = fill(t, {'MODE': 'real', 'CONFIG': W + '/cfg_v4/config_real.json', 'CONFIG_SHA': real, 'RUN_DIR': W + '/formal', 'COMMON_SHA': cs}).encode()
F['call_rehearsal.sh'] = fill(t, {'MODE': 'standin', 'CONFIG': D + '/config_reh.json', 'CONFIG_SHA': H(F['config_reh.json']), 'RUN_DIR': D + '/reh/formal', 'COMMON_SHA': cs}).encode()
diff('call_formal.sh', 'call_rehearsal.sh')
run = 'RUN_DIR=%s/reh/formal\n' % D
env = '. %s/v4/env.sh ||' % W
variant('call_rehearsal.sh', 'call_t_env_fails.sh', [(run, 'RUN_DIR=%s/t_env_fails/formal\n' % D), (env, '. %s/env_fails.sh ||' % D)])
variant('call_rehearsal.sh', 'call_t_env_absent.sh', [(run, 'RUN_DIR=%s/t_env_absent/formal\n' % D), (env, '. %s/env_absent.sh ||' % D)])
variant('call_rehearsal.sh', 'call_t_common.sh', [(cs, cs[:-1] + ('0' if cs[-1] != '0' else '1'))])
variant('call_rehearsal.sh', 'call_t_config.sh', [(run, 'RUN_DIR=%s/t_config/formal\n' % D), ('CONFIG_SHA=%s\n' % H(F['config_reh.json']), 'CONFIG_SHA=%s\n' % real)])
F['env_fails.sh'] = b'return 7\n'
F['NOT_A_RULING.txt'] = b'rehearsal with synthetic labels: this is not a ruling and releases nothing\n'
place = [("CONFIG = '%s/cfg_v4/config_real.json'" % W, "CONFIG = '%s/config_reh.json'" % D), ("RUN_ROOT = '%s/formal/root'" % W, "RUN_ROOT = '%s/reh/formal/root'" % D),
         ("OUT = '%s/formal_release/RELEASE.json'" % W, "OUT = '%s/reh/formal_release/RELEASE.json'" % D)]
variant('make_release.py', 'make_release_unfilled.py', place)
variant('make_release.py', 'make_release_rehearsal.py', place + [("RULING_SHA256 = 'NOT_APPROVED_YET'", "RULING_SHA256 = '%s'" % H(F['NOT_A_RULING.txt']))])
F['shared_log.py'] = rd('src/shared_log.py')                             # runs on the PC
for n in sorted(F):
    open('stage/' + n, 'xb').write(F[n])
    print(H(F[n]), n)
