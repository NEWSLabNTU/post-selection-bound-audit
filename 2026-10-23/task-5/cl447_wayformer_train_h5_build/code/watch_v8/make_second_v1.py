#!/usr/bin/env python3
"""CL447 watch v8, ruling CL545 section 1 items 2 and 3, derived from the v3 package (its files are kept).

release_v8_v4.py  differs from v3 only in: its own name; the attempt marker; event2_<stamp>; one precondition near the
                  start (second_gate_v1.py); (b) = nothing after the line, and judge_five_v1.py's conclusion.
                  From step M to the end of the file it is byte for byte v3.
steps_v8_v3.sh    adds "second"; start and poststart take second:<S>; nothing runs until pins_v3 is enabled.
RUNBOOK_v4.md     the second attempt written into step 2.
Every replaced text must occur exactly once; nothing is written unless all do.
argv: <code/watch_v8 dir>
"""
import os
import sys

sys.dont_write_bytecode = True
D = sys.argv[1]
made = {}


def derive(src, dst, changes):
    s = open(os.path.join(D, src), encoding='utf-8', newline='').read()
    for old, new in changes:
        if s.count(old) != 1:
            sys.exit('%d, expected 1, in %s: %s' % (s.count(old), src, old[:70]))
        s = s.replace(old, new)
    made[dst] = s
    return s


r4 = derive('release_v8_v3.py', 'release_v8_v4.py', [
    ("ATTEMPT = 'records/watch_v8/release_attempt_0019.txt'\nSELF = 'code/watch_v8/release_v8_v3.py'\n",
     "ATTEMPT = 'records/watch_v8/release_attempt_0019_second.txt'\nSELF = 'code/watch_v8/release_v8_v4.py'\n"
     "# v4 (ruling CL545 1.2): the second attempt; where the docstring above describes (b), the block at (b) below holds\n"
     "GATE, JUDGE = 'code/watch_v8/second_gate_v1.py', 'code/watch_v8/judge_five_v1.py'\n"),
    ("         os.path.isabs(bash) and os.path.isfile(bash) and os.path.basename(bash).lower() == 'bash.exe', bash)\n",
     "         os.path.isabs(bash) and os.path.isfile(bash) and os.path.basename(bash).lower() == 'bash.exe', bash)\n"
     "    # v4 precondition: a first attempt that stopped on (b) alone, and none of the three products\n"
     "    second = os.path.basename(run.rstrip('/'))[len('event2_'):]\n"
     "    rc, got, _ = child(py + [b + '/' + GATE, b, second, pins], run + '/children/second_gate', 120)\n"
     "    need('P the first attempt stopped on (b) alone', rc == 0 and text(got).rstrip('\\n').endswith('SECOND_GATE CHECKS_PASS'),\n"
     "         text(got).strip().split('\\n')[-1])\n"),
    ("os.path.basename(run.rstrip('/')) == 'event_' + stamp",
     "os.path.basename(run.rstrip('/')) == 'event2_' + stamp"),
    ("    later = []\n"
     "    if line is not None and events.count(line) == 1:\n"
     "        later = [x for x in events[events.index(line) + 1:] if ROW_0019.match(x)]\n"
     "    held.append(check('b the first 0019 row after that line is shell_start EXPECT',\n"
     "                      bool(later) and bool(EXPECT_START.match(later[0])), repr(later[:1])))\n",
     "    # v4 (b), ruling CL544 section 1: nothing of 0019 and no driver_start after the line, and the five clauses\n"
     "    after, five = None, False\n"
     "    if line is not None and events.count(line) == 1:\n"
     "        after = [x for x in events[events.index(line) + 1:] if re.match(r'^\\S+ +0019 |^\\S+ +driver_start(\\s|$)', x)]\n"
     "        rc, got, _ = child(py + [b + '/' + JUDGE, '%s/records/watch_v8/query2_%s.txt' % (b, stamp), phb,\n"
     "                                 run + '/full_state.txt', line], run + '/children/judge_five', 120)\n"
     "        five = rc == 0 and lines_of(got)[-1:] == ['FIVE CHECKS_PASS']\n"
     "    held.append(check('b no driver_start and no 0019 row after that line', after == [], repr(after)))\n"
     "    held.append(check('b the five clauses hold (judge_five_v1)', five))\n"),
])
r3 = open(os.path.join(D, 'release_v8_v3.py'), encoding='utf-8', newline='').read()
FROM_M = "    made = [rel for rel in (ACK4, V8, DIFF)"
if r3.count(FROM_M) != 1 or r4.count(FROM_M) != 1 or r3[r3.index(FROM_M):] != r4[r4.index(FROM_M):]:
    sys.exit('M, R or the end would change')

