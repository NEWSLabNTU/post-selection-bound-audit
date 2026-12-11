"""CL565 W4: build checks/s19_drill_watch_v4.py from checks/s18_drill_watch_v3.py so that every kept v3 line is copied, not retyped.
Kept lines get only the renames s18_watch_alarm_v3.py -> s19_watch_alarm_v3_1.py and watch_v5_3.py -> watch_v5_4.py; the v3 lines replaced
here are exactly those listed in checks/s19_watch_v5_4.reason.txt (section W4), each asserted by its first characters; the new items are
inserted at fixed v3 line numbers.  Output is an exclusive create; its SHA-256 is printed.  Nothing is run.
usage (from the task directory): python -B checks/s19_build_drill_v4.py"""
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
V3_SHA = 'a9c7d9fe1fcc0ae4e54f7ffbff43c646beb4f2b485031a6a9925b38e42c9212d'
raw = (H / 'checks/s18_drill_watch_v3.py').read_bytes()
assert hashlib.sha256(raw).hexdigest() == V3_SHA
v3 = raw.decode('utf-8').splitlines()
assert len(v3) == 551 and v3[13] == 'import contextlib'

DOC = r'''"""CL565 section 1 C + CL570 X1: drill v4 of watcher v5.4, alarm v3.1, process check v3 (unchanged) and probe v5.3, on this PC, on
synthetic rounds and with a replaced ssh.  Nothing is sent to 142.  Expectations are fixed here before the first run.
Every item of checks/s18_drill_watch_v3.py is kept with its expectation, except the lines listed in checks/s19_watch_v5_4.reason.txt
(section W4) and in CHANGED_V3 below; the item "V3 items kept verbatim" checks every other line against the v3 file (sha256 pinned).
 A  replay: v3's cases (B7 now reports row numbers), then for every new or changed v3.1 event a case that must fire and one that must not.
 B  the process: v3's items, then: a repeated seq after the acknowledged row (ALARM_V3-2), stale_log's row number, old_probe with a row
    appended after ARMED (fires) and with a v5.3 row appended (does not).
 C  watcher v5.4: v3's items with --probe-sha256, then (CL570 X1): wrong digest at start (exit 3, nothing sent), probe replaced while
    running (exit 4, next round not sent), digest in pid file and rows, absolute LOG, malformed option.
 D  process check v3: v3's items, then main() on the pid file watcher v5.4 really wrote (ALARM_V3-12).
 E  constants against records/s18_deadlines_1.txt (v3's item) and records/s19_deadlines_2.txt.
 F  probe v5.3 against probe v5.2 (v5.1 lies inside v5.2, drill 3); ecc_both with stand-ins and one real hanging child; last_epoch; flags.
Not covered: the real ssh to 142 and the probe's main() (pgrep, /proc, os.statvfs, nvidia-smi exist only there); the combined ECC query on
real hardware; real watcher and alarm processes over days; pid reuse under tasklist.
usage (from the task directory): python -B checks/s19_drill_watch_v4.py s19_watch_drill_4"""
'''

INS = {}  # v3 line number -> text inserted after it
REP = {}  # v3 first line -> (v3 last line, prefix of first, prefix of last, replacement text)

INS[24] = ('import sys', r'''import threading
''')

INS[146] = ("R2V = 'formal-s20261006-v2'", r'''# ---- v3.1 (CL565 W1, W3): a probe v5.3 reading carries four more fields; D_RESTART and D_THIRD are A's constants
NEW.update(ecc_gpu1={'uncorrected': 0, 'corrected': 0, 'mode': 'Enabled'}, restart_pending=[], third_started=False, alerted=[])
RS, DT = A.D_RESTART, A.D_THIRD
''')

