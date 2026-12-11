"""Derive the harness v2 that will be frozen (new folder harness_v2/) from the reviewed draft in this folder, which stays untouched.

Why, written before anything is frozen or run: records/review_harness_v2_01/findings.txt.  Only what CL534's six points need:
  point 1  the fixed six names, the executed copies checked against the freeze, after-checks on every exit, TODAY.json pinned
  point 3  088/089: the pin refusal comes from the watcher's own run_start (line 105), not from a call the harness made
  point 4  nothing cut, the text of every control and log file, an observation also on a crash or deadline
  point 5  each case confined (private /tmp, /var/tmp, /dev/shm, /run; read-only /), a true header, os.kill replaced in the watcher only
  point 6  the inner entry points accept rehearsal_02 only
  and v1's four waiting times are restored, because the approved table does not change them.
No case, specification or expectation of v1 is touched.  Cases and assertions that the review proposed beyond the approved table are not added.

Every replacement states how many times its anchor must occur.   usage: python -I -B derive_harness_v2_final.py NEW_DIR"""
import ast, hashlib, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
DRAFT = {}
with open(os.path.join(HERE, 'records', 'harness_v2_static_01', 'scripts.sha256'), encoding='utf-8') as f:
    for ln in f:
        h, n = ln.split()
        DRAFT[n.lstrip('*')] = h
out = sys.argv[1]
os.makedirs(out)


def draft(name):
    with open(os.path.join(HERE, name), 'rb') as f:
        data = f.read()
    if hashlib.sha256(data).hexdigest() != DRAFT[name]:
        sys.exit('STOP: %s is not the reviewed draft' % name)
    return data.decode('utf-8')


def sub(text, old, new, times=1):
    if text.count(old) != times:
        sys.exit('STOP: anchor %r occurs %d times, not %d' % (old[:90], text.count(old), times))
    return text.replace(old, new)


def resub(text, pattern, new):
    got, n = re.subn(pattern, lambda m: new, text, count=1, flags=re.S | re.M)
    if n != 1:
        sys.exit('STOP: pattern %r' % pattern[:90])
    return got


def put(name, text):
    if name.endswith('.py'):
        ast.parse(text, name)
    data = text.encode('utf-8')
    with open(os.path.join(out, name), 'xb') as f:
        f.write(data)
    print('%s  %s' % (hashlib.sha256(data).hexdigest(), name))


# ---------------------------------------------------------------- sandbox
t = draft('sandbox_case_v2.py')
t = resub(t, r'\A""".*?"""\n', '''"""One rehearsal case, inside its own user, mount and PID namespace, with only this case's processes in /proc.

Private tmpfs at /home, /mnt, /tmp, /var/tmp, /dev/shm and /run; / read-only; this script and the fixtures read-only at /mnt/harness.
The package's bytes run unedited at their 241 paths.  Replaced:
  nvidia-smi, df, sleep          PATH shims
  sha256sum                      a shim that passes through, except for stand-in data files that name the digest they stand for
                                 (H5 lists and manifest, whose real bytes are only on 241); `sha256sum -c` always passes through
  the env's python               a stub: runs the real cpu_probe.py over a stand-in torch, answers for diag_init.py, stands in for the job
  M_X's job                      a stand-in process with the job's script path in its argv (installer cases: job.pid is 1, this script)
  M_X's end record               written by the real job's finish(), or by its main() with a stand-in do_run, or injected as raw bytes
  in the watcher (in-process)    its own view of os.kill records and sends nothing (the global os.kill is untouched); time is fast; the smoke
                                 run's process table is a stand-in; where the case says so, its own UID
In the installer cases nothing is replaced inside the watcher: it is the installed, unmodified watcher v4 as a process of its own.

What actually happens to files and processes (CL534 section 2, point 5):
  - every file is written inside this case's own tmpfs; cases that inject a change overwrite or rename files there, the watcher replaces its
    own state file there, and bash makes and unlinks here-document files in the private /tmp;
  - stand-ins normally end by themselves; the case 128 holder ends when its stdin closes;
  - this script signals only itself (its 390 s alarm); where one of its subprocess time limits or that alarm passes, Python kills that child,
    which this case started; at 405 s this script exits; at 420 s the driver kills the process it started for the case;
  - when this script exits its namespace ends: the kernel kills every process still in it (in case 125 the installed, unmodified watcher v4,
    which is then waiting) and discards the tmpfs;
  - nothing that existed before the run is written, renamed, deleted or signalled.

Harness v2, supersedes ../../20261122_cl526/sandbox_case.py.  Changes (CL534 section 2): Stuck and a harness fault derive from BaseException,
so the watcher's `except Exception` cannot turn them into a hold; the line of each watcher decision is recorded; a pin refusal comes from
the watcher's own run_start; the TypeError of the job's main is recorded with its line and tolerated only for a run without terminal state;
the full observation is printed, also on a crash or deadline.  The waiting times are v1's.  Prints one OBS line.

usage: python3 -I -B /mnt/harness/sandbox_case_v2.py /mnt/harness/fixtures SPEC_JSON"""
''')
t = sub(t, 'import ast, contextlib, hashlib, importlib.util, io, json, os, re, subprocess, sys, time, traceback, types',
        'import ast, contextlib, faulthandler, hashlib, importlib.util, io, json, os, re, signal, stat, subprocess, sys, time, traceback, types')
