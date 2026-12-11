V=/home/thsxw/cl131/cl243_prior/v1
for i in $(seq 1 170); do test -f $V/stage1.done && break; sleep 20; done
date -Iseconds; cd $V; for f in tests.rc dry.rc stage1.started stage1.done; do echo "$f: $(cat $f 2>/dev/null)"; done
tail -5 tests.log; tail -30 dry.stderr; grep -E "Elapsed|Maximum resident" dry.time; ls -la dry_out 2>/dev/null