REP[275] = (278, "case_at('v3 B7 the same seq twice'", "case_at('v3 B7 on a failed reading too'", r'''case_at('v3 B7 the same seq twice', [1, 2, 2], [d(), d(), d()], [1, 2, 3], '', '', 'duplicate_seq')
case_at('v3 B7 a lower seq comes after the largest', [1, 3, 2, 4], [d(), d(), d(), d()], [1, 2, 3, 4], '', '', 'duplicate_seq', '')
case_at('v3 B7 increasing seqs with a gap', [1, 2, 5], [d(), d(), d()], [1, 2, 3], '', '', '')
case_at('v3 B7 on a failed reading too', [1, 2, 2], [d(), ERR, ERR], [1, 2, 3], '', '', 'duplicate_seq,unreadable_twice')

# ---- v3.1 new and changed events (CL565 W3): each a case that must fire and one that must not
ended = dict(frozen, runs={R1: 'interrupted_unused', R2: 'running'}, trainers=1, interrupted=[R1])
one = dict(frozen, runs={R1: 'finished', R2: 'running'}, finished=[R1], trainers=1)
left = dict(frozen, runs={R1: 'finished', R2: 'interrupted_unused'}, finished=[R1], alerted=[R2], interrupted=[R2], third_started=True,
            trainers=0)


def endt(t, **kw):
    """20261006 v1 interrupted, 20261007 training (its timing file 5 s old) at T0 + t."""
    x = dict(ended, timing={R2: tm(t - 5)})
    x.update(kw)
    return e(t, **x)


def onet(t, **kw):
    """20261006 v1 finished, 20261007 training (its timing file 5 s old) at T0 + t."""
    x = dict(one, timing={R2: tm(t - 5)})
    x.update(kw)
    return e(t, **x)


case('v31 restart_overdue: pending past D_RESTART', [train(0), endt(600, restart_pending=[R1]), endt(600 + RS + 1, restart_pending=[R1])],
     START, 'interruption', 'restart_overdue')
case('v31 restart_overdue: not at the deadline', [train(0), endt(600, restart_pending=[R1]), endt(600 + RS, restart_pending=[R1])],
     START, 'interruption', '')
case('v31 restart_overdue: once per run', [train(0), endt(600, restart_pending=[R1]), endt(600 + RS + 1, restart_pending=[R1]),
                                            endt(600 + RS + 601, restart_pending=[R1])], START, 'interruption', 'restart_overdue', '')
case('v31 restart_overdue: a lost restart (no flag, no alert)', [train(0), endt(600), endt(600 + RS + 1)], START, 'interruption', 'restart_overdue')
case('v31 restart_overdue: not for an alerted run', [train(0), endt(600, alerted=[R1]), endt(600 + RS + 1, alerted=[R1])],
     START, 'interruption', '')
case('v31 restart_overdue: not once the next version is in the state',
     [train(0), endt(600, restart_pending=[R1]),
      e(600 + RS + 1, runs={R1: 'interrupted_unused', R2V: 'running', R2: 'running'}, trainers=2, interrupted=[R1],
        timing={R2V: tm(600 + RS - 4), R2: tm(600 + RS - 4)}, **frozen)],
     START, 'interruption', 'run_started,second_run_version')
case('v31 third_seed_overdue past D_THIRD', [train(0), onet(600), onet(600 + DT + 1)], START, 'seed_finished', 'third_seed_overdue')
case('v31 third_seed_overdue: not at the deadline', [train(0), onet(600), onet(600 + DT)], START, 'seed_finished', '')
case('v31 third_seed_overdue: not once third_started', [train(0), onet(600), onet(600 + DT + 1, third_started=True)], START, 'seed_finished', '')
case('v31 no_run_left once nothing can start again', [train(0), e(600, **left), e(600 + DT + 1, **left)],
     START, 'interruption,seed_finished', 'no_run_left')
case('v31 no_run_left: not inside the third-seed window', [train(0), e(600, **left), e(600 + DT, **left)], START, 'interruption,seed_finished', '')
case('v31 no_run_left: not while a restart is pending', [train(0), e(600, **dict(left, alerted=[], restart_pending=[R2])),
                                                          e(600 + RS + 1, **dict(left, alerted=[], restart_pending=[R2]))],
     START, 'interruption,seed_finished', 'restart_overdue')
case('v31 no_run_left: not when all three finished', [train(0), e(600, runs={R1: 'finished', R2: 'finished', R3: 'finished'},
                                                                  finished=[R1, R2, R3], third_started=True, trainers=0, **frozen)],
     START, 'run_started,seed_finished')
case('v31 state_stale in the launch window after D_LAUNCH', [e(0, **frozen), e(L + 1, state_mtime=T0 + L + 1 - SS - 1, **frozen)],
     'sums_written,frozen', 'launch_overdue,state_stale')
case('v31 state_stale in the freeze window after D_FREEZE', [e(0, **summed), e(F + 1, state_mtime=T0 + F + 1 - SS - 1, **summed)],
     'sums_written', 'freeze_overdue,state_stale')
case('v31 state_stale: not inside a restart window', [train(0), endt(600, state_mtime=T0 + 600 - SS - 1)], START, 'interruption')
case('v31 state_stale after the restart window', [train(0), endt(600), endt(600 + RS + 1, state_mtime=T0 + 600 + RS + 1 - SS - 1)],
     START, 'interruption', 'restart_overdue,state_stale')
case('v31 state_stale: not inside the third-seed window', [train(0), onet(600, state_mtime=T0 + 600 - SS - 1)], START, 'seed_finished')
case('v31 state_stale after the third-seed window', [train(0), onet(600), onet(600 + DT + 1, state_mtime=T0 + 600 + DT + 1 - SS - 1)],
     START, 'seed_finished', 'third_seed_overdue,state_stale')
case('v31 ECC: GPU 1 uncorrected grew', [e(0), e(600, ecc_gpu1=ecc(1))], '', 'ecc_uncorrected_grew')
case('v31 ECC: GPU 1 corrected only does not wake', [e(0), e(600, ecc_gpu1=ecc(0, 5))], '', '')
case('v31 ECC: a failed GPU 1 query is skipped, growth still seen', [e(0), e(600, ecc_gpu1='query failed: x'), e(1200, ecc_gpu1=ecc(2))],
     '', '', 'ecc_uncorrected_grew')
case('v31 freeze_overdue: not on an unreadable state after the freeze',
     [train(0), train(F + 1, state_readable=False, prepared=False, runs={R1: 'in_log_only', R2: 'in_log_only'}, timing={})],
     START, 'state_unreadable')
case('v31 launch_overdue: not on an unreadable state and a missing log',
     [train(0), train(L + 1, state_readable=False, prepared=False, runs={}, timing={}, log_present=False)],
     START, 'daemon_log_shrank,state_unreadable')


def case_armed(name, seq, armed, *expect):
    """As case(), with the number of rows the alarm process found when it armed (old_probe)."""
    done[0] += 1
    got = [set(e) for _, e in A.replay(rows(seq), armed)]
    want = [set(e.split(',')) if e else set() for e in expect]
    shown.update(*got)
    ok = got == want
    print('%s %-48s | observed %s' % ('OK  ' if ok else 'DIFF', name, [sorted(x) for x in got]))
    if not ok:
        bad.append(name)


case_armed('v31 old_probe: first good round after arming lacks server_epoch', [d(), d()], 1, '', 'old_probe')
case_armed('v31 old_probe: first good round after arming has it', [d(), e(600)], 1, '', '')
case_armed('v31 old_probe: rounds before arming are not judged', [d(), d(), e(1200)], 2, '', '', '')
case_armed('v31 old_probe: a failed reading is not a good round', [d(), ERR, d()], 1, '', '', 'old_probe')
case_armed('v31 old_probe: judged once per arming', [d(), d(), d()], 1, '', 'old_probe', '')
case_armed('v31 old_probe: an empty log at arming', [d()], 0, 'old_probe')
''')

