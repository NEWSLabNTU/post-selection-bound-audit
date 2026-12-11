#!/usr/bin/env python3
"""CL447 watch v7: v2 of the two rehearsal scripts from v1 (kept, never run).  Written before any rehearsal.

Why changed (findings of the read-only pre-run review, records/watch_v7/review/findings.md):
  ruling-1 (= runtime-2, rehearsal-1): the "clean" relay log was the live log, so a real relay event in the gap would have
            failed the rehearsal.  Now: the byte prefix the last clean poll judged, pinned by that poll's recorded SHA.
  rehearsal-2: one wrong-round case could not show that both halves of check R work.  Two cases are added.
  ruling-6: group P's stated scope was wider than the code.  The wording now matches and the uncompared polls are printed.
What is compared afterwards: the same cases and expectations as v1, plus the two new ones.  Nothing is loosened.
argv: <code/watch_v7 dir>
"""
import os
import sys

sys.dont_write_bytecode = True
D = sys.argv[1]


def revise(src, dst, pairs):
    s = open(os.path.join(D, src), encoding='utf-8').read()
    for old, new in pairs:
        if s.count(old) != 1:
            sys.exit('%s: not exactly once: %s' % (src, old[:70]))
        s = s.replace(old, new)
    return os.path.join(D, dst), s


out = [revise('replay_wrapper_v1.py', 'replay_wrapper_v2.py', [
    ('import contextlib\n', 'import contextlib\nimport hashlib\n'),
    ("elif kind == 'no_line':",
     "elif kind in ('round_stdout', 'round_stderr'):   # another consistent entry that differs in one of the two streams only\n"
     "    if kind == 'round_stdout':\n"
     "        files['stdout.txt'] = flip(files['stdout.txt'])\n"
     "    else:\n"
     "        files['stderr.txt'] = read(os.path.join(spec['other'], 'stderr.txt'))\n"
     "    meta['n'] = 9000\n"
     "    for x in ('stdout', 'stderr'):\n"
     "        meta[x + '_sha256'] = hashlib.sha256(files[x + '.txt']).hexdigest()\n"
     "    remeta()\n"
     "    where = '9000_%s' % H243\n"
     "    text = text.replace(mark, '[ssh_log] #9000 host=%s' % H243)\n"
     "elif kind == 'no_line':"),
]), revise('rehearse_v7_v1.py', 'rehearse_v7_v2.py', [
    ('"""CL447 watch v7: the rehearsal required',
     '"""v2 of rehearse_v7_v1.py (by make_v2_drafts.py, before any run; see there for why).\n\n'
     'CL447 watch v7: the rehearsal required'),
    ('P every stored poll of v3-v6 bound to its real log entry',
     'P every v3, v5 and v6 poll that has a .flags file, bound to its real log entry'),
    ("    'D_meta_n': ",
     "    'D_round_stdout':       (7, \"REFUSED R: this round's stdout\", 'round_stdout', 'clean', ['failed']),\n"
     "    'D_round_stderr':       (7, \"REFUSED R: this round's stderr\", 'round_stderr', 'clean', ['failed']),\n"
     "    'D_meta_n': "),
    ("snapshot = new(X + '/inputs/pipeline_snapshot.log', read(T5 + '/cl471_wayformer_training/raw/pipeline_local.log'))",
     "pin = re.match(r'log_sha256 ([0-9a-f]{64}) bytes (\\d+)', read('%s/%s.relay' % (B, EARLIER)).decode('utf-8', 'replace'))\n"
     "if not pin:\n"
     "    stop('the last clean poll recorded no log SHA')\n"
     "live = read(T5 + '/cl471_wayformer_training/raw/pipeline_local.log')[:int(pin.group(2))]\n"
     "if hashlib.sha256(live).hexdigest() != pin.group(1):\n"
     "    stop('the log prefix is not the one the last clean poll judged')\n"
     "print('SCOPE relay log = the first %s bytes, sha256 %s, as the last clean poll judged' % (pin.group(2), pin.group(1)))\n"
     "snapshot = new(X + '/inputs/pipeline_snapshot.log', live)"),
    ('replay_wrapper_v1.py" "%s"\' % (B, spec)', 'replay_wrapper_v2.py" "%s"\' % (B, spec)'),
    ("    if 'rounds' and name in ", "    if name in "),
    ("if not polls:\n",
     "every = sorted(p[:-len('.b64')].replace(os.sep, '/') for p in glob.glob('%s/raw/watch_v3g*/*.b64' % B))\n"
     "skipped = [p for p in every if p not in polls]\n"
     "print('SCOPE stored polls compared=%d (v3, v5, v6 with a .flags file); present but not compared=%d %s'\n"
     "      % (len(polls), len(skipped), ['/'.join(p.split('/')[-2:]) for p in skipped]))\n"
     "if not polls:\n"),
])]
if any(os.path.exists(p) for p, _ in out):
    sys.exit('a v2 file exists')
for p, s in out:
    with open(p, 'x', encoding='utf-8', newline='\n') as f:
        f.write(s)
    print('WRITTEN', os.path.basename(p))
