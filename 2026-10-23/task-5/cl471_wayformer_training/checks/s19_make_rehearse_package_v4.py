"""CL565 A and B: build checks/s19_rehearse_package_v4.py from checks/s18_rehearse_package_v3.py by asserted replacements.  Expectations fixed
here, before the first run.
Kept: every case with its setup, change, rc, word and reason, except these, changed by the rulings:
  - start: the two formal_tmp failures before the launch now answer START_NOT_STARTED, rc 5 (CL565 B);
  - release: the case "refused on an old line, then passes on a new one" becomes "refused as too new, then passes" (CL565 A, last list item);
  - release: every setup that starts v3.2 now waits in real time until the daemon's own waiting line is 155 s old before the case's change
    (r4 refuses a line younger than 150 s, so without the wait every release case would be refused for that reason first).
Added: start: three environment counter-cases (no TMPDIR, two TMPDIR entries, another value);  release: the reproduced loop-error case now
refused, 149 s refused / 151 s passes (a `date` shim fixes "now"), grep returning 2, a stopped daemon, an earlier loop error then normal
waiting (passes and prints the line);  other: the pre-switch look and its judge (absent, formal_tmp present, after the start).
The hung nvidia-smi cycle and the daemon-with-a-child case are in checks/s19_rehearse_release_cycle_v1.py (they change the world's stub).
Runs a group in parts: GROUP [PART NPARTS], cases whose number % NPARTS == PART."""
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
SRC, DST = 'checks/s18_rehearse_package_v3.py', 'checks/s19_rehearse_package_v4.py'
text = (H / SRC).read_text(encoding='utf-8')
before = text

TWO_TMPDIR = r'''exec /usr/bin/python3 -c 'import ctypes, os, sys
env = [k + "=" + v for k, v in os.environ.items()] + ["TMPDIR=" + os.environ.get("TMPDIR", "")]
args = ["/usr/bin/nohup"] + sys.argv[1:]
libc = ctypes.CDLL(None, use_errno=True)
A = (ctypes.c_char_p * (len(args) + 1))(*[a.encode() for a in args], None)
E = (ctypes.c_char_p * (len(env) + 1))(*[e.encode() for e in env], None)
libc.execve(b"/usr/bin/nohup", A, E)
raise SystemExit("execve failed")' "$@"'''


def once(old, new):
    global text
    assert text.count(old) == 1, (old[:90], text.count(old))
    text = text.replace(old, new)


once('"""CL555 package r3 (built by checks/s18_make_rehearse_package_v3.py from s14_rehearse_package_v2.py): positive and negative rehearsal',
     '"""CL565 package r4 (built by checks/s19_make_rehearse_package_v4.py from s18_rehearse_package_v3.py; see there what changed): positive and negative rehearsal')
once('import os\nimport re\n', 'import datetime\nimport os\nimport re\n')
once("'remote/stop_v3_1_r2.sh', 'remote/start_v3_2_r3.sh'\n", "'remote/stop_v3_1_r2.sh', 'remote/start_v3_2_r4.sh'\n")
once("CHECK, REL = 'remote/switch_check_v3_2_r2.sh', 'remote/release_hold_r3.sh'\n",
     "CHECK, REL = 'remote/switch_check_v3_2_r2.sh', 'remote/release_hold_r4.sh'\nLOOK = 'checks/s19_preswitch_look_142_v1.sh'\n")