t = sub(t, "time.sleep(4.0 if float(sys.argv[1]) >= 15 else 1.0)  # v2: 15 -> 4 s, 10 -> 1 s (v1 1.0 and 0.3), so a stand-in has written before it is read",
        'time.sleep(min(float(sys.argv[1]), 1.0) if float(sys.argv[1]) >= 15 else 0.3)')
t = sub(t, 'def facts(o):\n', '''TEXT_KEPT = re.compile(r'^(ctl/watch[34]/[^/]+|mx_r2/code/job/[^/]+|my_r2/prestart/.*|(my_r2|smoke/[^/]+)/code/job/(?!job_payload|job\\.json)[^/]+)$')


def snapshot():
    """Everything below this case's task root: type, size, digest, link target; the text of control and log files, uncut."""
    out = {}
    for base, dirs, names in os.walk(H):
        for n in sorted(dirs + names):
            p = os.path.join(base, n)
            rel = os.path.relpath(p, H)
            e = {}
            try:
                st = os.lstat(p)
                e.update(type=stat.filemode(st.st_mode), size=st.st_size)
                if stat.S_ISLNK(st.st_mode):
                    e.update(target=os.readlink(p), target_exists=os.path.exists(p))
                elif stat.S_ISREG(st.st_mode):
                    with open(p, 'rb') as f:
                        data = f.read()
                    e['sha256'] = sha(data)
                    if TEXT_KEPT.match(rel) and not rel.endswith(('.py', 'SCRIPT_SHA256.json')):
                        e['text'] = data.decode('utf-8', 'replace')
            except OSError as exc:
                e['error'] = repr(exc)
            out[rel] = e
    return out


def facts(o):
    o['snapshot'] = snapshot()
''')
t = sub(t, 'text_of(path)[:4000]', 'text_of(path)')
t = sub(t, "                wrote['caught'] = None\n                return", "                wrote['caught'] = None\n                wrote['stdout'] = buf.getvalue()\n                return")
t = sub(t, 'buf.getvalue()[:8000]', 'buf.getvalue()')
t = sub(t, 'errors.append(repr(e)[:2000])', 'errors.append(repr(e))')
t = sub(t, 'errors.append(repr(e)[:200])', 'errors.append(repr(e))')
t = sub(t, '            if s in (30, 120):\n                time.sleep(1.0)', '            if s in (30, 120):\n                time.sleep(0.2)')
t = sub(t, '    time.sleep(0.5)\n    deployed', '    time.sleep(0.2)\n    deployed')
t = sub(t, '        calls.append(run_id)\n        M.script(bus, run_id)\n        starts.append(run_id)\n', '        calls.append(run_id)\n')
t = sub(t, '    M.run_start = run_start\n', '''    M.run_start = run_start
    real_script = M.script

    def script(bus, run_id):
        found = real_script(bus, run_id)  # called by the watcher's own run_start
        starts.append(run_id)  # as in v1: the pin was passed, the script has not run yet
        return found

    M.script = script
''')
t = sub(t, '    real_kill = os.kill\n', '')
t = sub(t, '    os.kill = no_signal\n', '    M.os = types.SimpleNamespace(**dict(vars(os), kill=no_signal))  # the watcher only: subprocess can still end its own child\n')
t = sub(t, '        os.kill = real_kill\n', '')
t = resub(t, r'^if os\.getpid\(\) != 1.*\Z', '''class CaseDeadline(BaseException):
    """390 s: the case ends itself and still prints what it saw."""


def ring(*_):
    raise CaseDeadline()


def safely(fn):
    try:
        return fn()
    except Exception as exc:
        return {'unread': repr(exc)}


def isolated():
    ro = lambda p: bool(os.statvfs(p).f_flag & os.ST_RDONLY)
    return (os.getpid() == 1 and os.getuid() == 1000 and not os.path.exists('/mnt/d') and not any(os.scandir('/home/thsxw'))
            and ro('/') and ro(FX) and not os.access(os.path.dirname(os.path.abspath(__file__)), os.W_OK)
            and os.path.ismount('/tmp') and not any(os.scandir('/tmp')))


if not isolated():
    sys.exit('STOP: not in the isolated namespace')
signal.signal(signal.SIGALRM, ring)
signal.alarm(390)
faulthandler.dump_traceback_later(405, exit=True)
try:
    build_world()
    obs = {'watcher': watcher_case, 'script': script_case, 'installer': installer_case}[SPEC['type']]()
except BaseException as e:
    signal.alarm(0)
    sys.settrace(None)
    text = lambda b: b.decode('utf-8', 'replace') if isinstance(b, bytes) else b
    obs = {'case_error': '%s: %r' % (type(e).__name__, e), 'traceback': traceback.format_exc(), 'partial_stdout': text(getattr(e, 'stdout', None)),
           'partial_stderr': text(getattr(e, 'stderr', None)), 'job_writes': JOB_WRITES, 'snapshot': safely(snapshot), 'seen': safely(seen),
           'seen_text': safely(lambda: text_of(LOG))}
signal.alarm(0)
print('OBS ' + json.dumps(obs, sort_keys=True, default=repr))
''')
put('sandbox_case_v2.py', t)

