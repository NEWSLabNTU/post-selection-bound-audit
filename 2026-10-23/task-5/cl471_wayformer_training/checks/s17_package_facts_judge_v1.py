"""Judge of the saved output of checks/s17_package_facts_142_v1.sh.  Expectations are fixed here, before the probe is sent; pins are read
from the package's own scripts, none is typed.  It compares each fact a package script or the entry depends on; it does not run a package script.
usage: python -B checks/s17_package_facts_judge_v1.py RAW_RECORD"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
t = (H / sys.argv[1]).read_text(encoding='utf-8', errors='replace').replace('\r', '')
stop = (H / 'remote/stop_v3_1_r2.sh').read_text(encoding='utf-8')
daemon = (H / 'remote/formal_daemon_v3_2.py').read_text(encoding='utf-8')
W, T = '/home/thsxw/wf_train', '/tmp3/thsxw_wf'
ACC = 'acceptance_train-s02-batch-0001-wayformer-full-a2.json'
count = [0]
bad = []


def check(name, ok, seen):
    count[0] += 1
    print('%s %s | observed %s' % ('OK  ' if ok else 'DIFF', name, str(seen)[:700]))
    if not ok:
        bad.append(name)


def lines(head):
    return [l[len(head) + 1:] for l in t.split('\n') if l.startswith(head + ' ')]


check('1 the probe ran to its end', '\nEND_PACKAGE_FACTS' in t, '')
gpu = {}
for l in lines('GPU'):
    p = [x.strip() for x in l.split(',')]
    if len(p) >= 4:
        gpu[p[0]] = p[1:]
cards = dict((m.group(2), (m.group(1), m.group(3))) for m in
             re.finditer(r"'uuid': '([^']+)', 'bus': '([^']+)', 'index': '[01]',\s*'parent': '([^']+)'", daemon))
check('2 the daemon names two cards', len(cards) == 2, cards)
for bus, idx in (('00000001:01:00.0', '1'), ('00000000:01:00.0', '0')):
    uuid, parent = cards.get(bus, ('', ''))
    got = gpu.get(idx, ['', ''])
    check('3.%s parent uuid and bus of gpu %s' % (idx, idx), got[0] == parent and got[1].upper() == bus.upper(), got)
    check('4.%s the uuid the daemon passes is listed' % idx, bool(uuid) and any(uuid in d for d in lines('DEVICE')), uuid)
check('5 no compute process', 'COMPUTE []' in t, lines('COMPUTE'))
check('6 exactly one daemon v3.1', bool(re.search(r'^DAEMON \[\d+\]$', t, re.M)), lines('DAEMON'))
env = dict(l.split(' ', 1) for l in lines('ENV'))
for k in ('CUBLAS_WORKSPACE_CONFIG', 'CUDA_DEVICE_ORDER', 'CUDA_VISIBLE_DEVICES', 'PYTHONHASHSEED', 'PYTHONPATH'):
    check('7 %s unset for the entry launcher to set' % k, env.get(k) == 'unset', env.get(k))
names = {}
for l in lines('NAME'):
    d, n = l.split(' ', 1)
    names.setdefault(d, []).append(n)
acc = [n for n in names.get(W + '/frozen', []) if n.startswith('acceptance_')]
check('8 old_untouched: the only acceptance file', acc == [ACC], acc)
formal = [(d, n) for d in names for n in names[d] if d.split('/')[-1] in ('configs', 'control', 'logs') and 'formal-s' in n]
check('9 old_untouched: no formal names', not formal and all('LISTED %s/%s' % (W, d) in t for d in ('configs', 'control', 'logs')), formal)
f20 = [n for n in names.get(W + '/frozen', []) if 'f20' in n]
check('10 old_untouched: nothing f20', not f20, f20)
m = re.search(r'^TASKDIR (\S+) \d+ (\d+) directory tmp3_dev=(\d+)$', t, re.M)
check('11 top_ok', bool(m) and m.group(1) == 'thsxw' and m.group(2) == m.group(3), lines('TASKDIR'))
for p in (T + '/formal_v3_2', T + '/formal_logs/formal_daemon_v3_2.log', T + '/train', T + '/repack/markers/HOLD_CL522.released',
          T + '/repack/lzf/SHA256SUMS_LZF.txt', T + '/repack/lzf/SHA256SUMS_LZF.txt.part'):
    check('12 absent %s' % p, 'ABSENT %s\n' % p in t, '')
check('13 no staging directory', 'STAGING_COUNT 0\n' in t, lines('STAGING_COUNT'))
check('14 old_log_clean: start line', [int(x) > 0 for x in lines('OLDLOG_START')] == [True], lines('OLDLOG_START'))
check('15 old_log_clean: forbidden lines', lines('OLDLOG_FORBIDDEN') == ['0'], lines('OLDLOG_FORBIDDEN'))
last = ''.join(lines('OLDLOG_LAST'))
check('16 last_line_waiting', last.endswith(' conditions A(lzf sums)=False B(gate1)=True') or ' loop error OSError(28, ' in last, last)
ok = sorted(x[:-3] for x in lines('MARKER') if x.endswith('.ok'))
ver = sorted(x[:-9] for x in lines('XFER') if x.endswith('.verified'))
dirs = sorted(lines('LZFDIR'))
check('17 hold present', 'MARKER HOLD_CL522.running\n' in t, '')
check('18 every .ok is a transferred batch with a directory', set(ok) <= set(ver) and set(ok) <= set(dirs), (len(ok), len(ver), len(dirs)))
check('19 every lzf directory is a transferred batch', set(dirs) <= set(ver), sorted(set(dirs) - set(ver)))
batch = [re.match(r'^train-s02-batch-(\d{4})-wayformer-full(-a\d+)?$', p) for p in ver]
check('20 product names, each batch once', all(batch) and len({b.group(1) for b in batch if b}) == len(ver), len(ver))
check('21 no FAILED marker', not [x for x in lines('MARKER') if '.FAILED' in x], '')
files = dict((l.split()[1], l.split()[0]) for l in lines('FILE'))
pins = re.findall(r'^([0-9a-f]{64})  (/home/thsxw/wf_train/\S+)$', stop, re.M)
wrong = [p for h, p in pins if files.get(p) != h]
check('22 code_pins, all of them', len(pins) == 21 and not wrong, (len(pins), wrong))
pin = dict(re.findall(r'^(STATE_SHA|ACC_SHA|REPACK_SHA)=([0-9a-f]{64})$', stop, re.M))
check('23 state', files.get(W + '/daemon_state.json') == pin['STATE_SHA'], '')
check('24 acceptance 0001', files.get(W + '/frozen/' + ACC) == pin['ACC_SHA'], '')
new = re.findall(r'^([0-9a-f]{64})  (GATES_PASSED\.json|configs/\S+|refs/\S+|daemon_state\.json)$', stop, re.M)
wrong = [p for h, p in new if files.get(W + '/' + p) != h]
check('25 the five files migrate copies', len(new) == 5 and not wrong, (len(new), wrong))
check('26 repack daemon bytes', [x.split()[0] for x in lines('REPACK')] == [pin['REPACK_SHA']], '')
check('27 the saved 0001 digest', [x.split()[0] for x in lines('BEFORE_0001')] == [pin['ACC_SHA']], lines('BEFORE_0001'))
avail = dict(l.split() for l in lines('AVAIL'))
base, per = [int(re.search(r'^%s=(\d+)$' % k, stop, re.M).group(1)) for k in ('TMP3_BASE', 'TMP3_PER_BATCH')]
need = base + max(20 - len(ok), 0) * per
check('28 space_ok', int(avail.get('/tmp3', 0)) >= need, (avail.get('/tmp3'), need))
print('PACKAGE_FACTS items=%d differences=%d %s' % (count[0], len(bad), bad))
sys.exit(1 if bad else 0)
