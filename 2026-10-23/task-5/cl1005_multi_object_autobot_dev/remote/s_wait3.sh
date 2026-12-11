V=/home/thsxw/cl131/cl1005_multiobj/v3
for i in $(seq 1 160); do test -f $V/stage1.done && break; sleep 20; done
date -Iseconds; uptime; cd $V; for f in stage1.done tests.rc dry.rc; do echo "$f: $(cat $f 2>/dev/null)"; done
grep -v -E "UserWarning|_attn_layers.append" dry.stderr | tail -30; cat dry_out/CHECK_FAILED.json 2>/dev/null
grep -E "Elapsed|Maximum resident" dry.time 2>/dev/null; ls -la dry_out 2>/dev/null; true
