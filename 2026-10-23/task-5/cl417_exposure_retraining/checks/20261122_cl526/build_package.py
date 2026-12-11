"""Step 4 (CL514 section 6.4, CL526 sections 2 and 4.2): build the M_Y start package from SHA-bound files.  Writes one new folder; sends nothing.

  watch_241_v4.py        v3 (4fa3c829) with the success-only gate; every edit is anchored on a line number and asserts the old line
  cpu_probe.py           what CL526 (a) records
  start_241_my_cl526.sh  the pinned M_Y start script (7ece89f9) plus step 6b and one changed record line; entry, payload and job unchanged
  SCRIPT_SHA256.json     the watcher's pins: both start-check scripts unchanged, the arm script new
  install_watch4_241.sh  the intended deployment, plain text: copies by SHA what 241 already holds and carries only what is new
  diffs and plain views

usage: python -I -B build_package.py NEW_OUT_DIR"""
import base64, difflib, importlib.util, json, os, re, shlex, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
spec = importlib.util.spec_from_file_location('cl417_lib', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cl417_lib.py'))
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)
out = sys.argv[1]
os.makedirs(out)
W4 = L.H + '/ctl/watch4'
W3 = L.H + '/ctl/watch3'
RB = L.H + '/rebuild_cl526_01'
BUS = '00000000_04_00.0'


def put(name, text):
    data = text.encode('utf-8')
    path = os.path.join(out, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'xb') as f:
        f.write(data)
    print('%s  %s' % (L.sha(data), name))
    return L.sha(data)


def expect(lines, n, part):
    if part not in lines[n - 1]:
        sys.exit('STOP: line %d is %r, expected to hold %r' % (n, lines[n - 1][:120], part))


# the success value, taken from the code
job = L.rd(L.C + 'launch/job_formal_local.py', L.JOB_SHA).decode('utf-8').split('\n')
entry = L.rd(L.T5 + 'cl117_port_entry/rev11/src/train_entry.py', L.entry_shas()['train_entry.py']).decode('utf-8').split('\n')
expect(job, 770, "TERMINAL_BY_RC = {0: 'finished', 12: 'controlled_stopped'}")
expect(job, 930, 'terminal = TERMINAL_BY_RC.get(rc)')
expect(job, 1005, "state = 'completed_' + ctx['result']['terminal_state']")
expect(entry, 878, "'finished'")

# ---------------------------------------------------------------- watcher v4
V3 = L.rd(L.C + 'launch/watch_241_v3.py', '4fa3c8299af0c74cd893be96c2b504538cd8339a3a7f7191d6cec1d2c85664b8').decode('utf-8')
v = V3.split('\n')
for n, part in ((1, '"""CL417 watcher v3'), (22, 'import hashlib, json, os, re, signal, subprocess, sys, time'), (30, "SCRIPTS = '/home/thsxw/cl417_exposure/ctl/watch3'"),
                (110, 'def terminal(ddir):'), (112, 'return json.load(open(p))'), (115, 'def step_rows(wd):'), (255, "print('dry v3:"), (257, "version='v3')"),
                (258, 'save()'), (260, "while not terminal('%s/mx_r2/code' % H):"), (273, "log(event='mx_ended'"), (274, "do_arm('my', exclude=lambda: set())")):
    expect(v, n, part)