REP[348] = (349, "check('B v3 B7 a duplicate seq wakes through the process'", "got = alarm(dup, '--after', '2', '--until-idle')",
            r'''check('B v3 B7 a duplicate seq wakes through the process', got == (10, (3, 'duplicate_seq')), got)
got = alarm(dup, '--after', '3', '--until-idle')
''')

INS[354] = ("check('B v3 a v5.2 round missing a field is a bad round'", r'''
# ---- v3.1 through the process (ALARM_V3-2, ALARM_V3-10, ALARM_V3-3)


def alarm_text(log, *args):
    k[0] += 1
    pid = OUT / ('alarm_%d.pid' % k[0])
    p = subprocess.run([sys.executable, '-B', str(H / 'checks/s19_watch_alarm_v3_1.py'), '--log', str(log), '--pid-file', str(pid), '--poll', '0.2']
                       + list(args), stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30)
    return p.returncode, p.stdout.decode()


def seq_log(name, seqs, seq):
    p = OUT / name
    with open(p, 'x', encoding='utf-8', newline='\n') as f:
        for r in rows_at(seqs, seq):
            f.write('ROUND %s\n' % json.dumps(r))
    return p


three = [d(), d(hold=False), d(hold=False, daemon=[])]
rc, text = alarm_text(seq_log('dup_after.log', [1, 2, 2], three), '--after', '2')
check('B v31 a repeated seq after the acknowledged row wakes with its events', rc == 10 and 'EVENT seq=3 daemon_gone,duplicate_seq own_seq=2' in text,
      (rc, text.splitlines()[-1:]))
rc, text = alarm_text(seq_log('nodup_after.log', [1, 2, 3], three), '--after', '2')
check('B v31 increasing seqs: no duplicate_seq', rc == 10 and 'EVENT seq=3 daemon_gone own_seq=3' in text, (rc, text.splitlines()[-1:]))
rc, text = alarm_text(seq_log('stale_rows.log', [1, 3, 2], [d(), d(), d()]), '--after', '3', '--stale', '1')
check('B v31 stale_log gives the row count and the own seq', rc == 11 and 'EVENT seq=3 stale_log own_seq=2' in text, (rc, text.splitlines()[-1:]))


def live(name, first, appended, *args):
    """The alarm armed on a one-row log; one row appended (as the watcher would) after it printed ARMED."""
    log = write_log(name, [first])
    k[0] += 1
    p = subprocess.Popen([sys.executable, '-B', str(H / 'checks/s19_watch_alarm_v3_1.py'), '--log', str(log), '--pid-file',
                          str(OUT / ('alarm_%d.pid' % k[0])), '--poll', '0.2'] + list(args), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    armed_line = p.stdout.readline().decode()
    with open(log, 'a', encoding='utf-8', newline='\n') as f:
        f.write('ROUND %s\n' % json.dumps(dict(seq=2, epoch=time.time(), data=appended)))
    try:
        out, _ = p.communicate(timeout=30)
    except subprocess.TimeoutExpired:
        p.kill()
        out, _ = p.communicate()
        return None, armed_line + out.decode()
    return p.returncode, armed_line + out.decode()


rc, text = live('live_old.log', d(), d())
check('B v31 old_probe: a v5.1 round after ARMED wakes', rc == 10 and 'rows=1' in text and 'EVENT seq=2 old_probe own_seq=2' in text,
      (rc, text.splitlines()))
rc, text = live('live_new.log', e(0), e(0), '--stale', '2')
check('B v31 old_probe: a v5.3 round after ARMED does not', rc == 11 and 'rows=1' in text and 'EVENT seq=2 stale_log own_seq=2' in text
      and 'old_probe' not in text, (rc, text.splitlines()))
''')