once("def after_release():\n",
     "def line_age():\n"
     "    lines = [x for x in w.read(w.NEWLOG).splitlines() if x.strip()]\n"
     "    try:\n"
     "        return time.time() - datetime.datetime.strptime(lines[-1].split(' ', 1)[0], '%Y-%m-%dT%H:%M:%S%z').timestamp()\n"
     "    except (IndexError, ValueError):\n"
     "        return -1.0\n\n\n"
     "def age_line(at_least=155, limit=420):\n"
     "    \"\"\"r4 (CL565 A): wait in real time until the newest line of v3.2's log, the daemon's own, is at_least seconds old.\"\"\"\n"
     "    end = time.time() + limit\n"
     "    while time.time() < end:\n"
     "        if line_age() >= at_least:\n"
     "            return\n"
     "        time.sleep(1)\n"
     "    raise RuntimeError('the newest log line did not reach %d s' % at_least)\n\n\n"
     "def aged_started(**kw):\n"
     "    started(**kw)\n"
     "    age_line()\n\n\n"
     "def aged_then_passes():\n"
     "    \"\"\"CL565 A: refused for a too new line (already compared: nothing changed); once the line is 155 s old the same script passes.\"\"\"\n"
     "    age_line()\n"
     "    rc, lines = w.send(REL)\n"
     "    return rc == 0 and bool(lines) and lines[-1].startswith('RELEASED ') and after_release()\n\n\n"
     "def boundary(age):\n"
     "    \"\"\"r4: a waiting line stamped 10 s ago, and a date shim (this case's own directory) whose `date +%s` answers stamp + age.\"\"\"\n"
     "    def go():\n"
     "        t = int(time.time()) - 10\n"
     "        w.append(w.NEWLOG, '%s conditions A(lzf sums)=False B(gate1)=True\\n' % time.strftime('%Y-%m-%dT%H:%M:%S%z', time.localtime(t)))\n"
     "        shim('date', 'case \"$*\" in\\n  \"+%%s\") echo %d ;;\\n  *) exec /usr/bin/date \"$@\" ;;\\nesac' % (t + age))()\n"
     "    return go\n\n\n"
     "def earlier_loop_error():\n"
     "    \"\"\"r4: an old loop error line, then a waiting line 200 s old as the newest line (stamps older than the daemon's line: only the\n"
     "    newest line and the count of loop errors are read by the release).\"\"\"\n"
     "    t = time.time()\n"
     "    f = lambda s: time.strftime('%Y-%m-%dT%H:%M:%S%z', time.localtime(s))\n"
     "    w.append(w.NEWLOG, \"%s loop error OSError(28, 'No space left on device')\\n\" % f(t - 400))\n"
     "    w.append(w.NEWLOG, '%s conditions A(lzf sums)=False B(gate1)=True\\n' % f(t - 200))\n\n\n"
     "def released_and_printed():\n"
     "    return after_release() and any(x.startswith('LOOP_ERRORS 1 last=[') and x.endswith(\"loop error OSError(28, 'No space left on device')]\")\n"
     "                                   for x in S.get('lines', []))\n\n\n"
     "def look_judge(expect_pass):\n"
     "    def last():\n"
     "        S['look'] = S.get('look', 0) + 1\n"
     "        path = '/out/preswitch_%d.txt' % S['look']\n"
     "        w.put(path, '\\n'.join(S.get('lines', [])) + '\\n')\n"
     "        j = subprocess.run(['/usr/bin/python3', '-B', '/pkg/checks/s19_preswitch_judge_v1.py', path], stdout=subprocess.PIPE)\n"
     "        w.put(path + '.judge', j.stdout)\n"
     "        return (j.returncode == 0) == expect_pass\n"
     "    return last\n\n\n"
     "def after_release():\n")
once("    case('start r3 tmp directory cannot be made (shim)', t, shim('mkdir', 'exit 1'), START, 4, 'START_UNCONFIRMED', 'cannot create ' + TMPD,\n"
     "         path_first='/tmp/shim')\n"
     "    case('start r3 tmp directory of mode 755 (shim)', t, shim('mkdir', 'exec /usr/bin/mkdir -m 755 -- \"$4\"'), START, 4, 'START_UNCONFIRMED',\n"
     "         'owner or mode of ' + TMPD, path_first='/tmp/shim')\n",
     "    case('start r4 tmp directory cannot be made (shim)', t, shim('mkdir', 'exit 1'), START, 5, 'START_NOT_STARTED', 'cannot create ' + TMPD,\n"
     "         path_first='/tmp/shim')\n"
     "    case('start r4 tmp directory of mode 755 (shim)', t, shim('mkdir', 'exec /usr/bin/mkdir -m 755 -- \"$4\"'), START, 5, 'START_NOT_STARTED',\n"
     "         'owner or mode of ' + TMPD, path_first='/tmp/shim')\n"
     "    case('start r4 daemon without TMPDIR (nohup shim drops it)', t, shim('nohup', 'unset TMPDIR\\nexec /usr/bin/nohup \"$@\"'), START, 4,\n"
     "         'START_UNCONFIRMED', 'not one TMPDIR in the environment of', path_first='/tmp/shim')\n"
     "    case('start r4 daemon with two TMPDIR entries (nohup shim)', t, shim('nohup', " + repr(TWO_TMPDIR) + "), START, 4,\n"
     "         'START_UNCONFIRMED', 'not one TMPDIR in the environment of', path_first='/tmp/shim')\n"
     "    case('start r4 daemon with another TMPDIR (nohup shim)', t, shim('nohup', 'export TMPDIR=/tmp3/thsxw_wf/other_tmp\\nexec /usr/bin/nohup \"$@\"'),\n"
     "         START, 4, 'START_UNCONFIRMED', 'TMPDIR of ', path_first='/tmp/shim')\n")
