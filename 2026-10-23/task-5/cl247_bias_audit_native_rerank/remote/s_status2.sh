date -Iseconds; uptime
V=/home/thsxw/cl131/cl247_bias/v2; cd $V; for f in tests.rc replay.rc dry.rc stage1.started stage1.done; do echo "$f: $(cat $f 2>/dev/null)"; done
tail -4 tests.log; tail -8 replay.stderr; cat replay_out/REPLAY.json 2>/dev/null | head -30; tail -15 dry.stderr; grep -E "Elapsed|Maximum resident" replay.time dry.time 2>/dev/null