INS[362] = ("         ('missing program'", r'''PSHA = hashlib.sha256((H / 'remote/watch_probe_v5_3.py').read_bytes()).hexdigest()  # CL570 X1: the digest given as --probe-sha256
''')

REP[368] = (368, "    got = V.main(['--log', str(wlog)", "    got = V.main(['--log', str(wlog)", r'''    got = V.main(['--log', str(wlog), '--pid-file', str(OUT / ('watch_%d.pid' % i)), '--once', '--probe-sha256', PSHA])
''')

REP[377] = (377, "probe = (H / 'remote/watch_probe_v5_2.py')", "probe = (H / 'remote/watch_probe_v5_2.py')", r'''probe = (H / 'remote/watch_probe_v5_3.py').read_bytes()
''')

REP[381] = (381, "got = V.main(['--log', str(wlog2)", "got = V.main(['--log', str(wlog2)", r'''got = V.main(['--log', str(wlog2), '--pid-file', str(OUT / 'watch_sha.pid'), '--once', '--probe-sha256', PSHA])
''')

REP[383] = (383, "check('C v5.3 sends exactly the bytes of probe v5.2'", "check('C v5.3 sends exactly the bytes of probe v5.2'",
            r'''check('C v5.4 sends exactly the bytes of probe v5.3', got == 0 and last.get('data', {}).get('sha') == hashlib.sha256(probe).hexdigest(),
''')