# ---------------------------------------------------------------- driver
t = draft('rehearse_package_v2.py')
t = sub(t, 'Supersedes ../20261122_cl526/rehearse_package.py.', 'Supersedes ../../20261122_cl526/rehearse_package.py.')
t = sub(t, 'if not TABLE:\n    os.makedirs(OUT)', '''if not TABLE:
    if not OUT.endswith('/records/rehearsal_02/observations') or os.path.realpath(FX) != os.path.realpath(HERE + '/fixtures'):
        sys.exit('STOP: the one run writes records/rehearsal_02/observations and reads the fixtures beside this driver')
    os.makedirs(OUT)''')
t = resub(t, r"^    inner = \('mount.*?(?=^    out, err = r\.stdout)", '''    inner = ('mount -t tmpfs tmpfs /home && mkdir -p /home/thsxw && mount -t tmpfs tmpfs /mnt && mkdir -p /mnt/evo/thsxw /mnt/harness && '
             'mount --bind "$0" /mnt/harness && mount -o remount,bind,ro /mnt/harness && '
             'mount -t tmpfs tmpfs /tmp && mount -t tmpfs tmpfs /var/tmp && mount -t tmpfs tmpfs /dev/shm && mount -t tmpfs tmpfs /run && '
             'mount -o remount,bind,ro / && cd / && '
             'exec unshare --user --map-user=1000 --map-group=1000 /usr/bin/python3 -I -B /mnt/harness/sandbox_case_v2.py /mnt/harness/fixtures "$1"')
    cmd = ['unshare', '-Urm', '--pid', '--fork', '--mount-proc', 'sh', '-c', inner, HERE, json.dumps(spec)]
    try:
        r = subprocess.run(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=420, start_new_session=True)
    except subprocess.TimeoutExpired as e:
        return {'case_error': 'the case passed 420 s', 'raw_stdout': (e.stdout or b'').decode('utf-8', 'replace'), 'raw_stderr': (e.stderr or b'').decode('utf-8', 'replace')}
''')
t = sub(t, 'return dict(json.loads(lines[0][4:]), sandbox_stderr=err)',
        "return dict(json.loads(lines[0][4:]), sandbox_stderr=err, sandbox_stdout=[x for x in out.splitlines() if not x.startswith('OBS ')])")
t = sub(t, "'lines': [349, do_arm_line, 100]", "'lines': [349, do_arm_line, 105, 100]")
t = sub(t, "('watch', 349, \"do_arm('my'\"))", "('watch', 349, \"do_arm('my'\"), ('watch', 105, 'path, rel = script(bus, run_id)'))")
put('rehearse_package_v2.py', t)

# ---------------------------------------------------------------- fixtures
t = draft('make_fixtures_v2.py')
t = sub(t, 'Supersedes ../20261122_cl526/make_fixtures.py', 'Supersedes ../../20261122_cl526/make_fixtures.py')
t = sub(t, "OLD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '20261122_cl526')",
        "OLD = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), '20261122_cl526')")
