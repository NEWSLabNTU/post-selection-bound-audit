#!/usr/bin/env python3
"""CL447: watch v5 from v3 (both kept).  Supersedes watch_v3g_v4.sh, which never ran: the shell heredoc that saved
make_watch_v4.py turned the doubled backslash of tr's '\\r' into one, so a raw carriage return landed in the script.
Why a new watch at all: 0012's relay passed the 30% mark on 11-22 14:33 and nobody was told, because the comparison was a
manual step.  One exit is added: a newly finished relay above 30% (relay_rate_v1.py, the metric reported to the user).
Everything of v3 stays: flags, ack list, driver-gone, progress.  argv: <v3> <v5 out>"""
import sys

sys.dont_write_bytecode = True
s = open(sys.argv[1], encoding='utf-8').read()


def put(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)


put('#!/usr/bin/env bash\n', '#!/usr/bin/env bash\n'
    '# v5 (from v3 by code/watch_0013/make_watch_v5.py): also exits when a finished CL471 relay is more than 30% above 0005.\n')
put('OUT=$B/raw/watch_v3g_v3;', 'RACK=$B/records/watch_0013/relay_ack_v4.txt\nOUT=$B/raw/watch_v3g_v5;')
put('    LAST=$NOW\n', '    LAST=$NOW\n'
    '    python -B "$B/code/watch_0013/relay_rate_v1.py" "$T5/cl471_wayformer_training/raw/pipeline_local.log" > "$F.relay"'
    ' || { echo "RELAY_SCRIPT_ERROR $F"; exit 6; }\n'
    '    awk \'/SLOWER_THAN_30PCT/ && !/RUNNING/{print $1}\' "$F.relay" | tr -d \'\\r\''
    ' | grep -Fxv -f <(tr -d \'\\r\' < "$RACK") > "$F.slow"\n'
    '    [ -s "$F.slow" ] && { echo "RELAY_SLOWER $F"; cat "$F.slow"; exit 5; }\n')
assert '\r' not in s, 'raw carriage return'
with open(sys.argv[2], 'x', encoding='utf-8', newline='\n') as f:
    f.write(s)
print('WRITTEN', sys.argv[2])