DOC = '''"""CL417 watcher v4 (supplement 09 section 2; CL526): v3 with one change of behaviour: M_Y is started only when M_X's terminal record shows
successful completion, state 'completed_finished' (job_formal_local.py:1005, from :770 and :930; train_entry.py:878).  Any other state, an
unreadable or malformed record, or the M_X job gone without a record: write ALERT_mx_not_successful, hold M_Y, exit; nothing is launched.
SCRIPTS is watch4 because the M_Y arm's start script now carries CL526's two records; the two start-check scripts are v3's, same SHAs.
v3 description follows.
'''
GATE = '''MX_SUCCESS = 'completed_finished'  # job_formal_local.py:1005 'completed_' + terminal_state; :770 and :930 rc 0 -> 'finished'


def no_duplicate_keys(pairs):
    out = dict(pairs)
    if len(out) != len(pairs):
        raise ValueError('duplicate key')
    return out


def no_constant(name):
    raise ValueError('not JSON: %s' % name)


def mx_record():
    """(kind, why, record); kind is absent, success or hold.  v4: only a whole, well-formed successful record is success."""
    p = '%s/mx_r2/code/job/terminal.json' % H
    try:
        info = os.lstat(p)
    except FileNotFoundError:
        return 'absent', None, None
    except OSError as exc:
        return 'hold', 'terminal record unreadable: %r' % (exc,), None
    if not stat.S_ISREG(info.st_mode):
        return 'hold', 'terminal record is not a regular file', None
    try:
        with open(p, 'rb') as f:
            rec = json.loads(f.read().decode('utf-8'), object_pairs_hook=no_duplicate_keys, parse_constant=no_constant)
    except Exception as exc:
        return 'hold', 'terminal record unreadable or malformed: %s' % repr(exc)[:200], None
    if not isinstance(rec, dict) or not isinstance(rec.get('state'), str):
        return 'hold', 'terminal record malformed: no state', None
    if rec['state'] != MX_SUCCESS:
        return 'hold', 'M_X ended %r, not %r' % (rec['state'][:80], MX_SUCCESS), rec
    result = rec.get('result')
    if not isinstance(result, dict) or result.get('terminal_state') != 'finished':
        return 'hold', 'terminal record malformed: %s without result.terminal_state finished' % MX_SUCCESS, rec
    return 'success', None, rec


def mx_job_alive(pid):
    """v4: this account's process whose argv holds M_X's own job script path (a reused PID does not count)."""
    try:
        if os.stat('/proc/%d' % pid).st_uid != UID:
            return False
        argv = open('/proc/%d/cmdline' % pid, 'rb').read().split(b'\\0')
    except OSError:
        return False
    return ('%s/mx_r2/code/job_formal_local.py' % H).encode() in argv


def hold_mx(why, rec=None):
    """Alert file, M_Y held.  Nothing here launches or signals, also when one of the writes fails."""
    STATE['my'].update(phase='held', why=why, mx_terminal=rec)
    try:
        with open(os.path.join(W, 'ALERT_mx_not_successful'), 'x') as f:
            f.write(time.strftime('%Y-%m-%dT%H:%M:%S%z') + ' ' + why + chr(10))
    except Exception as exc:
        print('alert not written: %r; %s' % (exc, why), file=sys.stderr, flush=True)
    for write in (save, lambda: log(event='mx_not_successful', why=why)):
        try:
            write()
        except Exception as exc:
            print('record not written: %r; %s' % (exc, why), file=sys.stderr, flush=True)


'''
MAIN = '''    try:  # v4: M_Y only after M_X finished successfully; everything else holds
        save()
        mx_pid = int(open('%s/mx_r2/code/job/job.pid' % H).read().strip())
        while True:
            kind, why, rec = mx_record()
            if kind == 'success':
                break
            if kind == 'hold':
                hold_mx(why, rec)
                return
            STATE['my']['mx_checked'] = time.strftime('%Y-%m-%dT%H:%M:%S%z'); save()
            time.sleep(POLL_CARD_S)
            if not mx_job_alive(mx_pid) and mx_record()[0] == 'absent':  # supplement 08: the job must live while it has no end record
                hold_mx('M_X job %d gone without an end record' % mx_pid)
                return
    except Exception as exc:
        hold_mx('the gate failed: %s' % repr(exc)[:200])
        return
    STATE['my']['mx_terminal'] = rec; save()
    log(event='mx_ended', state=rec['state'])'''
