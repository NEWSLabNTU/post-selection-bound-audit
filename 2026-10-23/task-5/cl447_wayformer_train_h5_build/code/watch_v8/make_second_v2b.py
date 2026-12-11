#!/usr/bin/env python3
"""CL447 watch v8: the second attempt after its one review round (CL545), from the drafts, which are kept and never ran.

Why changed (reviews wf_0349d8f5-d67 and wf_c7cdf1c1-c8f):
  second_gate_v2.py  the deadline is enforced: enabled strictly before line (a) (logic-1, procedure-01); the first attempt
                     used these very pins, and the wrapper and starters are pinned (ruling1-05, -06)
  release_v8_v4b.py  its own name and the gate's; nothing else
  steps_v8_v3b.sh    the names
  RUNBOOK_v4b.md     the deadline, and the frozen set as the fallback when not enabled (procedure-02)
  test_second_v2.py  every refusal by its own gate line, not_readable never counts, N16 is (a) alone, N31 requires every
                     item present, and the missing cases.  No expectation of the 58 carried cases changes.
judge_five_v1.py is unchanged.
argv: <code/watch_v8 dir>
"""
import os
import sys

sys.dont_write_bytecode = True
D = sys.argv[1]
made = {}
ANY = None
NAMES = [('release_v8_v4.py', 'release_v8_v4b.py', ANY), ('second_gate_v1.py', 'second_gate_v2.py', ANY),
         ('steps_v8_v3.sh', 'steps_v8_v3b.sh', ANY), ('RUNBOOK_v4.md', 'RUNBOOK_v4b.md', ANY)]


def derive(src, dst, changes):
    s = open(os.path.join(D, src), encoding='utf-8', newline='').read()
    for old, new, times in changes:
        n = s.count(old)
        if times is not ANY and n != times:
            sys.exit('%d, expected %d, in %s: %s' % (n, times, src, old[:70]))
        s = s.replace(old, new)
    made[dst] = s


derive('release_v8_v4.py', 'release_v8_v4b.py', NAMES)
derive('steps_v8_v3.sh', 'steps_v8_v3b.sh', NAMES + [('RUNBOOK_v4,', 'RUNBOOK_v4b,', 1)])

derive('RUNBOOK_v4.md', 'RUNBOOK_v4b.md', NAMES + [
    ('# CL447：0019 事件时照做的步骤 v4（CL545；取代 v3。只在 pins_v3 已启用时有效，步骤脚本自己会拒绝）\n',
     '# CL447：0019 事件时照做的步骤 v4b（CL545；取代 v3、v4）\n\n'
     '**只有 `records/watch_v8/pins_v3.enabled` 在 0019 的事件之前写下，本流程才有效。** 否则本流程不适用：照当前冻结的 '
     '`code/watch_v8/RUNBOOK_v2.md`、`code/watch_v8/steps_v8_v1.sh`、`records/watch_v8/pins.sha256` 做那一次放行，没有第 2a 步。'
     '只在从未按时启用、且没有任何放行尝试标记时，`STEP_REFUSED pins_v3 is not enabled` 才不算一次放行尝试、才退回冻结的那一套；已按时启用而摘要对不上：停下报告，不退回。事件之后不得再启用，事件之后写下的启用对 `release` 与 `second` 都无效。\n', 1),
])

derive('second_gate_v1.py', 'second_gate_v2.py', NAMES + [
    ('"""CL447 watch v8: may the second attempt begin?',
     '"""v2, from second_gate_v1.py by make_second_v2.py: G6, the same pins as the first attempt, more needed pins.\n\n'
     'CL447 watch v8: may the second attempt begin?', 1),
    ('argv: <cl447 dir> <poll stamp> <pins .sha256>\n',
     'G6 pins were enabled (<pins>.enabled) strictly before the time of line (a); 243 being slow errs towards refusal\n'
     'argv: <cl447 dir> <poll stamp> <pins .sha256>\n', 1),
    ('import hashlib\n', 'import datetime as dt\nimport hashlib\n', 1),
    ("'code/watch_v8/RUNBOOK_v4b.md', D243)",
     "'code/watch_v8/RUNBOOK_v4b.md', D243,\n"
     "          '../cl131_post_seed2_tools/phase_b/ssh_log.py', 'code/watch_v8/release_v8_v3.py',\n"
     "          'code/watch_v8/start_gate_v1.py', 'code/watch_v8/start_v8_v2.sh')", 1),
    ("    said = lines(run + '.txt')\n",
     "    item('G1 the first attempt used these pins',\n"
     "         os.path.isfile(run + '/pins.sha256') and read(run + '/pins.sha256') == read(pins))\n"
     "    said = lines(run + '.txt')\n", 1),
    ("        item('G5 no driver_start, no 0019 row after it', not hit, repr(hit[:2]))\n",
     "        item('G5 no driver_start, no 0019 row after it', not hit, repr(hit[:2]))\n"
     "        on = pins[:-len('.sha256')] + '.enabled' if pins.endswith('.sha256') else ''\n"
     "        mark = lines(on) if on and os.path.isfile(on) else []\n"
     "        ok = len(mark) == 2 and mark[0] == 'ENABLED ' + hashlib.sha256(read(pins)).hexdigest() and mark[1].startswith('AT ')\n"
     "        clock = lambda x: dt.datetime.strptime(x, '%Y-%m-%dT%H:%M:%S%z')\n"
     "        ok = ok and clock(mark[1][3:]) < clock(fresh[0].split(' ', 1)[0])\n"
     "        item('G6 enabled before line (a)', ok, repr(mark[1:]))\n", 1),
])

