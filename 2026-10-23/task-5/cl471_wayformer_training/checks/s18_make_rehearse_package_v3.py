"""CL555 ruling 1: build checks/s18_rehearse_package_v3.py from checks/s14_rehearse_package_v2.py by asserted replacements.
Every one of the 131 cases keeps its setup, change, script role, rc, word and reason; START and REL now name the r3 files.
Added (expectations fixed here, before the first run): 4 start cases and 6 release cases of CL555 ruling 1 and its three additions."""
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
SRC, DST = 'checks/s14_rehearse_package_v2.py', 'checks/s18_rehearse_package_v3.py'
text = (H / SRC).read_text(encoding='utf-8')
before = text


def once(old, new):
    global text
    assert text.count(old) == 1, (old, text.count(old))
    text = text.replace(old, new)


once('"""CL528 package r2: positive and negative rehearsal',
     '"""CL555 package r3 (built by checks/s18_make_rehearse_package_v3.py from s14_rehearse_package_v2.py): positive and negative rehearsal')
once("MIG, STOP, START = 'remote/migrate_v3_2_r2.sh', 'remote/stop_v3_1_r2.sh', 'remote/start_v3_2_r2.sh'\n"
     "CHECK, REL = 'remote/switch_check_v3_2_r2.sh', 'remote/release_hold_r2.sh'\n",
     "MIG, STOP, START = 'remote/migrate_v3_2_r2.sh', 'remote/stop_v3_1_r2.sh', 'remote/start_v3_2_r3.sh'\n"
     "CHECK, REL = 'remote/switch_check_v3_2_r2.sh', 'remote/release_hold_r3.sh'\n"
     "TMPD = '/tmp3/thsxw_wf/formal_tmp'\n")
once("def after_release():\n",
     "def after_start_tmpdir():\n"
     "    \"\"\"r3: the daemon's environment holds exactly TMPDIR=TMPD, and TMPD is an empty, real directory of mode 700.\"\"\"\n"
     "    pids = w.daemons(2)\n"
     "    if not (after_start() and len(pids) == 1 and os.path.isdir(TMPD) and not os.path.islink(TMPD)):\n"
     "        return False\n"
     "    with open('/proc/%d/environ' % pids[0], 'rb') as f:\n"
     "        env = [e for e in f.read().split(b'\\0') if e.startswith(b'TMPDIR=')]\n"
     "    return env == [b'TMPDIR=' + TMPD.encode()] and os.stat(TMPD).st_mode & 0o777 == 0o700 and os.listdir(TMPD) == []\n\n\n"
     "def wait_line(age):\n"
     "    \"\"\"Append a waiting line to v3.2's log, stamped `age` seconds before now (negative: in the future), as the daemon stamps it.\"\"\"\n"
     "    def go():\n"
     "        stamp = time.strftime('%Y-%m-%dT%H:%M:%S%z', time.localtime(time.time() - age))\n"
     "        w.append(w.NEWLOG, '%s conditions A(lzf sums)=False B(gate1)=True\\n' % stamp)\n"
     "    return go\n\n\n"
     "def now_line(s):\n"
     "    return lambda: w.append(w.NEWLOG, '%s %s\\n' % (time.strftime('%Y-%m-%dT%H:%M:%S%z'), s))\n\n\n"
     "def fresh_then_passes():\n"
     "    \"\"\"CL555 ruling 1 addition 1: after the refusal (already compared: nothing changed), a new waiting line lets the release pass.\"\"\"\n"
     "    wait_line(5)()\n"
     "    rc, lines = w.send(REL)\n"
     "    return rc == 0 and bool(lines) and lines[-1].startswith('RELEASED ') and after_release()\n\n\n"
     "def after_release():\n")
once("    case('start with /home read-only', t, home_read_only, START, 0, 'STARTED_V32', last=after_start)\n",
     "    case('start with /home read-only', t, home_read_only, START, 0, 'STARTED_V32', last=after_start)\n"
     "    case('start r3 sets TMPDIR of the daemon', t, None, START, 0, 'STARTED_V32', last=after_start_tmpdir)\n"
     "    case('start r3 tmp directory exists', t, lambda: os.mkdir(TMPD), START, 3, A, 'exists: ' + TMPD)\n"
     "    case('start r3 tmp directory cannot be made (shim)', t, shim('mkdir', 'exit 1'), START, 4, 'START_UNCONFIRMED', 'cannot create ' + TMPD,\n"
     "         path_first='/tmp/shim')\n"
     "    case('start r3 tmp directory of mode 755 (shim)', t, shim('mkdir', 'exec /usr/bin/mkdir -m 755 -- \"$4\"'), START, 4, 'START_UNCONFIRMED',\n"
     "         'owner or mode of ' + TMPD, path_first='/tmp/shim')\n")
once("    case('release /tmp3 low', ready, small_tmp3, REL, 3, N, 'the line is')\n",
     "    case('release r3 newest line 3 h old', ready, wait_line(3 * 3600), REL, 3, N, 's old (the bound is 720 s)')\n"
     "    case('release r3 newest line 730 s old', ready, wait_line(730), REL, 3, N, 's old (the bound is 720 s)')\n"
     "    case('release r3 newest line 700 s old passes', ready, wait_line(700), REL, 0, 'RELEASED', last=after_release)\n"
     "    case('release r3 newest line from the future', ready, wait_line(-3600), REL, 3, N, 'from the future')\n"
     "    case('release r3 newest line a fresh ENOSPC loop error', ready, now_line(\"loop error OSError(28, 'No space left on device')\"), REL, 3, N,\n"
     "         'not a waiting line')\n"
     "    case('release r3 refused on an old line, then passes on a new one', ready, wait_line(3 * 3600), REL, 3, N, 's old (the bound is 720 s)',\n"
     "         last=fresh_then_passes)\n"
     "    case('release /tmp3 low', ready, small_tmp3, REL, 3, N, 'the line is')\n")

assert '\r' not in text
with open(H / DST, 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
d = difflib.unified_diff(before.splitlines(), text.splitlines(), SRC, DST, lineterm='', n=0)
with open(H / 'records/s18_rehearse_package_v2_v3.diff', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(d) + '\n')
print('GENERATED %s %s' % (hashlib.sha256(text.encode('utf-8')).hexdigest(), DST))