new = list(v)
new[258 - 1:273] = MAIN.split('\n')
new[257 - 1] = v[256].replace("version='v3'", "version='v4'")
new[255 - 1] = v[254].replace('dry v3:', 'dry v4:').replace('after M_X (mx_r2) ends', 'only after M_X (mx_r2) finished successfully')
new[115 - 1:115 - 1] = GATE.rstrip('\n').split('\n') + ['', '']
new[30 - 1] = "SCRIPTS = '/home/thsxw/cl417_exposure/ctl/watch4'  # v4: the two start-check scripts as v3; the arm script with CL526's records"
new[22 - 1] = 'import hashlib, json, os, re, signal, stat, subprocess, sys, time'
new[1 - 1:1] = DOC.rstrip('\n').split('\n') + [v[0][3:]]
V4 = '\n'.join(new)
compile(V4, 'watch_241_v4.py', 'exec')
v4_sha = put('watch_241_v4.py', V4)
put('DIFF_watch_v3_to_v4.diff', '\n'.join(difflib.unified_diff(v, new, 'launch/watch_241_v3.py', 'package_my/watch_241_v4.py', lineterm='', n=2)) + '\n')

# ---------------------------------------------------------------- the probe
PROBE = '''"""CL526 (a): the two CPU dispatch variables and the capability torch reports, in the interpreter that will run the entry.  Prints one line."""
import os
import sys

import torch

state = ['%s=%s' % (k, 'set:%r' % os.environ[k] if k in os.environ else 'unset') for k in ('ATEN_CPU_CAPABILITY', 'MKL_CBWR')]
print(' '.join(state + ['cpu_capability=%s' % torch.backends.cpu.get_cpu_capability(), 'torch=%s' % torch.__version__, 'interpreter=%s' % os.path.realpath(sys.executable)]))
'''
compile(PROBE, 'cpu_probe.py', 'exec')
probe_sha = put('cpu_probe.py', PROBE)

# ---------------------------------------------------------------- the M_Y start script
O = L.rd(L.OUT + L.MY_ID + '/start_241.sh', L.MY_START).decode('utf-8')
o = O.split('\n')
for n, part in ((129, '=== 6 the arm frozen H manifest'), (130, 'STOP: arm manifest differs'), (131, '=== 7 deploy (first write)'), (7661, '"$DDIR/job/start_gpu.txt"'),
                (7664, 'nohup setsid env -u ATEN_CPU_CAPABILITY -u MKL_CBWR "$PY" -B -I -S "$DDIR/job_formal_local.py"')):
    expect(o, n, part)
built = L.jload(L.REBUILD + 'built/BUILT.json')
verdict = L.rd(L.REBUILD + 'verdict_AB.txt').decode('utf-8')
if not re.search(r'^RESULT PASS part=AB checks=54 failed=0$', verdict, re.M):
    sys.exit('STOP: the rebuild verdict')
today = {}
for ln in L.rd(L.REBUILD + 'B.stdout.txt').decode('utf-8').splitlines():
    if ln.startswith('DIAG|my|'):
        d = json.loads(ln.split('|', 2)[2])
        today = {'param': d['param_bytes_sha256'], 'state': d['initial_model_state_sha256'], 'torch_state': d['seeded']['torch_state_sha256'],
                 'cap': d['cpu_capability'], 'torch': str(d['torch']), 'threads': str(d['num_threads'])}
if not today or today['torch_state'] != built['mx_v2_seeded']['torch_state_sha256'] or ('RECORD my ' not in verdict) or today['param'] not in verdict:
    sys.exit("STOP: today's M_Y rebuild")
