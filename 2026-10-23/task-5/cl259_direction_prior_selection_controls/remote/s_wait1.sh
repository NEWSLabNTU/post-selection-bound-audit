V=/home/thsxw/cl131/cl259_dirprior/v1
for i in $(seq 1 165); do test -f $V/stage1.done && break; sleep 20; done
date -Iseconds; uptime; cd $V; for f in stage1.started stage1.done tests.rc dry.rc; do echo "$f: $(cat $f 2>/dev/null)"; done
tail -32 dry.stderr; grep -E "Elapsed|Maximum resident|Percent of CPU" dry.time 2>/dev/null; ls -la dry_out 2>/dev/null; true
