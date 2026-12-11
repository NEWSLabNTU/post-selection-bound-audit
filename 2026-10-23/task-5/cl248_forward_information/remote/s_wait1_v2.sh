V=/home/thsxw/cl131/cl248_fwdinfo/v2
for i in $(seq 1 175); do test -f $V/stage1.done && break; test -f $V/replay.rc && [ "$(cat $V/replay.rc)" != 0 ] && break; sleep 20; done
date -Iseconds; cd $V; for f in tests.rc replay.rc dry.rc stage1.started stage1.done; do echo "$f: $(cat $f 2>/dev/null)"; done
tail -4 tests.log; cat replay.stderr | tail -8; tail -15 dry.stderr; grep -E "Elapsed|Maximum resident" replay.time dry.time 2>/dev/null; ls -la dry_out replay_out 2>/dev/null