env = built['runs']['my']['env']
ENV = ' '.join(shlex.quote('%s=%s' % (k, env[k])) for k in sorted(env) if k != 'CUDA_VISIBLE_DEVICES') + ' CUDA_VISIBLE_DEVICES='
pre = [(L.DIAG_SHA, RB + '/bin/diag_init.py'), (built['runs']['my']['input_sha256'], RB + '/inputs/my.json'), (probe_sha, W4 + '/cpu_probe.py')]
pre += [(h, '%s/src/%s' % (RB, n)) for n, h in sorted(L.entry_shas().items())]
INSERT = r'''echo "=== 6b CL526: CPU record and M_Y rebuild, before the entry (first write: my_r2/prestart)"
CTL=@W4@
RB=@RB@
PRE=@H@/my_r2/prestart
PRE_WANT=$(cat <<'PRE_EOF'
@PRE_LINES@
PRE_EOF
)
if ! printf '%s\n' "$PRE_WANT" | sha256sum -c --quiet - > /dev/null 2>&1; then echo "STOP: a pre-start program or input differs"; echo "=== end"; exit 3; fi
if [ -e "$PRE" ] || ! mkdir "$PRE" < /dev/null; then echo "STOP: prestart directory exists or cannot be made"; echo "=== end"; exit 3; fi
state_of() { if [ -n "${!1+x}" ]; then printf 'set:%q' "${!1}"; else printf 'unset'; fi; }
CPU=$(timeout 300 env -u ATEN_CPU_CAPABILITY -u MKL_CBWR CUDA_VISIBLE_DEVICES= "$PY" -B -I "$CTL/cpu_probe.py" < /dev/null 2> "$PRE/cpu_probe.err"); rc=$?
CPU_REC="cl526_cpu inherited_ATEN_CPU_CAPABILITY=$(state_of ATEN_CPU_CAPABILITY) inherited_MKL_CBWR=$(state_of MKL_CBWR) at_entry: $CPU"
echo "$CPU_REC"; printf '%s\n' "$CPU_REC" > "$PRE/cpu_probe.txt"
if [ "$rc" -ne 0 ]; then echo "STOP: CPU probe rc $rc"; echo "=== end"; exit 3; fi
case "$CPU" in "ATEN_CPU_CAPABILITY=unset MKL_CBWR=unset cpu_capability=@CAP@ torch=@TORCH@ "*) ;; *) echo "STOP: CPU state differs from the 11-22 rebuild"; echo "=== end"; exit 3;; esac
( cd "$RB" && timeout 600 env -u PYTHONPATH -u ATEN_CPU_CAPABILITY -u MKL_CBWR @ENV@ nice -n 19 "$PY" -B "$RB/bin/diag_init.py" "$RB/src" "$RB/inputs/my.json" @INPUT_SHA@ "$PRE/rebuild" nocuda < /dev/null > "$PRE/rebuild.out" 2> "$PRE/rebuild.err" ); rc=$?
if [ "$rc" -ne 0 ]; then echo "STOP: rebuild rc $rc"; echo "=== end"; exit 3; fi
field() { grep '^DIAG ' "$PRE/rebuild.out" | grep -o "\"$1\": \"\{0,1\}[^\",}]*" | sed "s/^\"$1\": \"\{0,1\}//"; }
PT=$(sha256sum < "$PRE/rebuild/nocuda/initial_model_state.pt" | cut -c1-64)
RB_GOT="param_bytes_sha256=$(field param_bytes_sha256) initial_model_state_sha256=$(field initial_model_state_sha256) file_sha256=$PT seeded_torch_state_sha256=$(field torch_state_sha256) cpu_capability=$(field cpu_capability) torch=$(field torch) num_threads=$(field num_threads)"
RB_WANT="@RB_WANT@"
RB_REC="cl526_rebuild $RB_GOT"
echo "$RB_REC"
if [ "$RB_GOT" != "$RB_WANT" ]; then echo "STOP: the M_Y rebuild differs from 11-22"; echo "=== end"; exit 3; fi'''
RB_WANT = ('param_bytes_sha256=%(param)s initial_model_state_sha256=%(state)s file_sha256=%(state)s seeded_torch_state_sha256=%(torch_state)s '
           'cpu_capability=%(cap)s torch=%(torch)s num_threads=%(threads)s') % today
for k, val in (('@W4@', W4), ('@RB@', RB), ('@H@', L.H), ('@PRE_LINES@', '\n'.join('%s  %s' % p for p in pre)), ('@CAP@', today['cap']), ('@TORCH@', today['torch']),
               ('@ENV@', ENV), ('@INPUT_SHA@', built['runs']['my']['input_sha256']), ('@RB_WANT@', RB_WANT)):
    INSERT = INSERT.replace(k, val)
