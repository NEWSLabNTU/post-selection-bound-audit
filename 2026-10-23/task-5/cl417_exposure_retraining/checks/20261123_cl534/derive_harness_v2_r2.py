"""Derive harness v2 r2 (new folder harness_v2_r2/, the one to freeze) from the candidate in harness_v2/, which stays untouched.

Why, written before anything is frozen or run: records/review_harness_v2_02_show2/findings.txt, the sceptic's smallest fixes.
  compliance-1  exit 0 only after the final check was reached (an interrupted runner recorded final_rc=0)
  compliance-2  what a case had already observed is printed on a crash or deadline too
  compliance-3, 4, 5, 7  header and label sentences made true
  compliance-6  cl417_lib.py runs from its hashed source, never from cached bytecode
  regression-1  WSL is asked for its Python before the one-run record is created
No case, specification, expected value, waiting time or reason changes.

usage: python -I -B derive_harness_v2_r2.py NEW_DIR"""
import ast, hashlib, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
CAND = {}
with open(os.path.join(HERE, 'records', 'harness_v2_static_03', 'candidate.sha256'), encoding='utf-8') as f:
    for ln in f:
        h, n = ln.split()
        CAND[n.lstrip('*')] = h
out = sys.argv[1]
os.makedirs(out)


def candidate(name):
    with open(os.path.join(HERE, 'harness_v2', name), 'rb') as f:
        data = f.read()
    if hashlib.sha256(data).hexdigest() != CAND[name]:
        sys.exit('STOP: %s is not the reviewed candidate' % name)
    return data.decode('utf-8')


def sub(text, old, new, times=1):
    if text.count(old) != times:
        sys.exit('STOP: anchor %r occurs %d times, not %d' % (old[:90], text.count(old), times))
    return text.replace(old, new)


def put(name, text):
    if name.endswith('.py'):
        ast.parse(text, name)
    data = text.encode('utf-8')
    with open(os.path.join(out, name), 'xb') as f:
        f.write(data)
    print('%s  %s' % (hashlib.sha256(data).hexdigest(), name))


t = candidate('sandbox_case_v2.py')
t = sub(t, "  M_X's job                      a stand-in process with the job's script path in its argv (installer cases: job.pid is 1, this script)",
        "  M_X's job                      a stand-in process with the job's script path in its argv, except the two reused-PID kinds, which have\n"
        "                                 another path (installer cases: job.pid is 1, this script)")
t = sub(t, "or by its main() with a stand-in do_run, or injected as raw bytes",
        "or by its main() with a stand-in do_run, or injected as\n                                 bytes, a directory, a FIFO or a symlink")
t = sub(t, "                                 run's process table is a stand-in; where the case says so, its own UID",
        "                                 run's process table is a stand-in; where the case says so, its own UID; run_start and script are\n"
        "                                 wrapped to record (run_start also fills that table); main, do_arm, mx_record and mx_job_alive are\n"
        "                                 traced where they exist\n"
        "  watcher v3's pins              in the three v3 controls the pins file is built by the harness")
t = sub(t, "at 405 s this script exits; at 420 s the driver kills the process it started for the case;",
        "at 405 s this script exits; at 420 s the driver kills only the unshare\n"
        "    parent it started, so a case hung before its 405 s backstop was armed may outlive that kill and the run;")
t = sub(t, "the full observation is printed, also on a crash or deadline.  The waiting times are v1's.  Prints one OBS line.",
        "the full observation is printed.  On a crash or the 390 s deadline what was observed until then is printed, except what an\n"
        "interrupted child still held in its pipes; on the 405 s and 420 s paths only raw stdout and stderr remain.  The waiting times are v1's.\n"
        "Prints one OBS line.")
t = sub(t, "JOB_WRITES = []\n", "JOB_WRITES = []\nLIVE = {}  # what the case has observed so far, for the crash and deadline path\n")
t = sub(t, "        buf = io.StringIO()\n        wrote =", "        buf = io.StringIO()\n        LIVE['job_stdout'] = buf\n        wrote =")
t = sub(t, "    sys.settrace(call_trace)\n",
        "    LIVE.update(calls=calls, starts=starts, signals=signals, sleeps=sleeps, sleep_lines=sleep_lines, returns=returns, escaped=escaped,\n"
        "                wait_cards=wait_cards, errors=errors, watcher_stderr=err, state=M.STATE, mx_pid=mx.p.pid)\n"
        "    sys.settrace(call_trace)\n")
