# -*- coding: utf-8 -*-
"""Supersedes check_seal_02.py and check_seal.py (both kept unchanged).  Pairs with fetch_seal_02.py / s91 _02.

Why, written before this runs: the read-only review workflow wf_cd2f1bed-268 confirmed, among others:
  robustness F1/F2 - an empty EPOCH, MONITOR or HOME_AVAIL value raised and hid every later check;
  false-pass F1    - V2 took the expected check count from the review file it judged;
  false-pass F5    - nothing bounded the seal / acceptance receipt file times from above.
The remote template _02 now sends guard ticks only and a count of unchecked events.  Changes (each applies once):
  a. the _02 MAN_KIND parser fix;  b. EPOCH, MONITOR, HOME_AVAIL parse without raising (a bad value is DIFFERENT);
  c. 'none unchecked' reads GUARD_UNCHECKED as well;  d. V2: every review is 59/0 as in the delivered N1_0 review (its
  digest held to SHA256SUMS_CL308_W2_PARTITION_N1_0.txt), made by the frozen check_partition_02.py, unchanged after,
  rc 0;  e. seed 08: seal file time <= seal end epoch, acceptance file time <= acceptance end epoch;  f. an exception
  inside the checks is printed and counted as one DIFFERENT;  g. four more self-test mutations.
Nothing compared before is dropped; no expected value changes meaning.
usage: as check_seal.py
"""
import difflib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent
old = (S / 'check_seal.py').read_text(encoding='utf-8')
changes = [
    # a
    ("kinds = dict((k, int(v)) for k, v in (x.split(' ') for x in field('MAN_KIND')))",
     "kinds = dict((re.sub(r'^\"kind\":\"(.*)\"$', r'\\1', k), int(v)) for k, v in (x.split(' ') for x in field('MAN_KIND')))"),
    # b
    ("        st, e, v = x.split(' ')\n        ep[(st, e)] = None if v == 'absent' else float(v)\n",
     "        m_ = re.fullmatch(r'(\\S+) (start|end) ?(.*)', x)\n"
     "        if not m_:\n"
     "            print('    unparsed EPOCH line', repr(x[:80]))\n"
     "            continue\n"
     "        try:\n"
     "            ep[(m_.group(1), m_.group(2))] = float(m_.group(3))\n"
     "        except ValueError:\n"
     "            ep[(m_.group(1), m_.group(2))] = None\n"),
    ("          dict((k, [int(v[0]) > 0, v[0] == v[1]]) for k, v in mon.items()),",
     "          dict((k, [len(v) == 2 and v[0].isdigit() and int(v[0]) > 0, len(v) == 2 and v[0].isdigit() and v[0] == v[1]])\n"
     "               for k, v in mon.items()),"),
    ("    check('/home available at or above 10**12 B', int(one('HOME_AVAIL', '0')) >= 10 ** 12, True)",
     "    ha_ = one('HOME_AVAIL') or ''\n"
     "    check('/home available at or above 10**12 B', ha_.isdigit() and int(ha_) >= 10 ** 12, True)"),
    # c
    ("        check('G2 guard: none unchecked since arming', sum(x['event'] == 'guard_not_checked' for x in ev), 0)",
     "        check('G2 guard: none unchecked since arming (count on 241; none among the ticks sent)',\n"
     "              [one('GUARD_UNCHECKED'), sum(x['event'] == 'guard_not_checked' for x in ev)], ['0', 0])"),
    # d
    ("            'summary': re.findall(r'^checks (\\d+), different (\\d+)$', t, re.M),",
     "            'summary': re.findall(r'^checks (\\d+), different (\\d+)$', t, re.M),\n"
     "            'script': re.findall(r'^script (\\S+) sha256 before ([0-9a-f]{64})$', t, re.M),\n"
     "            'after': re.findall(r'^script sha256 after ([0-9a-f]{64})$', t, re.M),\n"
     "            'end': re.findall(r'^===== end rc (\\d+) ', t, re.M),"),
    ("        check('V2 all ten partition reviews 0 different', dict((p, r['summary']) for p, r in REVIEWED.items()),\n"
     "              dict((p, [(r['summary'][0][0] if r['summary'] else '?', '0')]) for p, r in REVIEWED.items()))",
     "        n10 = R / 'PARTITION_REVIEW_N1_0_CHECK_OUTPUT.txt'\n"
     "        sums = (R / 'SHA256SUMS_CL308_W2_PARTITION_N1_0.txt').read_text(encoding='utf-8')\n"
     "        check('V2 reference review N1_0 = its delivered digest',\n"
     "              re.search(r'^([0-9a-f]{64}) \\*records/PARTITION_REVIEW_N1_0_CHECK_OUTPUT\\.txt$', sums, re.M).group(1),\n"
     "              sha(n10.read_bytes()))\n"
     "        n59 = re.findall(r'^checks (\\d+), different (\\d+)$', n10.read_text(encoding='utf-8'), re.M)\n"
     "        pre = dict(x.split(' *')[::-1] for x in (R / 'PARTITION_REVIEW_PRE_RUN.sha256').read_text(encoding='utf-8').split('\\n') if x)\n"
     "        cp = pre['resume01/check_partition_02.py']\n"
     "        check('V2 all ten partition reviews: as many checks as N1_0, 0 different, frozen checker, unchanged, rc 0',\n"
     "              dict((p, r) for p, r in REVIEWED.items()),\n"
     "              dict((p, dict(r, summary=[(n59[0][0], '0')], script=[('check_partition_02.py', cp)], after=[cp], end=['0']))\n"
     "                   for p, r in REVIEWED.items() if r is not None))"),
    # e
    ("            chain = chain and t[1] <= t_seal_m + datetime.timedelta(seconds=1)",
     "            chain = chain and t[1] <= t_seal_m + datetime.timedelta(seconds=1) and \\\n"
     "                rec['SEED_SEAL_%s.json' % SEED]['mtime'] <= ep[('seal_' + SEED, 'end')] and \\\n"
     "                rec['ACCEPT_%s.json' % SEED]['mtime'] <= ep[('accept_' + SEED, 'end')]"),
    # f
    ("def run(raw):\n    results = []\n", "def run(raw):\n    results = HOLD[-1]\n"),
    ("    res = run(raw0)\n", "    res = safe_run(raw0)\n"),
    ("        r = run(f(raw0))\n", "        r = safe_run(f(raw0))\n"),
    ("def main():\n",
     "HOLD = []\n\n\n"
     "def safe_run(raw):\n"
     "    HOLD.append([])\n"
     "    try:\n"
     "        run(raw)\n"
     "    except Exception as e:\n"
     "        import traceback\n"
     "        print('DIFFERENT the checker raised after %d checks: %s' % (len(HOLD[-1]), repr(e)[:200]))\n"
     "        print('    ' + traceback.format_exc().strip().split('\\n')[-3][:200])\n"
     "        HOLD[-1].append(False)\n"
     "    return HOLD[-1]\n\n\n"
     "def main():\n"),
    # g
    ("        ('guard tick not clean', None if ev_absent(raw0) else",
     "        ('an unchecked guard event counted on 241', sub(r'^GUARD_UNCHECKED 0$', 'GUARD_UNCHECKED 1')),\n"
     "        ('an empty seal end epoch', sub(r'^(EPOCH seal_\\d+ end) \\S+$', r'\\1 ')),\n"
     "        ('empty monitor counts', sub(r'^(MONITOR accept_\\d+) \\d+ \\d+$', r'\\1  ')),\n"
     "        ('empty /home reading', sub(r'^HOME_AVAIL \\d+$', 'HOME_AVAIL ')),\n"
     "        ('guard tick not clean', None if ev_absent(raw0) else"),
]
new = old
for a, b in changes:
    if new.count(a) != 1:
        sys.exit('STOP: change does not apply exactly once: %r' % a[:60])
    new = new.replace(a, b)
sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True), 'check_seal.py',
                                           'check_seal.py as amended by _03', n=0))
sys.stdout.flush()
exec(compile(new, 'check_seal.py (as amended by _03)', 'exec'), {'__name__': '__main__', '__file__': str(S / 'check_seal.py')})
