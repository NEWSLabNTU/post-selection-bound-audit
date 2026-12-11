"""CL471 supplement 06: generate the candidates that go with v3.1 (supersedes s06_make_start_v1.py, never run); nothing is sent anywhere.

remote/deploy_start_v3_1.sh   from the v2 template: pins read from records/s06_facts_142_v1.txt and cross-checked with the local copies;
                              the three payload files are embedded as hex.
remote/watch_launch_v4_1.sh   v4 with the daemon's file name and log path, and a truthful header (3 lines; no other behaviour change).
checks/s06_test_watcher_v1.sh supplement 05's 16 branch tests, pointed at v4.1 (one line).
All exclusive creates.
"""
import difflib
import hashlib
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent


def sha(rel):
    return hashlib.sha256((H / rel).read_bytes()).hexdigest()


def once(text, old, new):
    assert text.count(old) == 1, (old, text.count(old))
    return text.replace(old, new)


facts = (H / 'records/s06_facts_142_v1.txt').read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
block = facts.split('### shas\n', 1)[1].split('### state\n', 1)[0].strip().split('\n')
pins = {}
for line in block:
    m = re.match(r'^([0-9a-f]{64})  (\S+)$', line)
    assert m, line
    pins[m.group(2)] = m.group(1)
assert len(pins) == 20
local = {'tools/make_frozen.py': 'remote/make_frozen.py', 'tools/make_config.py': 'remote/make_config.py'}
local.update({'entry/' + p.name: 'entry/' + p.name for p in (H / 'entry').glob('*.py')})
assert len(local) == 15
for remote, rel in local.items():
    assert pins[remote] == sha(rel), remote
checker = (H / 'remote/launch_preconditions_v1.py').read_text(encoding='utf-8')
for name in ('GATES_PASSED.json', 'configs/gate2b_s1_pin.json'):
    assert "('%s', '%s')" % (name, pins[name]) in checker, name
acc_name = 'acceptance_train-s02-batch-0001-wayformer-full-a2.json'
acceptance = 'frozen/' + acc_name
before = (H / 'records/s05_live_after_v1.txt').read_text(encoding='utf-8', errors='replace')
assert '%s  /home/thsxw/wf_train/%s' % (pins[acceptance], acceptance) in before

payload = {'DAEMON': ('remote/formal_daemon_v3_1.py', 'tools/formal_daemon_v3_1.py', '6582177450b32e594d5060389fce508f3c8d8f7f110e8e184cbc1d28eae7305f'),
           'CHECKER': ('remote/launch_preconditions_v1.py', 'tools/launch_preconditions_v1.py', 'bc5105365f8ade8e05abdd55576a9b4d905faf7dea6f4d1eb502789193e0d901'),
           'REF': ('ref241/configs/formal-s20261007-v1.json', 'refs/autobot_formal-s20261007-v1.json', '4e2cc2363f3483132830b1ac4e94c13fe574d757d9beec197b04af2106160a3f')}
start = (H / 'checks/deploy_start_v3_1_v2.template.sh').read_bytes().decode('utf-8')
start = once(start, '@PINNED@', '\n'.join('%s  %s' % (pins[p], p) for p in pins))
start = once(start, '@ACCEPTANCE_NAME@', acc_name)
assert start.count('@ACCEPTANCE@') == 2
start = start.replace('@ACCEPTANCE@', acceptance)
placed = []
for tag, (rel, target, want) in payload.items():
    data = (H / rel).read_bytes()
    assert hashlib.sha256(data).hexdigest() == want, rel
    hexed = data.hex()
    start = once(start, '@HEX_%s@' % tag, '\n'.join(hexed[i:i + 120] for i in range(0, len(hexed), 120)))
    placed.append('%s  %s' % (want, target))
start = once(start, '@PLACED@', '\n'.join(placed))
assert not re.search(r'@[A-Z_]+@', start) and '\r' not in start
# the guards of remote/ssh142.py, so that the approved file is one that the wrapper accepts
assert not re.search(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|docker|podman)\b", start)
assert not re.search(r"\brm\s", start)

assert sha('remote/watch_launch_v4.sh') == '651040d50d36be1c0ff926e0129f045be4e1b2f31848f18b5bdb18c281a7836b'
old = (H / 'remote/watch_launch_v4.sh').read_bytes().decode('utf-8')
watch = once(old, '[t]ools/formal_daemon_v3[.]py', '[t]ools/formal_daemon_v3_1[.]py')
watch = once(watch, '/home/thsxw/wf_train/logs/formal_daemon_v3.log', '/tmp3/thsxw_wf/formal_logs/formal_daemon_v3_1.log')
watch = once(watch, '# CL471 local watcher v4 (supplement 05):', '# CL471 local watcher v4.1 (supplement 06; supersedes v4 651040d5, which cannot see formal_daemon_v3_1):')
watch = once(watch, '# usage: watch_launch_v4.sh ', '# usage: watch_launch_v4_1.sh ')
d = list(difflib.unified_diff(old.split('\n'), watch.split('\n'), lineterm='', n=0))
assert sum(l.startswith('+') for l in d[2:]) == 3 and sum(l.startswith('-') for l in d[2:]) == 3
test = (H / 'checks/s05_test_watcher_v1.sh').read_bytes().decode('utf-8')
test = once(test, 'W="$H/remote/watch_launch_v4.sh"', 'W="$H/remote/watch_launch_v4_1.sh"')

# the literals that must agree: the daemon's LOGS, the start script's directory, the watcher's log
daemon = (H / payload['DAEMON'][0]).read_text(encoding='utf-8')
logs = re.search(r"^LOGS = '([^']+)'", daemon, re.M).group(1)
out = re.search(r"^OUT = '([^']+)'", daemon, re.M).group(1)
t = re.search(r'^T=(\S+)$', start, re.M).group(1)
assert logs == t + '/formal_logs' and '  LOGS=$T/formal_logs\n' in start
assert not (logs + '/').startswith(out + '/') and not (out + '/').startswith(logs + '/')
assert logs + '/formal_daemon_v3_1.log' in watch and logs.startswith('/tmp3/')

for rel, text in (('remote/deploy_start_v3_1.sh', start), ('remote/watch_launch_v4_1.sh', watch), ('checks/s06_test_watcher_v1.sh', test)):
    with open(H / rel, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('GENERATED %s %s' % (hashlib.sha256(text.encode('utf-8')).hexdigest(), rel))
print('LITERALS_AGREE LOGS=%s OUT=%s' % (logs, out))
print('\n'.join(d))