t = sub(t, "    out = r.stdout.decode('utf-8', 'replace')\n    time.sleep(0.2)",
        "    out = r.stdout.decode('utf-8', 'replace')\n    LIVE.update(rc=r.returncode, stdout=out, stderr=r.stderr.decode('utf-8', 'replace'))\n    time.sleep(0.2)")
t = sub(t, "    whole = r.stdout.decode('utf-8', 'replace')\n",
        "    whole = r.stdout.decode('utf-8', 'replace')\n    LIVE.update(rc=r.returncode, stdout=whole, stderr=r.stderr.decode('utf-8', 'replace'))\n")
t = sub(t, "'job_writes': JOB_WRITES, 'snapshot': safely(snapshot)",
        "'job_writes': JOB_WRITES,\n"
        "           'live': safely(lambda: {k: v.getvalue() if isinstance(v, io.StringIO) else v for k, v in LIVE.items()}), 'snapshot': safely(snapshot)")
put('sandbox_case_v2.py', t)

t = candidate('rehearse_package_v2.py')
t = sub(t, 'The last case checks', 'The last record, a static check that is not a case, checks')
t = sub(t, "print('REHEARSAL cases=%d failed=%d with_asserted_reason=%d' %",
        "print('REHEARSAL cases=%d failed=%d with_asserted_reason=%d (135 v1 records + 1 citation check; no case added)' %")
put('rehearse_package_v2.py', t)

t = candidate('make_fixtures_v2.py')
t = sub(t, 'Two changes: the package is bound', 'Four changes: TODAY.json is pinned to the digest the expected\n'
        'reasons were written against; cl417_lib.py runs from its hashed source, not from cached bytecode; the package is bound')
t = sub(t, "spec.loader.exec_module(L)",
        "with open(spec.origin, 'rb') as source:\n    exec(compile(source.read(), spec.origin, 'exec'), L.__dict__)")
put('make_fixtures_v2.py', t)

put('wsl_rehearsal_v2.sh', candidate('wsl_rehearsal_v2.sh'))

t = candidate('run_package_rehearsal_v2.sh')
t = sub(t, "re-listed on every exit after the record folder exists.  Exit 0 needs 136 PASS lines and 136 observation files.",
        "re-listed on every exit after the record folder exists (after an interruption that may precede the end of the WSL side; a forced kill\n"
        "# runs no re-hash).  Exit 0 needs the final check to be reached: 136 PASS lines and 136 observation files.")
t = sub(t, 'K=$D/harness_v2\n', 'K=$D/harness_v2_r2\n')
t = sub(t, '"$WK/harness_v2/wsl_rehearsal_v2.sh" "$WK/harness_v2"', '"$WK/harness_v2_r2/wsl_rehearsal_v2.sh" "$WK/harness_v2_r2"')
t = sub(t, 'mkdir "$R" || { echo "STOP: cannot make $R"; exit 3; }',
        'MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu-22.04 -- python3 --version > /dev/null < /dev/null || { echo "STOP: no WSL python"; exit 3; }\n'
        'mkdir "$R" || { echo "STOP: cannot make $R"; exit 3; }')
t = sub(t, '  trap - EXIT\n  bad=0\n',
        '  trap - EXIT\n  bad=0\n'
        '  [ "$code" != 0 ] || [ "$done_ok" = 1 ] || { echo "STOP: interrupted before the final check"; code=9; }\n')
t = sub(t, 'trap after EXIT\n', 'done_ok=\ntrap after EXIT\n')
t = sub(t, '> "$R/output.txt" 2> "$R/stderr.txt"\n', '< /dev/null > "$R/output.txt" 2> "$R/stderr.txt"\n')
t = sub(t, 'fi\nexit "$c"\n', 'fi\n[ "$c" != 0 ] || done_ok=1\nexit "$c"\n')
put('run_package_rehearsal_v2.sh', t)