REP[385] = (392, 'w52, w53 = ', "check('C v5.3 code differs from v5.2 only in the probe file name'", r'''w53, w54 = [(H / r).read_text(encoding='utf-8') for r in ('remote/watch_v5_3.py', 'remote/watch_v5_4.py')]
cli = [re.findall(r"ap\.add_argument\([^\n]*\)", x) for x in (w53, w54)]
check('C v5.4 CLI is v5.3 plus --probe-sha256 (CL570 X1)', cli[1] == cli[0] + ["ap.add_argument('--probe-sha256', required=True, type=sha256_hex)"]
      and len(cli[0]) == 4, cli[1])
cmd = [re.search(r"^COMMAND = \[.*?'/usr/bin/python3 -I -S -'\]$", x, re.M | re.S).group(0) for x in (w53, w54)]
check('C v5.4 ssh command line equals v5.3', cmd[0] == cmd[1], cmd[1][-60:])
gone = [x for x in w53[w53.index('\nimport '):].splitlines() if x not in w54.splitlines()]
keys = ["read_bytes().replace(b'\\r\\n', b'\\n')", "os.getpid(), a.log))", "row = {'seq': seq}"]
check('C v5.4 drops exactly three v5.3 lines (CRLF change, pid-file write, row start)', len(gone) == 3
      and all(sum(k_ in x for x in gone) == 1 for k_ in keys), gone)

# ---- v5.4 (CL570 X1; PROBE_WATCHER-6, ALARM_V3-12): the digest at start and before every send, pid file and rows
pidtext = (OUT / 'watch_sha.pid').read_text(encoding='utf-8')
check('C v5.4 pid file: absolute LOG and the probe digest', re.search(r'^LOG (.+)$', pidtext, re.M).group(1) == str(wlog2.resolve())
      and re.search(r'^PROBE (.+) ([0-9a-f]{64})$', pidtext, re.M).group(2) == PSHA
      and re.search(r'^PROBE (.+) ', pidtext, re.M).group(1).endswith('watch_probe_v5_3.py'), pidtext.splitlines())
sent16 = [json.loads(x[6:]).get('probe_sha256_16') for p_ in (wlog, wlog2) for x in p_.read_text(encoding='utf-8').splitlines() if x.startswith('ROUND ')]
check('C v5.4 every round records the first 16 hex of the sent digest', len(sent16) == len(WATCH) + 1 and set(sent16) == {PSHA[:16]},
      (len(sent16), set(sent16)))
rel = os.path.relpath(OUT / 'watch_rel.log')
got = V.main(['--log', rel, '--pid-file', str(OUT / 'watch_rel.pid'), '--once', '--probe-sha256', PSHA])
logged = re.search(r'^LOG (.+)$', (OUT / 'watch_rel.pid').read_text(encoding='utf-8'), re.M).group(1)
check('C v5.4 a relative --log is recorded absolute', got == 0 and os.path.isabs(logged) and logged == str(pathlib.Path(rel).resolve()),
      (got, rel, logged))
mark_py, mark_ok, mark_no = OUT / 'mark_standin.py', OUT / 'sent_marker_ok.txt', OUT / 'sent_marker_wrong.txt'
with open(mark_py, 'x', encoding='utf-8', newline='\n') as f:
    f.write("import sys\nopen(sys.argv[1], 'x').close()\nsys.stdin.buffer.read()\nprint('PROBE {}')\n")
V.COMMAND = [sys.executable, '-B', str(mark_py), str(mark_ok)]
got = V.main(['--log', str(OUT / 'watch_mark.log'), '--pid-file', str(OUT / 'watch_mark.pid'), '--once', '--probe-sha256', PSHA])
check('C v5.4 matching digest: the stand-in ssh is called (control for the next item)', got == 0 and mark_ok.exists(), (got, mark_ok.exists()))
V.COMMAND = [sys.executable, '-B', str(mark_py), str(mark_no)]
wrong = '0' * 64
wlog3 = OUT / 'watch_wrong.log'
got = V.main(['--log', str(wlog3), '--pid-file', str(OUT / 'watch_wrong.pid'), '--once', '--probe-sha256', wrong])
lines3 = wlog3.read_text(encoding='utf-8').splitlines() if wlog3.exists() else []
check('C v5.4 wrong digest at start: exit 3, nothing sent, no pid file, one line why', got == 3 and not mark_no.exists()
      and not (OUT / 'watch_wrong.pid').exists() and len(lines3) == 1 and lines3[0].startswith('PROBE_MISMATCH ')
      and ' at start: ' in lines3[0] and PSHA in lines3[0] and wrong in lines3[0], (got, mark_no.exists(), lines3))
same, other = OUT / 'probe_same', OUT / 'probe_other'
same.mkdir()
other.mkdir()
with open(same / 'watch_probe_v5_3.py', 'xb') as f:
    f.write(probe)
with open(other / 'watch_probe_v5_3.py', 'xb') as f:
    f.write(probe + b'# replaced\n')
HERE0 = V.HERE
V.COMMAND = py + ["import hashlib, sys; print('PROBE {\"sha\": \"%s\"}' % hashlib.sha256(sys.stdin.buffer.read()).hexdigest())"]
wlog4 = OUT / 'watch_replaced.log'
box = {}
V.HERE = same
th = threading.Thread(target=lambda: box.update(rc=V.main(['--log', str(wlog4), '--pid-file', str(OUT / 'watch_replaced.pid'), '--interval', '3',
                                                           '--probe-sha256', PSHA])), daemon=True)
th.start()
until = time.monotonic() + 20
while time.monotonic() < until and not (wlog4.exists() and 'ROUND ' in wlog4.read_text(encoding='utf-8')):
    time.sleep(0.05)
V.HERE = other
th.join(30)
V.HERE = HERE0
lines4 = wlog4.read_text(encoding='utf-8').splitlines() if wlog4.exists() else []
r4 = [json.loads(x[6:]) for x in lines4 if x.startswith('ROUND ')]
m4 = [x for x in lines4 if x.startswith('PROBE_MISMATCH ')]
check('C v5.4 probe replaced while running: exit 4, the next round not sent', box.get('rc') == 4 and not th.is_alive() and len(r4) == 1
      and r4[0].get('data', {}).get('sha') == PSHA and len(m4) == 1 and ' before round 2: ' in m4[0], (box, len(r4), m4))
codes, buf = [], io.StringIO()
for bad_opt in (['--probe-sha256', PSHA.upper()], ['--probe-sha256', PSHA[:63]], []):
    with contextlib.redirect_stderr(buf):
        try:
            V.main(['--log', str(OUT / 'watch_opt.log'), '--pid-file', str(OUT / 'watch_opt.pid'), '--once'] + bad_opt)
            codes.append(None)
        except SystemExit as exc:
            codes.append(exc.code)
check('C v5.4 a missing or malformed --probe-sha256 is a usage error (exit 2), nothing written', codes == [2, 2, 2]
      and not (OUT / 'watch_opt.log').exists() and not (OUT / 'watch_opt.pid').exists(), codes)
''')

