#!/usr/bin/env python3
"""CL447: watch v6 from v5 (kept as it is), as ruling 5e38e682 section 2 says.

Changed: v5's exit on a relay more than 30% slower is taken out; the relay exits only for the ruling's two cases
(relay_cases_v1.py), and they are evaluated before the progress exit, so a poll that sees a new PASS does not skip them.
The per-batch relay table is still saved at every poll, as a description.
Unchanged: flags and their ack list, driver-gone, progress, 24 h, the sleep intervals, the original ssh_log.py.

With --substitute a copy for the rehearsal is written: stored state files instead of SSH, a substitute log, its own
output directory, and one poll only.
argv: <v5> <v6 out> | <v6> <substitute out> --substitute <state .txt> <state .b64> <log> <out dir>
"""
import sys

sys.dont_write_bytecode = True


def read(p):
    return open(p, encoding='utf-8').read()


def edit(s, old, new):
    if s.count(old) != 1:
        sys.exit('not exactly once: ' + old[:70])
    return s.replace(old, new)


def line_starting(s, head):
    found = [x for x in s.split('\n') if x.startswith(head)]
    if len(found) != 1:
        sys.exit('not exactly one line: ' + head)
    return found[0] + '\n'


def write(path, s):
    if '\r' in s:
        sys.exit('raw carriage return')
    with open(path, 'x', encoding='utf-8', newline='\n') as f:
        f.write(s)
    print('WRITTEN', path)


if '--substitute' not in sys.argv:
    s = read(sys.argv[1])
    s = edit(s, line_starting(s, '# v5 (from v3'),
             '# v6 (from v5 by code/watch_v6/make_watch_v6.py, ruling 5e38e682): relay speed no longer exits; two relay cases do.\n')
    s = edit(s, line_starting(s, 'RACK='),
             'CLLOG=$T5/cl471_wayformer_training/raw/pipeline_local.log\n'
             'RREP=$B/records/watch_v6/relay_reported.txt\n')
    s = edit(s, 'OUT=$B/raw/watch_v3g_v5;', 'OUT=$B/raw/watch_v3g_v6;')
    table = line_starting(s, '    python -B "$B/code/watch_0013/relay_rate_v1.py"')
    s = edit(s, table, '')
    s = edit(s, line_starting(s, "    awk '/SLOWER_THAN_30PCT/"), '')
    s = edit(s, line_starting(s, '    [ -s "$F.slow" ]'), '')
    anchor = line_starting(s, '    NOW=$(')
    s = edit(s, anchor,
             '    python -B "$B/code/watch_0013/relay_rate_v1.py" "$CLLOG" > "$F.relay" || { echo "RELAY_SCRIPT_ERROR $F"; exit 6; }\n'
             '    python -B "$B/code/watch_v6/relay_cases_v1.py" "$F.txt" "$F.b64" "$CLLOG" > "$F.cases"'
             ' || { echo "RELAY_CASES_ERROR $F"; cat "$F.cases"; exit 6; }\n'
             "    grep '^HIT ' \"$F.cases\" | tr -d '\\r' | grep -Fxv -f <(tr -d '\\r' < \"$RREP\") > \"$F.cases_new\"\n"
             '    [ -s "$F.cases_new" ] && { echo "RELAY_CASE $F"; cat "$F.cases_new"; exit 5; }\n' + anchor)
    write(sys.argv[2], s)
else:
    s = read(sys.argv[1])
    txt, b64, log, out = sys.argv[4:8]
    ssh = line_starting(s, '  if python -B "$T5/cl131_post_seed2_tools')
    s = edit(s, ssh, '  if cat "%s" > "$F.b64" && cat "%s" > "$F.txt"; then\n' % (b64, txt))
    s = edit(s, line_starting(s, 'CLLOG='), 'CLLOG="%s"\n' % log)
    s = edit(s, 'OUT=$B/raw/watch_v3g_v6;', 'OUT="%s";' % out)
    s = edit(s, line_starting(s, '  if [ "$FAILS" -ge 3 ]'), '  echo "SUBSTITUTE_POLL_CLEAN $F"; exit 0\n')
    write(sys.argv[2], s)