t = sub(t, "new('TODAY.json', json.dumps({'diag': diag[0], 'env': built['runs']['my']['env']}, indent=1, sort_keys=True).encode('utf-8'))",
        "today = json.dumps({'diag': diag[0], 'env': built['runs']['my']['env']}, indent=1, sort_keys=True).encode('utf-8')\n"
        "if L.sha(today) != '170a6582802587b42fceee1bc3acb4a79bd3c7daaa1d1a2c2008af9e17c558ee':\n"
        "    sys.exit('STOP: TODAY.json is not the one the expected reasons were written against')\n"
        "new('TODAY.json', today)")
put('make_fixtures_v2.py', t)

# ---------------------------------------------------------------- the two shell scripts
put('wsl_rehearsal_v2.sh', '''#!/usr/bin/env bash
# WSL side of harness v2: copies the frozen scripts and fixtures off /mnt (which each case hides) into a new /tmp folder, checks every copy
# against the freeze or the fixture list, and runs the driver once.  Only records/rehearsal_02 is accepted.
# Supersedes ../../20261122_cl526/wsl_rehearsal.sh.
# usage: bash wsl_rehearsal_v2.sh HARNESS_DIR RECORD_DIR
set -u
set -C
[ "$2" = "$(dirname "$1")/records/rehearsal_02" ] || { echo "STOP: only records/rehearsal_02"; exit 3; }
[ -f "$2/frozen.sha256" ] && [ ! -e "$2/observations" ] || { echo "STOP: not frozen, or already run"; exit 3; }
( cd "$1" && sha256sum -c --strict --quiet "$2/frozen.sha256" ) || { echo "STOP: a script differs from the frozen one"; exit 3; }
S=$(mktemp -d /tmp/cl417_rehearsal_v2.XXXXXX) || { echo "STOP: mktemp"; exit 3; }
cp -r "$2/fixtures" "$S/fixtures" || { echo "STOP: copy fixtures"; exit 3; }
cp "$1/sandbox_case_v2.py" "$1/rehearse_package_v2.py" "$S/" || { echo "STOP: copy scripts"; exit 3; }
pins=$(grep -E ' [ *](sandbox_case_v2|rehearse_package_v2)[.]py$' "$2/frozen.sha256")
[ "$(printf '%s\\n' "$pins" | grep -c .)" = 2 ] || { echo "STOP: two pins"; exit 3; }
( cd "$S" && printf '%s\\n' "$pins" | sha256sum -c --strict --quiet - ) || { echo "STOP: a copy is not the frozen script"; exit 3; }
( cd "$S/fixtures" && sha256sum -c --strict --quiet FIXTURES.sha256 ) || { echo "STOP: copied fixtures differ"; exit 3; }
echo "WSL work=$S python=$(python3 --version 2>&1) bash=$BASH_VERSION kernel=$(uname -r) started=$(date -Iseconds)"
printf '%s\\n' "$pins" | sed 's/^/WSL copy as frozen /'
python3 -I -B "$S/rehearse_package_v2.py" "$S/fixtures" "$2/observations"
c=$?
( cd "$S" && printf '%s\\n' "$pins" | sha256sum -c --strict --quiet - ) || { echo "STOP: a copied script changed"; exit 9; }
( cd "$S/fixtures" && sha256sum -c --strict --quiet FIXTURES.sha256 ) || { echo "STOP: a copied fixture changed"; exit 9; }
echo "WSL finished=$(date -Iseconds) rc=$c"
exit "$c"
''')