G4 = 'G4 P, (a), (c) OK and (b) alone STOP'
G3 = 'G3 the first attempt left its record'
G5 = 'G5 no driver_start, no 0019 row after it'
G2 = 'G2 none of the three products'
G6 = 'G6 enabled before line (a)'
Q = "{'stdout': diag(FIVE)}"


def refuse(name, events, mutation, old_events=None, old_mutation=None, label=G4):
    head = "    '%s':" % name
    return (head, label, events, mutation, old_events or events, old_mutation or mutation)


changes = NAMES + [
    ('test_second_v1, from test_release_v3.py',
     'test_second_v2, from test_second_v1.py by make_second_v2.py (after the review).\ntest_second_v1, from test_release_v3.py', 1),
    ("new(b + '/records/watch_v8/pins_v3.enabled', 'ENABLED %s\\n' % sha(''.join(pins).encode()))",
     "new(b + '/records/watch_v8/pins_v3.enabled', 'ENABLED %s\\nAT %s\\n' % (sha(''.join(pins).encode()),\n"
     "            '2026-11-23T06:20:00+0800' if mutation == 'late' else '2026-11-23T02:30:00+0800'))", 1),
    ("if Q.get('script'):\n",
     "if Q.get('host'):\n"
     "    sys.argv[sys.argv.index('10.4.42.243')] = Q['host']\n"
     "if Q.get('script'):\n", 1),
    ("FIVE = [R_START, R_END, R_ACC]\n",
     "FIVE = [R_START, R_END, R_ACC]\n"
     "R_0020 = 'ROW %s 1795385760050000000 0020 shell_end WRITE rc=0 ok=None attempt=None' % END_T\n"
     "R_EXPECT = 'ROW 2026-11-23T06:40:00+0800 1795387200100000000 0019 shell_start EXPECT rc=None ok=None attempt=None'\n"
     "OTHER_PID = PRE.replace('unparsed_lines 0\\n', re.search(r'(?m)^\\s*\\d+ \\w{3} .*wf_driver_v3g\\.py run.*\\n', PRE).group(0)"
     ".replace(re.search(r'(?m)^\\s*(\\d+) \\w{3} .*wf_driver_v3g\\.py run', PRE).group(1), '4242') + 'unparsed_lines 0\\n')\n", 1),
    ("{'stdout': diag(FIVE + [R_LOCK])}, 'ready', []),",
     "{'stdout': diag([R_START, R_END, R_0020, R_ACC, R_LOCK, R_EXPECT])}, 'ready', []),", 1),
    ("'N16_first_a_only':      (GOOD + [KILL], None,", "'N16_first_a_only':      (GOOD, 'relay',", 1),
]
for name, label in (('N15_first_a_and_b', G4), ('N16_first_a_only', G4), ('N17_first_a_relay', G4), ('N18_first_c', G4),
                    ('N19_first_p', G3), ('N20_first_was_ready', G4), ('N21_no_first', G3), ('N22_driver_start', G5),
                    ('N23_row_0019_after', G5), ('N24_product_exists', G2)):
    changes.append(("    '%s':" % name, "    '%s': # gate: %s\n       " % (name, label), 1))