once("def ready():\n    started(prods=P)\n", "def ready():\n    started(prods=P)\n    age_line()  # r4\n")
assert text.count('lambda: started(prods=') == 4, text.count('lambda: started(prods=')
text = text.replace('lambda: started(prods=', 'lambda: aged_started(prods=')
once("    case('release r3 refused on an old line, then passes on a new one', ready, wait_line(3 * 3600), REL, 3, N, 's old (the bound is 720 s)',\n"
     "         last=fresh_then_passes)\n",
     "    case('release r4 refused as too new, then passes once the line is 155 s old', lambda: started(prods=P), None, REL, 3, N,\n"
     "         'the newest log line is only', last=aged_then_passes)\n"
     "    case('release r4 the reproduced case: a loop error, then a fresh waiting line', ready,\n"
     "         then(now_line(\"loop error OSError(28, 'No space left on device')\"), wait_line(0)), REL, 3, N, 'the newest log line is only')\n"
     "    case('release r4 line 149 s old (date shim)', ready, boundary(149), REL, 3, N, 'the newest log line is only 149 s old', path_first='/tmp/shim')\n"
     "    case('release r4 line 151 s old passes (date shim)', ready, boundary(151), REL, 0, 'RELEASED', last=after_release, path_first='/tmp/shim')\n"
     "    case('release r4 grep returns 2 (shim)', ready, shim('grep', 'case \"$*\" in\\n  *make_frozen*) exit 2 ;;\\nesac\\nexec /usr/bin/grep \"$@\"'),\n"
     "         REL, 3, N, 'or is unreadable', path_first='/tmp/shim')\n"
     "    case('release r4 daemon stopped (T)', ready, freeze_process(2), REL, 3, N, 'never asleep without a child')\n"
     "    case('release r4 an earlier loop error, then normal waiting: passes and prints it', ready, earlier_loop_error, REL, 0, 'RELEASED',\n"
     "         last=released_and_printed)\n")
once("    d, N = T + '/pilot2', 'PILOT_STOP_REFUSED'\n",
     "    case('preswitch look: all absent before the switch', w.fresh, None, LOOK, 0, 'END_PRESWITCH', last=look_judge(True))\n"
     "    case('preswitch look: formal_tmp exists', w.fresh, lambda: os.mkdir(T + '/formal_tmp'), LOOK, 0, 'END_PRESWITCH', last=look_judge(False))\n"
     "    case('preswitch look: after start r4', started, None, LOOK, 0, 'END_PRESWITCH', last=look_judge(False))\n\n"
     "    d, N = T + '/pilot2', 'PILOT_STOP_REFUSED'\n")
once("    last = lines[-1] if lines else ''\n", "    last = lines[-1] if lines else ''\n    S['lines'] = lines\n")
once("(c['script'] in (CHECK, CMP))", "(c['script'] in (CHECK, CMP, LOOK))")
once("    group = sys.argv[1]\n", "    group = sys.argv[1]\n    part, parts = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)\n")
once("    for number, c in enumerate(cases):\n", "    for number, c in enumerate(cases):\n        if number % parts != part:\n            continue\n")
once("    print('PACKAGE_REHEARSAL group=%s cases=%d differences=%d' % (group, len(cases), results.count(False)))\n",
     "    print('PACKAGE_REHEARSAL group=%s part=%d/%d cases=%d of %d differences=%d' % (group, part, parts, len(results), len(cases), results.count(False)))\n")

assert '\r' not in text
compile(text, DST, 'exec')
with open(H / DST, 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
d = difflib.unified_diff(before.splitlines(), text.splitlines(), SRC, DST, lineterm='', n=0)
with open(H / 'records/s19_rehearse_package_v3_v4.diff', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(d) + '\n')
print('GENERATED %s %s' % (hashlib.sha256(text.encode('utf-8')).hexdigest(), DST))