SSH = ('  python -B "$T5/cl131_post_seed2_tools/phase_b/ssh_log.py" 10.4.42.243 --script "$C/d243_write_to_expect_v2.sh"'
       ' --timeout 120 > "$Q.txt" 2> "$Q.err"\n')
derive('steps_v8_v2.sh', 'steps_v8_v3.sh', [
    ('RUNBOOK_v3', 'RUNBOOK_v4'),
    ('#   start     <S of the release>                 first start and every restart\n',
     '#   second    <watch output> <S>                 CL545: the one query, then the one second attempt\n'
     '#   start     <S of the release | second:S>      first start and every restart\n'),
    ('#   poststart <S of the release> <S before this start>', '#   poststart <S of the release | second:S> <S before this start>'),
    ('PINS=$R/pins_v2.sha256', 'PINS=$R/pins_v3.sha256'),
    ('cd "$B" || exit 8\n',
     'cd "$B" || exit 8\n'
     'NOW_PINS=$(sha256sum < "$PINS" | cut -d\' \' -f1)\n'
     'grep -qxF "ENABLED $NOW_PINS" "$R/pins_v3.enabled" 2>/dev/null || { echo "STEP_REFUSED pins_v3 is not enabled"; exit 8; }\n'
     'rec() { case "$1" in second:*) echo "$R/event2_${1#second:}" ;; *) echo "$R/event_$1" ;; esac; }\n'),
    ('start)\n  bash "$C/start_v8_v2.sh" "$B" "$R/event_${2:?}.txt" "$R/event_$2/release.sha256" "$PINS"; exit $? ;;\n',
     'second)\n'
     '  W=${2:?}; S=${3:?}; G=$R/second_gate_$S.txt; Q=$R/query2_$S; OUT=$R/event2_$S.txt\n'
     '  for f in "$G" "$Q.txt" "$Q.err" "$OUT"; do [ -e "$f" ] && { echo "STEP_REFUSED $f exists"; exit 8; }; done\n'
     '  python -B "$C/second_gate_v1.py" "$B" "$S" "$PINS" > "$G" 2>&1 || { echo "SECOND_REFUSED before the query $G"; tail -1 "$G"; exit 1; }\n'
     + SSH +
     '  python -B "$C/release_v8_v4.py" "$B" "$T5" "$GITBASH" "$W" "$PINS" "$R/event2_$S" > "$OUT" 2>&1\n'
     '  RC=$?; echo "second rc=$RC $OUT"; tail -1 "$OUT"; exit $RC ;;\n'
     'start)\n  E=$(rec "${2:?}")\n'
     '  bash "$C/start_v8_v2.sh" "$B" "$E.txt" "$E/release.sha256" "$PINS"; exit $? ;;\n'),
    ('  REL=${2:?}; AFTER=${3:?}; W=${4:?}\n', '  E=$(rec "${2:?}"); AFTER=${3:?}; W=${4:?}\n'),
    ('"$R/event_$REL/release.sha256" "$R/event_$REL.txt"', '"$E/release.sha256" "$E.txt"'),
])

derive('RUNBOOK_v3.md', 'RUNBOOK_v4.md', [
    ('步骤 v3（取代 v2；v1、v2 都没有在事件上执行过）', '步骤 v4（CL545；取代 v3。只在 pins_v3 已启用时有效，步骤脚本自己会拒绝）'),
    ('steps_v8_v2.sh', 'steps_v8_v3.sh'),
    ('2. **末行不是 `RELEASE READY_TO_START`**（',
     '2a. **第一次只败在 (b)（CL544 第 1 节、CL545）：** 后台运行一次 `second <WOUT> <EVENT 轮的 S>`，等它自己结束。它先核前提，不成立就不查询；成立才只读查询 243 一次，再做一次第二次尝试。末行是 READY：照第 3 步，但 `start` 与 `poststart` 的放行参数都写 `second:<S>`。否则照第 2 步停下，不再查询、不再尝试。事件期间不写、不改任何脚本。\n'
     '2. **末行不是 `RELEASE READY_TO_START`，且第 2a 步不适用或也没有 READY**（'),
])

for dst, s in made.items():
    if dst.endswith('.py'):
        compile(s, dst, 'exec')
    if os.path.exists(os.path.join(D, dst)):
        sys.exit('exists: ' + dst)
for dst, s in made.items():
    with open(os.path.join(D, dst), 'x', encoding='utf-8', newline='') as f:
        f.write(s)
    print('WRITTEN', dst)