INS[453] = ("check('D the real tasklist lists this drill as python.exe", r'''PC.tasklist_pids = lambda: (0, {me})
rc, text = run_pc(OUT / 'watch_sha.pid', pidfile('a_real.pid', me))
check('D process check v3 on the pid file watcher v5.4 wrote (ALARM_V3-12)', rc == 0 and 'WATCHER_V53 alive=True' in text
      and ('log=%s ' % wlog2.resolve()) in text, text.splitlines()[-3:])
''')

INS[461] = ("check('E constants equal records/s18_deadlines_1.txt'", r'''d2 = (H / 'records/s19_deadlines_2.txt').read_text(encoding='utf-8')
want2 = {k_: int(v) for k_, v in re.findall(r'^CONST ([A-Z_]+) (\d+)$', d2, re.M)}
have2 = dict(have, D_RESTART=A.D_RESTART, D_THIRD=A.D_THIRD)
check('E v3.1 constants equal records/s19_deadlines_2.txt', have2 == want2 and len(want2) == 12 and A.D_RESTART == A.D_LAUNCH
      and A.D_THIRD == A.D_LAUNCH + 600, sorted(set(have2.items()) ^ set(want2.items())) or sorted(have2.items()))
''')

REP[464] = (478, 'p51 = ', 'writes = re.findall(', r'''p52 = (H / 'remote/watch_probe_v5_2.py').read_text(encoding='utf-8')
p53 = probe.decode('utf-8')
L52, L53 = p52.splitlines(), p53.splitlines()
kept = [x for x in L52 if "d['" in x or 'pids(' in x or 'roots(' in x]
missing = [x for x in kept if x not in L53]
check('F W1 v5.2 count, pattern and field lines kept (v5.1 inside them)', len(kept) >= 34
      and missing == ["    d['log_last_epoch'] = line_epoch(lines[-1]) if lines else None"], (len(kept), missing))
ll = [x for x in L52 if "'nvidia-smi', '-L'" in x]
check('F W1 the nvidia-smi -L call is unchanged', len(ll) == 1 and ll[0] in L53, ll)
check('F W1 pgrep patterns unchanged', re.findall(r"pids\('([^']+)'\)", p52) == re.findall(r"pids\('([^']+)'\)", p53), re.findall(r"pids\('([^']+)'\)", p53))
fields = []
for src_ in (p52, p53):
    first = re.search(r"^    d = \{(.*)\}$", src_, re.M).group(1)
    fields.append(set(re.findall(r"d\['([a-z0-9_]+)'\]", src_)) | set(re.findall(r"'([a-z0-9_]+)': ", first)))
check('F W1 exactly four new fields over v5.2', fields[0] <= fields[1] and fields[1] - fields[0] == {'ecc_gpu1', 'restart_pending', 'third_started', 'alerted'},
      sorted(fields[1] - fields[0]))
writes = re.findall(r"open\([^)]*['\"][wax+]b?['\"]|os\.(?:makedirs|mkdir|remove|unlink|rename|replace|rmdir|symlink|link|chmod|truncate)\(|shutil", p53)
''')

REP[480] = (480, "check('F the probe ends with one main() call'", "check('F the probe ends with one main() call'", r'''check('F the probe ends with one main() call', p53.endswith('\n\nmain()\n') and p53.count('\nmain()') == 1, p53[-12:])
''')

REP[482] = (482, 'exec(compile(p52', 'exec(compile(p52', r'''exec(compile(p53[:-len('main()\n')], 'watch_probe_v5_3.py', 'exec'), ns)
''')

REP[496] = (496, 'fake = types.SimpleNamespace(', 'fake = types.SimpleNamespace(', r'''fake = types.SimpleNamespace(PIPE=subprocess.PIPE, DEVNULL=subprocess.DEVNULL, TimeoutExpired=subprocess.TimeoutExpired, run=None, Popen=None)
''')

REP[501] = (503, 'def ecc_of(**kw):', "    return ns['ecc0']()", r'''class Smi:
    """A stand-in for subprocess.Popen of the ECC query: records the command, its keywords, the timeout and a kill; answers as told."""

    def __init__(self, out=b'', rc=0, exc=None, hang=False):
        self.out, self.returncode, self.exc, self.hang = out, rc, exc, hang
        self.cmd, self.kw, self.timeout, self.killed, self.calls = None, None, None, False, 0

    def __call__(self, cmd, **kw):
        self.calls += 1
        self.cmd, self.kw = cmd, kw
        if self.exc is not None:
            raise self.exc
        return self

    def communicate(self, timeout=None):
        self.timeout = timeout
        if self.hang:
            raise subprocess.TimeoutExpired('nvidia-smi', timeout)
        return self.out, b'stand-in'

    def kill(self):
        self.killed = True


def ecc_of(used=0.0, **kw):
    fake.Popen = Smi(**kw)
    return ns['ecc_both'](used)
''')

