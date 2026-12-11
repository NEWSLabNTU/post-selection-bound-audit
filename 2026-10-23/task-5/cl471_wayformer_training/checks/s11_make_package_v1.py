"""CL528: generate the package.  Local only; nothing is sent.  All exclusive creates.

  remote/formal_daemon_v3_2.py   formal_daemon_v3_1.py with five changed lines and one added line (paths only)
  remote/make_config_v2.py       make_config.py with line 12 changed (FROZEN)
  records/s11_daemon_v3_1_v3_2.diff, records/s11_make_config_v1_v2.diff
  remote/{migrate_v3_2,stop_v3_1,start_v3_2,switch_check_v3_2,release_hold_v1}.sh   template + common part, pins filled in
Pins are read from records and files, not typed; the SHA of the two sources and of the send guard are asserted.
Every generated remote script, the pilot stop and the compare script are checked with the two regexes of remote/ssh142.py itself.
"""
import difflib
import hashlib
import importlib.util
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
W, R = '/home/thsxw/wf_train', '/tmp3/thsxw_wf/formal_v3_2'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def sha(rel):
    return digest((H / rel).read_bytes())


def once(text, old, new):
    assert text.count(old) == 1, (old, text.count(old))
    return text.replace(old, new)


def write(rel, text):
    with open(H / rel, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('GENERATED %s %s' % (digest(text.encode('utf-8')), rel))


def derive(src, dst, want, edits, diff, removed, added):
    assert sha(src) == want, src
    old = (H / src).read_bytes().decode('utf-8')
    assert '\r' not in old
    new = old
    for a, b in edits:
        new = once(new, a, b)
    d = list(difflib.unified_diff(old.splitlines(), new.splitlines(), src, dst, lineterm='', n=0))
    assert sum(l.startswith('-') for l in d[2:]) == removed and sum(l.startswith('+') for l in d[2:]) == added, d
    write(dst, new)
    write(diff, '\n'.join(d) + '\n')
    return new


daemon = derive('remote/formal_daemon_v3_1.py', 'remote/formal_daemon_v3_2.py', '6582177450b32e594d5060389fce508f3c8d8f7f110e8e184cbc1d28eae7305f', [
    ("W = '/home/thsxw/wf_train'\n",
     "W = '%s'  # CL528: everything the daemon writes or derives a path from\nCODE = '%s'  # CL528: code, only read\n" % (R, W)),
    ("W + '/tools/make_frozen.py', W + '/entry', W + '/frozen'", "CODE + '/tools/make_frozen.py', CODE + '/entry', W + '/frozen'"),
    ("W + '/tools/make_config.py'", "W + '/tools/make_config_v2.py'"),
    ("checker = W + '/tools/launch_preconditions_v1.py'", "checker = CODE + '/tools/launch_preconditions_v1.py'"),
    ("cwd=W + '/entry'", "cwd=CODE + '/entry'"),
], 'records/s11_daemon_v3_1_v3_2.diff', 5, 6)
config = derive('remote/make_config.py', 'remote/make_config_v2.py', '85eae8a7abc2e4210b0cd7109a498c28376a4dde4dd0c5aa369ccd12b8f177fe', [
    ("FROZEN = '/home/thsxw/wf_train/frozen'", "FROZEN = '%s/frozen'" % R),
], 'records/s11_make_config_v1_v2.diff', 1, 1)

facts = (H / 'records/s09_facts_142_1.txt').read_text(encoding='utf-8')
live = {p: s for s, p in re.findall(r'^([0-9a-f]{64})  (/\S+)$', facts, re.M)}
code = {p: s for p, s in live.items() if p.startswith(W + '/') and not p.endswith('formal_daemon_v3_1.py')}
assert len(code) == 16, sorted(code)  # make_frozen, make_config, checker, 13 entry files
code[W + '/tools/formal_daemon_v3_1.py'] = live[W + '/tools/formal_daemon_v3_1.py']
for p, s in code.items():
    name = p.rsplit('/', 1)[1]
    assert s == sha('entry/' + name if '/entry/' in p else 'remote/' + name), p
unpack = (H / 'records/s11_unpack_1.txt').read_text(encoding='utf-8')
fetched = {p: s for s, p in re.findall(r'^SAME ([0-9a-f]{64}) (\S+)$', unpack, re.M)}
COPIES = ('daemon_state.json', 'GATES_PASSED.json', 'configs/gate2b_s1_pin.json', 'configs/approved_env_exceptions_142.json',
          'refs/autobot_formal-s20261007-v1.json')
new_pins = {rel: fetched['%s/%s' % (W, rel)] for rel in COPIES}
code.update(('%s/%s' % (W, rel), s) for rel, s in new_pins.items() if rel != 'daemon_state.json')
new_pins['tools/formal_daemon_v3_2.py'] = digest(daemon.encode('utf-8'))
new_pins['tools/make_config_v2.py'] = digest(config.encode('utf-8'))

look = (H / 'records/s11_hold_look_1.txt').read_text(encoding='utf-8')
watch = (H / 'remote/watch_launch_v4_1.sh').read_text(encoding='utf-8')
ACC = 'acceptance_train-s02-batch-0001-wayformer-full-a2.json'
values = {
    'HOLD_SHA': re.search(r'^hold sha ([0-9a-f]{64})$', look, re.M).group(1),
    'STATE_SHA': new_pins['daemon_state.json'],
    'ACC_NAME': ACC,
    'ACC_SHA': fetched['%s/frozen/%s' % (W, ACC)],
    'REPACK_SHA': live['/tmp3/thsxw_wf/cl471/code/repack_daemon.sh'],
    'TMP3_BASE': re.search(r'^TMP3_BASE=(\d+)', watch, re.M).group(1),
    'TMP3_PER_BATCH': re.search(r'^TMP3_PER_BATCH=(\d+)', watch, re.M).group(1),
    'PINS_CODE': '\n'.join('%s  %s' % (code[p], p) for p in sorted(code)),
    'PINS_NEW': '\n'.join('%s  %s' % (new_pins[p], p) for p in sorted(new_pins)),
}
common = (H / 'checks/s11_switch_common_v1.sh').read_bytes().decode('utf-8').rstrip('\n')
for k, v in values.items():
    common = once(common, '@%s@' % k, v)

assert sha('remote/ssh142.py') == '03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d'
spec = importlib.util.spec_from_file_location('ssh142', H / 'remote/ssh142.py')
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)