RECORD = r'''printf '%s\n' "$SNAP" "$CPU_REC" "$RB_REC" > "$DDIR/job/start_gpu.txt" < /dev/null'''
new_start = o[:130] + INSERT.split('\n') + o[130:7660] + [RECORD] + o[7661:]
START = '\n'.join(new_start)
start_sha = put('start_241_my_cl526.sh', START)
put('DIFF_start_my_to_cl526.diff', '\n'.join(difflib.unified_diff(o, new_start, 'pinned start_241.sh 7ece89f9', 'package_my/start_241_my_cl526.sh', lineterm='', n=1)) + '\n')


def plain(text):
    """The same script with every encoded body replaced by its plain text, for line-by-line reading."""
    rx = re.compile(r'(base64 -d > "([^"]+)" <<\'B64_EOF\'\n)(.*?)(^B64_EOF$)', re.S | re.M)

    def body(m):
        data = base64.b64decode(m.group(3))
        return '%s##### PLAIN TEXT of the encoded body, %d bytes, sha256 %s\n%s##### END of %s\n%s' % (m.group(1), len(data), L.sha(data), data.decode('utf-8'), m.group(2), m.group(4))
    return rx.sub(body, text)


put('plain/start_241_my_cl526.plain.txt', plain(START))
smokes = {}
for rid in L.SMOKE_IDS:
    t = L.rd(L.OUT + rid + '/start_241.sh').decode('utf-8')
    smokes[rid] = L.sha(t.encode('utf-8'))
    put('plain/%s.start_241.plain.txt' % rid, plain(t))
if sorted(smokes.values()) != sorted(('68b5b75248b2c90504f38a7c4ea7b64c8ced3ca44f0cdc7f262da96644bb65e4', '7f7dc4f901621da1a1ccff2ad44bb83d8d1206403f3374f87ae737a020f8b418')):
    sys.exit('STOP: start-check pins')

# ---------------------------------------------------------------- pins and installer
pins = {'%s/%s/start_241.sh' % (BUS, rid): h for rid, h in smokes.items()}
pins['%s/%s/start_241.sh' % (BUS, L.MY_ID)] = start_sha
PINS = json.dumps(pins, indent=1, sort_keys=True) + '\n'
pins_sha = put('SCRIPT_SHA256.json', PINS)
for text, mark in ((V4, 'WATCH_V4_EOF'), (PROBE, 'CPU_PROBE_EOF'), (PINS, 'PINS_EOF'), (INSERT + '\n', 'INSERT_6B_EOF'), (RECORD + '\n', 'RECORD_LINE_EOF')):
    if not text.endswith('\n') or mark in text.split('\n'):
        sys.exit('STOP: here-document %s' % mark)