REP[506] = (520, 'results = {', "      and ns['ECC_FIELDS'] ==", r'''rec1 = [x for x in ECC_REC if x.startswith('1, ')]
D0 = {'uncorrected': 0, 'corrected': 0, 'mode': 'Enabled'}
results = {
    'record lines': ecc_of(out=('%s\n%s\n' % (rec_line[0], rec1[0])).encode() if rec_line and rec1 else b''),
    'counts': ecc_of(out=b'0, 3, 7, Enabled\n1, 2, 0, Enabled\n'),
    'N/A on GPU 1': ecc_of(out=b'0, 0, 0, Enabled\n1, [N/A], [N/A], Disabled\n'),
    'rc 6': ecc_of(out=b'', rc=6),
    'one line': ecc_of(out=b'0, 0, 0, Enabled\n'),
    'three lines': ecc_of(out=b'0, 0, 0, Enabled\n1, 0, 0, Enabled\n2, 0, 0, Enabled\n'),
    'swapped': ecc_of(out=b'1, 0, 0, Enabled\n0, 0, 0, Enabled\n'),
    'timeout': ecc_of(hang=True),
    'missing program': ecc_of(exc=FileNotFoundError(2, 'No such file or directory')),
}
ok = (results['record lines'] == (D0, D0) and results['counts'] == ({'uncorrected': 3, 'corrected': 7, 'mode': 'Enabled'},
                                                                      {'uncorrected': 2, 'corrected': 0, 'mode': 'Enabled'})
      and results['N/A on GPU 1'][0] == D0 and isinstance(results['N/A on GPU 1'][1], str)
      and all(isinstance(results[x][0], str) and results[x][0] == results[x][1] for x in ('rc 6', 'one line', 'three lines', 'timeout', 'missing program'))
      and all(isinstance(v, str) for v in results['swapped']))
check('F W1 ecc_both: both cards parsed, every failure kept as a string', ok, results)
fake.Popen = Smi(out=b'0, 0, 0, Enabled\n1, 0, 0, Enabled\n')
ns['ecc_both'](0.0)
check('F W1 ecc_both asks both GPUs at once for the four fields (no -i), stdin from DEVNULL',
      fake.Popen.cmd == ['nvidia-smi', '--query-gpu=' + ns['ECC_FIELDS'], '--format=csv,noheader,nounits']
      and ns['ECC_FIELDS'] == 'index,ecc.errors.uncorrected.volatile.total,ecc.errors.corrected.volatile.total,ecc.mode.current'
      and fake.Popen.kw.get('stdin') == subprocess.DEVNULL, (fake.Popen.cmd, fake.Popen.kw))
''')

INS[537] = ("check('F the GPU list of the v3 cases is the 142 record (3 lines)'", r'''
# ---- probe v5.3 (CL565 W1): the timeout budget, a real hanging child, last_epoch, flags, where the ECC query sits in main()
timeouts = []
for used in (0.0, 35.0, 49.0):
    fake.Popen = Smi(out=b'0, 0, 0, Enabled\n1, 0, 0, Enabled\n')
    ns['ecc_both'](used)
    timeouts.append(fake.Popen.timeout)
fake.Popen = Smi(out=b'0, 0, 0, Enabled\n1, 0, 0, Enabled\n')
skipped = ns['ecc_both'](49.5)
check('F W1 ECC timeout = min(20, 50 - used); under 1 s left it is skipped, no process', timeouts == [20, 15.0, 1.0] and fake.Popen.calls == 0
      and skipped[0] == skipped[1] and skipped[0].startswith('skipped: '), (timeouts, fake.Popen.calls, skipped))
slow = OUT / 'slow_smi_standin.py'
with open(slow, 'x', encoding='utf-8', newline='\n') as f:
    f.write('import time\ntime.sleep(30)\n')
children = []


def real_popen(cmd, **kw):
    children.append(subprocess.Popen([sys.executable, '-B', str(slow)], **kw))
    return children[-1]


fake.Popen = real_popen
t0 = time.monotonic()
hung = ns['ecc_both'](48.0)
took = time.monotonic() - t0
code = children[0].wait(timeout=20) if children else None
check('F W1 ECC: a query with no answer is killed at its timeout and not waited for', len(children) == 1 and hung[0] == hung[1]
      and 'killed, not waited for' in hung[0] and 1.9 <= took < 8 and code is not None, (hung, round(took, 2), code))
la = '2026-11-23T10:35:34+0800 conditions A(lzf sums)=False B(gate1)=True'
lb = '2026-11-23T10:45:34+0800 ALERT PRECONDITION first RuntimeError: formal-s20261006-v1 refused, rc 1'
LE = ns['last_epoch']
check('F W1 log_last_epoch: the last line that has a stamp', LE([la, lb, 'checker output, no stamp', '']) == ns['line_epoch'](lb)
      and LE([la]) == ns['line_epoch'](la) and LE(['no stamp', '']) is None and LE([]) is None and ns['line_epoch'](lb) is not None
      and "    d['log_last_epoch'] = last_epoch(lines)" in L53 and "    d['last'] = lines[-1][:240] if lines else ''" in L53,
      [LE([la, lb, 'x', '']), LE([la]), LE(['x', '']), LE([])])
state_ = {'runs': {R1: {'state': 'interrupted_unused', 'restart_pending': True},
                   R2: {'state': 'interrupted_unused', 'restart_pending': False, 'alert': True}, R3: {'state': 'running'}}, 'third_started': True}
check('F W1 restart_pending, third_started, alerted from the state file', ns['flags'](state_) == ([R1], True, [R2])
      and ns['flags']({}) == ([], False, []) and "    d['restart_pending'], d['third_started'], d['alerted'] = flags(state)" in L53,
      (ns['flags'](state_), ns['flags']({})))
body = p53[p53.index('\ndef main():\n'):]
spots = [body.find(x) for x in ("    started = time.monotonic()\n", "    d['identity'] = ",
                                "    d['ecc_gpu0'], d['ecc_gpu1'] = ecc_both(time.monotonic() - started)\n", "    print('PROBE ' + ")]
check('F W1 ECC once for both GPUs, after every v5.1 reading, before the PROBE line', -1 not in spots and spots == sorted(spots)
      and body.count('ecc_both(') == 1 and "'-i'" not in p53 and 'to be confirmed on 142' not in p53 and 'ecc0' not in p53, spots)
''')