put('run_package_rehearsal_v2.sh', '''# Harness v2, the one run (CL534 section 2).  The record name is fixed, so a second run refuses.  Sends nothing to a server; deletes nothing.
# Exactly the six named scripts are frozen beforehand in records/harness_v2_frozen/frozen.sha256; they, the package and rehearsal_01 are
# re-hashed and re-listed on every exit after the record folder exists.  Exit 0 needs 136 PASS lines and 136 observation files.
# Supersedes ../../20261122_cl526/run_package_rehearsal.sh.
# usage: bash run_package_rehearsal_v2.sh   (start it as a background task, without a time limit)
set -u
set -C
set -o pipefail
D=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl534
K=$D/harness_v2
O=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261122_cl526
PKG=$O/records/package_build_01/package
OLD=$O/records/rehearsal_01
F=$D/records/harness_v2_frozen/frozen.sha256
R=$D/records/rehearsal_02
SIX='../../20261122_cl526/cl417_lib.py
make_fixtures_v2.py
rehearse_package_v2.py
run_package_rehearsal_v2.sh
sandbox_case_v2.py
wsl_rehearsal_v2.sh'
[ ! -e "$R" ] || { echo "STOP: rehearsal_02 exists; one run only"; exit 3; }
[ -f "$F" ] || { echo "STOP: not frozen"; exit 3; }
cd "$K" || exit 3
[ "$(sed -E 's/^[0-9a-f]{64} [ *]//' "$F" | LC_ALL=C sort)" = "$(printf '%s\\n' "$SIX" | LC_ALL=C sort)" ] || { echo "STOP: not exactly the six named scripts"; exit 3; }
sha256sum -c --strict --quiet "$F" || { echo "STOP: a script differs from the frozen one"; exit 3; }
( cd "$PKG" && sha256sum -c --strict --quiet "$OLD/package.sha256" ) || { echo "STOP: the package differs from rehearsal_01's"; exit 3; }
mkdir "$R" || { echo "STOP: cannot make $R"; exit 3; }
list() { ( cd "$1" && find . -type f | LC_ALL=C sort ); }
after() {
  code=$?
  trap - EXIT
  bad=0
  ( cd "$K" && sha256sum -c --strict "$R/frozen.sha256" ) > "$R/frozen_after.txt" 2>&1 || { echo "STOP: a frozen script changed during the run"; bad=9; }
  ( cd "$PKG" && sha256sum -c --strict "$OLD/package.sha256" ) > "$R/package_after.txt" 2>&1 || { echo "STOP: the package changed"; bad=9; }
  ( cd "$OLD" && sha256sum -c --strict "$R/rehearsal_01_before.sha256" ) > "$R/rehearsal_01_after.txt" 2>&1 || { echo "STOP: rehearsal_01 changed"; bad=9; }
  list "$PKG" > "$R/package_list_after.txt" && cmp -s "$R/package_list_before.txt" "$R/package_list_after.txt" || { echo "STOP: the package's file list changed"; bad=9; }
  list "$OLD" > "$R/rehearsal_01_list_after.txt" && cmp -s "$R/rehearsal_01_list_before.txt" "$R/rehearsal_01_list_after.txt" || { echo "STOP: rehearsal_01's file list changed"; bad=9; }
  echo "rehearsal_rc=$code integrity_rc=$bad"
  [ "$bad" = 0 ] || code=$bad
  echo "final_rc=$code" > "$R/final_rc.txt"
  exit "$code"
}
trap after EXIT
cp "$F" "$R/frozen.sha256" || { echo "STOP: freeze snapshot"; exit 3; }
list "$PKG" > "$R/package_list_before.txt" || { echo "STOP: package list"; exit 3; }
list "$OLD" > "$R/rehearsal_01_list_before.txt" || { echo "STOP: rehearsal_01 list"; exit 3; }
( cd "$OLD" && xargs -d '\\n' sha256sum < "$R/rehearsal_01_list_before.txt" ) > "$R/rehearsal_01_before.sha256" || { echo "STOP: rehearsal_01 hashes"; exit 3; }
python -I -B make_fixtures_v2.py "$(cygpath -m "$PKG")" "$(cygpath -m "$R/fixtures")" > "$R/fixtures.txt" 2>&1 || { echo "STOP: fixtures"; cat "$R/fixtures.txt"; exit 3; }
WK=/mnt/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl534
MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu-22.04 -- bash "$WK/harness_v2/wsl_rehearsal_v2.sh" "$WK/harness_v2" "$WK/records/rehearsal_02" > "$R/output.txt" 2> "$R/stderr.txt"
c=$?
echo "rc=$c" > "$R/rc.txt"
grep -E '^FAIL|^       !|^REHEARSAL|^WSL|^STOP' "$R/output.txt" || echo "no summary line"
p=$(grep -c '^PASS ' "$R/output.txt" || true)
n=$(find "$R/observations" -maxdepth 1 -type f -name '*.json' 2> /dev/null | grep -c . || true)
echo "pass_lines=$p observation_files=$n stderr_bytes=$(wc -c < "$R/stderr.txt")"
if [ "$c" = 0 ]; then
  s=$(grep -c '^REHEARSAL cases=136 failed=0 ' "$R/output.txt" || true)
  w=$(grep -c '^WSL finished=.* rc=0$' "$R/output.txt" || true)
  [ "$s $w $p $n" = "1 1 136 136" ] || { echo "STOP: exit 0 without 136 passes and 136 observations"; c=9; }
fi
exit "$c"
''')