installed = [(v4_sha, 'watch_241_v4.py'), (probe_sha, 'cpu_probe.py'), (pins_sha, 'SCRIPT_SHA256.json')]
installed += [(h, 'scripts/' + rel) for rel, h in sorted(pins.items())]
orig = '"$V3/scripts/%s/%s/start_241.sh"' % (BUS, L.MY_ID)
copies = '\n'.join('cp "$V3/scripts/{b}/{r}/start_241.sh" "$W/scripts/{b}/{r}/start_241.sh" < /dev/null || stop "copy {r}"'.format(b=BUS, r=r) for r in L.SMOKE_IDS)
v3_lines = '\n'.join('%s  %s/scripts/%s/%s/start_241.sh' % (h, W3, BUS, r) for r, h in sorted(list(smokes.items()) + [(L.MY_ID, L.MY_START)]))
INSTALL = ('''#!/usr/bin/env bash
# CL417 step 4: install and start watcher v4 (M_Y on GPU1, only after M_X v2 finished successfully).  One-shot; plain text.
# NOT TO BE SENT before the reviewer approves its SHA-256.
# Writes only under @W4@.  The watcher inherits priority 0, as M_X v2 has: v3's installer started it with nice -n 10, and M_Y would have inherited that.
nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total --format=csv,noheader || { echo "STOP: nvidia-smi"; echo "=== end"; exit 3; }
set -u
set -C
export LC_ALL=C
date -Is
H=@H@
W=@W4@
V3=@W3@
stop() { echo "STOP: $*"; echo "=== end"; exit 3; }
[ "$(nice)" = 0 ] || stop "priority is not 0"
[ ! -e "$W" ] || stop "$W exists"
if pgrep -u "$(id -un)" -f watch_241 > /dev/null; then stop "a watcher is running"; fi
for p in my_r2/code my_r2/runtime my_r2/prestart smoke/my_r2_b2 smoke/my_r2_b3; do [ ! -e "$H/$p" ] || stop "$p exists"; done
V3_WANT=$(cat <<'V3_SHA_EOF'
@V3_LINES@
V3_SHA_EOF
)
printf '%s\\n' "$V3_WANT" | sha256sum -c --quiet - || stop "v3's installed scripts differ"
mkdir "$W" "$W/scripts" "$W/scripts/@BUS@" @RUN_DIRS@ || stop "mkdir"
@COPIES@
cat > "$W/watch_241_v4.py" <<'WATCH_V4_EOF'
@V4@WATCH_V4_EOF
cat > "$W/cpu_probe.py" <<'CPU_PROBE_EOF'
@PROBE@CPU_PROBE_EOF
cat > "$W/SCRIPT_SHA256.json" <<'PINS_EOF'
@PINS@PINS_EOF
{
head -n 130 @ORIG@
cat <<'INSERT_6B_EOF'
@INSERT@INSERT_6B_EOF
sed -n '131,7660p' @ORIG@
cat <<'RECORD_LINE_EOF'
@RECORD@RECORD_LINE_EOF
tail -n +7662 @ORIG@
} > "$W/scripts/@BUS@/@MY_ID@/start_241.sh"
WANT=$(cat <<'INSTALLED_SHA_EOF'
@INSTALLED@
INSTALLED_SHA_EOF
)
( cd "$W" && printf '%s\\n' "$WANT" | sha256sum -c --quiet - ) || stop "installed bytes differ"
echo "installed 6 files as bound"
chmod -R a-w "$W/scripts" "$W/watch_241_v4.py" "$W/cpu_probe.py" "$W/SCRIPT_SHA256.json" || stop "chmod"
python3 -B -I "$W/watch_241_v4.py" "$W" --dry 2>&1 | tail -3
[ "${PIPESTATUS[0]}" = 0 ] || stop "dry run"
cd "$W" || stop "cd"
nohup setsid python3 -B -I "$W/watch_241_v4.py" "$W" > "$W/watch.out" 2> "$W/watch.err" < /dev/null &
WP=$!
echo "$WP" > "$W/watch.pid"
echo "watch_pid=$WP"
sleep 15
echo "watch_priority=$(ps -o ni= -p "$WP" | tr -d ' ')"
cat "$W/state.json"
echo
cat "$W/watch.log"
tail -c 600 "$W/watch.err"
echo "=== end"
''')
repl = (('@W4@', W4), ('@W3@', W3), ('@H@', L.H), ('@V3_LINES@', v3_lines), ('@BUS@', BUS), ('@MY_ID@', L.MY_ID),
        ('@RUN_DIRS@', ' '.join('"$W/scripts/%s/%s"' % (BUS, r) for r in (L.MY_ID,) + L.SMOKE_IDS)), ('@COPIES@', copies), ('@ORIG@', orig),
        ('@INSTALLED@', '\n'.join('%s  %s' % x for x in installed)))
for k, val in repl:
    INSTALL = INSTALL.replace(k, val)
for k, val in (('@V4@', V4), ('@PROBE@', PROBE), ('@PINS@', PINS), ('@INSERT@', INSERT + '\n'), ('@RECORD@', RECORD + '\n')):
    if INSTALL.count(k) != 1:
        sys.exit('STOP: installer slot %s' % k)
    INSTALL = INSTALL.replace(k, val)
put('install_watch4_241.sh', INSTALL)
print('BUILD OK')