changes += [
    ("    'N25_not_enabled':       (WAITING, 'disabled', " + Q + ", 'step', []),\n}\n",
     "    'N25_not_enabled':       (WAITING, 'disabled', " + Q + ", 'step', []),\n"
     "    'N32_enabled_late':      (WAITING, 'late', " + Q + ", 'refuse', []),\n"
     "    'N33_other_host':        (WAITING, None, {'stdout': diag(FIVE), 'host': '10.4.42.241'}, 'stop', ['L', 1, 2, 3, 4, 5]),\n"
     "    'N34_two_drivers':       (WAITING, None, {'stdout': OTHER_PID + ''.join(x + '\\n' for x in FIVE)}, 'stop', [5]),\n"
     "    'N35_row_before_accept': (WAITING, None, {'stdout': diag([R_START, R_END, R_LOCK, R_ACC])}, 'stop', [3]),\n"
     "    'N36_newer_poll':        (WAITING, 'newer_after', " + Q + ", 'p_stop', []),\n"
     "    'N37_rehearsal_fails':   (WAITING, 'watch', " + Q + ", 'r_stop', []),\n"
     "}\n"
     "REFUSED_BY = {'N15': %r, 'N16': %r, 'N17': %r, 'N18': %r, 'N19': %r, 'N20': %r, 'N21': %r, 'N22': %r, 'N23': %r,\n"
     "              'N24': %r, 'N32': %r}\n" % (G4, G4, G4, G4, G3, G4, G3, G5, G5, G2, G6), 1),
    ("    before = first_files(b)\n",
     "    if mutation == 'newer_after':\n"
     "        new(b + '/raw/watch_v3g_v7/state_20261123T070000.source', read(POLL + '.source'))\n"
     "    before = first_files(b)\n", 1),
    ("{'ready': 0, 'stop': 1, 'refuse': 1, 'step': 8}[want]",
     "{'ready': 0, 'stop': 1, 'refuse': 1, 'step': 8, 'p_stop': 1, 'r_stop': 1}[want]", 1),
    ("if queried != (want in ('ready', 'stop')):", "if queried != (want in ('ready', 'stop', 'p_stop', 'r_stop')):", 1),
    ("    elif os.path.exists(lst) or (any(made) if want == 'stop' else False):\n",
     "    elif os.path.exists(lst) or (any(made) if want in ('stop', 'p_stop') else False):\n", 1),
    ("    if want == 'stop':\n",
     "    if want == 'refuse':\n"
     "        gate = text(read('%s/records/watch_v8/second_gate_%s.txt' % (b, S))).split('\\n')\n"
     "        if not any(x.startswith('%-52s STOP' % REFUSED_BY[short]) for x in gate) or any(x.startswith('not readable') for x in gate):\n"
     "            why.append('not refused by %s' % REFUSED_BY[short])\n"
     "    if want == 'p_stop' and 'RELEASE STOP P the EVENT poll is the newest poll of v7\\n' not in said:\n"
     "        why.append('not stopped by P newest')\n"
     "    if want == 'r_stop' and not (all(made) and 'REHEARSAL FAIL' in said and 'RELEASE STOP R rehearsal\\n' in said):\n"
     "        why.append('not stopped by the rehearsal')\n"
     "    if want == 'stop':\n", 1),
    ("# the second attempt's real output through steps",
     "# before the query: a pins list that differs (the gate alone, as steps calls it)\n"
     "t5, b, err, wout = second_roots['N09']\n"
     "good_pins = text(read(b + '/records/watch_v8/pins_v3.sha256'))\n"
     "for name, rel, label in (('N38_diag_differs', 'code/watch_v8/d243_write_to_expect_v2.sh', \"G1 the second attempt's files are pinned\"),\n"
     "                         ('N39_pinned_differs', 'code/watch_flags_v2.py', 'G1 pinned files'),\n"
     "                         ('N40_first_other_pins', None, 'G1 the first attempt used these pins')):\n"
     "    rows = [x for x in good_pins.split('\\n') if x]\n"
     "    rows = ['%s *%s' % ('0' * 64, rel) if rel and x.endswith(' *' + rel) else x for x in rows]\n"
     "    rows = rows if rel else rows[::-1]\n"
     "    other = new('%s/%s/other.sha256' % (OUT, name.split('_')[0]), ''.join(x + '\\n' for x in rows))\n"
     "    g = go([sys.executable, '-B', b + '/code/watch_v8/second_gate_v2.py', b, S, other])\n"
     "    said = text(g.stdout).split('\\n')\n"
     "    record(name, [] if g.returncode == 1 and any(x.startswith('%-52s STOP' % label) for x in said) else ['not by its own item'])\n"
     "t5, b, err, wout = second_roots['N22']\n"
     "d = go([sys.executable, '-B', b + '/code/watch_v8/release_v8_v4b.py', b, t5, BASH, wout,\n"
     "        b + '/records/watch_v8/pins_v3.sha256', b + '/records/watch_v8/event2_' + S])\n"
     "record('N41_release_alone_driver_start', [] if d.returncode == 1 and b'RELEASE STOP P the first attempt stopped on (b) alone' in d.stdout\n"
     "       and not any(os.path.exists('%s/%s' % (b, p)) for p in (ACK4, V8, DIFF)) else ['not refused'])\n\n"
     "# the second attempt's real output through steps", 1),
    ("got = {key: any(' STOP observed=' in x for x in judged if x.startswith(label)) for key, label in CLAUSE.items()}",
     "items = {key: [x for x in judged if x.startswith(label)] for key, label in CLAUSE.items()}\n"
     "got = {key: any(' STOP observed=' in x for x in v) if v else None for key, v in items.items()}", 1),
]
derive('test_second_v1.py', 'test_second_v2.py', changes)

for dst, s in made.items():
    if dst.endswith('.py'):
        compile(s, dst, 'exec')
    if os.path.exists(os.path.join(D, dst)):
        sys.exit('exists: ' + dst)
for dst, s in made.items():
    with open(os.path.join(D, dst), 'x', encoding='utf-8', newline='') as f:
        f.write(s)
    print('WRITTEN', dst)
