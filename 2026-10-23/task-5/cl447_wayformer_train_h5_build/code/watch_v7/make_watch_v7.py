#!/usr/bin/env python3
"""CL447 watch v7 from v6 (kept as it is), ruling 512128de section 2.

The only change is where the state text comes from: full_state_v1.py takes this round's complete stderr from the wrapper's
log, or the watch exits 7 before anything is judged.  The wrapper's tail is still saved (<poll>.tail) for that cross-check.
Unchanged: ssh_log.py, the 243 state script, watch_flags_v2.py, relay_cases_v1.py, every rule and exit, the intervals.
A remote or ssh failure that the wrapper logged is still an "ssh failure" with v6's back-off.

CHECKS before writing: every replaced line occurs once; every line of v6 outside the four named ones is kept, in order.
argv: <v6> <v7 out>
"""
import difflib
import sys

sys.dont_write_bytecode = True
src, dst = sys.argv[1:3]
v6 = open(src, encoding='utf-8').read()
if '\r' in v6:
    sys.exit('v6 has a carriage return')
lines = v6.split('\n')


def index(head):
    found = [i for i, x in enumerate(lines) if x.startswith(head)]
    if len(found) != 1:
        sys.exit('not exactly one line: ' + head)
    return found[0]


title = index('# v6 (from v5')
wrap = index('T5=')
out = index('OUT=$B/raw/watch_v3g_v6;')
call = index('  if python -B "$T5/cl131_post_seed2_tools/phase_b/ssh_log.py"')
capture, sep, test = lines[call].partition(' 2> "$F.txt" && ')
if not sep or test != "grep -q '=== progress' \"$F.txt\"; then":
    sys.exit('the wrapper call line is not as expected')
new = {
    title: ['# v7 (from v6 by code/watch_v7/make_watch_v7.py, ruling 512128de): the state is this round\'s complete stderr',
            '#   from the wrapper\'s log (code/watch_v7/full_state_v1.py); if it cannot be bound, exit 7 and judge nothing.'],
    wrap: [lines[wrap], 'PHB=$T5/cl131_post_seed2_tools/phase_b'],
    out: ['OUT=$B/raw/watch_v3g_v7; mkdir -p "$OUT"'],
    call: ['  ' + capture[len('  if '):] + ' 2> "$F.tail"',
           '  WRC=$?',
           '  python -B "$B/code/watch_v7/full_state_v1.py" "$PHB" "$F.b64" "$F.tail" "$F.txt" > "$F.source" 2>&1'
           ' || { echo "STATE_SOURCE_ERROR $F"; cat "$F.source"; exit 7; }',
           '  if [ "$WRC" = 0 ] && ' + test],
}
result = []
for i, line in enumerate(lines):
    result += new.get(i, [line])
kept = [x for tag, a1, a2, b1, b2 in difflib.SequenceMatcher(None, lines, result, False).get_opcodes()
        if tag == 'equal' for x in lines[a1:a2]]
want = [x for i, x in enumerate(lines) if i not in (title, out, call)]
if kept != want:
    sys.exit('a line outside the named ones would change')
with open(dst, 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(result))
print('WRITTEN', dst)