REP[539] = (549, '# ---- every v2 item kept', "check('V2 items kept verbatim, in order'", r'''# ---- every v3 item kept with its expectation, except the lines listed (reason file, section W4); only loaded file names renamed
V3_SHA = 'a9c7d9fe1fcc0ae4e54f7ffbff43c646beb4f2b485031a6a9925b38e42c9212d'
CHANGED_V3 = ([275, 276, 277, 278, 348, 349, 368, 377, 381, 383] + list(range(385, 393)) + list(range(464, 479)) + [480, 482, 496, 501, 502, 503]
              + list(range(506, 521)) + list(range(539, 550)))
v3b = (H / 'checks/s18_drill_watch_v3.py').read_bytes()
v3 = v3b.decode('utf-8').splitlines()
v4 = pathlib.Path(__file__).read_text(encoding='utf-8').splitlines()
renamed = [x.replace('s18_watch_alarm_v3.py', 's19_watch_alarm_v3_1.py').replace('watch_v5_3.py', 'watch_v5_4.py') for x in v3]
pos, missing, n_renamed = 0, [], 0
for i in range(14, len(v3) + 1):
    if i in CHANGED_V3:
        continue
    x = renamed[i - 1]
    n_renamed += x != v3[i - 1]
    if x in v4[pos:]:
        pos = v4.index(x, pos) + 1
    else:
        missing.append(i)
check('V3 items kept verbatim, in order, except the listed lines', hashlib.sha256(v3b).hexdigest() == V3_SHA and not missing and n_renamed == 4
      and len(v3) == 551 and len(CHANGED_V3) == 65, (len(v3), len(CHANGED_V3), n_renamed, missing[:5]))
''')

CHANGED = sorted(set(sum((list(range(a, b + 1)) for a, (b, _, _, _) in REP.items()), [])))
WANT = ([275, 276, 277, 278, 348, 349, 368, 377, 381, 383] + list(range(385, 393)) + list(range(464, 479)) + [480, 482, 496, 501, 502, 503]
        + list(range(506, 521)) + list(range(539, 550)))
assert CHANGED == WANT and len(WANT) == 65, (CHANGED, WANT)
out = DOC.splitlines()
i = 14
while i <= len(v3):
    if i in REP:
        last, p_first, p_last, text = REP[i]
        assert v3[i - 1].startswith(p_first) and v3[last - 1].startswith(p_last), (i, last)
        out += text.splitlines()
        i = last
    else:
        out.append(v3[i - 1].replace('s18_watch_alarm_v3.py', 's19_watch_alarm_v3_1.py').replace('watch_v5_3.py', 'watch_v5_4.py'))
    if i in INS:
        prefix, text = INS[i]
        assert v3[i - 1].startswith(prefix), i
        out += text.splitlines()
    i += 1
text = '\n'.join(out) + '\n'
compile(text, 'checks/s19_drill_watch_v4.py', 'exec', dont_inherit=True)
with open(H / 'checks/s19_drill_watch_v4.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print('BUILT %s checks/s19_drill_watch_v4.py (%d lines; from %s checks/s18_drill_watch_v3.py; %d v3 lines replaced, %d insertions)'
      % (hashlib.sha256(text.encode('utf-8')).hexdigest(), len(out), V3_SHA, len(WANT), len(INS)))
