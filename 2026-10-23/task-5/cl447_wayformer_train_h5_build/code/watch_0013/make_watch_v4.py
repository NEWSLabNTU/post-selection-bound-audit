#!/usr/bin/env python3
"""CL447: watch v4 from v3 (kept).  Why: 0012's relay passed the 30% mark on 11-22 14:33 and nobody was told, because the
comparison was a manual step.  v4 adds one exit: a newly finished relay above 30% (relay_rate_v1.py, unchanged metric).
Everything of v3 stays: flags, ack list, driver-gone, progress.  argv: <v3> <v4 out>"""
import sys
s = open(sys.argv[1], encoding='utf-8').read()
def put(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)
put('#!/usr/bin/env bash\n', '#!/usr/bin/env bash\n'
    '# v4 (from v3 by code/watch_0013/make_watch_v4.py): also exits when a finished CL471 relay is more than 30% above 0005.\n')
put('OUT=$B/raw/watch_v3g_v3;', 'RACK=$B/records/watch_0013/relay_ack_v4.txt\nOUT=$B/raw/watch_v3g_v4;')
put('    LAST=$NOW\n', '    LAST=$NOW\n'
    '    python -B "$B/code/watch_0013/relay_rate_v1.py" "$T5/cl471_wayformer_training/raw/pipeline_local.log" > "$F.relay" || { echo "RELAY_SCRIPT_ERROR $F"; exit 6; }\n'
    '    awk \'/SLOWER_THAN_30PCT/ && !/RUNNING/{print $1}\' "$F.relay" | tr -d \'\r\' | grep -Fxv -f <(tr -d \'\r\' < "$RACK") > "$F.slow"\n'
    '    [ -s "$F.slow" ] && { echo "RELAY_SLOWER $F"; cat "$F.slow"; exit 5; }\n')
open(sys.argv[2], 'x', encoding='utf-8', newline='\n').write(s)
