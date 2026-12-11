"""CL536: build package r2 from the r1 sources by asserted replacements (reason first: checks/s13_package_r2.reason.txt).
Local only.  All exclusive creates.  Each output gets a diff against its r1 file; pins are read from records and files, as in r1."""
import difflib
import hashlib
import importlib.util
import json
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
W = '/home/thsxw/wf_train'


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def get(rel):
    text = (H / rel).read_bytes().decode('utf-8')
    return text.replace('\r\n', '\n') if rel.startswith('records/') else text


def once(text, old, new):
    assert text.count(old) == 1, (old, text.count(old))
    return text.replace(old, new)


def save(rel, text, before=None):
    assert '\r' not in text, rel
    if rel in ('checks/s13_switch_common_v2.sh', 'checks/s13_release_v2.template.sh'):
        assert get(rel) == text, rel
        print('IDENTICAL %s %s' % (digest(text), rel))
        return
    with open(H / rel, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('GENERATED %s %s' % (digest(text), rel))
    if before:
        d = difflib.unified_diff(get(before).splitlines(), text.splitlines(), before, rel, lineterm='', n=0)
        with open(H / ('records/s13_r1_r2_%s.diff' % pathlib.PurePosixPath(rel).name), 'x', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(d) + '\n')


def edit(rel, pairs):
    text = get(rel)
    for a, b in pairs:
        text = once(text, a, b)
    return text


# ---- 1. common part
common = edit('checks/s11_switch_common_v1.sh', [
    ("# ---- common part (checks/s11_switch_common_v1.sh)", "# ---- common part (checks/s13_switch_common_v2.sh)"),
    ("no_daemon() {\n",
     "roots() {  # pattern -> our matching processes whose parent is not itself a match, one per line; \"error\" if that cannot be read\n"
     "  local pids rc p pp\n"
     "  pids=$(pgrep -u thsxw -f \"$1\")\n"
     "  rc=$?\n"
     "  if [ \"$rc\" -gt 1 ]; then echo error; return; fi\n"
     "  pids=\" $(echo $pids) \"\n"
     "  for p in $pids; do\n"
     "    pp=$(awk '{print $4}' \"/proc/$p/stat\" 2> /dev/null)\n"
     "    if [ -z \"$pp\" ]; then continue; fi  # gone since it was listed (a short-lived child)\n"
     "    case \"$pids\" in\n"
     "      *\" $pp \"*) ;;\n"
     "      *) echo \"$p\" ;;\n"
     "    esac\n"
     "  done\n"
     "}\n\n"
     "no_daemon() {\n"),
    ("  local n\n  PID=\n"
     "  n=$(nprocs '[f]ormal_daemon[^ ]*[.]py')\n"
     "  [ \"$n\" = 1 ] || { fail \"formal daemon processes: $n\"; return 1; }\n"
     "  PID=$(pgrep -u thsxw -f '[f]ormal_daemon[^ ]*[.]py')\n",
     "  local n list\n  PID=\n"
     "  list=$(roots '[f]ormal_daemon[^ ]*[.]py')\n"
     "  if [ \"$list\" = error ]; then fail \"cannot count formal daemons\"; return 1; fi\n"
     "  n=$(printf '%s' \"$list\" | grep -c .)\n"
     "  [ \"$n\" = 1 ] || { fail \"formal daemon processes: $n\"; return 1; }\n"
     "  PID=$list\n"),
])
save('checks/s13_switch_common_v2.sh', common)

# ---- 2. release
counts = {re.search(r'batch-(\d{4})', r['root_id']).group(1): r['h_count']
          for r in json.loads(get('ref241/configs/formal-s20261007-v1.json'))['fields']['train_roots']['value']}
assert hashlib.sha256((H / 'ref241/configs/formal-s20261007-v1.json').read_bytes()).hexdigest() == '4e2cc2363f3483132830b1ac4e94c13fe574d757d9beec197b04af2106160a3f'
assert sorted(counts) == ['%04d' % i for i in range(1, 21)] and sum(counts.values()) == 705832
cases = ''.join('    %s) echo %d ;;\n' % (b, counts[b]) for b in sorted(counts))
release = edit('checks/s11_release.template.sh', [
    ("checks/s11_release.template.sh and checks/s11_switch_common_v1.sh.", "checks/s13_release_v2.template.sh and checks/s13_switch_common_v2.sh."),
    ("remote/release_hold_v1.sh", "remote/release_hold_r2.sh"),
    ("repack_ok() {\n  local n p\n",
     "autobot_count() {  # batch -> its record count in AutoBot's formal config (4e2cc236...)\n"
     "  case \"$1\" in\n" + cases +
     "    *) echo none ;;\n"
     "  esac\n"
     "}\n\n"
     "repack_ok() {\n  local n p\n"),
    ("  n=$(nprocs '[r]epack_daemon[.]sh')\n"
     "  [ \"$n\" = 1 ] || { fail \"repack daemon processes (a job counts too): $n\"; return 1; }\n"
     "  p=$(pgrep -u thsxw -f '[r]epack_daemon[.]sh')\n",
     "  p=$(roots '[r]epack_daemon[.]sh')\n"
     "  if [ \"$p\" = error ]; then fail \"cannot count repack daemons\"; return 1; fi\n"
     "  n=$(printf '%s' \"$p\" | grep -c .)\n"
     "  [ \"$n\" = 1 ] || { fail \"repack daemons: $n\"; return 1; }\n"),
    ("  local oks ver dirs batches want p f\n", "  local oks ver dirs batches want p f b c\n"),
    ("    grep -q '\"differences\": 0' \"$MK/$p.ok\" || { fail \"$p.ok does not say 0 differences\"; return 1; }\n",
     "    grep -qE '^VERIFY .*\"differences\": 0[,}]' \"$MK/$p.ok\" || { fail \"$p.ok does not say 0 differences\"; return 1; }\n"
     "    b=${p#train-s02-batch-}\n"
     "    b=${b:0:4}\n"
     "    c=$(autobot_count \"$b\")\n"
     "    grep -qE \"^VERIFY .*\\\"groups_compared\\\": $c[,}]\" \"$MK/$p.ok\" || { fail \"$p.ok does not verify AutoBot's $c records\"; return 1; }\n"
     "    grep -qF \"\\\"dst\\\": \\\"$L/$p/0.h5\\\"\" \"$MK/$p.ok\" || { fail \"$p.ok names another repack destination\"; return 1; }\n"
     "    c=$(cat \"$XM/$p.verified\") || { fail \"cannot read $p.verified\"; return 1; }\n"
     "    [[ $c =~ ^[0-9a-f]{64}$ ]] || { fail \"$p.verified is not a receipt digest\"; return 1; }\n"),
    ("  repack_ok || refuse \"$WHY\"\n  markers_ok || refuse \"$WHY\"\n", "  markers_ok || refuse \"$WHY\"\n  repack_ok || refuse \"$WHY\"\n"),
])
save('checks/s13_release_v2.template.sh', release)

# ---- 3. values, as in r1
facts = get('records/s09_facts_142_1.txt')
live = {p: s for s, p in re.findall(r'^([0-9a-f]{64})  (/\S+)$', facts, re.M)}
code = {p: s for p, s in live.items() if p.startswith(W + '/')}
assert len(code) == 17
fetched = {p: s for s, p in re.findall(r'^SAME ([0-9a-f]{64}) (\S+)$', get('records/s11_unpack_1.txt'), re.M)}
COPIES = ('daemon_state.json', 'GATES_PASSED.json', 'configs/gate2b_s1_pin.json', 'configs/approved_env_exceptions_142.json',
          'refs/autobot_formal-s20261007-v1.json')
new_pins = {rel: fetched['%s/%s' % (W, rel)] for rel in COPIES}
code.update(('%s/%s' % (W, rel), s) for rel, s in new_pins.items() if rel != 'daemon_state.json')
daemon, config = get('remote/formal_daemon_v3_2.py'), get('remote/make_config_v2.py')
assert digest(daemon) == '07ed3b73cab807b3278c335d6d7e6cc467b44ac19bd271086a19b91dd1dd1053'
assert digest(config) == '94cedeed9367797690e9d2229a6557b01ef206c84c6d36580781066b73ed977c'
new_pins['tools/formal_daemon_v3_2.py'], new_pins['tools/make_config_v2.py'] = digest(daemon), digest(config)
watch = get('remote/watch_launch_v4_1.sh')
ACC = 'acceptance_train-s02-batch-0001-wayformer-full-a2.json'
values = {
    'HOLD_SHA': re.search(r'^hold sha ([0-9a-f]{64})\s*$', get('records/s11_hold_look_1.txt'), re.M).group(1),
    'STATE_SHA': new_pins['daemon_state.json'],
    'ACC_NAME': ACC,
    'ACC_SHA': fetched['%s/frozen/%s' % (W, ACC)],
    'REPACK_SHA': live['/tmp3/thsxw_wf/cl471/code/repack_daemon.sh'],
    'TMP3_BASE': re.search(r'^TMP3_BASE=(\d+)', watch, re.M).group(1),
    'TMP3_PER_BATCH': re.search(r'^TMP3_PER_BATCH=(\d+)', watch, re.M).group(1),
    'PINS_CODE': '\n'.join('%s  %s' % (code[p], p) for p in sorted(code)),
    'PINS_NEW': '\n'.join('%s  %s' % (new_pins[p], p) for p in sorted(new_pins)),
}
filled = common.rstrip('\n')
for k, v in values.items():
    filled = once(filled, '@%s@' % k, v)
for tag, r1, r2 in (('migrate', 'migrate_v3_2.sh', 'migrate_v3_2_r2.sh'), ('stop', 'stop_v3_1.sh', 'stop_v3_1_r2.sh'),
                    ('start', 'start_v3_2.sh', 'start_v3_2_r2.sh'), ('switch_check', 'switch_check_v3_2.sh', 'switch_check_v3_2_r2.sh'),
                    ('release', 'release_hold_v1.sh', 'release_hold_r2.sh')):
    if tag == 'release':
        text = release
    else:
        text = edit('checks/s11_%s.template.sh' % tag,
                    [('and checks/s11_switch_common_v1.sh.', 'and checks/s13_switch_common_v2.sh.')])
        text = text.replace('checks/s11_make_package_v1.py', 'checks/s13_make_package_r2b.py')
        text = text.replace('--script remote/%s ' % r1, '--script remote/%s ' % r2)
    text = text.replace('checks/s11_make_package_v1.py', 'checks/s13_make_package_r2b.py')
    text = once(text, '@COMMON@', filled)
    if tag == 'migrate':
        for k, payload in (('HEX_DAEMON', daemon), ('HEX_CONFIG', config)):
            h = payload.encode('utf-8').hex()
            text = once(text, '@%s@' % k, '\n'.join(h[i:i + 120] for i in range(0, len(h), 120)))
    assert not re.search(r'@[A-Z0-9_]+@', text), r2
    assert '--script remote/%s ' % r2 in text, r2
    save('remote/' + r2, text, 'remote/' + r1)

# ---- 4. pilot2 stop
pilot = edit('remote/stop_pilot2_monitor_v1.sh', [
    ('--script remote/stop_pilot2_monitor_v1.sh ', '--script remote/stop_pilot2_monitor_v2.sh '),
    ("main() {\n  set -u -o pipefail -C\n",
     "roots() {  # pattern -> matches whose parent is not itself a match (the loop's short-lived subshells share its command line)\n"
     "  local pids p pp\n"
     "  pids=\" $(echo $(pgrep -u thsxw -f \"$1\")) \"\n"
     "  for p in $pids; do\n"
     "    pp=$(awk '{print $4}' \"/proc/$p/stat\" 2> /dev/null)\n"
     "    if [ -z \"$pp\" ]; then continue; fi\n"
     "    case \"$pids\" in\n"
     "      *\" $pp \"*) ;;\n"
     "      *) echo \"$p\" ;;\n"
     "    esac\n"
     "  done\n"
     "}\n\n"
     "main() {\n  set -u -o pipefail -C\n"),
    ("  [ \"$(pgrep -u thsxw -f '[p]ilot2/code/run_dual[.]sh' | sort -n | tr '\\n' ' ')\" = \"$MAIN_PID $LOOP_PID \" ] || refuse \"not exactly the two recorded pids\"\n",
     "  [ \"$(roots '[p]ilot2/code/run_dual[.]sh')\" = \"$MAIN_PID\" ] && test -d \"/proc/$LOOP_PID\" || refuse \"not exactly the recorded script and its loop\"\n"),
])
save('remote/stop_pilot2_monitor_v2.sh', pilot, 'remote/stop_pilot2_monitor_v1.sh')

# ---- 5. watcher
probe = edit('remote/watch_probe_v5.py', [
    ('the remote half of watcher v5:', 'the remote half of watcher v5.1:'),
    ("def argv(pid):\n",
     "def roots(found):\n"
     "    \"\"\"Those whose parent is not itself among them: a forked child keeps its parent's command line.\"\"\"\n"
     "    out = []\n"
     "    for p in found:\n"
     "        try:\n"
     "            with open('/proc/%d/stat' % p) as f:\n"
     "                parent = int(f.read().rsplit(')', 1)[1].split()[1])\n"
     "        except OSError:\n"
     "            continue  # gone since it was listed\n"
     "        if parent not in found:\n"
     "            out.append(p)\n"
     "    return out\n"
     "\n\n"
     "def argv(pid):\n"),
    ("    formal = pids('[f]ormal_daemon[^ ]*[.]py')\n", "    formal = roots(pids('[f]ormal_daemon[^ ]*[.]py'))\n"),
    ("    d['repack'] = len([p for p in pids('[r]epack_daemon[.]sh') if argv(p) == ['bash', T + '/cl471/code/repack_daemon.sh']])\n"
     "    d['trainers'] = len(pids('[t]rain_entry[.]py'))\n",
     "    repack = pids('[r]epack_daemon[.]sh')\n"
     "    d['repack'] = len([p for p in roots(repack) if argv(p) == ['bash', T + '/cl471/code/repack_daemon.sh']])\n"
     "    d['repack_processes'] = len(repack)\n"
     "    training = pids('[t]rain_entry[.]py')\n"
     "    d['trainers'] = len(roots(training))\n"
     "    d['trainer_processes'] = len(training)\n"),
    ("    marks = names(MK)\n",
     "    d['nonfinite'] = len([x for x in status.splitlines() if 'loss finite: False' in x]) if status else 0\n\n"
     "    marks = names(MK)\n"),
])
save('remote/watch_probe_v5_1.py', probe, 'remote/watch_probe_v5.py')
watcher = edit('remote/watch_v5.py', [
    ('local watcher v5 for', 'local watcher v5.1 for'),
    ('  python -B -u remote/watch_v5.py ', '  python -B -u remote/watch_v5_1.py '),
    ('checks/s11_watch_alarm_v2.py turns', 'checks/s13_watch_alarm_v2_1.py turns'),
    ("(HERE / 'watch_probe_v5.py')", "(HERE / 'watch_probe_v5_1.py')"),
])
save('remote/watch_v5_1.py', watcher, 'remote/watch_v5.py')
alarm = edit('checks/s11_watch_alarm_v2.py', [
    ('usage: python -B -u checks/s11_watch_alarm_v2.py ', 'usage: python -B -u checks/s13_watch_alarm_v2_1.py '),
    ("over watcher v5's log", "over watcher v5.1's log"),
    ('Not seen: a hung training (no new steps), a non-finite loss except through the status lines,',
     'Not seen: a hung training (no new steps), a non-finite loss between two status lines (10 epochs),'),
    ("    if d['sums'] and not (prev and prev['sums']):\n",
     "    if d['nonfinite'] > (prev['nonfinite'] if prev else 0):\n"
     "        out.add('loss_not_finite')\n"
     "    if d['sums'] and not (prev and prev['sums']):\n"),
])
save('checks/s13_watch_alarm_v2_1.py', alarm, 'checks/s11_watch_alarm_v2.py')
print('PINS code=%d new_root=%d' % (len(code), len(new_pins)))