def guard_ok(name, text, allow_term):
    checked = re.sub(r'kill -TERM "\$p"', '', text) if allow_term else text
    assert not guard.DENY.search(checked), (name, guard.DENY.search(checked).group(0))
    assert not guard.RM.findall(text), (name, guard.RM.findall(text))
    if allow_term:
        assert text.count('kill -TERM "$p"') == 1 and guard.DENY.search(text), name
    print('GUARD_OK %s deny=0 rm=0 allow_term_own=%s' % (name, allow_term))


out = {}
for tag, name in (('migrate', 'migrate_v3_2'), ('stop', 'stop_v3_1'), ('start', 'start_v3_2'), ('switch_check', 'switch_check_v3_2'),
                  ('release', 'release_hold_v1')):
    text = once((H / ('checks/s11_%s.template.sh' % tag)).read_bytes().decode('utf-8'), '@COMMON@', common)
    if tag == 'migrate':
        for k, payload in (('HEX_DAEMON', daemon), ('HEX_CONFIG', config)):
            h = payload.encode('utf-8').hex()
            text = once(text, '@%s@' % k, '\n'.join(h[i:i + 120] for i in range(0, len(h), 120)))
    assert not re.search(r'@[A-Z0-9_]+@', text) and '\r' not in text, name
    guard_ok(name, text, tag == 'stop')
    out['remote/%s.sh' % name] = text
for rel in ('remote/stop_pilot2_monitor_v1.sh', 'checks/s11_acceptance_compare_142_v3.sh'):
    text = (H / rel).read_bytes().decode('utf-8')
    assert '\r' not in text, rel
    guard_ok(rel, text, False)
for rel, text in out.items():
    write(rel, text)
print('PINS code=%d new_root=%d' % (len(code), len(new_pins)))
